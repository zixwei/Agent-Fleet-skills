---
name: gsq-measure
description: >-
  Use when writing a new gs_quant timeseries measure with
  @plot_measure/@risk_measure and its pytest test inside a clone of the gs-quant
  repository (contributor workflow).
---

## 运行前提(给其他 AI)

- 依赖与授权:用模拟会话编写 measure 和 pytest 是本地的,不需要账号.对真实 Marquee 数据运行才需要高盛账号.仓库改动按原文交给云端代理,不在这里另定流程.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编).用模拟会话编写 measure 和 pytest 不需要 GS OAuth;对真实 Marquee 数据运行才要账号.贡献者源码克隆 `/workspace/gsq-src` 与 venv 仍不在本仓库.不得假定其他 AI 可访问 `/workspace`.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-measure/SKILL.md`.旧文档名对照:[README.md](../gsq-overview/README.md).
- 环境不符:请 ai总管安排具备源码树的成员执行.要对真实数据运行时,还需要用户已提供的账号.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0).

1. Read the full guide with Read: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-measure/SKILL.md`. A copy of the GitHub source is at `/workspace/gsq-src`.
2. Run code only with `/workspace/stock-skills/gs-quant/.venv/bin/python`.
3. Writing and unit-testing a measure with mocked sessions is local and free; running it against real Marquee data needs a Goldman account. Repository changes go to a cloud agent per the code-changes skill.
