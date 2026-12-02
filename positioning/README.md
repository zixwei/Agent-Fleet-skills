# Positioning

A positioning built for what you sell: your real alternatives, what only you have, the value it creates and the proof behind it, turned into one statement every message can build on, kept in Runbase.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: the `gtm-strategy` skill run first, so this skill starts from your GTM context instead of asking again.
- Optional: a Runbase workspace with the MCP server connected, to keep the positioning and let the other skills read it.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `positioning` | The statement, category, best-fit customers, primary value and main alternative, versioned |
| Object | `alternative` | What buyers use instead of you, with a threat score |
| Object | `proof_point` | Values and the proof behind each, scored, with a status (proven, partial, unproven) |
| Page | Positioning | The statement, the alternatives map and the proof points to collect |

Without Runbase, you get the same positioning as a markdown document.

## Try it

Ask your agent: "Help me define my positioning."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
