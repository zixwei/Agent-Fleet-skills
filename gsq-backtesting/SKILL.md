---
name: gsq-backtesting
description: >-
  Use when building a gs_quant backtest: Strategy, triggers (periodic, risk,
  market, date, aggregate), actions (add trade, delta HedgeAction, scaled entry,
  exit), GenericEngine/EquityVolEngine, and result_summary/trade_ledger.
---

## 运行前提(给其他 AI)

- 依赖与授权:回测引擎在高盛服务器定价,需要 Marquee GsSession.没有账号时按原文直说;免费本地回测改用其他工具(正文举例 `finance-quant-skills`).不打印凭据.回测不是投资建议.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编).回测引擎按 GUIDE 文首在高盛服务器定价,要 Marquee 会话;这不表示成本模型对象或别的本地构造要 GS OAuth.venv 不在本仓库.不得假定其他 AI 可访问 `/workspace`.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-backtesting/SKILL.md`.交易成本全文:[gsq-transaction-costs/GUIDE.md](../gsq-transaction-costs/GUIDE.md).免费本地回测仍见 [finance-quant-skills/SKILL.md](../finance-quant-skills/SKILL.md).旧文档名对照:[README.md](../gsq-overview/README.md).
- 环境不符:请 ai总管安排具备账号与该库的成员执行.读到方法不等于已经具备能力.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0).

1. Read the full guide with Read: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-backtesting/SKILL.md`. For transaction costs see `gsq-transaction-costs`.
2. Run code only with `/workspace/stock-skills/gs-quant/.venv/bin/python`.
3. Credential-only: the engines price on Goldman servers and need a Marquee GsSession. Without an account, say so; for a free local backtest on public data use another tool (e.g. `finance-quant-skills` Backtrader scripts). Never print or hard-code credentials. Backtests are analysis, not investment advice.
