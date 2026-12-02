# Value metric and model by business type

The value metric is the unit the price scales with. A good one grows with the value the customer gets, is easy to understand, easy to measure and hard to game.

## Scoring a candidate metric

Score each candidate 1 to 5 on four criteria, with one line of reason each:

| Criterion | 5 means | 1 means |
| --- | --- | --- |
| `value_alignment` | The customer gets clearly more value when the unit grows | Unit grows without more value |
| `predictability` | The customer can forecast the bill a year ahead | Bill swings month to month |
| `measurability` | You already count it, no dispute possible | Needs new tracking or invites disputes |
| `growth` | Grows naturally as the customer grows | Flat or shrinks over time |

`metric_score = value_alignment x 2 + predictability + measurability + growth` (max 25).

Any criterion left unknown: the score is not computed, the candidate stays `to_validate`, and the reason names the missing input. Unknown never counts as 1. Pick the highest score; on a tie, pick the higher `predictability` (fewer billing disputes).

## Candidate metrics by business model

| Model | Typical metrics | Watch out |
| --- | --- | --- |
| B2B SaaS, seats | users, active users, employees scheduled | Seat sharing; penalises adoption |
| B2B SaaS, usage | contacts, events, API calls, documents, locations | Bill shock; add included volume per tier |
| Local service | per visit, per square metre, per hour, monthly contract per site | Travel time; minimum call-out fee |
| Agency or freelance | monthly retainer per scope, per deliverable, per channel managed, outcome fee | Scope creep; write the scope limit in the tier |
| Ecommerce app or plugin | orders per month, revenue processed, products, stores | Seasonal peaks; cap or smooth over 3 months |
| Ecommerce brand | per unit, bundle, subscription per delivery | Margin per bundle; shipping thresholds |

## Hybrid

A fixed platform fee plus a value metric works when the cost to serve has a fixed part (onboarding, account manager, site visit). Write both parts in the plan: `base_price` and `unit_price` above `included_units`.
