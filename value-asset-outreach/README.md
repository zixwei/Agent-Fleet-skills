# Value asset outreach

One useful asset per prospect, built on their own public data: an audit, a benchmark, a calculator result or a data sample, delivered as a file with its own link, ready for your outreach sequence. Example: an AI-visibility audit sent to 40 agencies, each showing which of their core services ChatGPT and Google cite them for, against 3 local competitors.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- An asset design from `value-asset-designer` and a scored shortlist from `lead-scoring` (or a CSV of prospects).
- Optional: a Runbase workspace with the MCP server connected, to store the assets, collect missing data and review them.
- Optional: an Apify account, used through the Runbase Apify connector to collect missing data per prospect. You name the secret that holds the token.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `asset_instance` | One asset per prospect: inputs with sources, computed sections, link |
| Object | `asset_benchmark` | Segment benchmarks the assets compare against, each with its source |
| Function | `build-asset` | Computes every section in code and decides if an asset is ready |
| Workflow | Collect asset data | Runs the Apify actors for missing inputs, under your spend cap |
| Workflow | Read asset data | Reads finished Apify runs and rebuilds the assets |
| Page | Asset outreach | Review ready and incomplete assets, preview one, copy its link |

Without Runbase, you get one markdown asset per prospect and a CSV to send by hand.

## Try it

Ask your agent: "Build the audit for my tier A leads and give me a link per prospect."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
