# GTM strategy

A go-to-market plan built for what you sell: segments, ICP, personas, positioning, channels, signals and first campaigns, kept as a living plan in Runbase.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: a Runbase workspace with the MCP server connected, to keep the plan and let the other skills read it.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `gtm_context` | What you sell, price, motion, goal, constraint, positioning: read by every other skill |
| Object | `segment` | Segments ranked by fit, size and reachability |
| Object | `gtm_plan` | Plan items with the skill that executes each, status and success metric |
| Page | GTM plan | The plan, its progress and the segments |

Without Runbase, you get the same plan as a markdown document.

## Try it

Ask your agent: "Build a go-to-market plan for my business."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
