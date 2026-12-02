# Tiers, anchoring and discount rules

## Tier design

- 3 tiers by default: entry, core (the one you want most buyers on), premium. 2 when the market is small or the motion is local; 4 only when a free tier or a custom enterprise tier is needed.
- Each tier maps to one segment or one persona job, never to a feature dump. Write who it is for in one line.
- Fences: what makes a buyer move up. Use the value metric volume first, then features the higher segment needs (approvals, multi-site, SSO, priority visit slots, dedicated manager), then service level.
- Price ratio between neighbouring tiers: pass if 1.5x <= ratio <= 4x, otherwise warn; design target 2x to 3x. Under 1.5x, buyers pick the higher one by default and the entry tier is wasted; over 4x, the jump blocks upgrades.

## Anchoring

- Show the premium tier first, or next to the core tier, so the core looks reasonable.
- Anchor against the main alternative's full cost (a hire, an agency, the time spent today), with the computation shown: `alternative_cost = hours_per_month x hourly_cost` or the competitor's public price.
- Mark the core tier as recommended.

## Price from value

`value_created` per customer per year comes from the user's numbers (hours saved x hourly cost, extra revenue x margin, avoided cost). Compare on the same unit: `annual_price = base_price x 12` (monthly), `x visits_per_year` (per_visit), `x 1` (yearly or one_off); `value_share = annual_price / value_created`. Target: 0.1 to 0.3. If `value_created` is unknown, say so and price from the alternatives map and the willingness-to-pay answers only, flagged as a hypothesis.

## Willingness-to-pay questions (Van Westendorp, 4 questions)

Ask 5 to 15 buyers from the target segment:

1. At what price would this be so expensive you would not consider it?
2. At what price would it start to feel expensive, but you would still consider it?
3. At what price would it feel like a bargain?
4. At what price would it be so cheap you would doubt the quality?

Acceptable range = from the median of answer 3 to the median of answer 2. Fewer than 5 answers: show the answers, compute nothing, keep the price as a hypothesis.

## Discount rules (explicit, coded)

| Rule | Default | Condition |
| --- | --- | --- |
| Annual prepay | 15 % to 20 % | Paid upfront for 12 months |
| Volume | step down `unit_price` above a volume threshold | Written per tier, never ad hoc |
| Multi-site or multi-year | up to 10 % more | Contract signed, not promised |
| Launch or pilot | max 3 months, end date written | Case study or testimonial in exchange |
| Max total | 30 % | Above it, the deal goes to the owner with a reason |

Every discount needs a give-get: the buyer gives something (prepay, longer term, case study, referral). No discount for "asked nicely".

## Pricing test rules

A test changes one thing (price, metric, tier fences, anchor, discount) for one segment, with a success threshold and a stop date.

- `result` depends on `metric`, and `sample` matches it:
  - `revenue_per_visitor`: `result = revenue / visitors`, `sample = visitors`;
  - `revenue_per_opportunity`: `result = revenue / opportunities`, `sample = opportunities`;
  - `conversion_rate`: `result = deals_won / opportunities`, `sample = opportunities` (for self-serve, opportunities are checkout visits).
- Verdict, computed when the stop date passes or `sample` reaches `min_sample`:
  - `insufficient_data` when `result`, `sample` or `baseline` is unknown, or `sample` < `min_sample`;
  - `win` if `result` >= `baseline` x (1 + `min_lift`);
  - `lose` if `result` <= `baseline` x (1 - `min_lift`);
  - `inconclusive` otherwise.
- Defaults: `min_lift` 0.1, `min_sample` 30 opportunities for sales-led, 300 visits for self-serve, 20 quotes for local services.
