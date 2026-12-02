# Market sizing

TAM, SAM and SOM for each of your segments, counted bottom-up (real accounts times what one customer is worth), and the segments ranked by size and reach so you pick where to start with numbers, not intuition.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: the output of `gtm-strategy` (or its `gtm_context` and `segment` in Runbase), so the skill asks almost nothing.
- Optional: an Apify account, used through the Runbase Apify connector, to count local businesses on Google Maps or companies on Google Search. Public statistics and CSV files work without it.
- Optional: a Runbase workspace with the MCP server connected, to keep the sizes and recompute them when real counts arrive.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `market_count` | Every count used: method, source, location, accounts, cost |
| Object | `market_size` | TAM, SAM, SOM per segment, reach, confidence, rank, proposed segment scores |
| Function | `compute-market-size` | Recomputes the sizes and the ranking from the counts, in code |
| Workflow | Run market counts | Runs the approved Apify counts under your budget cap (only if you use Apify) |
| Page | Market sizing | The ranking, the inputs you can edit, and the counts behind each number |

It reads `gtm_context`, `segment`, `icp`, `lead_query` and `lead` when they exist, and only proposes changes to the segment scores. Without Runbase, you get the same table and ranking as a markdown document and a CSV.

## Try it

Ask your agent: "How big is my market, and which segment should I start with?"

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
