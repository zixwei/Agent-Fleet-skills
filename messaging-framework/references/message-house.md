# Message house reference

## Structure

```
Core promise (outcome, buyer's words, < 15 words)
├── Pillar 1: claim | persona key | proof_point key (status)
├── Pillar 2: claim | persona key | proof_point key (status)
└── Pillar 3: claim | persona key | proof_point key (status)
Against the alternative: one line per alternative
```

## Angles

| Angle | Opens with | Works best when |
| --- | --- | --- |
| `pain` | the problem in the buyer's words | the pain is felt weekly and named by customers |
| `outcome` | the result after buying | proof is a metric |
| `proof` | a customer or number | proof is strong and checkable |
| `alternative` | what they do today and its cost | the main competitor is "do nothing" or a spreadsheet |
| `trigger` | a recent event at the prospect | a buying signal is available (hiring, opening, funding) |
| `risk` | what goes wrong if nothing changes | the blocker persona must approve |

## Examples across business types

**B2B SaaS** (shift scheduling for restaurant chains)
- Promise: "Schedules done in 40 minutes, not a Sunday afternoon."
- Pillar: "Builds the week from last year's covers" | `restaurant-chains-decision_maker` | `restaurant-chains-planning-time` (proven): 6 h to 40 min at 3 chains.
- Message, angle `alternative`, hook: "Still rebuilding the rota in a spreadsheet every Sunday?" CTA: book a 20-minute demo.

**Local services** (plumbing company, 2 vans)
- Promise: "A plumber at your door within 2 hours, price fixed before we start."
- Pillar: "Fixed quote on the phone" | `homeowners-decision_maker` | `homeowners-fixed-quote` (partial): 4.8 on Google, 190 reviews.
- Message, angle `risk`, flyer hook: "A slow leak costs more every day it waits." CTA: call for a fixed quote.

**Agency or freelance** (B2B content agency)
- Promise: "Two articles a week that your sales team actually sends."
- Pillar: "Written from your call recordings" | `b2b-saas-decision_maker` | `b2b-saas-sales-ready-articles` (proven): named client with permission.
- Message, angle `trigger`, hook: "Saw you hired your second SDR: what will they send prospects?" CTA: get a free teardown of 3 articles.

**E-commerce** (refillable cleaning products)
- Promise: "Clean home, no plastic bottles piling up."
- Pillar: "Refills cost less than the supermarket brand" | `eco-minded-parents-user` | `eco-minded-parents-refill-price` (proven): price per litre comparison.
- Message, angle `outcome`, ad hook: "One bottle for life, refills at 2.40 EUR." CTA: starter kit with code.

## Proof score

Proof comes from the `proof_point` records that `positioning` owns and scores; this skill cites their `key` and never stores its own proof. The pillar's `proof_score` comes from the proof point's `status`:

| `proof_point.status` | Typical proof | `proof_score` | Can be used in cold outreach |
| --- | --- | --- | --- |
| proven | a number or named customer the prospect can check | 3 | yes, if permitted |
| partial | reviews, a guarantee, a demo, or a number that cannot be checked | 1 | yes, phrased without overclaiming |
| unproven, or no proof point | none | 0 | no, hypothesis only |
