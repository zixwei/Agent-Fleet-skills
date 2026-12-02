# Lead scoring

A ranked shortlist of your leads: who fits, who has the problem, who is ready now, why, and which angle to open with, kept up to date in Runbase.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Recommended: run `icp-builder` first, so the scores apply your ICP. Without it, the skill asks for the criteria.
- Optional: a Runbase workspace with the MCP server connected, to keep the scores current and rescore when the data or the weights change.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `score_signal` | Need and timing signals per segment, with weights and freshness |
| Object | `lead_score` | One record per lead: fit, need, timing, total, tier, reasons and message |
| Function | `score_lead` | Applies the current ICP and the signals with explicit formulas |
| Workflow | Score new leads | Scores each new or updated lead |
| Workflows | Rescore on rule change | Rescore every lead when the ICP, a criterion, a signal or the do-not-contact list changes |
| Page | Lead shortlist | The leads ranked by score, with reasons, to shortlist or exclude |

It reads `icp`, `icp_criterion` and `dnc_domain` from `icp-builder`, and the angles from `messaging-framework`. Without Runbase, you get the same scores as a markdown table and a CSV.

## Try it

Ask your agent: "Score this list of leads against my ICP."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
