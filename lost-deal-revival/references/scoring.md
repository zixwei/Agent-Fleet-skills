# Revival scoring

The code computes every number here. The AI never picks a category, a score or a decision.

## Normalise

```js
const slug = (s) => (s || "").normalize("NFD").replace(/[̀-ͯ]/g, "")
  .toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
function accountKey({ domain, name, city }) {
  const d = (domain || "").trim().toLowerCase()
    .replace(/^https?:\/\//, "").replace(/^www\./, "").split("/")[0];
  return d ? d : `name:${slug(name)}|${slug(city)}`;
}
```

Loss reason to category: the first row whose keywords match the lowercased, accent-kept reason **on word boundaries** wins, never as a plain substring ("cher" must not match "chercher", "gel" must not match "logel" or "Angela"). Build one regex per keyword:

```js
const esc = (k) => k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const kw = (k) => new RegExp(`(^|[^\\p{L}\\p{N}])${esc(k)}($|[^\\p{L}\\p{N}])`, "u");
const category = (reason, table) =>
  table.find((row) => row.keywords.some((k) => kw(k).test((reason || "").toLowerCase())))?.category ?? "unknown";
```

(`\b` alone is ASCII-only in JS and breaks on accented letters, hence the Unicode form.) Extend the table with the user's own CRM values (store them in the `lost_deal` note).

| Order | Category | Keywords (EN, FR), matched as whole words or phrases |
|---|---|---|
| 1 | opt_out | do not contact, unsubscribe, ne plus contacter, désinscrit |
| 2 | bad_fit | not a fit, too small, out of area, pas la cible, hors zone |
| 3 | competitor | went with, chose (only as "chose " followed by a word that is not "to", never inside "quelque chose"), competitor, concurrent, a choisi, plus any name from `gtm_context.competitors` |
| 4 | budget | budget, freeze, no money, gel, pas de budget |
| 5 | price | price, expensive, cost, prix, cher, trop cher |
| 6 | timing | timing, later, next year, not now, plus tard, pas le moment |
| 7 | product_gap | missing, feature, integration, doesn't do, manque, fonctionnalité |
| 8 | no_decision | no decision, ghosted, no answer, went dark, sans suite, pas de réponse |
| - | unknown | nothing matched, or the reason is empty |

For "chose", test `/(^|[^\p{L}])chose\s+(?!to\b)\p{L}/u` and skip it when the reason contains "quelque chose". *Ex: "on cherche encore" gives unknown, not price; "il manque quelque chose" gives product_gap, not competitor; "chose Deputy" gives competitor.*

## Stage mapping

Map the CRM stage to `stage_reached` in code, first row whose keywords match on word boundaries; store the user's own stage names in the `lost_deal` note.

| stage_reached | Keywords (EN, FR) |
|---|---|
| negotiation | negotiation, contract sent, négociation, contrat envoyé |
| proposal | proposal, quote, quote sent, estimate, devis, devis envoyé, proposition |
| demo | demo, trial, sample, sample ordered, pilot, démo, essai, échantillon |
| meeting | meeting, call, discovery, site visit, visit, rendez-vous, rdv, visite |
| lead | lead, new, contacted, prospect, nouveau |
| unknown | nothing matched, or empty |

## Exclusions

In code, all values lowercased and trimmed:

- `dnc_domain`: excluded when `dnc_domain.domain` equals `lost_deal.domain`.
- `suppression`: excluded when `suppression.key` equals `lost_deal.contact_email` (suppression is keyed by email, LinkedIn URL or phone, never by account).
- `enrollment` with status `queued` or `active`: excluded when `enrollment.email` equals `lost_deal.contact_email`, or `slug(enrollment.company)` equals `slug(lost_deal.name)`.
- An empty value never matches, so a missing email does not exclude the deal.

## Components

```
best      = max over matching signals of (signal.weight x signal.freshness)
top       = the highest active weight among the signals of the segment (or among the pasted signals)
signal_pts = top > 0 ? min(40, round(40 * best / top)) : unknown
```

`reason_pts` (0-30), by loss category and whether the signal answers it:

| Category | Base | +10 when the signal answers it |
|---|---|---|
| timing, no_decision | 20 | any signal of change (new_location, hiring, funding) |
| budget | 15 | type `funding`, or type `hiring` whose lowercased `evidence` contains the lowercased `lost_deal.contact_role` (empty role: only `funding` counts) |
| competitor | 10 | evidence names the competitor (bad reviews, switch, job post asking for a replacement) |
| price | 10 | `lost_deal.new_price_tier` is true (step 1 answer stored on the record) |
| product_gap | 5 | `lost_deal.gap_fixed` is true (+20 instead of +10) |
| unknown | unknown | - |

`timing_pts` (0-20), months from `lost_on` to the signal's `event_date` (not today, so a rerun gives the same score), with `wait` = `lost_deal.wait_days / 30.44` months:

```js
const months = (lostOn, eventDate) => (Date.parse(eventDate) - Date.parse(lostOn)) / 86400000 / 30.44;
```

| Months from loss to signal | Points |
|---|---|
| under `wait` | 0, and the decision is `wait` whatever the score |
| `wait` to 18 | 20 |
| 18 to 36 | 10 |
| over 36 | 5 |
| `lost_on` or `event_date` empty | unknown |

`stage_pts` (0-10), on the mapped `stage_reached`: negotiation 10, proposal 8, demo 6, meeting 4, lead 2, unknown or empty: unknown.

## Decision

```js
function decide(parts, monthsSinceLoss, wait) {
  const max = { signal_pts: 40, reason_pts: 30, timing_pts: 20, stage_pts: 10 };
  const unknown = Object.keys(max).filter((k) => parts[k] == null);
  const score = Object.keys(max).reduce((s, k) => s + (parts[k] ?? 0), 0);
  const scoreMax = score + unknown.reduce((s, k) => s + max[k], 0);
  if (monthsSinceLoss != null && monthsSinceLoss < wait) return { score, scoreMax, unknown, decision: "wait" };
  const decision = score >= 60 ? "revive" : scoreMax >= 60 ? "to_check" : "wait";
  return { score, scoreMax, unknown, decision };
}
```

Unknown is never false: an unknown part adds 0 to the score but its maximum to `score_max`, so a deal with missing data goes to `to_check` instead of being dropped.

## Examples

- **B2B SaaS**: lost to a competitor 8 months ago at proposal stage; signal "job post for an ops manager to replace our current scheduling tool", weight 30 of top 40, freshness 0.9. signal_pts 27, reason_pts 20, timing_pts 20, stage_pts 8: 75, revive.
- **Local services**: quote refused on price 5 months ago, stage unknown; signal "new office opened", weight 35 of 35, freshness 0.75; no new price tier. signal_pts 30, reason_pts 10, timing_pts 20, stage unknown: 60, revive (score_max 70).
- **Agency**: pitch lost on budget 2 months ago, wait 3 months; signal "raised a seed round". Decision wait: retry when the wait ends, if the signal is still fresh.
- **Ecommerce**: wholesale account stopped ordering 14 months ago, reason empty; signal "opened a second shop", weight 20 of 40, freshness 0.5. signal_pts 10, reason unknown, timing_pts 20, stage_pts 2: 32, score_max 62: to_check, ask the user the loss reason.
