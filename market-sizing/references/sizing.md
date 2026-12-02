# Sizing formulas and scores

Every output is computed in code from the inputs shown. An unknown input leaves its outputs empty (null), never 0, and the table says which input is missing.

## TAM, SAM, SOM

| Output | Formula | Empty when |
|---|---|---|
| `tam_accounts` | count, statistic, or `density x population` (see counting.md) | no count and no hypothesis |
| `sam_share` | product of the shares passing each active ICP filter, on the sample | never: no filter gives 1 |
| `sam_accounts` | `tam_accounts in SAM area x sam_share` | `tam_accounts` empty |
| `reach_share` | `sum(with_contact) / sum(accounts)` over the sample counts | no sample |
| `som_accounts` | `min(sam_accounts x reach_share x win_rate, capacity_per_year x horizon_months / 12)` | see below |
| `*_value` | `accounts x acv` | accounts or `acv` empty |

**SOM bounds**: when only one of the two terms is known, use it alone and flag it ("capacity-bound only"). When both are unknown, SOM is empty. For a `product_led` motion, `capacity_per_year` stays unknown and SOM is bounded by the win rate (trial-to-paid conversion) only.

**ICP filter share**: measured on the sample when the source returns the field (category, rating, reviews count, website tech). A filter on a field the sample does not return gets share 1 and is listed as "not applied"; it never removes accounts. When that filter decides the ICP, flag SAM as an upper bound.

**Ranges**: when `acv`, `win_rate` or a count is a range, compute low and high separately and show both; store the midpoint and the range in the note.

## Rank

1. Rank key: `som_value` if every segment has it; else `reachable_sam_value = sam_value x reach_share` if every segment has it; else `sam_value`.
2. Sort descending. Ties: confidence (high > medium > low), then `reach_share`.

## Proposed `segment.size` (1 to 5)

When the goal gives a number of new customers (`needed`) by the deadline:

`ratio = sam_accounts / needed`

| ratio | size |
|---|---|
| < 10 | 1 |
| 10 to < 25 | 2 |
| 25 to < 50 | 3 |
| 50 to < 100 | 4 |
| >= 100 | 5 |

Otherwise, relative to the largest segment: `size = 1 + round(4 x sam_value / max(sam_value))`.

Proposed `segment.reachability` = `1 + round(4 x reach_share)`.

## Worked examples

**Local services** (office cleaning, Lyon area, 400 to 3,000 EUR per month per site: midpoint 1,700 x 12 = 20,400 EUR per year). A monthly price becomes a yearly `acv` by x12. TAM: register count of 3,100 medical practices in the department. Maps sample in 3 towns: 412 places, 371 with a phone or website: `reach_share` = 0.90. ICP filter "3+ practitioners" not returned by Maps: share 1, not applied. SAM area = Lyon only (register count 1,450): 1,450 x 1 = 1,450 accounts, 29.58 M EUR. Win rate 0.15, capacity 30 per year, horizon 12: `min(1,450 x 0.90 x 0.15, 30)` = `min(195.75, 30)` = 30 accounts, 612k EUR. Capacity-bound: hiring moves SOM, not marketing.

**B2B SaaS** (9k EUR per year). Footprint search: 640 distinct domains (lower bound). Website analysis on 80: 52 use a competitor tool, `sam_share` = 0.65: 416 accounts, 3.74 M EUR. Win rate unknown, capacity 40 per year: SOM = 40 (capacity-bound only), 360k EUR.

**Ecommerce supplier** (1,500 EUR per year, salons): statistic 9,800 salons, Maps sample shows 62 % independent: SAM 6,076 accounts. Goal 120 new customers: ratio 50.6, proposed size 4.

**Agency** (paid ads, 18k EUR per year, niche stores): 3 footprint queries give 210 domains, `capped` on one: lower bound, confidence low. Next cheapest count: split the capped query by product word.
