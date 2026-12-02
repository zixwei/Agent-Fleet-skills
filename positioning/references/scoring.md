# Scoring rules

The AI extracts facts from the user's answers; these formulas decide. Show every score with its one-line reason.

## Value strength (per value, 0 to 10)

Score each criterion with its points, unknown = empty (never 0):

| Criterion | Points | Rule |
|---|---|---|
| `uniqueness` | 0, 1 or 2 | 2 = no listed alternative has it, 1 = only weak alternatives have it, 0 = the main alternative has it |
| `importance` | 0, 1 or 2 | 2 = a best-fit customer cited it as a reason to buy, 1 = plausible, 0 = customers were asked and did not mention it. Leave it empty unless a customer quote or a lost/won reason supports the score: with intake answers only, it stays unknown |
| `proof` | 0 to 3 | 3 = number from a named customer or public result, 2 = case or reviews, 1 = demo or guarantee, 0 = claim only |
| `verifiable` | 0 or 1 | 1 = a prospect can check it without trusting the seller (public review, live demo, certification, trial) |
| `measurable` | 0 or 2 | 2 = expressed as a number (time, money, rate), 0 = qualitative |

`strength = sum(known scores) / sum(max of known criteria) x 10`, rounded to one decimal.
`confidence = number of known criteria / 5`.

Worked example: uniqueness 2, importance 2, proof 2, verifiable 1, measurable unknown. Strength = (2+2+2+1) / (2+2+3+1) = 7/8 x 10 = 8.8. Confidence = 4/5 = 0.8.

Rank values by strength. A value with `confidence < 0.6` is listed as `to confirm` and cannot be the primary value; ask the missing criteria instead of guessing them.

## Proof point status

Apply the first rule that matches, in this order:

1. proof unknown: `partial`, with a note (never `unproven` by default).
2. proof = 0: `unproven`.
3. proof >= 2 and verifiable = 1: `proven`.
4. otherwise (proof 1, or proof 2 or 3 with verifiable 0 or unknown): `partial`.

## Primary value

The primary value is the highest strength among values with `confidence >= 0.6` and `uniqueness >= 1`. If none qualifies, say so: positioning is not ready, and the next step is to collect proof (customer calls, reviews, a case) before writing messages.

## Alternative threat (per alternative, 3 to 15)

`threat = frequency x 2 + switching_ease`, each 1 to 5 from the user's answers (how often they lose to it; how easy it is for the buyer to stay with it). Unknown = left empty, the threat is shown as `?`. The main alternative is the highest known threat; it is the one the statement says "unlike".
