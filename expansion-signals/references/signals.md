# Signals: catalog, sources and detectors

Every signal is a rule the code checks on data. The AI never decides that a customer "seems unhappy". A signal is stored only when a source shows it in plain numbers or words, with a date and evidence.

## Two kinds

- `expansion`: the customer is ready to buy more (more seats, a higher plan, an add-on, a second site, more volume).
- `churn`: the customer may leave or shrink (lower usage, unpaid invoice, angry tickets, a competitor installed).

The same event can feed one kind only. Pick the one the user's business confirms.

## Catalog by family

| family | source | detector (code) | kind | example rule |
|---|---|---|---|---|
| `usage` | CRM or product export, or a Runbase object | field compared with a threshold or with the previous snapshot | expansion or churn | `seats_used / seats_limit >= 0.9` (expansion); `active_users_30d` fell by 30 % or more vs the previous snapshot (churn) |
| `support` | support tool export | count or flag in a window | churn (sometimes expansion) | `tickets_30d >= 5`; ticket tagged `cancel` or `refund`; feature request for a higher plan (expansion) |
| `billing` | billing or CRM export | flag, date or amount | churn or expansion | failed payment in the last 30 days; downgrade; renewal within 90 days with usage dropping; overage invoiced 2 months in a row (expansion) |
| `reviews` | Google Maps (`compass/crawler-google-places`) | rating or review count vs the previous snapshot; review text tagged by the AI with a quote | churn or expansion | the customer's own rating fell 0.3 or more in 90 days (churn for a service that promises reputation); review count up 50 % (expansion for a volume-priced tool) |
| `hiring` | Google SERP (`lofomachines/google-serp-scraper`) | job post title matches a role pattern and names the customer | expansion | hiring 2 or more roles that use the product |
| `new_location` | Google Maps | a place for the customer's brand or domain not in the previous snapshot | expansion | new site opened |
| `site_change` | website analysis (`api_harbor/website-intelligence`) | diff of two snapshots | churn or expansion | a competitor's tag or widget added (churn); a new store, language or checkout added (expansion) |
| `other` | any CSV the user pastes | same operators | either | anything the user already tracks |

Operators: `equals`, `in`, `between`, `gte`, `lte`, `contains`, `exists`, `change_pct_lte`, `change_pct_gte` (change vs the previous snapshot, in %).

## Examples by business type

- **B2B SaaS** (shift scheduling for restaurant chains): expansion = seats used at 90 % of the plan, a new restaurant on Google Maps, hiring restaurant managers; churn = weekly active managers down 30 %, 3 tickets tagged `bug` in 14 days, renewal in 60 days with no admin login in 30 days.
- **Local services** (commercial cleaning, Lyon): expansion = the client opens a second office (Maps), the client's site shows a new floor or building; churn = complaints logged twice in a month, invoice unpaid at 45 days, contract end in 90 days.
- **Agency** (paid ads for clinics): expansion = the clinic adds a location or a new service page, ad budget spent at 100 % 2 months in a row; churn = the client's Google rating falls (they blame marketing), a competitor agency's pixel appears on their site, reporting calls missed.
- **Ecommerce** (returns software for Shopify brands): expansion = order volume over the plan limit, a new country store; churn = a competitor returns app detected on the checkout, failed payment, support tickets about refunds up.

## Mapping table to show

One row per rule: `key`, kind, family, name, field or source, operator, value, weight, freshness (`max_age_days`), source, detector. A rule no source can observe is listed as "not watched" with the reason; it never counts as false.

## Guards (in order)

1. **Explicit only**: evidence (the value, or the two values compared, or the quote) and a link or the export name. No evidence, no signal.
2. **Quote check**: an AI quote must appear verbatim in the scraped text, otherwise the extraction is dropped.
3. **Right customer**: a scraped result matches by domain, or by name and city when there is no domain. A homonym goes to "to check".
4. **Dated**: `event_date` is the date the source shows; otherwise the export date or the first snapshot that shows it, flagged `undated`.
5. **One event once**: the `health_signal.key` includes the rule and the event date.

## AI extraction (optional)

Only for text rules (a review or a ticket that mentions cancelling). Uses the provider and model the user connected; there is no default. Schema:

```json
{ "type": "object", "required": ["matches", "quote"],
  "properties": {
    "matches": { "type": ["boolean", "null"] },
    "quote": { "type": "string" },
    "event_date": { "type": ["string", "null"], "format": "date" } } }
```

`matches = null` or an empty quote means unknown: no signal stored, nothing counted.
