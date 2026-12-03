---
name: global-stock-data
description: Use when a task needs real US or HK stock data fetched by code — quotes, daily K-lines, options chains (CBOE/Yahoo), SEC filings, Form 4 insider trades, 13F, financial statements, short volume, VIX, treasury yields. Not for A-shares (use a-stock-data; never mix the two).
---

## 运行前提(给其他 AI)

- 依赖与授权:美股/港股取数走公开或官方接口,不要求统一账号.SEC EDGAR 要环境变量 `SEC_CONTACT`(姓名和邮箱组成的联系人字符串,不是密钥).不登录券商,不下单.
- 输入 / 输出 / 入口:输入代码与函数名.先读本文件正文,再用其中的 venv 与 `skill_call.py`.输出是报价,K 线,期权链,文件,财报等研究数据.
- 未知:本文件没有从零安装步骤.其他环境是否已经有同一开源包,未知;有网络也不等于那台机器上的已知失败项会复现.
- 完整内容：见本文件正文。调用器与示例脚本见公开库根目录 `_lib/`（随技能一起迁移）。缺失：`global-stock-data/` 安装树与 venv 不在本仓库。本文件不是自足完整版。
- 环境不符:请总协调安排具备上述条件的成员执行.读到方法不等于已经具备能力.


# US/HK data (simonlin1212/global-stock-data v2.2.0)

Source: global-stock-data (commit cc6afb5, Apache-2.0). The original full text is not in this repo; this file keeps the usage, keys and known limits. Data-licence note: Yahoo is grade D (terms forbid automated scraping), so prefer official sources (SEC, CBOE, FINRA, Treasury) and only use Yahoo for personal research.

## Ground rules (must follow / 必须遵守)
- Research and data only. No trading, no order placement, no broker/account login, no posting.
- The bot is a mirror and a brake, never a stock picker: reflect the user's own thesis back with data, surface risks, counter-evidence and what would prove them wrong. Do not pick stocks, do not issue buy/sell calls, never promise or imply returns.
- Every output that discusses a security ends with: "仅供研究参考,不构成投资建议 / For research only, not investment advice."
- Report times in US Eastern (ET) with the label; convert source times (Beijing time CST+8, UTC) before reporting.
- Always state the data source and fetch time; flag stale or missing data instead of guessing.

## How to run
```bash
PY=global-stock-data/.venv/bin/python
CALL=_lib/skill_call.py
SK=global-stock-data/SKILL.md
export SEC_CONTACT="<name> <email>"          # required by SEC for EDGAR calls (User-Agent). Placeholder: set a real contact.
$PY $CALL $SK --list
$PY $CALL $SK us_stock_quote_sina AAPL                # live quote (timestamp is Beijing time)
$PY $CALL $SK stock_kline_yahoo AAPL range_=6mo       # daily OHLCV, exchange timezone
$PY $CALL $SK options_chain_cboe AAPL                 # full delayed chain with greeks/IV (official)
$PY $CALL $SK options_chain AAPL                      # Yahoo chain (expirations, calls, puts)
$PY $CALL $SK ticker_to_cik AAPL
$PY $CALL $SK sec_filings 0000320193 form_type=10-K
$PY $CALL $SK insider_trades AAPL days=30 max_filings=5
$PY $CALL $SK financial_statements_yahoo AAPL
$PY $CALL $SK short_volume_symbol AAPL days=5
$PY $CALL $SK vix_term_structure
$PY $CALL $SK hk_stock_quote_tencent 00700
```
Python: `from skill_loader import load_skill; s=load_skill(SK)` (with _lib on sys.path).
The loader reads SEC_CONTACT from the environment.

## Keys
- None. SEC needs only a contact string in SEC_CONTACT, not a key.

## Known limits (tested 2026-10-22, ET)
- Work: Sina/Tencent quotes, Sina and Yahoo K-lines, CBOE chain (3,310 AAPL contracts), Yahoo options and stats,
  SEC filings and Form 4, Treasury curve, VIX, FINRA short volume, HK quotes, Eastmoney financial statements.
- Flaky: Eastmoney push2his fund flow (fund_flow_daily) dropped the connection from this network.
- us_stock_kline_sina ignores num and returns full history, so slice the last N rows yourself.
- Sina timestamps are Beijing time. Yahoo dates are in exchange time. Report in ET.
