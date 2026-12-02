# Jobs to be done

The real reasons customers buy: the jobs they hire your product for, what pushed them to switch, what pulled them in, what almost stopped them, and the moment it tipped, pulled from your calls, interviews and reviews.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Some customer words: call transcripts, interview notes or reviews. No transcripts yet? The skill gives you a 30-minute interview guide.
- Optional: a Runbase workspace with the MCP server connected, to keep the jobs and grow them with every new source. Optional Apify connection to pull Google Maps reviews.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `job` | Job statements per segment, triggering moments, alternatives, evidence score and switch balance |
| Object | `job_force` | Push, pull, anxiety and habit forces per job, with quotes and evidence |
| Page | Jobs to be done | Jobs ranked by evidence, with their forces |

It reads `gtm_context` and `segment` (from `gtm-strategy`) and, if present, `persona` (from `persona-builder`). Without Runbase, you get the same analysis as a markdown document and a CSV.

## Try it

Ask your agent: "Here are 5 call transcripts, find the jobs our customers hire us for."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
