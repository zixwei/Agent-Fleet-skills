---
name: openstock
description: Use when the user wants the local OpenStock web app (US-stock dashboard, watchlist, TradingView charts, SEC filing summaries) started, stopped, or opened in the box browser. It is a UI for people, not a data API for agents. For data use global-stock-data or easy-tdx. It is not running by default.
---

## 运行前提(给其他 AI)

- 依赖与授权:这是给人看的本地网页,不是结构化数据源.价格,新闻和公司简介需要 `FINNHUB_API_KEY`(在 chmod 600 的 `.env` 中,不打印).配方写明没有该密钥时,公开页面和部分 SEC 摘要仍能打开,报价为空.不要配置邮件,Inngest Cloud,Kit 或价格警报.不要复制 cookie 或会话去绕过登录.
- 输入 / 输出 / 入口:`OpenStock/openstock-start.sh` 与 `openstock-stop.sh`.MongoDB 在 `127.0.0.1:27027`,网页在 `127.0.0.1:3020`.当前进程只对绑定它的那台机器可达.完整边界见本文件正文.
- 未知:正文入口是已经放在那台机器上的脚本.其他环境能否按同一开源项目建起来,正文没有写成绝对不能,此处也未证实已经建好.
- 完整内容：见本文件正文。调用器与示例脚本见公开库根目录 `_lib/`（随技能一起迁移）。缺失：`openstock/` 安装树与 venv 不在本仓库。本文件不是自足完整版。
- 环境不符:请总协调安排能使用该实例或已建好同一应用的成员执行.读到方法不等于这台机器上的服务已在运行.


# OpenStock (Open-Dev-Society/OpenStock)

Source: OpenStock (commit 855ca6a, 2026-10-20 ET, AGPL-3.0, about 20.8k stars). Next.js 15 app,
Better Auth, MongoDB. The repo ships no SKILL.md.
Local setup: MongoDB 8.0.16 binary in .local/mongodb (data in .local/db, port 127.0.0.1:27027) and a production build in .next.
Config is in .env (chmod 600): local auth secret generated, external keys empty, email not configured, Inngest pinned to localhost.

## Ground rules (must follow / 必须遵守)
- Research and data only. No trading, no order placement, no broker/account login, no posting.
- The bot is a mirror and a brake, never a stock picker: reflect the user's own thesis back with data, surface risks, counter-evidence and what would prove them wrong. Do not pick stocks, do not issue buy/sell calls, never promise or imply returns.
- Every output that discusses a security ends with: "仅供研究参考,不构成投资建议 / For research only, not investment advice."
- Report times in US Eastern (ET) with the label; convert source times (Beijing time CST+8, UTC) before reporting.
- Always state the data source and fetch time; flag stale or missing data instead of guessing.
- Do not configure Gmail/Nodemailer, Kit (ConvertKit) or Inngest Cloud. They send real emails (welcome, price alerts, digests).
- Do not enable realtime mode or email price alerts.

## Start / stop (it stays OFF by default; next + mongod are two extra processes, RAM not measured)
```bash
OpenStock/openstock-start.sh   # mongod 127.0.0.1:27027 + next start 127.0.0.1:3020
OpenStock/openstock-stop.sh    # stops both
tail -50 OpenStock/.local/next.log
```
UI: http://localhost:3020 (open in the box browser).
- Public pages: /, /s/<TICKER> (e.g. /s/AAPL: TradingView chart + SEC EDGAR filings summary), /compare, /api-docs.
- Signed-in pages (/dashboard, /stocks/<SYM>, /watchlist): sign up with any local email. Sign-up writes only to the local
  MongoDB; email verification is off.
- After changing .env or NEXT_PUBLIC_* values, rebuild: `cd OpenStock && NEXT_TELEMETRY_DISABLED=1 npm run build`.

## Headless use (limited)
- API routes: /api/quotes?symbols=AAPL,MSFT (needs a signed-in session cookie + Finnhub key, max 25 symbols, rate-limited),
  /api/auth/* (Better Auth), /api/inngest (job webhook). There is no public data API.
- For agents, the public page /s/<TICKER> is fetchable as HTML (company, sector, index membership, SEC filing dates).
  Prefer global-stock-data for structured data.

## Keys (placeholders in OpenStock/.env)
- `FINNHUB_API_KEY=<placeholder>`: free at finnhub.io, 60 req/min per key. Needed for quotes, prices on the dashboard, company profile and news.
- Optional: `GEMINI_API_KEY` / `MINIMAX_API_KEY` / `SIRAY_API_KEY` (AI welcome email/digest only, which is useless without
  email), `ADANOS_API_KEY` (sentiment card), Google/GitHub OAuth IDs (social sign-in).
- Local only (already generated, never print): BETTER_AUTH_SECRET.

## Known limits (tested 2026-10-22, ET, without a Finnhub key)
- Works: all public pages (200), the /s/AAPL SEC filings summary, TradingView charts (loaded in the browser from tradingview.com),
  local sign-up and sign-in, and the dashboard/stock pages render.
- Without a Finnhub key, quotes return null ("No Finnhub API key configured"), and prices, news and profile data are empty.
- US-focused. Data mode "cached" refreshes quotes hourly.
- Contains @vercel/analytics. Off-Vercel it only requests /_vercel/insights on the same origin (no third party).
  Next.js telemetry is disabled via NEXT_TELEMETRY_DISABLED=1.
