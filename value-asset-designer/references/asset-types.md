# Asset types, scoring and section patterns

## The types

| Type | What the prospect gets | Typical sources | Fits when |
|---|---|---|---|
| `audit` | a check of their site or setup against a list of criteria | website | the product fixes something visible on the site (speed, forms, tracking, checkout) |
| `review_audit` | what their public reviews say on the topic the product fixes | maps_reviews | local or multi-site businesses with Google reviews |
| `benchmark` | where they stand against named peers on 2 to 4 metrics | maps_reviews, serp, website | peers are public and comparable (rating, ranking, price shown) |
| `teardown` | a page-by-page critique of one flow, with the fix | website | agencies and tools that improve a page or funnel |
| `roi_calculator` | the gain in money from their own numbers | user (a short form) | the value is a clear formula and the prospect will type 3 numbers |
| `mini_report` | a short report on their market or niche, with their position | serp, maps_reviews, static | the user holds data or a view the prospect lacks |
| `data_sample` | a sample of the data the product delivers, about them | the product itself, lead | the product is data (leads, prices, signals) |
| `template` | a ready-to-use file prefilled with their details | lead, static | the product replaces a manual document (schedule, checklist, plan) |

## Score lines (0 to 3 each)

| Line | 0 | 3 |
|---|---|---|
| `value_proof` | unrelated to the value of the product | shows the exact problem the product fixes, in the prospect's numbers |
| `data_access` | no per-prospect data available outside | all inputs public, scrapable or already in `lead` |
| `verifiability` | the prospect cannot check the facts | every fact checkable in under a minute in a named public place |
| `unit_cost` | over 3x the budget or over 30 minutes of review | under the budget, under 5 minutes of review |
| `reuse` | every section written per prospect | most of the asset written once per segment |

`score = value_proof x 3 + verifiability x 2 + data_access x 2 + unit_cost + reuse` (max 27).
Unknown line: low end counts it 0, high end counts it 3; rank on the low end and list the unknown lines.
Gates: known `verifiability` < 2 gives `rejected`; known `data_access` = 0 gives `rejected` unless the user pastes the data.
Verdict: the top non-rejected score is `chosen`; the second is `fallback` when `chosen.score - second.score < 3`; others `kept`.

## Worked examples

**Local services, ClearWater (cleaning, Lyon), segment medical practices.** `review_audit`: value_proof 3 (reviews mention dirty waiting rooms), verifiability 3 (on Google Maps), data_access 3, unit_cost 3, reuse 2: 3x3 + 3x2 + 3x2 + 3 + 2 = 26. `roi_calculator`: value_proof 2, verifiability 1 (their own contract price, unknown outside), rejected by the gate.

**B2B SaaS, Shiftly (scheduling), segment restaurant chains.** `benchmark` of reviews mentioning staff or waiting across the chain's sites: value_proof 2, verifiability 3, data_access 3, unit_cost 2, reuse 2 = 6 + 6 + 6 + 2 + 2 = 22. `template` (a prefilled 4-week schedule): value_proof 3, verifiability unknown, data_access 1, unit_cost 2, reuse 3: low end 9 + 0 + 2 + 2 + 3 = 16, high end 22.

**Agency, Northbeam (CRO).** `teardown` of the landing page used in their ads: 3, 3, 3, 2, 1 = 9 + 6 + 6 + 2 + 1 = 24.

**Ecommerce app, Verdana (cart recovery).** `audit` of the checkout (steps, SMS opt-in, guest checkout): 3, 3, 3, 3, 2 = 26.

## Section patterns

Every asset follows the same arc: their situation (prospect, verifiable), the comparison or the gap (prospect or segment), the cost of the gap (formula), the fix (segment, static), the bridge to one `proof_point` (segment).

Rule examples, explicit and in code:

- `review_audit`, "cleanliness mentions": share = reviews whose text an extraction step classifies as `cleanliness_negative` / reviews read; show the 3 most recent quotes with their date. Fewer than 10 reviews read: drop the section.
- `benchmark`, "your rating vs nearby": prospect `totalScore` against the median of the 5 nearest places of the same category; gap = prospect - median, rounded to 0.1.
- `teardown`, "form length": count of visible input fields on the main form; over 5 = flagged, with the field list.
- `roi_calculator`: gain = hours saved per week x hourly cost x 52; every input typed by the prospect, the hours saved from a `proof_point`, never assumed.
