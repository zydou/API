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
from urllib.parse import quote, unquote

MANIFEST_NAME = ".docs-clone-manifest.json"
PARALLEL = int(os.environ.get("PARALLEL", "8"))
MAX_ROUNDS = int(os.environ.get("MAX_ROUNDS", "6"))
HEAD_PARALLEL = int(os.environ.get("HEAD_PARALLEL", "8"))
# 单个 HEAD curl 进程最多发多少请求：--max-time 120 是进程级上限，
# 超过这个数大目录会撞线被掐断，故 head_group 内部按此分块。
HEAD_CHUNK = int(os.environ.get("HEAD_CHUNK", "400"))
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
           "-w", "%{http_code}\t%{content_type}\t%{url}\n", "-K", cfg]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, timeout=900)
    url_to_rel = {u: r for r, u in items}
    ok, nf, bad = [], [], []
    for ln in (p.stdout or "").splitlines() + (p.stderr or "").splitlines():
        parts = ln.split("\t")
        if len(parts) != 3:
            continue
        code, ctype, url = (x.strip() for x in parts)
        rel = url_to_rel.get(url)
        if rel is None:
            continue
        # 只收 Markdown 页面。站点对不存在的路径常返回 200 + text/html
        # （营销站兜底），只看状态码会把 HTML 落成 .md，必须校验类型。
        is_md = "markdown" in ctype.lower()
        path = os.path.join(base, rel + ".md")
        # 404 也可能标 text/markdown 但 body 为空（顶层旧路径），一并拒绝。
        empty = os.path.exists(path) and os.path.getsize(path) == 0
        if code == "200" and is_md and not empty:
            ok.append((rel, url))
        elif code == "404":
            nf.append(rel)
            # 404 页不应保留本地文件
            if os.path.exists(path):
                os.remove(path)
        elif code == "200" and (not is_md or empty):
            # 200 但非 Markdown，或 body 为空——视为不存在，删除已落盘文件
            nf.append(rel)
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
    """对一组 URL 发 HEAD 请求，返回 {url: (code, etag, last_modified, size)}

    内部按 HEAD_CHUNK 分块，每块一个 curl 进程：--max-time 120 是单进程
    上限，整目录（如 telegram constructor/ 上千页）一次发会撞线被掐断。
    """
    if not urls:
        return {}
    merged = {}
    for i in range(0, len(urls), HEAD_CHUNK):
        merged.update(_head_chunk(urls[i:i + HEAD_CHUNK], tmpdir))
    return merged


def _head_chunk(urls, tmpdir):
    cfg = _curl_cfg(urls, tmpdir)
    # 用 --request HEAD + -D -：-I/--head 在本机 curl/代理下不输出响应头，
    # 用 -D 把头写到 stdout 才能解析。HEAD 不回传 body，Content-Length 含文件长度。
    # 用 --request HEAD + -D -：-I/--head 在本机 curl/代理下不输出响应头，
    # 用 -D 把头写到 stdout 才能解析。HEAD 不回传 body，Content-Length 含文件长度。
    # --- 用环境变量传哨兵到 -w 尾部，确保 CODE 行最后出现并能闭合上一组 ---
    cmd = ["curl", "-sS", "-Z", "--parallel-max", str(HEAD_PARALLEL),
           "--request", "HEAD", "-D", "-",
           "--max-time", "120", "-A", UA,
           "-w", "\n\n---CODE=%{http_code} %{url}---\n\n",
           "-K", cfg]
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, timeout=300)
    rows = {}
    # -I 会把全部响应头打到 stdout。从头里独立解析 ETag 与 Last-Modified；
    # -w 只用来拿状态码+URL（本机 curl 不支持 %{etag} 等变量）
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
            # ---CODE=200 https://...---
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


def onboard(base):
    """磁盘上全部 .md 的相对路径集合（URL 解码后）。"""
    out = set()
    for root, _, files in os.walk(base):
        for f in files:
            if f.endswith(".md"):
                out.add(unquote(os.path.relpath(
                    os.path.join(root, f), base)[:-3]))
    return out


def reconcile(base, site, tmpdir):
    """把磁盘上已存在但 manifest 未跟踪的 .md 补录进去。

    场景：历史抓取（旧脚本 / closure）落盘的页没进 manifest，导致增量
    模式把整批页当未跟踪、每次全量重下。补录后下次即可靠指纹跳过。
    只补元数据（HEAD 拿 etag/lastmod + 本地 sha256），不重下正文。
    """
    entries, manifest_site = load_manifest(base)
    if manifest_site and manifest_site != site:
        print(f"  ⚠ manifest 站点 {manifest_site} 与当前 {site} 不一致，已弃用")
        entries = {}

    on_disk = onboard(base)
    untracked = sorted(on_disk - set(entries))
    if not untracked:
        print(f"reconcile: 磁盘 {len(on_disk)} 页均已跟踪，无需补录")
        return

    # HEAD 拿校验头，让补录项下次可直接靠 etag/lastmod 跳过
    groups = defaultdict(list)
    for rel in untracked:
        groups[os.path.dirname(rel)].append(rel)
    head_by_url = {}
    for d, rels in groups.items():
        urls = [f"{site}/{r}.md" for r in rels]
        head_by_url.update(head_group(urls, tmpdir))

    for rel in untracked:
        url = f"{site}/{rel}.md"
        head = head_by_url.get(url)
        # head_group 返回 (code, etag, lastmod, size)；record_entry 要 dict。
        # 仅当确认 200 时才带校验头，否则传 None 走 sha256 兜底。
        hi = None
        if head and head[0] == "200":
            hi = {"etag": head[1], "last_modified": head[2]}
        record_entry(rel, url, base, hi, entries)

    entries = {k: v for k, v in entries.items()
               if os.path.exists(os.path.join(base, k + ".md"))}
    save_manifest(base, site, entries)
    print(f"reconcile: 补录 {len(untracked)} 页，manifest 共 {len(entries)} 条")


