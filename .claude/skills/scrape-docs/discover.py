#!/usr/bin/env python3
"""页面发现：枚举站点全部文档页并做链接闭包。

用法:
    discover.py --entry https://developers.openai.com/api/docs
    discover.py --entry https://core.telegram.org/api     # 自动发现 llms.txt
    discover.py --entry https://example.com/docs --base /tmp/out --max-pages 5000

输出:
    <base>/urls.txt          全部候选页面（相对路径，每行一个）
    <base>/deadlinks.txt     确认 404 的引用（官方文档自身的死链）

发现策略（按顺序叠加，最后取并集并逐个探测）:
  1. 索引：/llms.txt、/docs/llms.txt、/api/llms.txt 等常见位置，
     并跟随索引中链到的其它 llms.txt（路由索引）。
  2. 入口页导航：GET 入口 HTML，抽站内 href。
  3. 链接闭包：反复抓取已发现页，抽正文里的站内链接，
     直到无新页面。
最后统一逐页探测（只记 200 为存在；探测状态可缓存）。
"""
import argparse
import json
import os
import re
import subprocess
import tempfile
from collections import deque
from urllib.parse import unquote, urlsplit

UA = "Mozilla/5.0"
# 文本里提取站内链接的两种语法
MD_RE = re.compile(r"\]\((/[^\s)]+)")          # markdown 链接
HTML_RE = re.compile(r'href="([^"]+)"')          # HTML href


def http(url, want=None):
    """GET url；若 want 指定内容类型子串则要求匹配。返回 (body, code)。"""
    r = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", "120", "-A", UA,
         "-w", "%{http_code}\t%{content_type}", url],
        stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        return "", "000"
    tail = r.stdout.rsplit("\n", 1)
    if len(tail) == 2 and "\t" in tail[1]:
        body, meta = tail
        code = meta.split("\t", 1)[0]
        if want and want not in meta:
            return body, meta
        return body, code
    return r.stdout, "200"


def norm_link(raw, base_path):
    """把链接文本规范成相对路径；非站内链接返回 None。"""
    if raw.startswith(("http://", "https://", "//", "tg://", "tel:",
                       "mailto:", "data:")):
        return None
    p = unquote(raw.split("#")[0].split("?")[0]).lstrip("/")
    if p.endswith(".md"):
        p = p[:-3]
    if not p:
        return None
    if p.startswith(("img/", "css/", "js/", "file/", "bin/")):
        return None
    first = p.split("/", 1)[0]
    if "." in first:                       # 外部域名（Telegram 常见）
        return None
    if not p.startswith(base_path):
        return None
    # 静态资源
    if p.split("/")[-1].rsplit(".", 1)[-1] in (
            "png", "jpg", "jpeg", "gif", "svg", "webp", "ico", "json",
            "pdf", "mp4", "zip", "txt", "js", "css", "xml"):
        return None
    return p


def discover_indexes(entry):
    """返回 (llms.txt 队列, 候选页面集)"""
    host = urlsplit(entry).netloc
    base_path = "/".join(urlsplit(entry).path.strip("/").split("/")[:1])
    candidates = {"/llms.txt"}
    for prefix in (base_path, "api", "api/docs", "docs"):
        candidates.add(f"/{prefix}/llms.txt")
    candidates = {c.rstrip("/") + "/llms.txt" if not c.endswith("llms.txt") else c
                  for c in candidates}
    # 从入口相对路径向上回溯
    candidates.add(f"/{base_path}/llms.txt")
    queue, seen, pages = deque(sorted(candidates)), set(), set()
    while queue:
        rel = queue.popleft()
        if rel in seen:
            continue
        seen.add(rel)
        body, code = http(f"https://{host}{rel}", "text/plain")
        if code != "200" or not body:
            continue
        for m in re.finditer(r"\]\((https?://[^)\s]+)\)", body):
            url = m.group(1)
            path = re.sub(r"^https?://[^/]+", "", url)
            if path.endswith("/llms.txt"):
                queue.append(path)
                continue
            if path.endswith(".md"):
                pages.add(unquote(path[:-3]).lstrip("/"))
            elif not path.endswith((".txt", ".json")):
                pages.add(unquote(path).lstrip("/"))
    return pages


