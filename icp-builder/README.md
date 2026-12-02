# ICP builder

A sharp, weighted ideal customer profile built from your real best and worst customers, or as testable hypotheses when you have none yet, plus a do-not-contact list, kept versioned in Runbase to drive your lead scoring.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Recommended: run `gtm-strategy` first; this skill reads its context and asks only what is missing.
- Optional: a CRM export or CSV of your customers (and lost deals).
- Optional: a Runbase workspace with the MCP server connected, to keep the ICP versioned and let scoring apply it.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `icp` | ICP versions with status, source, validation test and tier thresholds |
| Object | `icp_criterion` | Firmographic, technographic, behavioral criteria and disqualifiers, with weights and evidence: read by `lead-scoring` |
| Object | `dnc_domain` | Do-not-contact entries, keyed by domain or name and city (customers, open deals, partners, competitors, opt-outs) |
| Page | My ICP | The current ICP, editable weights and the do-not-contact list |

Without Runbase, you get the same ICP as a markdown document and a `dnc_domains.csv` file.

## Try it

Ask your agent: "Build my ideal customer profile from this customer export."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
