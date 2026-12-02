# Presets for each step of the B2B SaaS play

A preset is a default the play proposes to the step's skill, so the user confirms instead of answering from scratch. The skill still owns its questions, formulas and objects: the play only pre-fills the answers below. The user can change every preset. A preset never overrides a fact the user gave or a field already stored.

`{x}` means a value read from `gtm_context` or the previous steps. When the value is unknown, the preset is not shown; the skill asks its own question.

## Fit check

Decide in code, before anything else. Each criterion is `true`, `false` or `unknown`, from `gtm_context` or the user's answer:

| Criterion | True when |
|---|---|
| `software` | the offer is software sold as a subscription or licence |
| `b2b` | the buyer is a company, not a consumer |
| `acv_ok` | `acv` >= 1000 in `gtm_context.currency` (convert other currencies at the rate the user gives) |
| `assisted` | `buying_mode` is `demo`, or `self_serve` with a sales touch for larger accounts |

- `known = count(criteria not unknown)`, `passed = count(criteria true)`.
- `fit` = `yes` when `passed = known` and `known >= 3`; `no` when any criterion is `false`; otherwise `unknown`.
- `unknown` never counts as `false`: ask the missing criteria in one message, then recompute.
- `no`: name the criterion that failed and route with `gtm-strategy` [plays](../../gtm-strategy/references/plays.md): local buyers to `play-local-services`, projects or retainers to `play-agency-freelance`, online stores as buyers to `play-ecommerce`. If the play is not installed, run the skills one by one without presets.

Examples:

- Shift scheduling for restaurant chains, 9k EUR per year, demo: 4 of 4, `fit = yes` (vertical SaaS).
- API monitoring for developer teams, 1.8k USD per year, self-serve then sales for teams over 20 seats: 4 of 4, `fit = yes` (product-led SaaS).
- Expense software for mid-market finance teams, price unknown, demo: 3 known, 3 passed, `fit = yes`, `acv_ok` stays a hypothesis.
- Office cleaning for medical practices, 4.8k EUR per year, quote after a visit: `software = false`, `fit = no`, route to `play-local-services`.
- Paid-ads agency on retainer: `software = false`, `fit = no`, route to `play-agency-freelance`.
- Reviews widget sold to Shopify stores, 600 EUR per year: `acv_ok = false`, `fit = no`, route to `play-ecommerce`.

## Presets per step

| Step | Skill | Preset proposed |
|---|---|---|
| 1 | `gtm-strategy` | `motion` = `sales_led` when `buying_mode` = `demo`, `product_led` when `self_serve`, `mixed` when both; channels to score first: outbound email, LinkedIn, content and SEO, partners (integrations marketplace); signals: hiring for the role the product helps, funding, job changes of a champion, tech change; value asset family: benchmark or ROI estimate; `play` = `play-b2b-saas` |
| 2 | `market-sizing` (optional) | count accounts from company lists the user owns or Google Search; skip when the goal is under 20 new customers |
| 3 | `icp-builder` | data path when the user has 10 or more customers (best customers by account value), hypothesis path otherwise; criteria to test first: headcount band, the role the product serves exists, tool used today (spreadsheet or a named competitor), funding stage |
| 4 | `persona-builder` | three roles: the budget owner (decision maker), the daily user, the IT or security reviewer (blocker); sources: call notes, G2 or Capterra reviews of competitors, job posts for the user role |
| 5 | `jobs-to-be-done` (optional) | only when the user has call transcripts or interviews |
| 6 | `positioning` | alternatives to map: spreadsheets, the closest competitor, an internal tool, doing nothing |
| 7 | `messaging-framework` | angles to test first: `trigger` (the signal), `pain`, `proof`; CTA: a 20-minute demo or the value asset |
| 8 | `channel-strategy` | candidates: outbound email, LinkedIn, content and SEO, integration partners; a 3-month horizon when `sales_cycle_days` <= 60 |
| 9 | `lead-sourcing` | Google Search for companies by what they publish (job posts, stack pages, customer pages), CSV import of a list the user owns (CRM, LinkedIn export); no Google Maps unless the buyers are storefront businesses |
| 10 | `lead-enrichment` | company first (headcount, tech), then the work email of the decision maker of step 4; only for leads that pass the ICP gates |
| 11 | `lead-scoring` | fit from the ICP criteria; timing signals: hiring for the role (90 days), funding (180 days), champion job change (120 days), competitor bad reviews (60 days) |
| 12 | `intent-signals-radar` | weekly, Monday 07:00, Google Search for hiring and funding, website analysis for tech change; watch tier A and B |
| 13 | `value-asset-designer` | types to score first: benchmark, ROI estimate, teardown of the prospect's public setup |
| 14 | `value-asset-outreach` | tier A only for the first batch |
| 15 | `campaign-hypotheses` | 2 tests: `signal x trigger angle x value asset` on email, `best-fit segment x proof angle x demo` on LinkedIn |
| 16 | `hook-and-sequence` | 4 touches over 14 days: email, LinkedIn connection, email, email; stop on reply |
| 17 | `reply-handler` | classes as the skill defines them; the user's chosen AI provider, none by default |
| 18 | `gtm-dashboard` | stages: leads, qualified (tier A and B), sends, replies, meetings, deals |
| 19 | `gtm-review` | weekly, Monday 08:00 |

Optional side steps, proposed only when the user asks or the diagnosis points to them: `competitor-intel` (when deals are lost to a named competitor), `pricing-packaging` (when the constraint is conversion or price), `content-engine` (when content and SEO is a top 3 channel).

## Output object per step (done check)

A step is `done` when its output has at least one record for the play's segment (`segment` = the exact `segment.name`, when the object has a `segment` field; otherwise any record). The code counts with `records.search`; the AI never decides it.

| Step | Output read | Owner |
|---|---|---|
| 1 | `gtm_plan` and an active `segment` | `gtm-strategy` |
| 2 | `market_size` | `market-sizing` |
| 3 | `icp` with status `current` | `icp-builder` |
| 4 | `persona` | `persona-builder` |
| 5 | `job` | `jobs-to-be-done` |
| 6 | `positioning` | `positioning` |
| 7 | `message` | `messaging-framework` |
| 8 | `channel` | `channel-strategy` |
| 9 | `lead` | `lead-sourcing` |
| 10 | `enriched_contact` | `lead-enrichment` |
| 11 | `lead_score` | `lead-scoring` |
| 12 | `watchlist` | `intent-signals-radar` |
| 13 | `value_asset` | `value-asset-designer` |
| 14 | `asset_instance` | `value-asset-outreach` |
| 15 | `campaign` | `campaign-hypotheses` |
| 16 | `sequence` | `hook-and-sequence` |
| 17 | `reply` | `reply-handler` |
| 18 | saved query `gtm-funnel` (`query.saved`) | `gtm-dashboard` |
| 19 | `review` | `gtm-review` |

If the output object does not exist, the step is `todo`. If the object exists but has no `segment` field, count every record and say so in the note.
