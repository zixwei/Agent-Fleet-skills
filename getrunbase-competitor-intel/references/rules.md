# Rules: threat, changes, battlecard freshness

The AI extracts facts from pages, reviews and the user's answers. These formulas decide. Unknown stays empty, never 0 or false, and every result is shown with its reason.

## Competitor key

`competitor.key` = the competitor's domain, lowercase, without `www.` (for example `planday.com`). With no website (a local business without a site): `<slug of name>-<slug of city>` (for example `dupont-depannage-villeurbanne`), slug = lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`. The same competitor in two segments keeps one key.

## Threat (per competitor, 3 to 15)

When the competitor is a `positioning` alternative, reuse its `threat` (owner `positioning`) and say so. Otherwise compute the same formula from the user's answers: `threat = frequency x 2 + switching_ease`, each 1 to 5. Unknown gives an empty threat, shown as `?`, ranked after the known ones.

## Change detection (per check)

A check reads the same sources as the last one and compares them in code. Each watched page is normalised first (lowercase, whitespace collapsed, dates, counters, cookie banners and tracking parameters removed) and hashed.

| Kind | Rule | Severity |
| --- | --- | --- |
| `pricing` | hash of a pricing page differs, or a price extracted from it differs | 3 |
| `offer` | a new or removed plan, package, offer page or guarantee | 3 |
| `messaging` | home page headline or main claim differs | 2 |
| `reviews` | rating moved by 0.2 or more, or review count up by 20 % or more since the last check | 2 |
| `serp` | competitor enters or leaves the top 10 of a tracked query, or starts or stops ads on it | 1 |
| `site` | any other watched page hash differs | 1 |

A source that failed or returned nothing gives no change (status `unknown` on the check), never a "removed" change. The first check of a competitor stores the baseline and creates no change.

`impact = severity x (competitor threat known ? ceil(threat / 5) : 1)`, so 1 to 9. Alert the user on `impact >= 6`; list the rest in the weekly digest.

The AI writes a one-line summary of a detected change from the before/after text, only when the user picked an AI connector. Without one, the summary is the rule that fired plus the changed lines. The AI never decides whether a change happened.

## Battlecard freshness

`stale` = true when any of:

- a change with severity 3 on the competitor is newer than `battlecard.updated_on`;
- `battlecard.updated_on` is older than 90 days;
- a field the card cites (price, rating) differs from the competitor's latest value.

A stale card is flagged, not rewritten: the agent proposes the edit, the user approves it.

## Battlecard content

Each claim on a card carries its source (URL, review link, date seen, or "user"). No source, no claim. The card holds:

1. **Who they are** in one line, and their price as last seen (with the date).
2. **When we win**: the user's lost/won reasons, plus `proof_point` records (owner `positioning`) that beat this competitor. Cite the `proof_point.key`.
3. **When we lose**: honest, from lost deals or their reviews' praise.
4. **Landmines**: questions the buyer can ask that expose the gap, each tied to a verifiable fact.
5. **Objection answers**: "they are cheaper", "we already use them", each with a proof.
6. **Their weak spots from reviews**: themes counted in code across the scraped reviews (a theme shows only with 3 or more mentions), with one short quote.

Examples by business type:

- *B2B SaaS*: "Planday: wins on brand and app ratings; loses when labour-law rules matter. Landmine: ask how a swap that breaks a rest rule is blocked."
- *Local services*: "City Franchise Plumbing: 4.1 on 920 reviews, 31 mention 'no show'. Landmine: ask if the same technician comes back."
- *Agency*: "Freelancer on Malt: cheaper day rate; loses on tested flows. Landmine: ask for 3 repeat-revenue results on Shopify brands."
- *Ecommerce*: "Pharmacy cream brand: 30 % cheaper; reviews mention 'wears off after 10 km'. Landmine: ask how long it holds in the rain."
