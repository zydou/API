#!/usr/bin/env python3
"""从 llms.txt 索引生成 jobs 清单（两列 TSV: 相对路径<TAB>URL）。

用法:
    jobs_from_llms.py https://code.claude.com/docs/llms.txt [--base PATH]
    jobs_from_llms.py https://core.telegram.org/llms.txt --append-existing /path/base

说明:
  * 每个 llms.txt 条目的 [标题](https://…/*.md) 都取 URL 中的路径。
  * 默认以 PATH 下实际已落盘的文件打补丁（--append-existing 时仅输出缺失）。
  * 非 .md 的条目（.txt 索引、.json 数据文件）按需保留，用 --include 决定。
"""
import argparse
import os
import re
import subprocess
import sys

LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")


def get(url):
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", "120",
                        "-A", "Mozilla/5.0", url],
                       stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, timeout=300)
    return r.stdout if r.returncode == 0 else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("index_url")
    ap.add_argument("--base")
    ap.add_argument("--append-existing", metavar="DIR",
                    help="跳过该目录下已存在的页面")
    args = ap.parse_args()

    text = get(args.index_url)
    rows = []
    seen = set()
    for m in LINK_RE.finditer(text):
        url = m.group(1)
        if url in seen:
            continue
        seen.add(url)
        # 从 URL 提取远端相对路径（去掉域名与 .md 后缀）
        path = re.sub(r"^https?://[^/]+/", "", url)
        path = path[:-3] if path.endswith(".md") else path
        rows.append((path, url))
    print(f"# {len(rows)} 个条目", file=sys.stderr)

    if args.append_existing:
        have = set()
        for root, _, files in os.walk(args.append_existing):
            for f in files:
                have.add(os.path.relpath(os.path.join(root, f),
                                         args.append_existing)[:-3]
                         .removesuffix(".md"))
        rows = [r for r in rows if r[0] not in have]

    for rel, url in rows:
        print(f"{rel}\t{url}")


if __name__ == "__main__":
    main()
