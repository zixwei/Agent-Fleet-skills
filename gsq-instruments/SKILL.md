---
name: gsq-instruments
description: >-
  Use when constructing gs_quant trades: IR swaps, cross-currency swaps,
  swaptions, caps, FX options/forwards/binaries, equity options, strikes by
  asset class, and FX premium pitfalls.
---

## 运行前提(给其他 AI)

- 依赖与授权:构造合约对象是本地的,不需要账号.`resolve()`,`calc()`,`.price()` 和风险指标需要 Marquee 账号.FX 期权按原文设置 `premium=0`.不打印凭据.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编).构造合约对象不需要 GS OAuth;`resolve()`,`calc()`,`.price()` 和风险指标才要 Marquee 账号,须自行核验.venv 不在本仓库.不得假定其他 AI 可访问 `/workspace`.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-instruments/SKILL.md`.旧文档名对照:[README.md](../gsq-overview/README.md).
- 环境不符:只构造对象时,具备该库即可.要定价却没有账号时,请 ai总管安排具备条件的成员执行.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0).

1. Read the full guide with Read: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-instruments/SKILL.md`.
2. Run code only with `/workspace/stock-skills/gs-quant/.venv/bin/python`.
3. Building instrument objects is local and free. Anything that resolves or prices them (`resolve()`, `calc()`, `.price()`, risk measures) needs a Goldman Marquee account; without one, say so plainly.
4. Always set `premium=0` on FX options (see the guide). Never print or hard-code credentials.
