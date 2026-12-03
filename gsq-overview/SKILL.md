---
name: gsq-overview
description: >-
  Use when writing or debugging any gs_quant (Goldman Sachs GS Quant) code:
  creating a GsSession, building/resolving instruments, grouping them in
  Portfolios, and choosing which other gsq-* skill to read.
---

## 运行前提(给其他 AI)

- 依赖与授权:本地构造合约或 Portfolio 不需要账号.GsSession,`resolve()`,`Portfolio.calc/resolve` 需要高盛 Marquee 机构客户凭据.凭据只从用户提供的环境变量读取,不打印,不写进代码.没有账号时按原文直说,并可以改用 `gsq-timeseries-free`.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编,前言保留官方出处).venv,以及未改动的官方原文目录 `/workspace/stock-skills/gs-quant/skills/gs-quant-overview/`,仍不在本仓库;不得假定其他 AI 可访问 `/workspace`.构造合约或 Portfolio 不需要 GS OAuth;会话,`resolve()` 和 `Portfolio.calc` 才要凭据,须自行核验.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-overview/SKILL.md`.免账号价格序列方法:[gsq-timeseries-free/SKILL.md](../gsq-timeseries-free/SKILL.md).旧文档名对照:[README.md](README.md).
- 环境不符:请 ai总管安排具备上述条件的成员执行.读到方法不等于已经具备能力.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0, https://github.com/goldmansachs/gs-quant).

1. Read the full guide with Read: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-overview/SKILL.md` (original Goldman text kept). Goldman's untouched originals are in `/workspace/stock-skills/gs-quant/skills/gs-quant-overview/`.
2. Run code only with `/workspace/stock-skills/gs-quant/.venv/bin/python`; never system python or pip into it.
3. Credentials: sessions, `resolve()` and `Portfolio.calc/resolve` need a Goldman Marquee account (client id/secret, institutional clients only). Building instrument/Portfolio objects is local and free. Without an account calls fail with `MqUninitialisedError`; say so plainly and offer `gsq-timeseries-free`.
4. Never print or hard-code client id/secret; read from env vars only if the user supplied them.
5. Sibling skills: gsq-pricing, gsq-instruments, gsq-results, gsq-datasets, gsq-backtesting, gsq-transaction-costs, gsq-errors, gsq-measure.
