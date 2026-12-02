# GTM review

A weekly or monthly review of your go-to-market: what each channel, campaign and message delivered against its target, and a clear keep, fix, kill or double-down for each, with the reason. Your plan updates from real results instead of staying a guess.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: a Runbase workspace with the MCP server connected, to read the plan and results, keep the review history and run it every week.
- Best with a plan from `gtm-strategy` and targets from `channel-strategy`. Without them, paste your targets and numbers.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `review` | One record per review period: totals, bottleneck, summary |
| Object | `review_decision` | One verdict per item and period, with the numbers and the rule that fired |
| Workflow | GTM weekly review | Prepares the review every week and asks for approval |
| Page | GTM reviews | Review history, decisions and trends |

It also updates the status of `gtm_plan` items and the version of `gtm_context` after you approve. Without Runbase, you get the review as a markdown table.

## Try it

Ask your agent: "Review my GTM results for this week."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
