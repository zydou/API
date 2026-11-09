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
from urllib.parse import urlsplit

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
    origin = urlsplit(args.index_url)
    site = f"{origin.scheme}://{origin.netloc}"
    rows = []
    seen = set()
    for m in LINK_RE.finditer(text):
        url = m.group(1)
        # 只收录与索引同源（scheme+host）的页面。llms.txt 常混入站外链接
        # （GitHub、Colab、MCP 站点等），这些不是镜像目标，抽成 jobs 会
        # 被拼成 github/... 越界目录落盘。
        u = urlsplit(url)
        if (u.scheme, u.netloc) != (origin.scheme, origin.netloc):
            continue
        # 归一化：去查询串与 fragment。同一 .md 路径常带 ?generate-content=true
        # 之类版本变体，它们落到同一本地路径会互相覆盖，只保留首个（规范页）。
        canonical = f"{site}{u.path}"
        if canonical in seen:
            continue
        seen.add(canonical)
        # 从 URL 提取远端相对路径（去掉域名与 .md 后缀）
        path = u.path.lstrip("/")
        path = path[:-3] if path.endswith(".md") else path
        rows.append((path, canonical))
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
