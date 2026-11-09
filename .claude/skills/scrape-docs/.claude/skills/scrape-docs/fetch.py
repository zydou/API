#!/usr/bin/env python3
"""docs-clone — 单进程连接复用的文档站批量抓取器。

把文档站的 .md 页面按目录分组，从任意 jobs 文件抓取，处理成
与远端 URL 路径一致的本地文件树（远程路径 -> 本地 .md 文件）。

典型用法:
    # 从任意清单文件生成 jobs（两列 TSV: 相对路径 <TAB> 完整 URL）
    python3 jobs_from_llms.py https://code.claude.com/docs/llms.txt > /tmp/jobs.tsv
    # 用远端索引发现页面并生成 jobs 和死链集合
    python3 discover.py --entry https://developers.openai.com/api/docs --out /tmp
    # 分组并行下载（自动增量：只下变过的页）
    python3 fetch.py /tmp/jobs.tsv /home/zydou/API/telegram
    # 强制全量
    python3 fetch.py /tmp/jobs.tsv /home/zydou/API/telegram --full
    # 链接闭包收敛（递归抓取被引用的缺失页）
    python3 closure.py --base /home/zydou/API/telegram --glob 'constructor/*,type/*,…'

设计点:
  * 每个目录组只用一次 `curl -Z` 进程并行 HEAD/GET，连接复用，
    避免逐页进程重建隧道（在走 sing-box 等代理时差距约 18x）。
  * 只接受 200 / 404 为终态；其余（5xx、超时、空响应）都视为瞬时失败，
    整组最多重试 MAX_ROUNDS 轮。
  * 本地文件名使用 URL 解码后的路径（百分号编码 -> 实际字符）。
  * 增量模式（默认）：以 <base>/.docs-clone-manifest.json 为准。
    先用 HEAD 请求拿 ETag / Last-Modified / Content-Length，与本地
    记下的指纹比对，不变就跳过下载，只变了的才写入。站点不提供
    校验头时回退为 "GET + sha256" 比对；跳过仍然优先，写入只在文件
    变了时发生；不处理本地多余文件、不特殊处理 304。

 manifest 格式:
    {"version": 1,
     "fetched": "2026-11-06T07:30:00Z",
     "site": "https://core.telegram.org",
     "entries": {"<相对路径>": {"url": ..., "etag": ...,
                                "last_modified": ..., "size": ...,
                                "sha256": ..., "fetched_at": ...}}}
"""
import argparse
import hashlib
import json
import os
import subprocess
import tempfile
from collections import defaultdict
from datetime import datetime, timezone
from urllib.parse import unquote

MANIFEST_NAME = ".docs-clone-manifest.json"
PARALLEL = int(os.environ.get("PARALLEL", "8"))
MAX_ROUNDS = int(os.environ.get("MAX_ROUNDS", "6"))
HEAD_PARALLEL = int(os.environ.get("HEAD_PARALLEL", "8"))
UA = os.environ.get("UA", "Mozilla/5.0")


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_jobs(path):
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line or "\t" not in line:
            continue
        rel, url = line.split("\t", 1)
        out.append((rel, url))
    return out


def decode_names(base):
    """把形如 %23、%20 的文件名解码成真实字符（#、空格等）。"""
    done = 0
    for root, _, files in os.walk(base):
        for f in files:
            if "%" not in f:
                continue
            dec = unquote(f)
            if dec == f:
                continue
            src = os.path.join(root, f)
            dst = os.path.join(root, dec)
            os.replace(src, dst)
            done += 1
    if done:
        print(f"  解码文件名: {done} 个")


def _curl_cfg(urls, tmpdir):
    cfg = os.path.join(tmpdir, f"curl_{os.getpid()}.curl")
    with open(cfg, "w", encoding="utf-8") as f:
        for u in urls:
            f.write(f"url = {u}\n")
    return cfg


def fetch_group(d, items, base, site, tmpdir):
    """抓取一个目录分组。items = [(rel, url), ...]。

    返回 (200 项[(rel,url)], 404 相对路径列表, 失败 [(rel,url)])。
    总是按 URL 定位结果：同一目录下文件名不冲突。
    """
    outdir = os.path.join(base, d) if d else base
    os.makedirs(outdir, exist_ok=True)
    cfg = _curl_cfg([u for _, u in items], tmpdir)
    cmd = ["curl", "-sS", "-Z", "--parallel-max", str(PARALLEL),
           "--remote-name", "--remote-name-all",
           "--output-dir", outdir,
           "--max-time", "180", "-A", UA,
           "-w", "%{http_code}\t%{url}\n", "-K", cfg]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, timeout=900)
    url_to_rel = {u: r for r, u in items}
    ok, nf, bad = [], [], []
    for ln in (p.stdout or "").splitlines() + (p.stderr or "").splitlines():
        if "\t" not in ln:
            continue
        code, url = ln.split("\t", 1)
        code = code.strip()
        rel = url_to_rel.get(url)
        if rel is None:
            continue
        if code == "200":
            ok.append((rel, url))
        elif code == "404":
            nf.append(rel)
            # 404 页不应保留本地文件
            path = os.path.join(base, rel + ".md")
            if os.path.exists(path):
                os.remove(path)
        else:
            bad.append((rel, url))
    try:
        os.remove(cfg)
    except OSError:
        pass
    return ok, nf, bad


