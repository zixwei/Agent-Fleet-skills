# Agency and freelance presets

Defaults the play passes to each skill. The skill still asks its own questions and keeps its own formulas; a preset is a pre-filled answer the user can change.

## Niche score

`niche_score` = `clients` x 1 + `wins` x 2 + `proofs` x 3 + `capacity_fit` x 2

- `clients`: past clients in the niche (sector x company type x service bought).
- `wins`: clients who renewed, bought again or referred someone.
- `proofs`: case studies with a measured result a prospect can check.
- `capacity_fit`: 1 when `niche_value` (average project value of the niche's past clients) <= `monthly_capacity` (new clients per month x project price, or retainer price for retainer work), 0 when above, unknown when either is missing. *Ex: 2 clients a month x 8k EUR = 16k; SaaS niche average 12k: 1. Enterprise niche average 40k: 0.*
- Unknown adds 0 and flags the niche `incomplete`. It never counts as a no.

Examples:

| Business | Niche | clients | wins | proofs | capacity_fit | score |
|---|---|---|---|---|---|---|
| CRO agency | B2B SaaS 20-200 people on paid ads | 6 | 4 | 2 | 1 | 6 + 8 + 6 + 2 = 22 |
| CRO agency | Shopify stores | 2 | 1 | 0 | 1 | 2 + 2 + 0 + 2 = 6 |
| Freelance bookkeeper | independent restaurants, one city | 8 | 6 | 1 | 1 | 8 + 12 + 3 + 2 = 25 |
| Web studio | dental clinics | 3 | 1 | unknown | 1 | 3 + 2 + 0 + 2 = 7, incomplete |

## Value asset candidates

| Niche type | First candidate | Why |
|---|---|---|
| Online companies (SaaS, e-commerce) | `teardown` of the page they pay ads for, or of the checkout | the prospect sees it on their own site |
| Local businesses | `audit` of the website and Google profile, or `review_audit` | facts on public pages and reviews |
| Ops or finance services | `benchmark` against the niche's public numbers | a number they can compare |

`value-asset-designer` scores the candidates; the play only orders them.

## Sources by niche

| Niche type | Sources for `lead-sourcing` |
|---|---|
| Online companies | Google Search queries on the niche, company websites, the user's CSV |
| Local businesses | Google Maps by city and category, then websites |
| Any | past leads, lost proposals and referrals as a CSV |

## Signals that show the need

| Service | Signals for `intent-signals-radar` |
|---|---|
| Web, CRO, design | `site_change` (new landing page, redesign, new ads), `hiring` (growth or marketing role), `reviews` mentioning the site or booking |
| Marketing, content | `hiring` (first marketer, content role), `funding`, `new_location` |
| Ops, finance, IT | `hiring` (the role the service replaces), `new_location`, `tender` |

## Channels

Referrals asked actively (a request after each delivered project), outbound email and LinkedIn on the niche, and partners (adjacent agencies, tool vendors the niche uses). `channel-strategy` scores them with its own formula.
