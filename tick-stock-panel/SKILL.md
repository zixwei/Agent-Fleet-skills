---
name: tick-stock-panel
description: Use when the user wants the local TSP panel (A-share-focused screening, monitoring, backtest and review workbench) started, stopped or queried through its local HTTP API at 127.0.0.1:3018. It is not running by default.
---

## 运行前提(给其他 AI)

- 依赖与授权:本地选股,监控和回测面板,默认不运行.配方写明不填 `TICKFLOW_API_KEY` 时走免费档(历史日 K,单票;财务同步关闭).分钟,实时和财务数据要付费档.不要擅自打开飞书,企业微信或券商插件.不要把访问口令或会话复制出去.
- 输入 / 输出 / 入口:`tsp-start.sh` / `tsp-stop.sh`,路径见本文件正文.HTTP 在 `127.0.0.1:3018`.约占 420 MB 内存,用完即停.
- 未知:已启动的实例只在该机器的 127.0.0.1 上.其他环境是否安装了同一项目,未知;正文没有写绝对不能自建.
- 完整内容：见本文件正文。调用器与示例脚本见公开库根目录 `_lib/`（随技能一起迁移）。缺失：`tick-stock-panel/` 安装树与 venv 不在本仓库。本文件不是自足完整版。
- 环境不符:请总协调安排能启动该面板的成员执行.读到方法不等于面板已在运行.


# TSP · tick-stock-panel (shy3130/tick-stock-panel v0.3.13)

Source: tick-stock-panel (commit b0022a0, MIT). The repo ships no SKILL.md. Its own docs are
README.md, 操作说明书.md and mcp-server/README.md.
Install: backend venv at backend/.venv (symlinked as ./.venv), frontend built to frontend/dist and served by the backend.
Local data is stored in tick-stock-panel/data.

## Ground rules (must follow / 必须遵守)
- Research and data only. No trading, no order placement, no broker/account login, no posting.
- The bot is a mirror and a brake, never a stock picker: reflect the user's own thesis back with data, surface risks, counter-evidence and what would prove them wrong. Do not pick stocks, do not issue buy/sell calls, never promise or imply returns.
- Every output that discusses a security ends with: "仅供研究参考,不构成投资建议 / For research only, not investment advice."
- Report times in US Eastern (ET) with the label; convert source times (Beijing time CST+8, UTC) before reporting.
- Always state the data source and fetch time; flag stale or missing data instead of guessing.
- Do not enable the panel's AI strategy generation, signal push (Feishu/WeCom) or broker plugins without the user's explicit request.

## Start / stop (it stays OFF by default; backend uses about 420 MB RAM)
```bash
tick-stock-panel/tsp-start.sh   # binds 127.0.0.1:3018 only, waits for /health
tick-stock-panel/tsp-stop.sh
tail -50 tick-stock-panel/.run-backend.log
```
UI: http://127.0.0.1:3018 (open it in the box browser). No access password is set because it is bound to localhost.
Set one in the UI before exposing the port anywhere.

## Common API calls (while running)
```bash
B=http://127.0.0.1:3018
curl -s $B/health
curl -s -X POST "$B/api/kline/sync?symbol=600519.SH&days=250"   # pull daily bars into local store
curl -s "$B/api/kline/daily?symbol=600519.SH&days=20"           # bars + MA/EMA/MACD etc (days >= 10)
curl -s -X POST "$B/api/kline/sync?symbol=AAPL.US&days=250"     # US symbols also sync in free mode
curl -s "$B/api/kline/instruments/search?q=茅台"
curl -s $B/openapi.json                                          # all ~300 endpoints
```
Symbols use TickFlow format: 600519.SH, 000001.SZ, AAPL.US.

## Keys (all optional, placeholders only)
- `TICKFLOW_API_KEY=<placeholder>`: empty means free mode (historical daily K, single stock; financial sync disabled).
- `FUYAO_API_KEY=<placeholder>`: 同花顺 Fuyao plugin (concept/industry boards). Without it you get a startup warning, which is harmless.
- AI assistant: `AI_BASE_URL` / `AI_API_KEY` / `AI_MODEL`. It is OpenAI-compatible, so it could point at muse2api
  http://127.0.0.1:18610/v1. Not configured.
- MCP bridge (mcp-server/, not installed) needs a panel-issued `TSP_TOKEN=tsp_<placeholder>`.

## Known limits (tested 2026-10-22, ET)
- Works: startup, UI served, sync and read of 600519.SH (241 rows) and AAPL.US (250 rows) in free mode.
- Designed for A-shares. Minute data, realtime quotes and financials need paid TickFlow tiers.
- Optional Codex-CLI AI provider would reuse ~/.codex auth if present. Leave it off.