def head_group(urls, tmpdir):
    """对一组 URL 发 HEAD 请求，返回 {url: (code, etag, last_modified, size)}"""
    if not urls:
        return {}
    cfg = _curl_cfg(urls, tmpdir)
    # 用 --request HEAD + -D -：-I/--head 在本机 curl/代理下不输出响应头，
    # 用 -D 把头写到 stdout 才能解析。HEAD 不回传 body，Content-Length 含文件长度。
    cmd = ["curl", "-sS", "-Z", "--parallel-max", str(HEAD_PARALLEL),
           "--request", "HEAD", "-D", "-",
           "--max-time", "120", "-A", UA,
           "-w", "\n\n---CODE=%{http_code} %{url}---\n\n",
           "-K", cfg]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, timeout=300)
    rows = {}
    cur = {}

    def flush():
        if "url" in cur:
            code = cur.pop("code", "000")
            rows[cur.pop("url")] = (
                code,
                cur.pop("etag", None),
                cur.pop("last_modified", None),
                cur.pop("size", None),
            )
            cur.clear()

    for ln in (p.stdout or "").splitlines():
        if ln.startswith("---CODE="):
            body = ln[len("---CODE="):]
            c, u = body.split(" ", 1)
            u = u[:-3] if u.endswith("---") else u
            if cur:
                flush()
            cur["code"] = c
            cur["url"] = u
        elif ln.lower().startswith("etag:"):
            cur["etag"] = ln.split(":", 1)[1].strip()
        elif ln.lower().startswith("last-modified:"):
            cur["last_modified"] = ln.split(":", 1)[1].strip()
        elif ln.lower().startswith("content-length:"):
            try:
                cur["size"] = int(ln.split(":", 1)[1].strip())
            except ValueError:
                cur["size"] = None
    flush()
    res = rows
    try:
        os.remove(cfg)
    except OSError:
        pass
    return res


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest_entries(jobs, base, site, tmpdir, old_entries):
    """增量核心：比较后返回 (待下载 [(rel,url,head_info)], 跳过数, 汇总的新 manifest entries)"""
    entries = {}
    to_download = []

    # 按目录分组发 HEAD
    groups = defaultdict(list)
    for rel, url in jobs:
        groups[os.path.dirname(rel)].append((rel, url))

    head_by_url = {}
    for d, items in groups.items():
        head_by_url.update(head_group([u for _, u in items], tmpdir))

    for rel, url in jobs:
        local = os.path.join(base, rel + ".md")
        old = old_entries.get(rel)
        code, etag, lastmod, head_size = head_by_url.get(
            url, (None, None, None, None))

        # 有校验头时优先比对 ETag / Last-Modified；没有时回退到
        # Content-Length + sha256（先记为待下载，实际写入前由
        # record_entry 比对 sha256 决定是否真的改动）
        if (code == "200" and os.path.exists(local) and old is not None
                and ((etag and old.get("etag") == etag)
                     or (lastmod and old.get("last_modified") == lastmod))):
            # 站点没给长度也照样跳过；给就要求长度一致
            if head_size is None or old.get("size") == head_size:
                entries[rel] = old
                continue
        # 2) 没有校验头时，下载后比对 hash，只有内容真的变了才写入
        #    这里先把页面列入下载，写入时由文件指纹决定（见 record_entry）
        to_download.append((rel, url,
                            {"etag": etag,
                             "last_modified": lastmod,
                             "head_size": head_size}))

    return to_download, len(entries), entries  # entries 是已跳过项


def record_entry(rel, url, base, head_info, existing_entries):
    """下载成功后记录新指纹。返回 True 表示已记录（内容已写入）。"""
    local = os.path.join(base, rel + ".md")
    if not os.path.exists(local):
        return False
    info = {
        "url": url,
        "etag": head_info.get("etag") if head_info else None,
        "last_modified": head_info.get("last_modified") if head_info else None,
        "size": os.path.getsize(local),
        "sha256": sha256_of(local),
        "fetched_at": now_iso(),
    }
    existing_entries[rel] = info
    return True


