#!/usr/bin/env python3
"""递归爬取分层 llms.txt，生成 jobs 清单（两列 TSV: 相对路径<TAB>完整 URL）。

适用于 OpenAI 这类文档站：主 llms.txt 只列子索引和少量页，
真正的页面分散在各区块的子 llms.txt 里，且各区块 URL 前缀不一致
（/api/docs/guides/、/api/reference/、/plugins/ …），无法用单一
站点前缀拼接。本脚本沿 llms.txt 指针递归，收集全部 .md 页及其完整 URL。

用法:
    jobs_from_llms_tree.py https://developers.openai.com/llms.txt > jobs.tsv

说明:
  * 只收录与入口同站域名的 .md 页；站外链接（其它域名）忽略。
  * 子 llms.txt（路径以 llms.txt 结尾）入队递归，不作为页面输出。
  * 同一 URL 只输出一次。
"""
import argparse
import re
import subprocess
import sys
from collections import deque
from urllib.parse import urlparse

LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")


def get(url):
    r = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", "60", "-A", "Mozilla/5.0", url],
        stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120)
    return r.stdout if r.returncode == 0 else ""


def rel_of(url):
    """完整 URL -> 相对路径（去域名、去 .md 后缀）。"""
    path = urlparse(url).path.lstrip("/")
    return path[:-3] if path.endswith(".md") else path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("index_url", help="入口 llms.txt URL")
    ap.add_argument("--include-index", action="store_true",
                    help="同时输出各 llms.txt 索引本身（默认只输出 .md 页）")
    args = ap.parse_args()

    origin = urlparse(args.index_url)
    site = f"{origin.scheme}://{origin.netloc}"

    seen_idx, pages = set(), {}
    queue = deque([args.index_url])
    while queue:
        idx = queue.popleft()
        if idx in seen_idx:
            continue
        seen_idx.add(idx)
        body = get(idx)
        if args.include_index:
            pages.setdefault(rel_of(idx), idx)
        for m in LINK_RE.finditer(body):
            url = m.group(1)
            host = urlparse(url).netloc
            # 只跟同站域名（含子域）
            if not host.endswith(origin.netloc.split(".", 1)[-1]):
                continue
            if url.endswith("llms.txt"):
                queue.append(url)
            elif url.endswith(".md"):
                pages.setdefault(rel_of(url), url)

    print(f"# 爬 {len(seen_idx)} 个 llms.txt，得 {len(pages)} 页", file=sys.stderr)
    for rel, url in sorted(pages.items()):
        print(f"{rel}\t{url}")


if __name__ == "__main__":
    main()
