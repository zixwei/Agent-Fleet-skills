# Play: B2B SaaS

A ready-to-run go-to-market for B2B software: an ICP built from your best customers, buying signals (hiring, funding, job changes), a value asset that proves your value before the demo, email and LinkedIn sequences that stop on reply, and a weekly review. The play runs the gtm-skills in order with defaults that fit how software is bought, and keeps track of where you are.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- The other gtm-skills installed: the play runs them, starting with `gtm-strategy`.
- Optional: a Runbase workspace with the MCP server connected, to keep every step's data and resume the play later.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `play_run` | One record per step of the play: skill, presets confirmed, status, output count |
| Workflow | B2B SaaS play progress | Every Monday, counts what each step produced and marks finished steps done |
| Page | B2B SaaS play | Progress of the play and the next step |

Every other object, workflow and page is created by the skill that owns it (`gtm_context` and `segment` by `gtm-strategy`, `lead` by `lead-sourcing`, and so on).

Without Runbase, you get each skill's document or CSV and a `play-b2b-saas.md` summary of the run.

## Try it

Ask your agent: "Run the B2B SaaS play for my product."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
