# Messaging framework

One voice for outreach, content and landing pages: a message house (core promise, 3 pillars, proof) and a library of messages per persona and segment, with angles to test and the winners kept in Runbase.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Recommended: run `gtm-strategy` first; this skill reads its context instead of asking again.
- Optional: a Runbase workspace with the MCP server connected, to keep the library and track which angles win.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `message_pillar` | Core promise and pillars, each citing a `proof_point` from `positioning`, scored by strength |
| Object | `message` | Messages per segment x persona x angle, with status and results: read by `hook-and-sequence` |
| Page | Messaging | The message house and the library, ranked by test priority |

Without Runbase, you get the same framework as a markdown document and a CSV of messages.

## Try it

Ask your agent: "Build a messaging framework from my GTM plan."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
