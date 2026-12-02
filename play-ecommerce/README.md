# Play: e-commerce

A ready-to-run GTM plan for selling to online stores: store discovery by platform and niche, tech and traffic signals, a store audit as value asset, sequences, app store and partners. It runs every skill of the pack in order, pre-filled for this model, and tracks where you are.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- The skills of this pack it chains (at least `gtm-strategy`); a missing one is skipped with a manual next step.
- Optional: a Runbase workspace with the MCP server connected, to keep the plan, the stores and the sequences running.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `play_run` | One record per step of the play: skill, status, records count, presets used |
| Workflow | Play progress | Rechecks every step each week from the objects the chained skills own |
| Page | E-commerce play | Progress of the play, the next step, links to the GTM plan and dashboard |

Every other object, workflow and page is created by the skill that owns it. Without Runbase, you get each skill's document and a progress table.

## Try it

Ask your agent: "Run the e-commerce play: I sell a returns app to Shopify stores."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
