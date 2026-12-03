---
name: gsq-transaction-costs
description: >-
  Use when adding transaction costs to a gs_quant backtest action:
  ConstantTransactionModel, ScaledTransactionModel (by notional or risk),
  AggregateTransactionModel, plus backtest best practices.
---

## 运行前提(给其他 AI)

- 依赖与授权:成本模型对象可以本地构造.它们只在 gs_quant 回测里生效,而回测需要 Marquee 账号.不打印凭据.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编).成本模型对象可以本地构造,不需要 GS OAuth;放进 gs_quant 回测才要 Marquee 账号.包装第 3 步只是摘要.venv 不在本仓库.不得假定其他 AI 可访问 `/workspace`.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-transaction-costs/SKILL.md`.旧文档名对照:[README.md](../gsq-overview/README.md).
- 环境不符:只构造对象时,具备该库即可.要放进回测却没有账号时,请 ai总管安排具备条件的成员执行.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0), backtesting guide sections 8-9.

1. Read the full guide with Read: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-transaction-costs/SKILL.md`.
2. Run code only with `/workspace/stock-skills/gs-quant/.venv/bin/python`.
3. Pass models via an action's `transaction_cost` / `transaction_cost_exit`: `ConstantTransactionModel(500)`, `ScaledTransactionModel('notional_amount', 0.0001)`, or `AggregateTransactionModel(transaction_models=(...))`. Costs show in `backtest.result_summary` as 'Transaction Costs'.
4. The model objects are local, but only take effect inside a gs_quant backtest, which needs a Goldman Marquee account.
