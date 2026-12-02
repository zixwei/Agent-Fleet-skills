# Intent signals radar

Know who is ready to buy now: a radar that watches the signals that matter for your business (hiring, reviews, new locations, site changes, funding, tenders), keeps only the ones with evidence, and alerts you when an account crosses the line.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Recommended: run `lead-scoring` first, so the radar watches the timing signals and weights you already set. Without it, the skill asks for the signals.
- An Apify account and API token, used through the Runbase Apify connector (or run the actors yourself on apify.com and paste the CSV).
- Optional: a Runbase workspace with the MCP server connected, to run the radar on a schedule.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `watchlist` | What to watch: accounts and searches per source, frequency, result limit, last snapshot |
| Object | `signal` | Each observed signal with its date, evidence, weight, freshness and intent |
| Function | `detect-signals` | Compares new results with the last snapshot and applies the signal rules |
| Function | `compute-intent` | Scores intent per account with explicit formulas |
| Workflow | Harvest intent signals | Scheduled harvest through Apify, within a budget cap per run, with optional Slack alerts |
| Page | Intent radar | Accounts sorted by intent, with the evidence behind each signal |

Without Runbase, you get the radar as a markdown document and a `signals.csv`.

## Try it

Ask your agent: "Watch the buying signals for my best accounts and tell me who is ready now."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
