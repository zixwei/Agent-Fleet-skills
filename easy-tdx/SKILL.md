---
name: easy-tdx
description: Use when a task needs fast, keyless quotes or K-lines over the TongDaXin (通达信) TCP protocol for A-shares, US stocks, HK stocks or futures — daily/minute bars, live quotes, indicators (MACD/KDJ/RSI), board rankings — as JSON/CSV from a CLI. For SEC filings or options chains use global-stock-data; for deep A-share fundamentals use a-stock-data.
---

## 运行前提(给其他 AI)

- 依赖与授权:通达信协议行情免密钥,免账号.可选 LLM 密钥按原文未安装也不使用.不下单.
- 输入 / 输出 / 入口:市场与代码.入口是 `easy_tdx/.venv`,命令见本文件正文.输出 JSON 或 CSV 报价,K 线,指标.
- 未知:原文只记录某一台机器上明文 http 源(如中金所排名)会失败.其他网络是否通,未知.正文假定 venv 已在,没有从零安装步骤.
- 完整内容：见本文件正文。调用器与示例脚本见公开库根目录 `_lib/`（随技能一起迁移）。缺失：`easy-tdx/` 安装树与 venv 不在本仓库。本文件不是自足完整版。
- 环境不符:请总协调安排具备客户端且行情源可达的成员执行.读到方法不等于已经具备能力.


# easy-tdx (TDX protocol client, v1.32.6)

Source: easy_tdx, a mirror of the deleted github.com/handsomejustin/easy_tdx.
Chosen copy: https://github.com/V0idk/easy_tdx_1 @ 8432706 (2026-09-11). It holds upstream history up to the author's
last commit e374a0d (2026-09-06), plus a third-party fix for the 2026-09 TDX handshake change, which was reviewed.
MIT license. Only the core library + CLI is installed (pandas, tzdata, click). The web UI, LLM, warehouse and baostock
extras are not installed. The repo ships no SKILL.md. Docs are in README.md and docs/.

## Ground rules (must follow / 必须遵守)
- Research and data only. No trading, no order placement, no broker/account login, no posting.
- The bot is a mirror and a brake, never a stock picker: reflect the user's own thesis back with data, surface risks, counter-evidence and what would prove them wrong. Do not pick stocks, do not issue buy/sell calls, never promise or imply returns.
- Every output that discusses a security ends with: "仅供研究参考,不构成投资建议 / For research only, not investment advice."
- Report times in US Eastern (ET) with the label; convert source times (Beijing time CST+8, UTC) before reporting.
- Always state the data source and fetch time; flag stale or missing data instead of guessing.
- The built-in backtest/screen/optimize/strategy commands are historical simulations. Never present one as a signal or forecast.

## How to run
```bash
export EASY_TDX_CONFIG_DIR=easy_tdx/.easy_tdx_home   # keep config/cache inside the repo
E=easy_tdx/.venv/bin/easy-tdx
$E ping                                                   # server latency check (first step if calls fail)
$E kline SH 600519 --adjust QFQ --count 60 --output csv   # A-share daily, forward-adjusted (markets: SH/SZ/BJ)
$E kline SZ 000001 --period 5MIN --count 48               # minute bars: 1MIN/5MIN/15MIN/30MIN/60MIN, WEEKLY/MONTHLY
$E quote "SH 600519,SZ 000001"                            # live quotes incl. PE, market cap
$E ex kline US_STOCK AAPL --count 60 --output csv          # US daily
$E ex quote US_STOCK AAPL
$E ex kline HK_MAIN_BOARD 00700 --count 60 --output csv   # HK daily
$E ex markets                                             # all extended market codes (futures, options, FX, indices)
$E indicator MACD,KDJ,RSI -m SH -c 600519 --count 10      # indicators on A-share bars
$E f10 600519                                            # income statement (Sina source); see $E f10 --help for fzb/llb
$E announcement 600519                                    # CNINFO announcements
$E <command> --help                                       # every command documents its options
```
Output is JSON by default. Use `--output csv` or `--table` to change it. Python API: `from easy_tdx import ...` inside the venv (see README.md).

## Keys
- None for market data.
- Optional, not installed or used: LLM_BASE_URL / LLM_API_KEY / LLM_MODEL (only for the web AI features).

## Known limits (tested 2026-10-22, ET)
- Works from this box: TDX ping (about 400–480 ms to China servers), A-share 600519 daily, quotes, indicators,
  US AAPL daily and quote, HK 00700 daily, Sina F10 statements, CNINFO announcements.
- The CNINFO orgId lookup timed out and fell back to built-in rules. Results were still returned.
- Today's bar is partial while a market is open. US/HK bars come from TDX, so verify key numbers against an official
  source before relying on them.
- Volume units differ by market (A-share vol here is in shares; compare carefully with other sources).
- TDX servers changed their handshake in 2026-09. If K-lines come back empty, upstream may have changed again, and this
  mirror has no maintainer guarantee.
- Uses plain http:// for some side sources (e.g. CFFEX ccpm). Outbound port 80 is blocked on this box, so those fail.
