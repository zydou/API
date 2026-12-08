#!/usr/bin/env bash
# 增量更新一份 API 文档镜像。
# 用法: update-docs.sh <name> <out_dir>
#   <name>    站点代号: claude | openai | telegram
#   <out_dir> 本地输出目录（仓库内相对路径）
#
# 流程: 三源发现 -> 生成 jobs -> 增量抓取（manifest 判定跳过未变页）
#       -> 闭包收敛（补抓正文引用但缺失的页面）
# 退出码: 0 成功；1 站点代号未知
set -euo pipefail

NAME="${1:?usage: update-docs.sh <name> <out_dir>}"
OUT="${2:?usage: update-docs.sh <name> <out_dir>}"
SKILL="$(cd "$(dirname "$0")/../.claude/skills/scrape-docs" && pwd)"

case "$NAME" in
  claude)
    ENTRY="https://code.claude.com/docs/overview"
    SITE="https://code.claude.com"
    ONLY=()                       # Claude 站索引较全，不强制闭包前缀
    MODE="discover"               # 单一站点前缀，discover + 拼接即可
    ;;
  claude-platform)
    # Claude 平台/API 文档，与 claude（code.claude.com 的 Claude Code 文档）
    # 是两个独立站点。platform.claude.com/llms.txt 列全 999 个英文 .md 页，
    # 其中 /docs/en/api/ 下 638 页是完整 API 参考（Messages、Admin API 等）。
    LLMS="https://platform.claude.com/llms.txt"
    SITE="https://platform.claude.com"
    ONLY=(--only 'docs/en/*')     # 闭包仅兜底补 /docs/en/ 下的缺失页
    MODE="llms-flat"
    ;;
  openai)
    # 分层 llms.txt：各区块 URL 前缀不一致（/api/docs/、/api/reference/…），
    # 不能用单一 SITE 拼接，必须递归爬 llms.txt 拿完整 URL。
    LLMS="https://developers.openai.com/llms.txt"
    SITE="https://developers.openai.com"
    ONLY=(--only 'api/reference/' 'api/docs/guides/' 'api/docs/models/')
    MODE="llms-tree"
    ;;
  telegram)
    ENTRY="https://core.telegram.org/api"
    SITE="https://core.telegram.org"
    ONLY=(--only 'constructor/' 'type/' 'method/' 'bots/api/')
    MODE="discover"
    ;;
  gemini)
    # 单一扁平 llms.txt：一文件列全 277 个规范页，URL 前缀混用
    # /docs/ 与 /api-reference/，但都能直接落盘，无需递归爬子索引。
    LLMS="https://aistudio.google.com/llms.txt"
    SITE="https://aistudio.google.com"
    ONLY=()                       # llms.txt 已列全，闭包仅兜底补漏
    MODE="llms-flat"
    ;;
  *)
     echo "unknown site: $NAME" >&2; exit 1
                                            ;;
esac

WORK="$(mktemp -d -t "docs_${NAME}_XXXXXX")"
trap 'rm -rf "$WORK"' EXIT

if [ "$MODE" = "llms-tree" ]; then
  echo "::group::${NAME}: recursive llms.txt crawl from ${LLMS}"
  timeout 600 python3 -I "$SKILL/jobs_from_llms_tree.py" "$LLMS" > "$WORK/jobs.tsv" \
    || echo "::warning::${NAME}: llms tree crawl exceeded budget, using partial page set"
  echo "::endgroup::"
elif [ "$MODE" = "llms-flat" ]; then
  echo "::group::${NAME}: flat llms.txt index from ${LLMS}"
  # 只留 .md 页面。llms.txt 常附带 llms-full.txt 这类全站聚合文件，
  # fetch.py 会按 URL 原名落盘且只清理 rel+".md"，会留下几十 MB 的
  # 残留文件被 CI 的 git add -A 收进版本库。
  timeout 600 python3 -I "$SKILL/jobs_from_llms.py" "$LLMS" \
    | grep -E 'https?://[^[:space:]]+\.md$' > "$WORK/jobs.tsv" \
    || echo "::warning::${NAME}: llms index fetch exceeded budget, using partial page set"
  echo "::endgroup::"
else
  echo "::group::${NAME}: discover pages from ${ENTRY}"
  # CI 里只做「llms.txt + 入口导航」稳定发现，跳过 discover 的链接闭包：
  # 闭包逐页 GET 会随候选滚动而变慢且不稳定，新增页交给下方 closure.py 收敛。
  timeout 600 python3 -I "$SKILL/discover.py" --entry "$ENTRY" --base "$WORK" --no-closure \
    || echo "::warning::${NAME}: discover exceeded budget, using partial page set"
  echo "::endgroup::"

  echo "::group::${NAME}: generate jobs"
  python3 - "$WORK/urls.txt" "$SITE" > "$WORK/jobs.tsv" << 'PY'
import sys
site = sys.argv[2].rstrip("/")
for line in open(sys.argv[1], encoding="utf-8"):
    rel = line.strip()
    if rel:
        print(f"{rel}\t{site}/{rel}.md")
PY
  echo "::endgroup::"
fi

echo "jobs: $(wc -l < "$WORK/jobs.tsv")"

if [ ! -s "$WORK/jobs.tsv" ]; then
  echo "::warning::${NAME}: 0 pages discovered, skipping fetch"
  exit 0
fi

echo "::group::${NAME}: reconcile untracked pages into manifest"
# 把历史落盘但 manifest 未跟踪的页补录进去（只补元数据，不重下正文），
# 否则增量模式会把这批页当未跟踪、每次 CI 全量重下。
timeout 600 python3 -I "$SKILL/fetch.py" "$WORK/jobs.tsv" "$OUT" --reconcile --site "$SITE" \
  || echo "::warning::${NAME}: reconcile exceeded budget, continuing"
echo "::endgroup::"

echo "::group::${NAME}: incremental fetch into ${OUT}"
python3 -I "$SKILL/fetch.py" "$WORK/jobs.tsv" "$OUT"
echo "::endgroup::"

echo "::group::${NAME}: closure convergence (best-effort)"
# 闭包对引用密集的站可能不收敛，超时/失败不阻塞提交；已抓到的页仍会入库。
# CI 里给 15 分钟硬上限。
timeout 900 python3 -I "$SKILL/closure.py" --base "$OUT" --site "$SITE" "${ONLY[@]}" \
  || echo "::warning::${NAME}: closure did not converge within budget, keeping partial result"
echo "::endgroup::"
