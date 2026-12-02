# Channel strategy

A ranked list of acquisition channels for what you sell, scored on deal size, sales cycle, reach, team capacity and speed, with a 90-day plan for the top 2 or 3, kept in Runbase and measured.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: the output of `gtm-strategy` (or its `gtm_context` in Runbase), so the skill asks almost nothing.
- Optional: a Runbase workspace with the MCP server connected, to keep the plan and let `gtm-dashboard` measure it.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `channel` | Every channel considered, its five scores, total, confidence, status, and for the chosen ones goal, cadence, budget and metric |
| Page | Channel plan | The ranking, the active channels and their targets, editable |

It reads `gtm_context` and `segment` when they exist. Without Runbase, you get the same ranking and plan as a markdown document.

## Try it

Ask your agent: "Which acquisition channels should I focus on?"

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
