# Content plan: stages, formats, scoring

## Stage map

| Stage | Reader's question | Best sources | Angles |
|---|---|---|---|
| `awareness` | "Is this my problem?" | persona `pains`, `triggers`, `job` situation | pain, trigger |
| `consideration` | "What are my options?" | `job` alternatives, `message_pillar` kind `alternative`, `objection` category competitor or status_quo | alternative, outcome |
| `decision` | "Can I trust them?" | `objection` (price, trust, timing, fit), `proof_point` proven | proof, risk |

## Formats and hours (default per piece, the user can change them)

| Format | Length | Hours |
|---|---|---|
| post (LinkedIn, Facebook) | 80 to 220 words | 0.5 |
| local_post (Google Business) | 40 to 120 words | 0.25 |
| carousel | 6 to 10 slides, 25 words max each | 1.5 |
| article | 700 to 1,500 words | 3 |
| newsletter | 250 to 600 words | 1.5 |
| email (product, ecommerce) | 60 to 150 words | 0.5 |
| video (script) | 60 to 120 seconds, 150 to 300 words | 2 |

Cadence: `pieces_per_week = floor(weekly_hours / average_hours_of_chosen_formats)`, then `min(that, cadence_per_week)`. `channel.cadence` is free text from `channel-strategy` (for example "3 posts per week"): parse it in code to pieces per week (`N per week` = N, `N per day` = N x 7, `N per month` = N x 12 / 52, `daily` = 7, `weekly` = 1, `monthly` = 12 / 52). Text that does not parse is unknown: no cap, one-line note naming the channel. Never treat it as 0. 0 pieces means the capacity does not fit: propose a lighter format.

## Topic score

- `proof_score`: from the cited `proof_point.status`: proven = 3, partial = 1, unproven or none = 0.
- `source_score`: objection with confidence proven = 3, job or pain in the buyer's words (verbatim quote) = 2, pillar claim = 1, likely or hypothesis confidence = 1. Unknown source confidence leaves it empty.
- `stage_gap`: 1 when the persona has no `content_item` stored before this run at this stage (status not `retired`), else 0. Compute it only against pieces stored before the run, never against topics scored in the same run, so the order of scoring does not change the result. List topics in a fixed order (`persona.key`, then stage) for ties.
- `topic_score = proof_score x 2 + source_score + stage_gap`. Any empty input: `topic_score` empty, `scored = false`, listed after scored topics.

## Checks (in order)

```js
function checkDraft(d, proofs, banned) {
  const errors = [];
  for (const c of d.claims) {
    const p = proofs[c.proof_point];
    if (!p) errors.push(`claim without proof: ${c.text}`);
    else if (p.status === "unproven") errors.push(`unproven proof: ${c.proof_point}`);
  }
  const words = d.body.split(/\s+/).filter(Boolean).length;
  if (words < d.limit.min || words > d.limit.max) errors.push(`length ${words}`);
  const lower = (d.title + " " + d.body).toLowerCase();
  for (const b of banned) if (lower.includes(b.toLowerCase())) errors.push(`banned: ${b}`);
  if (!d.source_ref) errors.push("no pain, job or objection");
  return errors; // empty = pass
}
```

## Examples

- **B2B SaaS** (shift scheduling): decision-stage post from objection "we tried a tool, managers went back to Excel" (trust), proof `restaurant-chains.adoption-90d`.
- **Local services** (water treatment for clinics): awareness local_post on trigger "inspection letter received", proof "4.9 on Google, 230 reviews" (partial).
- **Agency** (paid acquisition): consideration article "in-house vs agency vs freelancer at 20k EUR per month", from `job` alternatives.
- **Ecommerce** (refillable cleaning products): awareness reel script on pain "cupboard full of plastic", CTA "first refill kit with code".
