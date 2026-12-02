# Lead enrichment

Verified work emails, phones and company facts for your leads, from the providers you choose, with the cost shown before every run and never paid twice for the same person.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- An account with at least one enrichment provider of your choice, and its API key.
- Optional: a Runbase workspace with the MCP server connected, to enrich new leads as they arrive and keep the cost ledger.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `enriched_company` | Company facts per lead: headcount, revenue band, industry, tech |
| Object | `enriched_contact` | Contacts with email, deliverability status, sendable flag and phone |
| Object | `provider_call` | Real cost ledger and cache: every call, its credits and result |
| Function | `plan-enrichment` | Plans the run: skips, caps and worst-case cost |
| Function | `enrich-contact` | Asks one of your providers for one lead and maps the answer |
| Function | `poll-enrichment` | Checks one pending provider job |
| Workflow | Enrich leads | Runs your waterfall lead by lead, waits for slow providers, writes the results (on new leads only if you accept it) |

Without Runbase, you get the same results as CSV files.

## Try it

Ask your agent: "Find the work emails of the decision makers in my lead list."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=lead-enrichment).
