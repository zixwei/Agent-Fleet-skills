# Weights and fit score

## Weights

Positive criteria share 100 points. Disqualifiers have weight 0: they gate, they do not add.

**Data path**: `weight_i = round(100 x (lift_i - 1) / sum(lift_j - 1))` over kept criteria. Adjust rounding on the largest weight so the total is 100.

**Hypothesis path**: the user ranks the criteria from most to least important (default order: trigger, size, industry, technographic, geography). Rank-sum weights: with n criteria, criterion at rank r gets `n - r + 1` points, then scale to 100. Example with 4 criteria: 4, 3, 2, 1 of 10 = 40, 30, 20, 10.

Every weight is stored with its reason (the lift, or the user's ranking).

## Fit score (applied by lead-scoring)

`lead-scoring` applies the one `icp` with status `current` for the account's segment, and its `icp_criterion` records where `icp` equals that `icp.key` and `active` is true. After a data run, the new version becomes `current` once the user approves retiring the previous one. After a hypothesis run, the hypothesis ranked first in each segment is `current` (source `hypothesis`) and the others stay `hypothesis` until a validation test promotes one; the promoted one becomes `current` and the previous one `retired`.

For one account:

```
if any active disqualifier is met: fit = 0, tier = disqualified
known  = active positive criteria whose field has a value
met    = known criteria the account meets
coverage = 100 x sum(weight of known) / 100
fit      = 100 x sum(weight of met) / sum(weight of known)   (no known criteria: fit = null)
tier     = needs_data if coverage < min_coverage
           A if fit >= tier_a_min, B if fit >= tier_b_min, else C
```

A disqualifier whose field is unknown does not disqualify; it is listed as "to check".

Every score is returned with its reasons: the criteria met, not met and unknown.

## Recalibration (gtm-review)

After at least 10 closed deals (won or lost) since the last version, recompute lift on deals instead of customers (won = best, lost = worst), propose new weights as a new ICP version, and wait for the user's yes before setting it `current`.
