---
name: a-stock-data
description: Use when a task needs real A-share (China mainland, 沪深北) data fetched by code — quotes, K-lines, fund flow, valuation, announcements, research reports, northbound, limit-up pools, macro. Not for US/HK stocks (use global-stock-data; never mix the two).
---

## 运行前提(给其他 AI)

- 依赖与授权:多数 A 股端点无密钥.只有 `iwencai_search` / `iwencai_query` 需要可选 `IWENCAI_API_KEY`(配方里是占位符).不与美股混用,不下单.
- 输入 / 输出 / 入口:六位代码等.先读本文件正文,再用 `a-stock-data/.venv` 的 `skill_call.py`.
- 未知:配方记录的是某一网络上 baostock,明文 http 和部分同花顺接口失败.这不是「公开接口都要账号」.其他网络是否成功,未知.正文没有完整安装步骤.
- 完整内容：见本文件正文。调用器与示例脚本见公开库根目录 `_lib/`（随技能一起迁移）。缺失：`a-stock-data/` 安装树与 venv 不在本仓库。本文件不是自足完整版。
- 环境不符:请总协调安排具备上述条件的成员执行.读到方法不等于已经具备能力.


# A-share data (simonlin1212/a-stock-data v3.10.2)

Source: a-stock-data (commit 29b07d2, Apache-2.0). The original full text (7.5k lines, including the "端点路由速查" table) is not in this repo; this file keeps the usage, keys and known limits.

## Ground rules (must follow / 必须遵守)
- Research and data only. No trading, no order placement, no broker/account login, no posting.
- The bot is a mirror and a brake, never a stock picker: reflect the user's own thesis back with data, surface risks, counter-evidence and what would prove them wrong. Do not pick stocks, do not issue buy/sell calls, never promise or imply returns.
- Every output that discusses a security ends with: "仅供研究参考,不构成投资建议 / For research only, not investment advice."
- Report times in US Eastern (ET) with the label; convert source times (Beijing time CST+8, UTC) before reporting.
- Always state the data source and fetch time; flag stale or missing data instead of guessing.

## How to run
The library is code embedded in the original SKILL.md. A loader runs only its definitions (no example calls).

```bash
PY=a-stock-data/.venv/bin/python
CALL=_lib/skill_call.py
SK=a-stock-data/SKILL.md
$PY $CALL $SK --list                                   # all functions + one-line docs
$PY $CALL $SK tencent_quote '["600519","000001"]'      # live quote, PE/PB/market cap (Beijing time)
$PY $CALL $SK tencent_kline 600519 count=60            # daily K, forward-adjusted (qfq)
$PY $CALL $SK tencent_kline 600519 period=week adjust=hfq start=2024-01-01 --csv /tmp/mt.csv
$PY $CALL $SK stock_fund_flow_120d 600519             # daily main-force fund flow, 120 days
$PY $CALL $SK full_valuation 600519                   # PE/forward PE/PEG digest
$PY $CALL $SK cninfo_announcements 600519 page_size=10 # filings (CNINFO)
$PY $CALL $SK eastmoney_reports 600519 max_pages=1      # broker research list
```
In Python: `sys.path.insert(0,"_lib"); from skill_loader import load_skill; s=load_skill(SK)`.
Codes: 6-digit (600519), or 600519.SH / sh600519. Stock codes stay strings.

## Keys
- None for most endpoints. Optional `IWENCAI_API_KEY=<placeholder>` only for iwencai_search / iwencai_query.

## Known limits (tested from this box on 2026-10-22, ET)
- Works: Tencent quote/K-line, Eastmoney fund flow, mootdx finance client.
- Fails: baostock (login error 10002007; its TCP port is blocked from this network), so baostock_* functions do not work here.
- Outbound plain HTTP (port 80) is blocked on this box, so http:// endpoints time out. 同花顺 basic.10jqka.com.cn also
  times out or returns 403, so full_valuation / ths_* calls fail here. Eastmoney reports and CNINFO announcements work.
- TDX (mootdx) K-line/order book/ticks are empty upstream since 2026-09; use tencent_kline instead.
- Eastmoney rate-limits (>5 req/s bans the IP). Keep calls serial and small; em_get() already throttles.
- Tencent volume unit: lots (手) except STAR 688/689 (shares). Tencent qfq is subtractive; long backtests should use adjust='' + sina_adjust_factor.
- Source timestamps are Beijing time (UTC+8). Convert to ET before reporting.
