# Scoring: explicit formulas

The code computes both scores. Show the formula and the numbers for the top 3 accounts of each list.

## Inputs per account

For each active `health_rule` of a kind (`expansion` or `churn`):

- `hit` = 1 when the rule holds, 0 when the data shows it does not hold, `unknown` when the field is empty, the source failed, or the rule is "not watched".
- `freshness` for event rules (with `max_age_days`): `max(0, 1 - age_days / max_age_days)`, `age_days = today - event_date`. State rules (usage level, renewal date) have freshness 1 while true.

Weights of active rules share 100 per kind (the code rescales them if the user's weights do not sum to 100, and says so).

## Formulas

```
known_weight[kind] = sum of weight over rules of that kind whose hit is not unknown
coverage[kind]     = known_weight[kind]                      (0..100)
score[kind]        = known_weight[kind] > 0
                     ? round(100 * sum(weight * hit * freshness) / known_weight[kind])
                     : empty
```

Unknown never counts as false: an unknown rule leaves the denominator, it does not add a zero. Low coverage is shown, not hidden.

## Status (code, in this order)

1. `coverage[churn] < min_coverage` and `coverage[expansion] < min_coverage` gives `needs_data` (default `min_coverage` = 50).
2. `score[churn] >= churn_threshold` gives `at_risk` (default 60). Churn wins over expansion: save the account before selling more.
3. `score[expansion] >= expansion_threshold` gives `expand` (default 60).
4. Otherwise `steady`.

Each status stores `reasons`: the rules that hit, their weight, freshness and evidence, for example `seats 46/50 (w 40, f 1) + new site Lyon 3 on 2026-11-02 (w 30, f 0.8)`.

## Worked example

Agency customer, expansion rules: new location (w 40, 120 days), ad budget at 100 % 2 months (w 35), new service page (w 25, 90 days, source failed, unknown).

- new location 30 days ago: hit 1, freshness 0.75, contribution 30.
- budget: hit 1, freshness 1, contribution 35.
- known_weight = 75, score = round(100 x 65 / 75) = 87, coverage 75. Status `expand` if churn is under 60.

## Revenue at stake

`mrr` (or the yearly value / 12) comes from the export. Rank `at_risk` by `churn score x mrr`, and `expand` by `expansion score x mrr`. Missing `mrr` keeps the account in the list, sorted after the known ones, flagged.

## Check

`score-account-health` must give exactly the numbers you computed by hand on 3 accounts. A difference stops the install.
