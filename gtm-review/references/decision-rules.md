# Decision rules

The AI extracts the numbers; these rules decide. Apply them in this order, per reviewed item (channel, campaign, message, segment, signal). Show the inputs and the rule that fired.

## Inputs per item

- `weeks = days in the period / 7`, rounded to 2 decimals (a 30-day month gives 4.29, a 7-day week gives 1).
- `target`: for a channel, `channel.weekly_target x weeks`, rounded to 2 decimals. For a `campaign` record, `campaign.target` (its `metric` names what it counts, `campaign.min_volume` is the `min_volume`). For a `gtm_plan` item, the number in `gtm_plan.success_metric` only when the text holds exactly one number ("10 demo calls per month" gives 10, scaled to the period the same way); otherwise ask the user for the number. Empty when no target is known.
- `metric`: what `target` and `actual` count. For a channel, `channel.leading_metric`. If `leading_metric` is empty, the metric is unknown: give `no_data` and ask which metric the `weekly_target` counts.
- `actual`: the result for the same metric and period, from the user or from Runbase records. Empty when unknown. A stated zero is `0`, not empty.
- `volume`: the activity behind the result (emails sent, posts, jobs done, ad clicks). Empty when unknown.
- `result`: the downstream result metric (meetings, deals, orders, booked jobs). Empty when unknown.
- `below_streak`: how many reviews in a row this item had `attainment < 0.7`, read from the previous `review_decision` records of the same `item_key`. With no history (standalone mode, first review), use the user's answer: below last period gives 1, not below gives 0, unknown stays empty. Empty is never read as 0.
- `past_stop`: true when the item's stop date (`gtm_plan.due`, `campaign.stop_date`, `channel.review_date`, `message.stop_date`) is before the review end date; empty when there is no stop date.

## Formulas

- `attainment = actual / target`, rounded to 2 decimals. Empty when `actual` or `target` is empty, or `target` is 0.
- `enough_volume = volume >= min_volume`. `min_volume` defaults: 100 for cold email, ads clicks, SMS or WhatsApp sends, 20 for calls or meetings asked, 10 for posts, content pieces or visits (door-to-door, site visits), 5 for referrals, partners or reviews asked, 2 for events or webinars. When no default fits (for example app-store listing views), ask the user for `min_volume`; never leave it empty when `volume` is known. The user can change it; store the value used. Empty `volume` gives empty `enough_volume`.

## Verdict, first rule that matches wins

1. `attainment` empty: `no_data`. Ask for the missing number, never decide. Unknown never counts as a failure.
2. `enough_volume` is false: `wait`. Too little activity to judge; the action is to reach `min_volume`.
3. `attainment >= 1.2` and `result >= 1`: `double_down`. Propose more volume or budget, capped by `gtm_context.team_capacity` and `monthly_budget`.
4. `attainment >= 0.7`: `keep`.
5. `attainment < 0.7` and (`below_streak >= 1` or `past_stop` is true): `kill`. Empty `below_streak` or `past_stop` never fires this rule. Two reviews in a row below, or the test ran out of time.
6. Otherwise (`attainment < 0.7`, first time, `enough_volume` empty or true): `fix`. One change only (angle, offer, segment or cadence), named, retested next review.

`double_down` with `result` empty becomes `keep` with the reason "leading metric high, no result yet".

## Goal pace

- `goal_number`: the number in `gtm_context.goal` ("20 new contracts this year" gives 20). If the goal holds no single number, ask the user; never guess.
- `days_total = goal_deadline - start`, `days_elapsed = review end date - start`, with `start = gtm_context.created_at` (date part).
- `pace = results_to_date / (goal_number x days_elapsed / days_total)`, rounded to 2 decimals. Empty when any input is empty or `days_elapsed` is 0; an empty pace is shown as `—`, never 0.

## Funnel check

For the whole period, compute each step's conversion `step_n / step_n-1` against the target funnel in the `metrics` plan item. The step with the lowest `actual_rate / target_rate` is the bottleneck. Say it in one line; the next week's focus goes there.

## Examples

| Business | Item | Target | Actual | Volume | Result | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| B2B SaaS (scheduling software) | outbound-email replies | 12 | 18 | 240 sent | 3 meetings | double_down (1.5) |
| Local services (cleaning company) | google-reviews received | 8 | 3 | 4 reviews asked | 1 booking | wait (4 < 5) |
| Agency (design studio) | linkedin-posts inbound leads | 4 | 1 | 12 posts | 0 | fix (0.25, first time) |
| E-commerce (coffee subscriptions) | meta-ads orders | 40 | 22 | 900 clicks | 22 orders | kill if below last review too (0.55) |
| Any | partner-referrals | 5 | unknown | 6 asks | unknown | no_data |
