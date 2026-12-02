# The local services chain

Sixteen steps, in order. For each: the skill, the presets the play proposes in that skill's intake (marked "(play default)", confirmed or edited by the user), the done test the play applies in code, and the manual step when the skill is not installed.

Presets never override what the context already holds: a field already stored by its owner skill wins over the preset. The play never writes them into another skill's object.

`{segment}` below is the exact `segment.name`; `{slug}` is kebab-case(`segment.name`).

## Done tests

A done test reads the owner object only. The object does not exist, or no record matches: `todo`. Records match: `done`. A test that cannot be evaluated (field missing in a customised schema) is `unknown`, shown as such and treated as not done; it never counts as done or as failed.

## Steps

| # | Skill | Presets (play default) | Done test (Runbase) | Done test (standalone) | Manual step if missing |
|---|---|---|---|---|---|
| 1 | `gtm-strategy` | Motion `local`; play `play-local-services`; segments named `{category} {city}` or `{category} {area}` (for example "Medical practices Lyon"); value asset idea "a free audit of the business's reviews or local visibility"; channels: cold email, visits, phone | `gtm_context` has a record and `segment` has a record with status `active` | `gtm-plan.md` | Write the offer, price, goal and 1 to 3 segments by category x city |
| 2 | `icp-builder` | Where you find them: Google Maps; criteria order: category, city, reviews count, rating, website present; disqualifiers: chains above the size you serve, permanently closed | `icp` with status `current` and `segment` = `{segment}` | `icp.md` | List 3 to 6 criteria a Maps listing can show |
| 3 | `persona-builder` | Decision maker: the owner or the manager on site; user: the staff who live with the problem; blocker: the current provider or the head office | `persona` with `segment` = `{segment}` | `personas.md` | One line per role: title, pain, trigger |
| 4 | `positioning` | Main alternative: the current provider, or doing it in-house; proof: a local customer result the user can name | `positioning` with `segment` = `{segment}` | `positioning.md` | One sentence: for whom, against what, why you, proof |
| 5 | `messaging-framework` | Angles: review facts (what customers say about the problem), website gaps, visibility against nearby competitors; tone: plain, local, no jargon | `message` with `segment` = `{segment}` | `messages.md` | 2 or 3 angles with one hook each |
| 6 | `channel-strategy` | Candidates: cold email, in-person visits (only when the user said visits yes), phone, Google Business profile and local SEO for inbound, local partners (accountants, suppliers, trade groups); LinkedIn scored low unless the decision maker is on it | `channel` with status `active` (`channel` has no `segment` field: per workspace) | `channels.md` | Pick 2 channels and a weekly volume |
| 7 | `lead-sourcing` | Source: Google Maps (`compass/crawler-google-places`); one query per category x city; test wave of 2 or 3 queries; website analysis only on leads where website criteria carry weight | `lead_query` whose key starts with `{slug}:` and at least one `lead` with `segment` = `{segment}` | `leads.csv` | Export a directory or Maps list as CSV |
| 8 | `lead-scoring` | Need signals: no website, website without booking or contact form, rating under 4.0, reviews mentioning the problem the user solves; timing signals: opened in the last 90 days, rating drop in 60 days, new owner or manager in 120 days | `lead_score` with `segment` = `{segment}` | `lead_scores.csv` | Rank leads by the 3 strongest signals |
| 9 | `lead-enrichment` | Who: the owner, then the manager; what: email first, phone when visits or calls are a channel; free-mail domains allowed for this segment (small businesses often write from one); provider: the user's own, no default | `enriched_contact` whose `lead` is the key of a `lead` of `{segment}` | `enriched.csv` | Read the contact page and the Maps listing |
| 10 | `value-asset-designer` | Types to score first: Google reviews audit, local visibility audit (who shows up on the buyer's Maps searches), website check; reader: the owner | `value_asset` with `segment` = `{segment}` and status `approved` | `value-asset.md` | Write one page of facts the owner can check on Maps |
| 11 | `value-asset-outreach` | Prospects: tier A and B of `{segment}`; test batch of 5; nearby competitors from the same Maps query | `asset_instance` with `segment` = `{segment}` | asset files | Build 5 assets by hand from the Maps listings |
| 12 | `hook-and-sequence` | Email touches opening on a fact from the listing or the asset; a visit or call step after touch 2 when that channel is active; send window in the business's opening hours | `sequence` with `segment` = `{segment}` and at least one `enrollment` | `sequence.md` | 3 emails and one visit or call |
| 13 | `intent-signals-radar` | Source: Google Maps; searches: each category x city of the segment (new places), plus tier A and B accounts (rating and review changes); weekly, Monday 07:00 | `watchlist` with `segment` = `{segment}` and `active` = true | `signals.csv` | Check new Maps listings weekly by hand |
| 14 | `reply-handler` | Positive replies route to a visit or a call; "not now" gets a date | `reply` exists for an `enrollment` of a `{segment}` sequence | `replies.md` | Classify replies by hand |
| 15 | `gtm-dashboard` | Goal from `gtm_context`; stages: leads, qualified (tier A and B), sent, replies, meetings or visits, deals | `funnel_target` has a record | `dashboard.md` | Track the 6 counts weekly in a sheet |
| 16 | `gtm-review` | Compare cities and categories; candidates to kill: queries with verdict `pause`, cities with verdict `pause` | `review` with `period_end` in the last 7 days | `review.md` | Weekly: keep, fix or drop each city |

Steps 14 to 16 need replies or data over time: before any `enrollment` exists they stay `todo` and are shown as "after the first sends", not as blocked.
