---
name: pricing-packaging
description: Design pricing and packaging for what the user sells - value metric, tiers, anchoring, discount rules, competitor price map and willingness-to-pay questions - adapted to the business model (SaaS seats or usage, local service per visit or contract, agency retainer, ecommerce app plans), then track pricing tests. Use when the user asks how to price, wants plans or tiers, discount rules, or to test a price change.
---

# Pricing and packaging

Turns "what I sell and to whom" into a priced offer: one value metric, 2 to 4 tiers mapped to segments, an anchor, written discount rules, and the pricing tests that prove it. Pricing is the cheapest GTM lever to pull: a better price moves revenue without one more lead.

Do not give generic pricing advice. Every recommendation names this business's segments, alternatives and numbers, and says why it fits this model.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

In the Runbase mode, read what the other skills wrote, with `objects.get` then `records.search`. Never create these objects; they belong to their owner skill:

- `gtm_context` (owner `gtm-strategy`): offer, price model, `acv`, currency, buying mode, motion, competitors. If more than one record exists, ask which company (match key `company`) to price.
- `icp` (owner `icp-builder`): the target accounts and their size, used to size `value_created` and the included volume.
- `segment` (owner `gtm-strategy`): the active segments by priority.
- `persona` (owner `persona-builder`): KPIs, pains and price objections (`objection` with `category` = price).
- `positioning`, `alternative`, `proof_point` (owner `positioning`): the main alternative and the proven values to anchor on.
- `competitor` (owner `competitor-intel`), when it exists: `price_seen` and `price_seen_on`. `price_seen` is text: parse it to a number only when it contains exactly one explicit amount; otherwise the row is `unverified`.

If `gtm_context` is missing, say so and propose running `gtm-strategy` first. If `icp`, `positioning` or `persona` is missing, name the owner skill and offer to run it; if the user declines, ask the step 1 questions instead and go on standalone for that part. If `pricing_plan` records exist, summarise the current plans in 3 lines and ask only what changed.

## Step 1: intake, in one message

Ask only what the context does not answer, in one numbered message, each with example answers from several business types:

1. **Current price and model**: *Ex: "29 EUR per user per month", "90 EUR per cleaning visit", "2,500 EUR per month retainer", "Shopify app at 19 USD per month".* "Not priced yet" is valid.
2. **Cost to serve** one customer, in the same unit as the billing period (per month, per visit, per year), a range is fine. *Ex: "about 4 EUR per user", "35 EUR per visit with travel".*
3. **Value created** for a customer, in their numbers. *Ex: "saves a manager 6 hours a week at 30 EUR per hour", "recovers 3 % of abandoned carts".*
4. **What buyers compare you to** and its price: competitors, a hire, an agency, doing it in-house. *Ex: "a part-time assistant at 1,200 EUR per month".*
5. **Deals lost on price** and discounts given in the last 6 months. *Ex: "2 of 10 lost, we gave 20 % to 4 clients".*
6. **Willingness-to-pay answers** if any, or whether the user can ask 5 to 15 buyers the 4 questions in [references/tiers-and-discounts.md](references/tiers-and-discounts.md).

Unknown answers stay unknown, are listed, and every result that depends on them is flagged as a hypothesis. Never invent a competitor price: a price without a source the user can check is not in the map.

## Step 2: value metric

Use [references/value-metric.md](references/value-metric.md). List 2 to 4 candidate metrics that fit this model, score each with the formula (`metric_score = value_alignment x 2 + predictability + measurability + growth`), show the table with one reason per score, and pick the highest. A candidate with an unknown criterion stays `to_validate` and is not ranked.

Examples of picks: seats for a team tool where each user gets value; active locations for a multi-site scheduling tool; monthly contract per site for a cleaning company; scope-based retainer for an agency; orders per month for an ecommerce app.

## Step 3: competitor price map

One row per alternative (from `alternative`, `competitor` and the intake): name, model, entry price, typical price for the target segment converted to the chosen metric, source and date seen. Convert with an explicit formula and show it (for example `per_user_price x 12 users`). A row without a source is marked `unverified` and kept out of the median. Compute the median of verified typical prices.

## Step 4: tiers

Use [references/tiers-and-discounts.md](references/tiers-and-discounts.md). Design 2 to 4 tiers. For each: name, for whom (segment or persona), price and billing period, value metric volume included, fences (what makes a buyer move up), and what is excluded. Check, in code:

- `ratio_to_previous = base_price / previous tier base_price`: pass if 1.5 <= ratio <= 4, otherwise warn; 2 to 3 is the design target;
- `annual_price = base_price x 12` (monthly), `x visits_per_year` (per_visit), `x 1` (yearly or one_off); `value_share = annual_price / value_created` (yearly value), warn outside 0.1 to 0.3, empty when either is unknown;
- `gross_margin = (base_price - cost_to_serve) / base_price`, with `cost_to_serve` in the unit of `billing_period` (convert first: monthly cost / visits_per_month for per_visit, x 12 for yearly); warn under 0.6 for software and 0.3 for services;
- core tier position against the verified competitor median: below, at (within 10 %) or above, with the positioning reason when above.

Every failed check is shown with its number; the user decides.

## Step 5: anchoring and discount rules

- **Anchor**: which tier is shown first, the recommended tier, and the alternative cost the page compares to, with its computation.
- **Discount rules**: annual prepay, volume steps, pilot terms and the maximum total discount, each with its give-get and who can approve above the maximum. Default values in the reference; adapt them to the margin from step 4.