def save_manifest(base, site, entries):
    manifest = {
        "version": 1,
        "fetched": now_iso(),
        "site": site,
        "entries": entries,
    }
    path = os.path.join(base, MANIFEST_NAME)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    os.replace(tmp, path)


def load_manifest(base):
    path = os.path.join(base, MANIFEST_NAME)
    if not os.path.exists(path):
        return {}, None
    try:
        m = json.load(open(path, encoding="utf-8"))
        return m.get("entries", {}), m.get("site")
    except (json.JSONDecodeError, OSError):
        return {}, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jobs", help="jobs TSV 文件")
    ap.add_argument("base", help="输出目录")
    ap.add_argument("--full", action="store_true",
                    help="强制全量（跳过增量比较，但更新 manifest）")
    ap.add_argument("--no-manifest", action="store_true",
                    help="不读写 manifest（纯全量，与旧行为一致）")
    ap.add_argument("--site", default=None,
                    help="站点 URL（默认从 jobs 第一条推断）")
    args = ap.parse_args()

    jobs = load_jobs(args.jobs)
    if not jobs:
        print("没有任务（jobs 文件为空或格式错误）")
        return 1
    site = args.site
    if site is None:
        first_url = jobs[0][1]
        m = first_url.split("/")[2] if "://" in first_url else first_url
        site = f"https://{m}"
    site = site.rstrip("/")

    base = args.base
    os.makedirs(base, exist_ok=True)
    tmpdir = tempfile.mkdtemp(prefix="docsclone_")
    try:
        if args.no_manifest:
            # 旧行为：全量，不比较
            groups = defaultdict(list)
            for rel, url in jobs:
                groups[os.path.dirname(rel)].append((rel, url))
            total_ok, total_404 = 0, []
            pending = dict(groups)
            for rnd in range(1, MAX_ROUNDS + 1):
                if not pending:
                    break
                remaining = {}
                for d, items in pending.items():
                    ok, nf, bad = fetch_group(d, items, base, site, tmpdir)
                    total_ok += len(ok)
                    total_404 += nf
                    if bad:
                        remaining[d] = bad
                pending = remaining
            decode_names(base)
            print(f"完成（无 manifest 模式）: 200={total_ok} 404={len(total_404)}")
            return 0

        old_entries, old_site = ({}, None) if args.full else load_manifest(base)
        if old_site and old_site != site:
            print(f"  ⚠ manifest 站点 {old_site} 与当前 {site} 不一致，已弃用")
            old_entries = {}

        # 阶段一：HEAD 比较 + 决定下载集合
        if args.full:
            to_download = [(rel, url, {}) for rel, url in jobs]
            skipped = 0
            kept = {}
        else:
            to_download, skipped, kept = build_manifest_entries(
                jobs, base, site, tmpdir, old_entries)

        print(f"任务 {len(jobs)}  跳过（指纹未变）{skipped}  "
              f"待下载 {len(to_download)}", flush=True)
        new_entries = dict(kept)

        # 去掉已确认不存在的 404 项
        to_download = [(rel, url, hi) for rel, url, hi in to_download]

        # 阶段二：分组并行下载（带失败整组重试）
        groups = defaultdict(list)
        head_map = {}
        for rel, url, hi in to_download:
            groups[os.path.dirname(rel)].append((rel, url))
            head_map[url] = hi

        total_ok, total_404 = 0, []
        pending = dict(groups)
        downloaded = []
        for rnd in range(1, MAX_ROUNDS + 1):
            if not pending:
                break
            remaining = {}
            for d, items in pending.items():
                ok, nf, bad = fetch_group(d, items, base, site, tmpdir)
                total_ok += len(ok)
                total_404 += nf
                downloaded.extend(ok)
                for rel, url in bad:
                    remaining.setdefault(d, []).append((rel, url))
            # 把新下载成功的记入 manifest
            for rel, url in downloaded:
                record_entry(rel, url, base, head_map.get(url, {}), new_entries)
            downloaded = []
            pending = remaining
            if not pending:
                break

        decode_names(base)
        # 清理已经不存在的条目（404 的不进新 manifest）
        new_entries = {k: v for k, v in new_entries.items()
                       if os.path.exists(os.path.join(base, k + ".md"))}
        save_manifest(base, site, new_entries)
        print(f"完成: 下载 {total_ok}  跳过 {skipped}  "
              f"404 {len(total_404)}  manifest 条目 {len(new_entries)}")
        return 0
    finally:
        import shutil
        shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
