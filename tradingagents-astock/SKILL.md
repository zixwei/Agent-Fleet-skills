---
name: tradingagents-astock
description: Use when the user explicitly asks for a multi-analyst bull/bear debate write-up on one stock (A-share by default, US via yfinance) to stress-test their own thesis. It is slow (minutes), costs LLM calls, and its BUY/HOLD/SELL label must never be passed on as advice.
---

## 运行前提(给其他 AI)

- 依赖与授权:多分析师辩论,评级不是建议.LLM 走本机 muse2api 的 openai 兼容接口,密钥不打印.额外付费 token 须用户先批准.不要启动网页 UI(原文写明它会把密钥明文存盘).不下单.
- 输入 / 输出 / 入口:先读本文件正文,再跑其中的 `.run/run_smoke.sh`.输入代码和日期.完整一轮要 20 分钟以上.
- 未知:配方只记录某一台机器上 A 股价格失败.其他网络是否成功,未知.正文没有从零克隆步骤.
- 完整内容：见本文件正文。调用器与示例脚本见公开库根目录 `_lib/`（随技能一起迁移）。缺失：`tradingagents-astock/` 安装树与 venv 不在本仓库。本文件不是自足完整版。
- 环境不符:请总协调安排具备上述条件的成员执行.读到方法不等于已经具备能力.


# TradingAgents-astock (simonlin1212/TradingAgents-astock v0.5.21)

Source: TradingAgents-astock (commit e3981af, Apache-2.0, fork of TauricResearch/TradingAgents).
The repo ships no SKILL.md. See README.md and CLAUDE.md there.
Pipeline: analysts (market/social/news/fundamentals/policy/hot_money/lockup) → bull vs bear debate → research manager
→ trader → risk debate → portfolio manager → final decision.

## Ground rules (must follow / 必须遵守)
- Research and data only. No trading, no order placement, no broker/account login, no posting.
- The bot is a mirror and a brake, never a stock picker: reflect the user's own thesis back with data, surface risks, counter-evidence and what would prove them wrong. Do not pick stocks, do not issue buy/sell calls, never promise or imply returns.
- Every output that discusses a security ends with: "仅供研究参考,不构成投资建议 / For research only, not investment advice."
- Report times in US Eastern (ET) with the label; convert source times (Beijing time CST+8, UTC) before reporting.
- Always state the data source and fetch time; flag stale or missing data instead of guessing.
- Mirror and brake: use the debate to list the strongest bull and bear arguments and the key risks for the user's own
  thesis. Do NOT relay the framework's final "BUY/HOLD/SELL" or "Overweight" rating or its target or position size as a
  recommendation. If quoted at all, label it "model debate output, not advice".

## How to run (OpenAI-compatible LLM; tested with local muse2api)
```bash
cd TradingAgents-astock
# Smoke/wrapper: reads MUSE2API_KEY from muse2api/.env without printing it; keeps state in ./.run
TA_VENDOR=yfinance .run/run_smoke.sh AAPL 2026-10-21    # US ticker, market analyst only, 1 debate round
.run/run_smoke.sh 600519 2026-10-21                      # A-share (see limits: price data fails on this box)
```
Custom config in Python (venv: .venv/bin/python):
```python
from tradingagents.graph.trading_graph import TradingAgentsGraph
cfg = {"llm_provider": "openai_compatible", "backend_url": "http://127.0.0.1:18610/v1",
       "deep_think_llm": "muse-spark", "quick_think_llm": "muse-spark", "output_language": "Chinese",
       "max_debate_rounds": 1, "max_risk_discuss_rounds": 1}
# key: env OPENAI_COMPATIBLE_API_KEY=<key>   (never print it)
ta = TradingAgentsGraph(selected_analysts=["market", "news", "fundamentals"], config=cfg)
state, decision = ta.propagate("AAPL", "2026-10-21")
```
For US tickers, set `cfg["data_vendors"]` to use `yfinance` for core_stock_apis, technical_indicators,
fundamental_data and news_data (see .run/smoke_llm.py). The prompts are A-share oriented (T+1, price limits), so
US output needs a skeptical read. Export state to ./.run with TRADINGAGENTS_RESULTS_DIR / _CACHE_DIR /
_MEMORY_LOG_PATH. Otherwise it writes to ~/.tradingagents.
Web UI (Streamlit, not started): `.venv/bin/tradingagents-web`. It saves LLM keys entered in the sidebar to
~/.tradingagents/llm_config.json, so prefer env vars.

## Keys
- One LLM: `OPENAI_COMPATIBLE_API_KEY=<placeholder>` + backend_url (muse2api works), or a vendor key
  (OPENAI_API_KEY / DEEPSEEK_API_KEY / DASHSCOPE_API_KEY / ANTHROPIC_API_KEY / XAI_API_KEY ... placeholders only).
- Optional data: ALPHA_VANTAGE_API_KEY (only if alpha_vantage vendor chosen).

## Known limits (tested 2026-10-22, ET)
- A-share price data fails on this box: mootdx TDX protocol is refused (it probes ~160 s first), and the Sina fallback
  uses http:// (outbound port 80 is blocked here). Fundamentals and news via Tencent/Eastmoney HTTPS may still work.
- Smoke run (AAPL, market analyst only, 1 round, via muse2api): the market analyst, bull/bear debate, research manager and
  trader all completed. It was cut off by a 15-minute timeout during the risk debate after repeated muse2api HTTP 502s,
  so no final decision was produced. Allow 20+ minutes or use a faster model.
- muse-spark returns no structured output, so manager nodes fall back to free text (works, logged as a warning).
  Expect occasional HTTP 502 retries.
- A full 7-analyst run makes dozens of LLM calls and takes many minutes. Use 1–3 analysts and 1 debate round.
- CLI `tradingagents` fetches an announcements JSON from api.tauric.ai on start (harmless GET).