def links_in(body, base_path):
    out = set()
    for rx in (MD_RE, HTML_RE):
        for m in rx.finditer(body):
            n = norm_link(m.group(1), base_path)
            if n:
                out.add(n)
    return out


def probe(pages, base_url):
    """批量探测页面，返回 (存在集, 404 集)"""
    exists, dead = set(), set()
    CHUNK = 60
    for i in range(0, len(pages), CHUNK):
        batch = pages[i:i + CHUNK]
        cfg = os.path.join(tempfile.gettempdir(), f"probe_{os.getpid()}.curl")
        with open(cfg, "w") as f:
            for p in batch:
                f.write(f"url = {base_url}/{p}.md\n")
        r = subprocess.run(
            ["curl", "-sS", "-Z", "--parallel-max", "8", "--max-time", "120",
             "-A", UA, "-w", "%{http_code}\t%{content_type}\t%{size_download}\t%{url}\n",
             "-K", cfg],
            stdin=subprocess.DEVNULL, capture_output=True, text=True,
            timeout=300)
        os.remove(cfg)
        for ln in (r.stdout or "").splitlines():
            ln = ln.strip()
            parts = ln.split("\t")
            if len(parts) != 4:
                continue
            c, ctype, size, u = parts
            p = unquote(u).replace(base_url + "/", "").lstrip("/")
            if p.endswith(".md"):
                p = p[:-3]
            # 站点对不存在的路径常返回 200/404 + text/markdown 但 body 是
            # 几百字节的占位（软404，claude 顶层旧路径 432-663B），真页再小
            # 也有 86B+（telegram）但那些不走 discover。取 256 居中：挡住
            # 占位页、不误杀真页。fetch 另有 0 字节硬守卫兜底。
            try:
                nbytes = int(size)
            except ValueError:
                nbytes = 0
            if c == "200" and "markdown" in ctype.lower() and nbytes > 256:
                exists.add(p)
            else:
                dead.add(p)
    return exists, dead


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entry", required=True, help="文档目录入口 URL")
    ap.add_argument("--base", default=".")
    ap.add_argument("--max-pages", type=int, default=8000)
    ap.add_argument("--no-closure", action="store_true",
                    help="跳过链接闭包（仅索引+导航）")
    args = ap.parse_args()

    entry = args.entry.rstrip("/")
    base_url = f"https://{urlsplit(entry).netloc}"
    base_path = urlsplit(entry).path.strip("/").split("/")[0] + "/"

    print(f"[索引] 枚举 llms.txt …")
    pages = discover_indexes(entry)
    print(f"[索引] 候选 {len(pages)} 页")

    body, code = http(entry, "text/html")
    pages |= links_in(body or "", base_path)
    print(f"[导航] 入口页累计候选 {len(pages)} 页")

    if not args.no_closure:
        seen = set(pages)
        frontier = set(pages)
        while frontier:
            batch = sorted(frontier)[:200]
            frontier -= set(batch)
            for p in batch:
                body, code = http(f"{base_url}/{p}.md")
                if code != "200":
                    continue
                for n in links_in(body, base_path):
                    if n not in seen:
                        seen.add(n)
                        frontier.add(n)
                        pages.add(n)
            print(f"[闭包] 已处理 {len(seen)}，累计候选 {len(pages)}")
            if len(seen) >= args.max_pages:
                break

    print(f"[探测] 逐个校验 {len(pages)} 个候选页面 …")
    exists, dead = probe(sorted(pages), base_url)
    print(f"[结果] 存在 {len(exists)}，404 {len(dead)}")

    os.makedirs(args.base, exist_ok=True)
    with open(os.path.join(args.base, "urls.txt"), "w") as f:
        for p in sorted(exists):
            f.write(p + "\n")
    with open(os.path.join(args.base, "deadlinks.txt"), "w") as f:
        for p in sorted(dead):
            f.write(p + "\n")
    json.dump({"count": len(exists), "dead": len(dead)},
              open(os.path.join(args.base, "summary.json"), "w"))
    print(f"[输出] {os.path.join(args.base, 'urls.txt')}")


if __name__ == "__main__":
    main()
