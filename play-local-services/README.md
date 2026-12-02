# Play: local services

A ready-to-run go-to-market for selling to local businesses: businesses found on Google Maps city by city, ranked on their website and reviews, a free audit for each one, and email sequences with visits. It runs every skill of the pack in order with the right defaults, and shows which cities turn into replies.

## Prerequisites

- An agent that supports skills (Claude Code, or any agent compatible with `npx skills`).
- The other skills of this pack installed: the play calls them in order and gives the manual step for any missing one.
- Optional: a Runbase workspace with the MCP server connected, to keep the run and let it work every week. An Apify account for Google Maps sourcing.

## What it creates in Runbase

| Type | Name | Purpose |
| --- | --- | --- |
| Object | `play_run` | One record per segment and step of the play (shared with the other plays): skill, status, records count, presets confirmed |
| Workflow | Local play progress | Weekly: checks each step's progress and the results per city |
| Page | Local play | The chain with the next step, and the city table with replies and verdicts |

Every other object, workflow and page is created by the skill that owns it (leads, scores, assets, sequences...). Without Runbase, you get the same run as a markdown document and CSV files.

## Try it

Ask your agent: "Run the local services play: I sell office cleaning to clinics in Lyon."

## What you need to run it

These skills give you value first: each one tells your agent exactly what to build. Runbase is the engine that keeps it running: the data, the workflows and the pages live there, and your agent drives it through the Runbase MCP server.

- **Self-host, free**: Runbase is open source (AGPL-3.0). Self-host it for free, with every feature.
- **Runbase Cloud**: the Free plan costs 0 EUR and includes every feature, MCP included, with 10k records and 2k runs per month.

No lock-in: you can export your data and move between Cloud and self-hosting anytime. Get started at [getrunbase.com](https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills).
