# Value asset designer

The free, personalised asset that gets you replies: an audit, benchmark, teardown, ROI calculator, mini-report, data sample or template, chosen by score for your business and designed so each prospect gets facts about their own business they can check.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: a Runbase workspace with the MCP server connected, to keep the asset spec and let `value-asset-outreach` generate one asset per prospect.
- Optional: an Apify account, used through the Runbase Apify connector, to read websites, Google Maps reviews and Google Search results.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `value_asset` | The chosen asset per segment: type, score, promise, inputs, cost per asset, status |
| Object | `value_asset_section` | Each section: scope, inputs, source, rule, and where the prospect verifies it |
| Page | Value assets | The specs, their cost and status, and editable section rules |

Without Runbase, you get the same spec as a markdown document, with the Apify inputs to run yourself.

## Try it

Ask your agent: "Design a free value asset I can offer my prospects."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