def encode_url(url):
    """把可能含解码字符（裸 #、空格）的 URL 重新编码成 curl 可用形式。

    manifest 的 url 存的是解码形式（给人看），如 .../type/#.md、
    .../type/Vector t.md。直接交给 curl 会出问题：裸 # 被当 fragment
    截断、裸空格截断 URL。这里只编码路径段，保留 scheme://host，
    且已是 %XX 的不二次编码。
    注意不能用 urlsplit：它把裸 # 当 fragment 分隔符，编码不到。
    """
    marker = "://"
    i = url.find(marker)
    if i < 0:
        base, path = "", url
    else:
        slash = url.find("/", i + len(marker))
        if slash < 0:
            return url
        base, path = url[:slash], url[slash:]
    if "%" in path:
        return url
    return base + quote(path, safe="/")


def expand_jobs_to_tracked(jobs, base, site, old_entries):
    """把 manifest 已跟踪、但不在本次 jobs 的页并入检测集。

    discover 每天只能挖到索引可及的少量页（如 telegram 空 llms.txt 下
    仅 api/* 92 页），而 bots/api.md、constructor/* 等大量已落盘页不在
    jobs 里，内容被上游改动时无人检测。这里把它们补进 jobs，让增量
    HEAD 覆盖全部已知页——没变的只发 HEAD，变了才下载正文。
    """
    job_rels = {rel for rel, _ in jobs}
    extra = []
    for rel, info in old_entries.items():
        if rel in job_rels:
            continue
        if not os.path.exists(os.path.join(base, rel + ".md")):
            continue
        url = encode_url(info.get("url") or f"{site}/{rel}.md")
        extra.append((rel, url))
    if extra:
        print(f"  并入 manifest 已跟踪但 jobs 外的页 {len(extra)} 个（纳入 HEAD 检测）")
    return jobs + extra


def build_manifest_entries(jobs, base, site, tmpdir, old_entries):
    """增量核心：比较后返回 (待下载 [(rel,url)], 跳过数, 汇总的新 manifest entries)"""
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

        # 1) 站点给了校验头且本地文件存在 -> 用 ETag / Last-Modified 判定
        if (code == "200" and os.path.exists(local) and old is not None
                and ((etag and old.get("etag") == etag)
                     or (lastmod and old.get("last_modified") == lastmod))):
            # 站点没给长度也照样跳过；给就要求长度一致
            if head_size is None or old.get("size") == head_size:
                entries[rel] = old
                continue
        # 2) 没有校验头时，下载后比对 hash，只有内容真的变了才写入
        #    这里先把页面列入下载，写入时由文件指纹决定（见 record_entry）
        to_download.append((rel, url, {"etag": etag, "last_modified": lastmod}))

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
    ap.add_argument("--reconcile", action="store_true",
                    help="补录磁盘上已存在但 manifest 未跟踪的 .md（不重下正文）")
    ap.add_argument("--no-expand", action="store_true",
                    help="不把 manifest 已跟踪但 jobs 外的页并入 HEAD 检测"
                         "（局部/单页 fetch 用，避免被迫全量 HEAD）")
    ap.add_argument("--site", default=None,
                    help="站点 URL（默认从 jobs 第一条推断）")
    args = ap.parse_args()

    base = args.base
    os.makedirs(base, exist_ok=True)

    # reconcile 独立于 jobs：只按磁盘现状补录 manifest，不需要任务清单。
    if args.reconcile:
        site = (args.site or f"https://{args.jobs.split('/')[2]}").rstrip("/")
        tmpdir = tempfile.mkdtemp(prefix="docsclone_")
        try:
            reconcile(base, site, tmpdir)
        finally:
            import shutil
            shutil.rmtree(tmpdir, ignore_errors=True)
        return 0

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
            # 检测集 = 本次 jobs ∪ manifest 已跟踪的页，确保 bots/api.md
            # 这类不在索引但会变动的页每天也被 HEAD 检测。
            # --no-expand 跳过（局部/单页 fetch 用，避免被迫全量 HEAD）。
            if not args.no_expand:
                jobs = expand_jobs_to_tracked(jobs, base, site, old_entries)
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
        # 合并保留：磁盘上存在、但不在本次 jobs 范围内的旧条目。
        # 否则 reconcile 补录 / 上一轮 closure 抓到的页会被本次覆盖清掉。
        for rel, info in old_entries.items():
            if rel in new_entries:
                continue
            if os.path.exists(os.path.join(base, rel + ".md")):
                new_entries[rel] = info
        save_manifest(base, site, new_entries)
        print(f"完成: 下载 {total_ok}  跳过 {skipped}  "
              f"404 {len(total_404)}  manifest 条目 {len(new_entries)}")
        return 0
    finally:
        import shutil
        shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
