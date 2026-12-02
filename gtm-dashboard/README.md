# GTM dashboard

One live funnel for your go-to-market: leads, qualified, sends, replies, meetings and deals against your targets, with cost per lead and the segment, angle and channel that bring meetings.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: a Runbase workspace with the MCP server connected, so the dashboard updates itself. It reads what the other gtm-skills stored and works with whatever is there.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `funnel_target` | Target per funnel stage, derived from your goal (reverse funnel) |
| Object | `kpi_snapshot` | Weekly snapshot of every metric, so the trend stays when records change |
| Saved queries | `gtm-funnel`, `gtm-breakdown` | The funnel and the breakdowns by segment, angle and channel |
| Workflow | GTM weekly snapshot | Every Monday, writes the snapshot and flags off-track stages |
| Page | GTM dashboard | KPI cards, funnel vs targets, trend and breakdowns |

Without Runbase, you get the same funnel as a markdown table from the numbers you paste.

## Try it

Ask your agent: "Show me my GTM funnel against my targets."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
