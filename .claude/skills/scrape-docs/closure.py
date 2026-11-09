#!/usr/bin/env python3
"""链接闭包收敛：反复扫描已落盘 .md，抓取被引用但缺失的页面。

对生成页型站点（每个方法/构造体/类型一页）特别有用：索引通常不是全集，
必须靠正文里的引用挖出历史/废弃/新增页面。

用法:
    closure.py --base /home/zydou/API/telegram
    closure.py --base /path/out --only 'constructor/,type/,method/,bots/api/*'
    closure.py --base /path/out --only 'docs/**' --unloader none

收敛判据: 一轮扫描后未发现任何待抓页面。
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from urllib.parse import unquote

# 复用 fetch.py 的 manifest 读写，让闭包抓到的页也进增量索引。
# 以脚本所在目录为导入根（python -I 不含 cwd，需显式加）。
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import encode_url, load_manifest, record_entry, save_manifest  # noqa: E402

UA = "Mozilla/5.0"
MD_RE = re.compile(r"\]\((/[^\s)]+)")          # markdown 链接
HTML_RE = re.compile(r'href="([^"]+)"')          # HTML href


def onboard(base):
    """已落盘路径集合（URL 解码后）"""
    out = set()
    for root, _, files in os.walk(base):
        for f in files:
            if f.endswith(".md"):
                out.add(unquote(os.path.relpath(
                    os.path.join(root, f), base)[:-3]))
    return out


def norm(p):
    """规范化站内路径；返回 None 表示非目标。"""
    # 拦截带 scheme 的站外绝对链接（https://claude.ai/... 等），
    # 否则会被当成相对路径抽出，拼出 https:/host/... 畸形 URL。
    if p.startswith(("http://", "https://", "//", "tg://", "tel:",
                     "mailto:", "data:")):
        return None
    p = unquote(p.split("#")[0].split("?")[0]).lstrip("/")
    if p.endswith(".md"):
        p = p[:-3]
    if not p:
        return None
    if p.startswith(("img/", "css/", "js/", "file/", "bin/")):
        return None
    first = p.split("/", 1)[0]
    # 站外域名两种形态都要挡：`host.com/...`（首段含 .）和 scheme 残片
    # `https:/...`（首段含 :，来自 https:// 被上面 lstrip('/') 削成一个斜杠）。
    if "." in first or ":" in first:
        return None
    if p.split("/")[-1].rsplit(".", 1)[-1] in (
            "png", "jpg", "jpeg", "gif", "svg", "webp", "ico", "json",
            "pdf", "mp4", "zip", "txt", "js", "css", "xml"):
        return None
    return p


def scan(base):
    """扫描全部已落盘 .md，返回被引用的站内路径集合"""
    refs = set()
    for root, _, files in os.walk(base):
        for f in files:
            if not f.endswith(".md"):
                continue
            txt = open(os.path.join(root, f), encoding="utf-8",
                       errors="replace").read()
            for rx in (MD_RE, HTML_RE):
                for m in rx.finditer(txt):
                    n = norm(m.group(1))
                    if n:
                        refs.add(n)
    return refs


def fetch(d, urls, base, site):
    # 只抓 .md 页。闭包扫描可能从正文引用里拼出 .txt / .ipynb / 无后缀的
    # 站外资源（如 llms-full.txt、GitHub blob），curl --remote-name 会把
    # 它们照写盘，污染镜像树。非 .md 一律不入组。
    urls = [u for u in urls if u.endswith(".md")]
    if not urls:
        return [], {}, [], []
    outdir = os.path.join(base, d)
    os.makedirs(outdir, exist_ok=True)
    cfg = os.path.join(tempfile.gettempdir(),
                       "curl_" + str(os.getpid()) + ".curl")
    with open(cfg, "w") as f:
        for u in urls:
            f.write(f"url = {u}\n")
    r = subprocess.run(
        ["curl", "-sS", "-Z", "--parallel-max", "8",
         "--remote-name", "--remote-name-all",
         "--output-dir", outdir, "--max-time", "180", "-A", UA,
         "-w", "%{http_code}\t%{content_type}\t%{url}\n", "-K", cfg],
        stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=600)
    os.remove(cfg)
    ok, ok_urls, nf, bad = [], {}, [], []
    for ln in (r.stdout or "").splitlines() + (r.stderr or "").splitlines():
        parts = ln.strip().split("\t")
        if len(parts) != 3:
            continue
        code, ctype, url = (x.strip() for x in parts)
        path = url.replace(site + "/", "")[:-3]
        # 站点对不存在的路径常返回 200 + text/html 兜底页，
        # 只看状态码会把 HTML 落成 .md，必须校验类型。
        is_md = "markdown" in ctype.lower()
        if code == "200" and is_md:
            ok.append(path)
            ok_urls[path] = url
        elif code == "404":
            nf.append(path)
            fp = os.path.join(outdir, url.rsplit("/", 1)[-1])
            if os.path.exists(fp):
                os.remove(fp)
        elif code == "200" and not is_md:
            # 200 但非 Markdown（HTML 兜底）——视为不存在
            nf.append(path)
            fp = os.path.join(outdir, url.rsplit("/", 1)[-1])
            if os.path.exists(fp):
                os.remove(fp)
        else:
            bad.append(url)
    return ok, ok_urls, nf, bad


def match(path, patterns):
    for pat in patterns:
        if pat.endswith("/*"):
            if path.startswith(pat[:-1]):
                return True
        elif path == pat:
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True, help="已落盘目录根")
    ap.add_argument("--site", default=None,
                    help="站点 URL（默认从 jobs/发现文件推断；不传则用 base 名推测）")
    ap.add_argument("--only", nargs="*", default=None,
                    help="仅闭包这些路径前缀，如 constructor/ type/ method/")
    ap.add_argument("--rounds", type=int, default=8)
    args = ap.parse_args()

    site = args.site
    if site is None:
        # 约定：--site 必须显式给出；否则用 https://core.telegram.org 兜底
        site = os.environ.get("DOCS_SITE", "https://core.telegram.org")
    site = site.rstrip("/")

    # 增量索引：闭包抓到的页也记入 manifest，否则 CI 每天会把这些
    # 「索引未列、仅正文引用可达」的页当未跟踪全量重下。
    entries, manifest_site = load_manifest(args.base)
    if manifest_site and manifest_site != site:
        print(f"  ⚠ manifest 站点 {manifest_site} 与当前 {site} 不一致，已弃用")
        entries = {}

    dead = set()
    for rnd in range(1, args.rounds + 1):
        have = onboard(args.base)
        refs = scan(args.base)
        if args.only:
            refs = {r for r in refs if match(r, args.only)}
        todo = sorted(refs - have - dead)
        print(f"--- 第 {rnd} 轮：引用 {len(refs)}，已落盘 {len(have)}，"
              f"待抓 {len(todo)} ---", flush=True)
        if not todo:
            print("闭包收敛")
            save_manifest(args.base, site, entries)
            print(f"    manifest 条目 {len(entries)}")
            return 0
        groups = defaultdict(list)
        for p in todo:
            # p 是解码后的相对路径（可能含 #、空格），拼 URL 需重新编码，
            # 否则裸 # 被当 fragment、空格截断 URL（同 expand 的坑）。
            groups[os.path.dirname(p)].append(encode_url(f"{site}/{p}.md"))
        added = 0
        for d, urls in sorted(groups.items()):
            for _ in range(3):
                ok, ok_urls, nf, bad = fetch(d, urls, args.base, site)
                added += len(ok)
                for p in ok:
                    record_entry(p, ok_urls.get(p, encode_url(f"{site}/{p}.md")),
                                 args.base, None, entries)
                dead |= {unquote(x) for x in nf}
                if not bad:
                    break
        print(f"    新增 {added}，确认 404 累计 {len(dead)}", flush=True)

    save_manifest(args.base, site, entries)
    print(f"    manifest 条目 {len(entries)}")


if __name__ == "__main__":
    main()
