# Campaign hypotheses

Turns your GTM plan into a short list of testable campaigns: segment x angle x offer x channel, each with one success criterion, a minimum volume and a stop date, so every campaign ends with a verdict instead of a feeling.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: a Runbase workspace with the MCP server connected, to track each hypothesis to a verdict.
- Best after `gtm-strategy`, `messaging-framework` and `channel-strategy`; it asks the minimum when they have not run.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `campaign` | One hypothesis: segment, angle, offer, channel, message, success criterion, minimum volume, stop date, results and verdict |
| Page | Campaign hypotheses | The hypotheses ranked by priority, their progress to minimum volume and their verdict |

Without Runbase, you get the same hypotheses as a markdown table or a CSV.

## Try it

Ask your agent: "Turn my GTM plan into campaigns I can test."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
