# Lead sourcing

Lists of companies that match your ICP, from the sources that fit your business (Google Maps, Google Search, your own CSV), with duplicates, junk and do-not-contact entries removed, and the yield of every search recorded so you see which sources pay off.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: an Apify account and token, for scraping through the Runbase Apify connector. Without it, import a CSV.
- Optional: a Runbase workspace with the MCP server connected, to keep the leads and rerun the searches.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `lead` | One record per company, keyed by domain, with the search that found it: read by `lead-scoring` |
| Object | `lead_query` | Every search with its results, new leads, cost and verdict (keep, widen, watch, pause) |
| Function | `ingest-leads` | Cleans, dedupes and gates the results, and updates the yield |
| Workflow | Run lead queries | Runs the active searches through Apify, under your budget cap |
| Workflow | Collect query results | Reads the finished runs and adds only new leads |
| Page | Lead sources | Yield per search, new leads to check, pause what stopped paying off |

Without Runbase, you get the actor inputs to run on apify.com, and a cleaned `leads.csv` from the export.

## Try it

Ask your agent: "Find 200 companies that match my ICP."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
