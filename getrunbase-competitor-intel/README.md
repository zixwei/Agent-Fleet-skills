# Competitor intel

Battlecards your team can use on the next call, built from your real competitors' sites, prices, reviews and search results, and kept current: when a competitor changes its prices or offer, you know and the card is flagged.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: the `gtm-strategy` and `positioning` skills run first, so this skill starts from your alternatives map instead of asking again.
- Optional: an Apify account and token, to scrape Google Maps, Google search results and competitor websites. Without it, paste your own CSV or notes.
- Optional: a Runbase workspace with the MCP server connected, to keep the battlecards and install the weekly check.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `competitor` | Each competitor watched: price seen, headline, rating, search presence, threat |
| Object | `competitor_change` | Every detected change (pricing, offer, messaging, reviews, search), with its impact |
| Object | `battlecard` | One card per competitor and segment: when we win, when we lose, landmines, objection answers, sources |
| Workflow | Competitor check | Scheduled rescrape through the Apify connector, change detection and stale-card flags |
| Page | Competitors | The map, the latest changes and the battlecards |

Without Runbase, you get the same map and battlecards as a markdown document.

## Try it

Ask your agent: "Build battlecards for my main competitors."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
