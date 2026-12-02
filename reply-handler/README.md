# Reply handler

Every reply sorted, the sequence stopped and the next step drafted for you to approve: interested, objection, referral, not now, unsubscribe or out of office, with nothing sent without your OK.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Recommended: run `hook-and-sequence` first (it owns the sequences this skill stops) and `persona-builder` (its objection library feeds the answers).
- Your replies: pasted in the chat, a CSV export, or logged on a Runbase page. This skill never reads a mailbox.
- Optional: a Runbase workspace with the MCP server connected, and the AI provider you choose for classification and drafts (none is set by default).

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `reply` | Each reply with its class, the reason, the matched objection, the draft and its approval status |
| Workflow | Handle reply | Classifies each new reply (rules, then your AI), stops the enrollment and drafts the next step |
| Page | Replies | Log a reply, review unclear ones, approve or edit drafts |

It also sets the reply fields `hook-and-sequence` designates on `enrollment`, and adds unsubscribes and bounces to its `suppression` list.

Without Runbase, you get a classified table of your replies, the drafts to approve and a CSV.

## Try it

Ask your agent: "Here are this week's replies to my outreach, sort them and draft my answers."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
