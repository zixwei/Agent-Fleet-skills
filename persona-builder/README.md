# Persona builder

Buyer personas for each segment (decision maker, user, champion, blocker) with their pains, objections, triggers and own words, kept in Runbase so every message and sequence talks to a person, not to a company.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: call transcripts, CRM notes, public reviews or job posts to build from real words.
- Optional: a Runbase workspace with the MCP server connected, to keep the personas and let the other skills read them.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `persona` | One record per buying role and segment: titles, KPIs, pains, outcomes, triggers, words, channels |
| Object | `objection` | Objections per persona with the answer, evidence score and confidence |
| Page | Personas | Persona cards by segment and the objections ranked by evidence |

Without Runbase, you get the same personas as a markdown document and the objections as a CSV.

## Try it

Ask your agent: "Build the buyer personas for my first segment."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
