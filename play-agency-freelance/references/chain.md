# The chain

The order the play runs the skills in, what each one produces for the niche, and the manual step when the skill is not installed. Each object is owned by the skill named; the play only reads it.

| Order | Skill | Output read by the play | Manual step if missing |
|---|---|---|---|
| 1 | `gtm-strategy` | `gtm_context`, `segment`, `gtm_plan` | write the niche, offer, price and goal in `gtm-plan.md` |
| 2 | `icp-builder` | `icp` (status `current` for the niche) | list 5 criteria from the best clients and 3 disqualifiers |
| 3 | `positioning` | `positioning`, `proof_point` | one sentence: for whom, against which alternative, which case study |
| 4 | `channel-strategy` | `channel` | pick referrals plus one outbound channel, with a weekly volume |
| 5 | `value-asset-designer` | `value_asset` | define 5 checks of a teardown the prospect can verify |
| 6 | `lead-sourcing` | `lead_query`, `lead` | build a list of 50 companies in the niche |
| 7 | `intent-signals-radar` | `watchlist`, `signal` | check the list by hand for one need signal each |
| 8 | `lead-enrichment`, `lead-scoring` | `enriched_contact`, `lead_score` | find the decision maker; rank by fit and signal |
| 9 | `value-asset-outreach` | `asset_instance` | write the teardown for the top 10 |
| 10 | `campaign-hypotheses`, `hook-and-sequence` | `campaign`, `sequence` | write one 3-touch sequence per angle |
| 11 | `reply-handler`, `gtm-dashboard`, `gtm-review` | `reply`, `funnel_target`, `review` | count replies, calls and proposals each week |

## Done checks

`{niche}` is the exact `segment.name`; `{slug}` is kebab-case(`segment.name`). Every check is a `records.search` on the owner object. A step with several skills is done when every check passes. A check that cannot run (object missing, read failed) is unknown: the step keeps its status, never `done`.

| Order | Done when |
|---|---|
| 1 | `segment` has a record with `name` = `{niche}`, and `gtm_context` has a record with `play` = `play-agency-freelance` |
| 2 | `icp` has a record with `segment` = `{niche}` and `status` = `current` |
| 3 | `positioning` has a record with `key` = `{slug}`, and `proof_point` has at least one record with `positioning` = `{slug}` (status `unproven` counts: no proof stays no proof) |
| 4 | `channel` has at least one record with `status` in (`active`, `test`); `channel` has no segment field, so this check is per workspace |
| 5 | `value_asset` has a record with `segment` = `{niche}` |
| 6 | `lead_query` and `lead` each have a record with `segment` = `{niche}` |
| 7 | `watchlist` has a record with `segment` = `{niche}` (a `signal` is not required: no signal yet is a valid result) |
| 8 | `lead_score` has a record with `segment` = `{niche}`, and `enriched_contact` has a record whose `lead` is the `key` of a `lead` with `segment` = `{niche}` |
| 9 | `asset_instance` has a record with `segment` = `{niche}` |
| 10 | `campaign` and `sequence` each have a record with `segment` = `{niche}` |
| 11 | `reply` has a record whose `sequence` is the `key` of a `sequence` with `segment` = `{niche}`; `funnel_target` has a record with `segment` = `{niche}`; `review` has a record with `period_end` on or after the step's `play_run.started_at` |
