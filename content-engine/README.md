# Content engine

An editorial calendar and inbound and social drafts written in your buyers' words, every claim backed by proof, published only when you approve, and tracked to the leads each piece brings.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Optional: a Runbase workspace with the MCP server connected, to keep the calendar and track leads per piece. Best after `messaging-framework`.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `content_calendar` | Recurring publishing slots per channel, format and weekday |
| Object | `content_item` | Each piece: persona, stage, source, claims and proof points, status, leads |
| Function | `publish_content` | Publishes an approved piece through the tool you choose (optional) |
| Workflow | Publish approved content | Publishes approved pieces on their date, never twice (optional) |
| Workflow | Content results | Weekly count of leads per piece |
| Page | Content | Calendar, approval queue and which topics bring leads |

Without Runbase, you get the plan, the calendar and the drafts as a markdown document and a CSV.

## Try it

Ask your agent: "Plan a month of LinkedIn posts that answer my buyers' objections."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
