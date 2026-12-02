# Play: agency and freelance

A ready-to-run GTM strategy for agencies and freelancers: one niche picked from your past clients, case-study-led positioning, a free audit or teardown for each prospect, and outreach to companies showing the need now.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- The skills of the chain installed, starting with `gtm-strategy`. Missing ones are replaced by a manual step.
- Optional: a Runbase workspace with the MCP server connected, to keep the play running every week.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `play_run` | Progress of the play: one record per niche and step, with status and output |
| Page | Agency play | The next step, the steps done and links to the pages of the chain |

The chained skills create their own objects, workflows and pages (plan, ICP, positioning, leads, signals, teardowns, sequences, replies, dashboard, weekly review). Without Runbase, you get the same play as markdown documents.

## Try it

Ask your agent: "Run the agency play for my studio."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
