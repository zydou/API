#!/usr/bin/env python3
"""完整性校验：检查已落盘的文档树是否完整、干净。

用法:
    check.py --base /home/zydou/API/telegram
    check.py --base /path/out --site https://core.telegram.org

校验项:
  1. 0 字节文件（抓取失败的残留）
  2. 非 Markdown 内容（HTML 正文混入）
  3. 确认的软 404（站点返回 200 但正文是 Page not found）
  4. 站内引用未落盘（正文里链了但目录里没有的页面）
  5. 死链（正文引用但实测 404 的路径）
输出: 体检报告，并把第 4 项写到 <base>/missing.txt 供补抓。
"""
import argparse
import os
import re
import subprocess
import tempfile
from urllib.parse import unquote

MD_RE = re.compile(r"\]\((/[^\s)]+)")
HTML_RE = re.compile(r'href="([^"]+)"')
SKIP_START = ("img/", "css/", "js/", "file/", "bin/")
SOFT404_RE = re.compile(r"<title>\s*Page not found\s*</title>", re.I)


def norm(p):
    p = unquote(p.split("#")[0].split("?")[0]).lstrip("/")
    if p.endswith(".md"):
        p = p[:-3]
    if not p or p.startswith(SKIP_START):
        return None
    first = p.split("/", 1)[0]
    if "." in first:
        return None
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--site", default="https://core.telegram.org")
    args = ap.parse_args()
    base = args.base
    print(f"体检目录: {base}\n")

    # 1/2/3. 文件质量
    empty, html, soft = [], [], []
    report_files = {"missing.txt", "missing-real.txt", "summary.json"}
    allfiles = []
    for root, _, files in os.walk(base):
        for f in files:
            if f in report_files:
                continue
            allfiles.append(os.path.join(root, f))
    for fp in allfiles:
        if os.path.getsize(fp) == 0:
            empty.append(os.path.relpath(fp, base))
        elif fp.endswith(".md"):
            head = open(fp, encoding="utf-8", errors="ignore").read(2048)
            if head.startswith("<!DOCTYPE") or head.startswith("<html"):
                html.append(os.path.relpath(fp, base))
            if SOFT404_RE.search(head):
                soft.append(os.path.relpath(fp, base))
    md_count = sum(1 for f in allfiles if f.endswith(".md"))
    print(f"  总文件 {len(allfiles)}，.md {md_count}")
    print(f"  0 字节: {len(empty)}", empty[:5] if empty else "")
    print(f"  HTML 正文混入: {len(html)}", html[:5] if html else "")
    print(f"  软 404 正文: {len(soft)}", soft[:5] if soft else "")

    # 4/5. 引用完整性
    have = {unquote(os.path.relpath(fp, base)[:-3])
            for fp in allfiles if fp.endswith(".md")}
    refs = set()
    for fp in allfiles:
        if not fp.endswith(".md"):
            continue
        t = open(fp, encoding="utf-8", errors="replace").read()
        for rx in (MD_RE, HTML_RE):
            for m in rx.finditer(t):
                n = norm(m.group(1))
                if n:
                    refs.add(n)
    missing = sorted(refs - have)
    print(f"  站内引用 {len(refs)}，未落盘 {len(missing)}")
    if missing:
        with open(os.path.join(base, "missing.txt"), "w") as f:
            f.write("\n".join(missing) + "\n")

    # 5. 探测死链（只对未落盘的引用）
    if missing:
        cfg = os.path.join(tempfile.gettempdir(),
                           "chk_" + str(os.getpid()) + ".curl")
        with open(cfg, "w") as f:
            for p in missing:
                f.write(f"url = {args.site.rstrip('/')}/{p}.md\n")
        r = subprocess.run(
            ["curl", "-sS", "-Z", "--parallel-max", "8", "--max-time", "120",
             "-A", "Mozilla/5.0", "-w", "%{http_code} %{url}\n", "-K", cfg],
            stdin=subprocess.DEVNULL, capture_output=True, text=True,
            timeout=300)
        os.remove(cfg)
        dead, real = [], []
        for ln in (r.stdout or "").splitlines():
            ln = ln.strip()
            if ln[:3].isdigit() and " " in ln:
                code, url = ln.split(" ", 1)
                path = url.replace(args.site.rstrip("/") + "/", "")[:-3]
                (dead if code == "404" else real).append(path)
        print(f"  其中真死链（404）: {len(dead)}")
        print(f"  其中可补抓（200）: {len(real)}")
        if real:
            with open(os.path.join(base, "missing-real.txt"), "w") as f:
                f.write("\n".join(real) + "\n")


if __name__ == "__main__":
    main()
