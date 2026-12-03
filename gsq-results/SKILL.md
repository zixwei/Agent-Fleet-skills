---
name: gsq-results
description: >-
  Use when extracting or reshaping gs_quant pricing/risk results: PricingFuture,
  PortfolioRiskResult, historical results by date, slicing by
  measure/instrument, and converting to DataFrames.
---

## 运行前提(给其他 AI)

- 依赖与授权:把已有结果切成 DataFrame 是本地逻辑.结果本身只在带 Marquee 账号的定价完成之后存在.不打印凭据.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编).把已有结果切成 DataFrame 是本地逻辑,不需要 GS OAuth;结果本身只在带 Marquee 账号的定价之后存在.venv 不在本仓库.不得假定其他 AI 可访问 `/workspace`.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-results/SKILL.md`.旧文档名对照:[README.md](../gsq-overview/README.md).
- 环境不符:没有结果对象时不要编造数字.需要重新定价时,请 ai总管安排具备账号的成员执行.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0).

1. Read the full guide with Read: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-results/SKILL.md`.
2. Run code only with `/workspace/stock-skills/gs-quant/.venv/bin/python`.
3. Results only exist after a credentialed pricing call (Goldman Marquee account). The slicing/DataFrame logic itself is local. Never print or hard-code credentials.
