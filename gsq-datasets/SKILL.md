---
name: gsq-datasets
description: >-
  Use when fetching Marquee market or reference data with gs_quant's Dataset
  class: get_data, get_data_series, get_data_last, get_coverage, batching large
  queries, uploads, TREOD, FXIVOL_STANDARD.
---

## 运行前提(给其他 AI)

- 依赖与授权:需要已登录的 Marquee GsSession,部分数据集还要单独授权.没有账号时改用 `global-stock-data`,`a-stock-data` 或 `easy-tdx`.不打印凭据.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编).本篇取数按 GUIDE 文首要 Marquee 会话,部分数据集还要单独授权;这不表示本地构造类技能都要 GS OAuth.venv 不在本仓库.不得假定其他 AI 可访问 `/workspace`.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-datasets/SKILL.md`.无账号时可改用:[global-stock-data/SKILL.md](../global-stock-data/SKILL.md),[a-stock-data/SKILL.md](../a-stock-data/SKILL.md),[easy-tdx/SKILL.md](../easy-tdx/SKILL.md).旧文档名对照:[README.md](../gsq-overview/README.md).
- 未知:调用者是否已有相应数据集授权,正文未记载,未知.
- 环境不符:请 ai总管安排具备账号的成员执行.读到方法不等于已经具备能力.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0).

1. Read the full guide with Read: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-datasets/SKILL.md`.
2. Run code only with `/workspace/stock-skills/gs-quant/.venv/bin/python`.
3. Credential-only: needs an authenticated Goldman Marquee GsSession, and some datasets need separate entitlements. Without an account, say so and use a free data skill instead (`global-stock-data`, `a-stock-data`, `easy-tdx`). Never print or hard-code credentials.
