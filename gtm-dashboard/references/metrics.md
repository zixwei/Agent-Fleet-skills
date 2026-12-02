# Metrics and formulas

The code computes every number below from records. The agent never estimates a metric. A metric whose inputs are unknown shows "unknown", never 0.

## Funnel stages

| Stage | Counted from (first source that exists) |
| --- | --- |
| `leads` | `lead_score` records (owned by `lead-scoring`), else records of the lead object (`lead`, `contact`, `prospect`), else `sum(channel weekly_target)` is shown as a target only |
| `qualified` | `lead_score` with `tier` `tier_a` or `tier_b`, else leads with tier A or B (or a `qualified` bool true); `needs_data` and empty tiers are not unqualified: a lead with no tier is not counted as unqualified, it is counted in `unscored` |
| `sends` | `touch` records with channel `email` and status `sent` in the period (owned by `hook-and-sequence`), else `sum(message.sends)` |
| `replies` | `enrollment` records with a `replied_at` in the period, else `sum(message.replies)` |
| `meetings` | deals or meetings with a meeting date, else `enrollment` with `reply_outcome` = positive (flagged as a proxy), else `sum(message.conversions)` when the message's success is a meeting |
| `deals` | won deals (`status` = won), else customers added since the plan start |

Every stage stores its `source` (object and field) so the user sees where a number comes from.

## Reverse funnel (targets)

Inputs come from `gtm_context` (owned by `gtm-strategy`) and rates the user confirms. Default rates are hypotheses and are flagged as such.

```
weeks_left      = max(1, ceil((goal_deadline - today) / 7))
weeks_elapsed   = max(1, ceil((today - start_date) / 7))      # start_date = funnel_target.start_date
weeks_total     = max(1, ceil((goal_deadline - start_date) / 7))
months_elapsed  = weeks_elapsed * 7 / 30.44
deals_needed    = goal_new_customers  (or goal_revenue / acv, rounded up)
meetings_needed = ceil(deals_needed / meeting_to_deal)
replies_needed  = ceil(meetings_needed / reply_to_meeting)
sends_needed    = ceil(replies_needed / reply_rate)
qualified_needed= ceil(sends_needed / sends_per_qualified)   # 1 when one send per lead
leads_needed    = ceil(qualified_needed / qualify_rate)
weekly_target   = ceil(stage_needed / weeks_left)
```

If `gtm-strategy` already stored the metrics targets (`gtm_plan` items with `part` = metrics), use those numbers and do not recompute; recompute only for the stages it left empty, and say which.

Starting rates when the user has no history (ask to confirm, mark `hypothesis` = true):

| Rate | B2B SaaS, demo | Local services, quote | Agency, call | Ecommerce wholesale |
| --- | --- | --- | --- | --- |
| `qualify_rate` | 0.4 | 0.6 | 0.5 | 0.5 |
| `reply_rate` | 0.05 | 0.10 | 0.06 | 0.08 |
| `reply_to_meeting` | 0.3 | 0.5 | 0.4 | 0.3 |
| `meeting_to_deal` | 0.2 | 0.4 | 0.3 | 0.35 |

## Meetings-rate goal

When the goal is a rate of meetings (for example "4 qualified calls per week"), there is no `deals_needed`:

```
meetings_weekly = stated rate                      # target_weekly of meetings
replies_weekly  = ceil(meetings_weekly / reply_to_meeting)
sends_weekly    = ceil(replies_weekly / reply_rate)
qualified_weekly= ceil(sends_weekly / sends_per_qualified)
leads_weekly    = ceil(qualified_weekly / qualify_rate)
deals_forecast  = meetings * meeting_to_deal       # forecast only, never a target, status unknown
stage_needed    = weekly * weeks_total             # when a deadline exists; else pace = actual_this_week / weekly
```

## Status per stage

```
pace       = actual_to_date / (stage_needed * weeks_elapsed / weeks_total)
status     = unknown   if actual is unknown or target is empty
           = on_track  if pace >= 1
           = at_risk   if 0.7 <= pace < 1
           = off_track if pace < 0.7
```

`unknown` never counts as `off_track` or `on_track`. The bottleneck is the first stage, top to bottom, whose conversion rate is below its target rate by more than 30 %, with both rates known.

## Cost metrics

```
spend          = sum(channel.monthly_budget) * months_elapsed   (unless the user gives real spend)
cost_per_lead  = spend / leads           (unknown if leads = 0 or spend unknown)
cost_per_meeting = spend / meetings      (unknown if meetings = 0)
cac            = spend / deals           (unknown if deals = 0)
payback_months = cac / (acv / 12)        (unknown if acv unknown)
```

## Breakdowns

Reply rate and meeting rate by `segment`, `message.angle`, `message.channel` and `persona`. A group is shown only with at least 30 sends; below that it is labelled "too few sends" and never ranked.

## Examples

- **B2B SaaS** (6k EUR ACV, goal 40 new customers by 31 Dec): `meeting_to_deal` 0.2 gives 200 meetings, 667 replies, 13,340 sends over 30 weeks, about 445 sends a week.
- **Local cleaning company** (goal 20 new contracts this year, 52 weeks): 50 meetings (site visits), 100 replies, 1,000 sends (about 20 a week), 1,000 qualified, 1,667 leads (1,000 / 0.6).
- **Agency** (goal 4 qualified calls per week, meetings-rate goal): 10 replies, 167 sends, 167 qualified, 334 leads a week; deals forecast 4 * 0.3 = 1.2 a week.
- **Ecommerce brand selling to shops** (goal 60 new stockists): 172 meetings, 574 replies, 7,175 sends.
