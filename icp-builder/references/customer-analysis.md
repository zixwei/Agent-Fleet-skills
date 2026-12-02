# Customer analysis (data path)

Used when the user has 10 or more customers with usable fields. The AI maps the columns; the code computes every number below.

## Normalise

| Field | Rule |
|---|---|
| `domain` | lowercase, strip `http(s)://`, `www.` and path |
| `size_band` | employees: 1-9, 10-49, 50-199, 200-999, 1000+; or sites: 1, 2-4, 5-19, 20+; or revenue bands for ecommerce |
| `industry` | one label per account, from the export or the website; keep the user's own labels when they have them |
| `region` | country, then region or city for local businesses |
| `deal_value` | yearly value in the context currency |
| `tenure_months` | from start date to churn date or today |
| `churned` | yes, no or unknown |
| `expanded` | yes if the deal value grew or sites/seats were added; no; unknown |
| `cycle_days` | first contact to signature, if known |

Show the column mapping and list ignored columns.

## Account value score (0 to 100)

Each component scores 0 to 1. Missing component = skipped, and the weights of the present ones are rescaled to sum to 1. Never treat a missing value as 0.

| Component | Weight | Score |
|---|---|---|
| Deal value | 0.35 | deal_value / max deal_value in the export (cap at the 95th percentile to limit outliers) |
| Retention | 0.30 | churned = 0; otherwise min(tenure_months / 24, 1) |
| Expansion | 0.20 | expanded yes = 1, no = 0 |
| Sales cycle | 0.15 | 1 - min(cycle_days / (2 x median cycle_days), 1) |

`account_value = 100 x sum(weight_i x score_i) / sum(weight_i present)`

Best = top 25 % by account value; worst = bottom 25 % plus every churned account under 6 months of tenure.

## Trait lift

For each trait value t (an industry, a size band, a region, a tool, a trigger, a source):

- `share_best(t)` = best accounts with t / best accounts with the trait known
- `share_all(t)` = all accounts with t / all accounts with the trait known
- `lift(t) = share_best(t) / share_all(t)`
- `lift_worst(t)` = share_worst(t) / share_all(t)

Keep t as a positive criterion if lift >= 1.5 and at least 3 best accounts have t. Make t a disqualifier candidate if lift_worst >= 2 and no more than 1 best account has t; ask the user to confirm each disqualifier. Mark traits backed by fewer than 5 accounts as weak.

## Example evidence table

| Trait | Best (n=12) | All (n=48) | Lift | Decision |
|---|---|---|---|---|
| 5 to 19 sites | 9 | 18 | 2.0 | Keep |
| Uses spreadsheets for scheduling | 8 | 20 | 1.6 | Keep |
| Single site | 0 | 14 (worst: 9 of 12) | 0 | Disqualifier candidate |
| Region: Paris | 4 | 15 | 1.07 | Drop, no signal |
