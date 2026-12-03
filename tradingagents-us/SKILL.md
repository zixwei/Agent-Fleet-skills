---
name: tradingagents-us
description: Use for a US-stock multi-analyst bull/bear stress test (TauricResearch/TradingAgents v0.7.1, SEC EDGAR fundamentals as filed, point-in-time) of zixwei's own thesis, or to score past model decisions with its backtest/settle tools for a hit-rate review. Slow, costs Muse quota; its rating is never advice. For A-shares use tradingagents-astock.
---

## 运行前提(给其他 AI)

- 依赖与授权:这是研究用压力测试,评级不是建议.本机包装脚本读取 muse2api 密钥且不打印.经 muse2api 时不调用框架自带的 Yahoo/SEC 工具,数字须再核.工具调用型 LLM,或额外付费 token,须用户先在聊天里批准.不要把真实券商持仓传给外部模型,不要把 `SEC_EDGAR_USER_AGENT` 设成用户邮箱,不要启动网页登录.不下单.
- 输入 / 输出 / 入口:代码与日期.目录 `/workspace/stock-skills/TradingAgents`,入口 `.run/run_us.sh`,`.run/settle.sh` 和 `tradingagents backtest`.报告在 `.run/data/logs/`.目录缺失时,正文 Restore 给出公开仓库克隆并检出 `c454491` 的步骤.
- 未知:克隆步骤可以在其他环境执行,但 muse2api 只在提供该本地服务的机器上.没有已批准的 LLM 时不能假定跑得通.
- 库内入口:[shared/skills/tradingagents-us/scripts/run_us.sh](scripts/run_us.sh),[shared/skills/tradingagents-us/scripts/settle.sh](scripts/settle.sh).缺失依赖:`/workspace/stock-skills/TradingAgents` 检出与 `.venv` 不在本仓库.不得假定其他 AI 可访问 `/workspace`.这两个脚本不是上游完整安装.
- 环境不符:请 ai总管安排具备上述条件的成员执行.读到方法不等于已经具备能力.

# TradingAgents (upstream, US stocks)

Install: `/workspace/stock-skills/TradingAgents` (commit c454491, v0.7.1, Apache-2.0), venv `.venv` (Python 3.13). Research only: no broker code, no order placement.
Wrapper (reads the muse2api key without printing it, keeps all state in `.run/data/`, 30-min timeout, update check off):
```bash
cd /workspace/stock-skills/TradingAgents
.run/run_us.sh NVDA 2026-10-30 market            # one analyst, 1 debate + 1 risk round (cheapest)
.run/run_us.sh NVDA 2026-10-30 market,news,fundamentals
```
Run it in the background (`nohup ... > log &`); muse-spark makes it take 10–30 min. Reports land in `.run/data/logs/`.

## Who uses it and how
- 交易助手 (US analysis): run on a ticker zixwei is considering; summarize the strongest bull case, bear case, key risks and what would prove the thesis wrong. Quote numbers only with their source (SEC EDGAR filing date / Yahoo) and ET time; re-check prices against 行情 data before using.
- 风控复盘官 (independent re-check): use it as a second opinion only. To score how the framework's own past calls did, run `.run/settle.sh` (calls `settle_all_pending()` on `.run/data/memory/trading_memory.md`; prints settled decisions with realized return and alpha), or `.venv/bin/tradingagents backtest NVDA,AAPL --start YYYY-MM-DD --end YYYY-MM-DD --every 7` (same env as the wrapper; many LLM calls, keep grids tiny). Report alpha vs benchmark by rating as PASS/BLOCK/UNKNOWN input, not as a verdict.

## Known limit with muse2api (tested 2026-11-01 08:30–08:50 ET, AAPL 2026-10-30)
- muse-spark through muse2api does not do OpenAI tool calls, so the framework's own data tools (Yahoo prices, indicators, SEC EDGAR, point-in-time snapshot) are NOT called. The analysts write from Muse's own web lookup instead (the AAPL market report said so and used a Finnhub snapshot). So with muse2api the point-in-time / as-filed guarantees do not hold: re-check every number against global-stock-data or 行情bot data before use.
- Structured output also fails (managers fall back to free text, logged as a warning). Market report + investment plan took ~15 min.
- Tool-grounded runs need an LLM with function calling (a paid API key) → only with zixwei's OK in chat.
- `.run/settle.sh` / backtest scoring of realized returns is computed by code from Yahoo prices; only the reflection paragraph uses the LLM.

## Ground rules
- Never relay its BUY/OVERWEIGHT/HOLD/SELL rating, target or size as a recommendation; label any quote "model debate output, not advice". End with: 仅供研究参考,不构成投资建议.
- Do not pass real IBKR/Schwab holdings via `--portfolio` (that sends account data to an external AI). A hypothetical book is fine.
- No orders (paper or live), no broker logins, no posting. Don't set `SEC_EDGAR_USER_AGENT` to zixwei's email. Don't start any web UI or `auth`/ChatGPT-plan login.
- Times in ET. If muse2api returns repeated 502/503, stop and report; don't loop.

## Restore
If `/workspace/stock-skills/TradingAgents` is missing: `git clone https://github.com/TauricResearch/TradingAgents /workspace/stock-skills/TradingAgents && cd $_ && git checkout c454491 && python3 -m venv .venv && .venv/bin/pip install -e . && mkdir -p .run && cp <this skill dir>/scripts/*.sh .run/ && chmod +x .run/*.sh`.
