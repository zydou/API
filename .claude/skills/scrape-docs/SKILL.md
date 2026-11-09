---
name: scrape-docs
description: 抓取文档站的 Markdown 内容到本地目录。适用于镜像、备份、离线查阅、或向向量/检索系统灌入第三方 API 文档。触发词：抓取文档、scrape docs、镜像文档、下载 .md 文档、llms.txt。
---

# scrape-docs

把文档站（Mintlify/Starlight/VitePress 等现代文档站）的 Markdown 页面批量抓到本地，保留原始目录结构。

**驱动**（本 skill 目录下，全部用 Python 3 标准库 + curl，无额外依赖）：

| 脚本 | 作用 |
|---|---|
| `discover.py` | 从入口 URL 发现全部页面（索引 + 导航 + 链接闭包），并输出 `urls.txt` 和 `deadlinks.txt` |
| `jobs_from_llms.py` | 从已知的 `llms.txt` 生成 jobs 清单（TSV：相对路径<TAB>URL） |
| `fetch.py` | 按目录分组，用单进程 `curl -Z` 连接复用下载，输出到本地树 |
| `closure.py` | 链接闭包收敛：反复扫描已落盘 `.md`，补抓正文引用但缺失的页面 |
| `check.py` | 完整性体检：0 字节 / HTML 混入 / 软 404 / 未落盘引用 / 死链 |

路径约定：**远端 URL 路径 → 本地 `.md` 文件名**。例如 `https://x.com/a/b.md` → `<输出目录>/a/b.md`。

## 前置条件

- Python 3.10+（仅标准库）
- curl 7.81+（需要 `-Z` 并行与 `-w %{http_code}`）
- 无需任何第三方包

## 典型流程

```bash
S=.claude/skills/scrape-docs
OUT=~/API/mysite

# 1. 如果只想用官方索引：直接生成 jobs
python3 -I $S/jobs_from_llms.py https://developers.notion.com/llms.txt > /tmp/jobs.tsv

# 2. 如果索引不完整或没有：用 discover 发现全部页面（含链接闭包）
python3 -I $S/discover.py --entry https://core.telegram.org/api --base /tmp/discovery
#    输出 /tmp/discovery/urls.txt（相对路径，每行一个）

# 3. 下载
python3 -I $S/fetch.py /tmp/jobs.tsv "$OUT"

# 4. 闭包收敛（生成页型站点必做，重复直到无新增）
python3 -I $S/closure.py --base "$OUT" --site https://core.telegram.org \
    --only 'constructor/*' 'type/*' 'method/*' 'bots/api/*'

# 5. 体检
python3 -I $S/check.py --base "$OUT" --site https://core.telegram.org
```

> `python3 -I`（isolated 模式）避免当前目录里的 `json.py` 之类文件污染解释器。

## Gotchas（实际踩过的坑）

1. **索引不是全集。** Telegram 的 `llms.txt` 只有 35 条，实际页面 3800+；
   Claude Code 的索引列 228 页，实际还多 7 个未被索引的栏目页。
   永远不要把 `llms.txt` 当作完整清单。
   对策：`discover.py` 用「索引 + 入口导航 + 链接闭包」三源取并集，
   `closure.py` 再按正文引用收敛。

2. **生成页型站点的索引会系统性漏页。** Telegram `/schema` 只列当前
   schema，链接闭包多挖出 102 个历史/废弃页面
   （`constructor/decryptedMessageMediaPhoto` 等）。
   对策：生成页（`method/`、`constructor/`、`type/`、`bots/api/types/`）
   必须跑 `closure.py`。

3. **逐页进程调 curl 慢 18 倍。** 每个 curl 子进程要重建一次隧道；
   走 sing-box 等代理时每次约 1.4 秒，3456 页跑 2 小时+。
   对策：`fetch.py` 用**单进程** `curl -Z --parallel-max 8` + `--remote-name`
   按目录分组下载，同一次进程内连接复用，实测 12.5 页/秒。

4. **`curl -o` 不支持 `%{urlpath}`/`%{#url}` 模板。**
   也没有"按 URL 路径落盘"的选项，`--remote-name` 只给 basename。
   对策：按目录分组 + `--output-dir`，basename 在同目录内本不冲突。

5. **站点对不存在的页面返回软 404。** Telegram 对不存在的页面返回
   HTTP 200 且正文是 `<title>Page not found</title>`（固定 ~4744 字节）。
   只看状态码会把这些误判为存在。
   对策：`check.py` 检查正文里的 `Page not found` 标记；
   判断"某页面存在"前，先验证 `<title>`。

6. **本地文件名必须 URL 解码。** `type/%23`（TL 的裸类型 `#`）和
   `type/Vector t`（含空格）这类路径，用 `--remote-name` 会写成
   `%23.md`、`Vector%20t.md`。
   `fetch.py` 的 `decode_names()` 抓完后自动解码成 `type/#.md`、`type/Vector t.md`。

7. **探测清单必须统一剥 `.md`。** 若引用里已带 `.md` 又拼接一次 `.md`，
   会产生 106 个假 404（模型卡在 OpenAI 站就是这样误报的）。
   所有脚本的路径归一化都统一 `p.removesuffix('.md')` 再操作。

8. **Markdown 正文里大量 `file/`、`_mintlify/`、`cdn/` 资源链接。**
   它们不是页面，过滤掉即可；但别把它们写进候选清单去探测。
   判定：以 `/` 开头 + 素材目录前缀，或含 `://`、`.png/.js/.css` 等后缀。

9. **错误页可能被写成正常文件。** 站点返回 404 的同时某些站点会把
   错误页落成文件（Claude 官方站对不存在的页面在 `.md` 模式下返回
   "Page Not Found" 正文但状态码不统一）。
   `fetch.py` 只认 200 落盘；`check.py` 按正文特征兜底。

10. **Markdown 里不要追加 slash 后缀。** `/method/foo.md` 和
    `/method/foo.md/` 是不同页面；给源页末尾加 `/` 会落到错误的 basename。
    统一去掉末尾的 `/`。

## Troubleshooting

| 症状 | 原因 | 修复 |
|---|---|---|
| 全部返回 503 | 代理间歇性限流/熔断 | 已由 `fetch.py` 的整组重试覆盖；若仍失败，降低 `PARALLEL` 到 4 |
| `curl: URL template not allowed for --output` | 给 `-o` 传了 `%{urlpath}` | 改用目录分组 + `--remote-name`（`fetch.py` 的做法） |
| 把站外域名当成站内页（如 `//desktop.telegram.org/...`） | 链接以 `/` 开头但实为 `//host` | 归一化时 `p.lstrip('/')` 后检查首段是否含 `.` |
| 出现 `/desktop.telegram.org` 等越界目录 | 绝对路径被 `os.path.join` 直接采纳 | 过滤后路径不得以 `/` 开头，`join` 时用 `os.path.relpath` |
| `HTTP 200` 但内容是 HTML 而非 Markdown | 软 404，或索引条目指向站外页面 | `check.py` 按正文判定；站外页（`help.notion.com`）应按站外处理 |
| 索引只有几十条 | `llms.txt` 是精选子集 | 用 `discover.py` 的三源发现 |
