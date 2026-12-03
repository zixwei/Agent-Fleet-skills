---
name: finance-quant-skills
description: >-
  Use when a task needs AKShare data (A-share, HK, US, futures, funds, FX,
  macro) through ready-made scripts, or an educational historical backtest with
  Backtrader. Use Tushare only when a TUSHARE_TOKEN is set.
---

## 运行前提(给其他 AI)

- 依赖与授权:AKShare,BaoStock 不需要账号.只有调用 Tushare 时才需要 `TUSHARE_TOKEN`.券商交易客户端按原文不安装,不使用.回测是教学模拟,不是预期收益.
- 输入 / 输出 / 入口:先读本文件正文.venv 在 `finance-quant-skills/`.示例回测是 `_lib/bt_sma_demo.py`.
- 未知:正文假定该 venv 已在.其他环境是否已安装 akshare 或 backtrader,未知.
- 完整内容：见本文件正文。调用器与示例脚本见公开库根目录 `_lib/`（随技能一起迁移）。缺失：`finance-quant-skills/` 安装树与 venv 不在本仓库。本文件不是自足完整版。
- 环境不符:请总协调安排具备上述条件的成员执行.读到方法不等于已经具备能力.


# Finance quant skills (lzwme/finance-quant-skills)

Source: finance-quant-skills (commit d973f35, no LICENSE file in the repo). The 13 original sub-skills live upstream under finance-quant-skills/skills/<name>/SKILL.md (not in this repo).
Installed on this box: akshare, baostock, tushare, backtrader, matplotlib.
Not installed: xtquant/miniqmt/qmt and tdxquant (Windows broker clients with trading functions), jqdatasdk, rqalpha, akquant.

## Ground rules (must follow / 必须遵守)
- Research and data only. No trading, no order placement, no broker/account login, no posting.
- The bot is a mirror and a brake, never a stock picker: reflect the user's own thesis back with data, surface risks, counter-evidence and what would prove them wrong. Do not pick stocks, do not issue buy/sell calls, never promise or imply returns.
- Every output that discusses a security ends with: "仅供研究参考,不构成投资建议 / For research only, not investment advice."
- Report times in US Eastern (ET) with the label; convert source times (Beijing time CST+8, UTC) before reporting.
- Always state the data source and fetch time; flag stale or missing data instead of guessing.
- Do not use the trade.py scripts (miniqmt/tdxquant). Backtests are historical simulations. Never present one as a forecast.

## How to run
```bash
PY=finance-quant-skills/.venv/bin/python
S=finance-quant-skills/skills
$PY $S/akshare/scripts/stock_data.py --type hist --symbol 600519 --start 20260101 --end 20261022 --adjust qfq   # A-share daily
$PY $S/akshare/scripts/stock_data.py --type us_hist --symbol AAPL     # US daily (returns FULL history since 1980s; filter by date yourself)
$PY $S/akshare/scripts/macro_data.py --type gdp
$PY $S/akshare/scripts/stock_data.py --help                          # all --type values
# Tushare (needs token)
TUSHARE_TOKEN=<your_tushare_token> $PY $S/tushare/scripts/market_data.py --type daily --ts_code 600519.SH --start_date 20261001
# Educational backtest: SMA 10/30 crossover on AKShare daily data, prints final value / max drawdown / trade count
$PY _lib/bt_sma_demo.py AAPL us 20240101
$PY _lib/bt_sma_demo.py 600519 a 20240101
```
In Python, `import akshare as ak` works inside this venv. See skills/akshare/references/api-catalog.md for function names.

## Keys
- AKShare and BaoStock: none.
- Tushare: `TUSHARE_TOKEN=<placeholder>`. Without it the scripts return a clean "missing token" error.
- JoinQuant (jqdatasdk, not installed): JQDATA_USERNAME / JQDATA_PASSWORD or JQDATA_TOKEN.

## Known limits (tested 2026-10-22, ET)
- Works: AKShare A-share hist (600519), AKShare US hist (AAPL), macro GDP, and the Backtrader demo (AAPL 2024-01 to 2026-10).
- Broken: `--type hk_hist` (the Eastmoney host drops the connection from this network) and `--type fundamental` (script bug: "'module' object is not callable"). For HK data use global-stock-data.
- BaoStock fails from this network (TCP blocked), the same as in a-stock-data.
- Outbound plain HTTP (port 80) is blocked on this box. Any AKShare function that calls an http:// URL will time out.
- AKShare endpoints change often. If a call breaks, upgrade with `$PY -m pip install -U akshare` (inside the venv only).
- The repo's pyproject points uv at a third-party mirror (pypi.gf.com.cn). That mirror was not used: packages came from pypi.org.
