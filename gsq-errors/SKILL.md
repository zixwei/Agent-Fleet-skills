---
name: gsq-errors
description: >-
  Use when a gs_quant call fails or misbehaves: PricingFuture attribute errors,
  websocket drops with is_batch, 504 HTML pages, 65s ReadTimeout, and how to
  build a minimal repro for GS support.
---

## 运行前提(给其他 AI)

- 依赖与授权:报错对照可以直接读,不需要账号.`MqUninitialisedError` 表示没有 Marquee 凭据,不是安装坏了.要复现定价或数据调用的错误,才需要相应会话.交给 GS 支持的最短片段不得包含凭据.
- 库内范围:完整方法已入库:[GUIDE.md](GUIDE.md)(gs_quant v2.2.1,Apache-2.0 改编).阅读报错对照不需要 GS OAuth;要复现定价或数据调用才需要相应会话.包装正文里的几条对照不是全文.venv 不在本仓库.不得假定其他 AI 可访问 `/workspace`.有该环境者仍可用本地路径 `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-errors/SKILL.md`.旧文档名对照:[README.md](../gsq-overview/README.md).
- 环境不符:只读对照谁都可以做.要复现线上定价错误却没有会话时,请 ai总管安排具备条件的成员执行.

Adapted from Goldman Sachs' official `gs_quant` 2.2.1 skill (Apache-2.0).

Full text: `/workspace/stock-skills/gs-quant/grokbot-skills/gsq-errors/SKILL.md`. Run code with `/workspace/stock-skills/gs-quant/.venv/bin/python`.

- `MqUninitialisedError: GsSession is not initialised`: no Marquee credentials. Not a bug; tell the user plainly.
- `'PricingFuture' object has no attribute ...` / `Cannot evaluate results under the same pricing context`: call `.result()` after the `with PricingContext` block, not inside it.
- `received 1000 (OK); then sent 1000 (OK)` / `Fatal error with websocket`: the `is_batch=True` websocket dropped; rerun with `is_batch=False`. Never gives wrong numbers, only missing ones.
- `504` / HTML 'There's a problem': group many small requests into one context (see gsq-pricing); otherwise server-side, retry later.
- `ReadTimeout ... (read timeout=65)`: retry, or ask for less per call (see gsq-datasets on large queries).

If nothing fixes it: cut the code to the shortest inline snippet that still reproduces it (explicit pricing date and market_data_location), then the user emails gs-quant-support@ny.email.gs.com with the snippet, full output and `gs_quant.__version__`. Never include credentials.
