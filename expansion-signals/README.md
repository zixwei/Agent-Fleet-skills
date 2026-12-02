# Expansion signals

Know which customers are ready to buy more and which may leave, before it shows in revenue: a daily health check on usage, support, billing, reviews, hiring and new locations, with the next step drafted for your approval.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Your customer list: a CRM export, or the Runbase object that holds your customers.
- Optional: an Apify account, used through the Runbase Apify connector, to watch reviews, new locations, hiring and site changes (or run the actors yourself on apify.com and paste the CSV).
- Optional: a Runbase workspace with the MCP server connected, to run the check every day.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `health_rule` | The upsell and churn rules, with weights, freshness and source |
| Object | `account_health` | One record per customer: expansion and churn scores, status, reasons, drafted next step |
| Object | `health_signal` | Each observed signal with its date and evidence |
| Function | `sync-customers` | Refreshes accounts from your customer object |
| Function | `select-due-scrapes` | Picks the accounts to scrape within the budget cap |
| Function | `detect-health-signals` | Compares scraped results with the last snapshot and applies the rules |
| Function | `score-account-health` | Scores each account with explicit formulas |
| Workflow | Check account health | Daily scoring, scheduled Apify checks, drafts for approval, optional Slack alert |
| Page | Account health | Accounts at risk and to expand, with evidence and drafts to approve |

Without Runbase, you get the same health check as a markdown document and an `account_health.csv`.

## Try it

Ask your agent: "Check my customers for churn risk and upsell opportunities."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
