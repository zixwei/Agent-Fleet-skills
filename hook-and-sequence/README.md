# Hook and sequence

Personalised outreach that stays honest: one hook per prospect built on a fact they can check, an email and LinkedIn sequence you approve before anything goes out, and sends that stop the moment someone replies.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- Recommended: run `gtm-strategy`, `persona-builder`, `positioning` and `messaging-framework` first; this skill reads their personas, messages and proof points instead of asking again.
- A prospect list (CSV or a Runbase object) with at least one sourced fact per prospect for personalised hooks.
- Optional: a Runbase workspace with the MCP server connected, and the sending tool you already use (SMTP relay or your outreach tool's API), to send from Runbase.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `sequence` | One sequence per segment and angle: steps, daily caps, sending window, status |
| Object | `enrollment` | One prospect in one sequence: the fact, its source, the hook and its check, reply outcome |
| Object | `touch` | Each email or LinkedIn step: draft, approved, sent, skipped or failed |
| Object | `suppression` | Unsubscribed, bounced and excluded contacts, never contacted again |
| Function | `send_touch` | Sends one approved email through your own sending tool, key stored in a secret you name |
| Workflow | Send due touches | Daily sends within your caps, follow-ups first, stops on reply |
| Page | Outreach | Approval queue, today's LinkedIn tasks, reply logging and reply rate per angle |

Without Runbase, you get the hooks, the sequences and a CSV of touches to import in your own tool.

## Try it

Ask your agent: "Write hooks and a sequence for this prospect list."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
