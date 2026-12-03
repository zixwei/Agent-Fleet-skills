---
name: gsq-pricing
description: >-
  Use when pricing gs_quant instruments or computing risk: PricingContext,
  HistoricalPricingContext, LiveMarket, market data location/close, is_batch,
  slow code, timeouts, or prices that look stale or differ from other tools.
---

## 运行前提(给其他 AI)

- 依赖与授权:这里的调用都走 Marquee API,需要已认证的 GsSession.没有账号会 `MqUninitialisedError`;按原文直说,并改用 `gsq-timeseries-free`.不打印凭据.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编).本篇按 GUIDE 文首走 Marquee 会话;这不表示其他技能里的本地构造也要 GS OAuth.venv 不在本仓库,账号是否已提供须自行核验.不得假定其他 AI 可访问 `/workspace`.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-pricing/SKILL.md`.免账号替代:[gsq-timeseries-free/SKILL.md](../gsq-timeseries-free/SKILL.md).旧文档名对照:[README.md](../gsq-overview/README.md).
- 未知:其他环境有没有凭据,未知.
- 环境不符:请 ai总管安排具备账号的成员执行.读到方法不等于已经具备能力.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0).

1. Read the full guide with Read: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-pricing/SKILL.md`.
2. Run code only with `/workspace/stock-skills/gs-quant/.venv/bin/python`.
3. Credential-only: everything here calls the Goldman Marquee API and needs an authenticated GsSession. Without an account it fails with `MqUninitialisedError`; tell the user plainly and offer `gsq-timeseries-free`.
4. Never print or hard-code credentials. Start with `gsq-overview` if new to gs_quant.
