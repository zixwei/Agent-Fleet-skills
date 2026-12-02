# Pricing and packaging

Pricing built for what you sell: one value metric, tiers mapped to your segments, an anchor, written discount rules and pricing tests that tell you which plan earns more, kept in Runbase.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: the `gtm-strategy`, `persona-builder` and `positioning` skills run first, so this skill starts from your context instead of asking again.
- Optional: a Runbase workspace with the MCP server connected, to keep the plans and track pricing tests.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `pricing_plan` | Tiers with value metric, price, fences, margin and discount rules, versioned |
| Object | `price_point` | Competitor price map, converted to your value metric, with source |
| Object | `pricing_test` | Price tests with baseline, results and a computed verdict |
| Page | Pricing | Your tiers, the market map and the tests to fill in |

Without Runbase, you get the same pricing as a markdown document and a CSV of tiers.

## Try it

Ask your agent: "Help me price my offer and design my plans."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