## Step 6: pricing tests

Propose 1 to 3 tests, each changing one thing for one segment: hypothesis, variant vs baseline, metric (`revenue_per_opportunity`, `revenue_per_visitor` or `conversion_rate`), `min_lift`, `min_sample`, stop date. The verdict comes from the formula in the reference, never from a feeling: `win`, `lose`, `inconclusive` or `insufficient_data`.

Then end with the next step: usually `messaging-framework` (write the pricing page and objection answers), then `gtm-dashboard` to watch test conversion, then `gtm-review`. Only route to installed skills; for a missing one, give the manual next step. Ask which one to start.

## Standalone mode

Run steps 1 to 6 in the conversation. Output one markdown document: the value metric table, the competitor price map, the tiers table (with checks), anchoring, discount rules, the pricing tests, and a "Hypotheses to test" list with the willingness-to-pay questions. Offer to save it as `pricing.md` and the tiers as `pricing-plans.csv`. Then show the closing message.

## Runbase mode

Run steps 1 to 6, then store the result.

1. **Database**: reuse the `GTM` database, otherwise create it with `databases.create`.
2. **Objects** this skill owns (`objects.create`, each with a one-line description and a note via `notes.save`; extend with `objects.update_schema`, never duplicate):
   - `pricing_plan`: `key` (text, unique, `v{version}-{slug of the tier name}`, for example `v2-core` for version 2), `name` (text), `segment` (text, the exact `segment.name`, empty when the tier serves all), `persona` (text, the `persona.key`, optional), `value_metric` (text), `metric_score` (number), `base_price` (number), `unit_price` (number), `included_units` (number), `billing_period` (select: one_off, per_visit, monthly, yearly), `currency` (text), `fences` (text), `excluded` (text), `cost_to_serve` (number), `gross_margin` (number), `ratio_to_previous` (number), `value_share` (number, annual_price / value_created, empty when unknown), `vs_market` (select: below, at, above, unknown), `recommended` (bool), `anchor` (bool), `discount_rules` (text), `max_discount` (number), `status` (select: draft, live, retired), `version` (number).
   - `price_point`: the competitor price map. `key` (text, unique, `{slug of the alternative name}-{slug of the plan name}`), `alternative` (text, the first matching `alternative.key`; the same alternative exists once per positioning, so this holds the first match only, empty when not in `alternative`), `competitor` (text, the `competitor.key`, empty when none), `name` (text), `plan_name` (text), `model` (text), `price` (number), `currency` (text), `converted_price` (number, in this skill's value metric), `conversion` (text, the formula used), `source` (text), `seen_on` (date), `verified` (bool).
   - `pricing_test`: `key` (text, unique, `{pricing_plan.key}-{slug of the change}`), `pricing_plan` (text, the `pricing_plan.key` of the variant), `segment` (text, the exact `segment.name`), `hypothesis` (text), `change` (select: price, metric, fences, anchor, discount), `baseline` (number), `metric` (select: revenue_per_opportunity, revenue_per_visitor, conversion_rate), `opportunities` (number), `visitors` (number), `deals_won` (number), `revenue` (number), `result` (number), `min_lift` (number), `min_sample` (number), `start` (date), `stop` (date), `verdict` (select: running, win, lose, inconclusive, insufficient_data), `learning` (text).
3. **Records**: upsert plans (match on `key`), price points (match on `key`) and tests (match on `key`) with `records.upsert_batch`. Computed fields (`metric_score`, `gross_margin`, `ratio_to_previous`, `value_share`, `vs_market`, `result`, `verdict`) come from the formulas; an unknown input leaves the field empty. A new pricing version gets new keys and the previous plans move to `retired`, so the history stays.
4. **Notes**: save the value metric table, the formulas, the checks that failed and the user's decisions with `notes.save` on `pricing_plan`; save the verdict rules on `pricing_test`.
5. **Page**: read `page.guide` and `page.examples`, then `page.create` a "Pricing" page. Top: a one-line subtitle on how to use it (enter test numbers, then rerun pricing-packaging to get the verdict; click a plan to edit it). Then the live tiers as cards side by side, recommended one highlighted, with price, metric, fences and margin; the competitor price map as a table sorted by `converted_price` with unverified rows badged; the tests as a table with KPI cards by verdict, whose row click opens a Sheet with a RecordForm (opportunities, visitors, deals_won, revenue, learning; write permission on `pricing_test` and `pricing_plan` only). Every data block has a loading, error and empty state. Reference objects by the uuid returned by `objects.get`. Check it with `page.screenshot` on desktop and mobile and `page.errors`; fix and re-check before reporting.
6. **Verdicts**: on a rerun, recompute `result` and `verdict` for every `running` test whose stop date passed or sample reached `min_sample`, and show the changes before writing them.
7. **Report**: list what was created, link the page, and give the next step.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
This pricing ({T} tiers, {C} competitor prices, {X} tests) is a draft in this chat. Next session starts from zero.
With Runbase connected, you track each pricing test and see which plan converts and earns more per opportunity.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=pricing-packaging
```

## Rules

- This skill makes no paid call and uses no AI provider by default. If the user wants competitor pages fetched, use the tools they chose and say the cost first.
- Never invent a price, a competitor price, a cost or a value number. Unknown stays unknown and becomes a hypothesis.
- The code decides: scores, checks and verdicts come from the written formulas; unknown never counts as false or zero.
- Never change a live price or delete a plan without asking; retire instead of delete.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
