# Lost deal revival

Your lost deals come back when the timing changes: each new signal on a lost account (a hire, a new site, funding, a switch away from the competitor they chose) scores the revival and drafts a message that cites the fact, ready for your OK.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Your lost deals: a CRM export (CSV) or a deal object in Runbase.
- Optional: a Runbase workspace with the MCP server connected, and `intent-signals-radar` running, so new signals trigger revivals on their own.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `lost_deal` | Your lost deals with account key, loss category, stage reached and exclusions |
| Object | `revival` | One proposed revival per lost deal and new signal: score with reasons, fact, draft, status |
| Function | `score-revival` | The explicit revival formula, no AI |
| Workflow | Revive lost deals | Runs on every new signal, scores, drafts and waits for your approval; never sends |
| Page | Lost deal revival | Review the fact and the score, edit and approve the draft |

Without Runbase, you get the ranked list and the drafts as a markdown document and a CSV.

## Try it

Ask your agent: "Which of my lost deals are worth reopening now?"

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
