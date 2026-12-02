# Qualifying signals and computing intent

The AI extracts, the code decides. The AI may only read raw text (a job post, a review, a page) and return a typed value with the exact quote it came from. Every rule, weight and score below is code.

## Signal types (business-agnostic)

| type | Detected by (code) | Example rule |
|---|---|---|
| `hiring` | a SERP or page result whose title matches a role pattern from the rule | role in `["restaurant manager", "operations manager"]` |
| `reviews` | rating drop or review count jump between two snapshots; or a review whose text the AI tags with a quoted mention of the problem | rating fell by 0.3 or more in 90 days; review mentions "cleanliness" |
| `new_location` | a place in the Maps results that was not in the previous snapshot, for a watched brand or area | new place for the same brand domain |
| `site_change` | a diff between two website snapshots | tech added `shopify`; new page `/careers`; booking widget removed |
| `funding` | a SERP news result whose title matches a funding pattern and names the account | "raises", "levée de fonds", "Series A" |
| `tender` | a SERP result on a tender site matching the offer keywords | "cleaning services" tender in the region |
| `other` | a rule the user wrote, same operators | any |

Each signal rule comes from a `score_signal` record (owner: `lead-scoring`) with `kind = timing` (or `need`): its `field`, `operator`, `value`, `weight`, `max_age_days`, `date_field`. The radar maps each rule to one source and one detector; it never changes the rule.

## Guards (apply in this order)

1. **Explicit only**: a signal counts only when the source shows it in plain words or numbers, with the evidence URL and the quote or the two values compared. No quote, no signal.
2. **Quote check**: the quote the AI returns must appear verbatim in the scraped text; otherwise the extraction is dropped (logged as `rejected: quote not found`).
3. **Right account**: the result must match the account by domain, or by name and city when there is no domain. A homonym is "to check", never stored as a signal.
4. **Buyer, not competitor**: a company hiring for a role is the account that has the need. A recruiter or job board posting for a client is attributed to the client when named, otherwise dropped. A company that sells what the user sells is a competitor: skip it (check against `gtm_context.competitors`).
5. **Do not contact**: an account matching `dnc_domain` with status `dnc` is skipped before scraping when possible, otherwise before storing.
6. **Dated**: `event_date` is the date shown by the source (post date, review date, press date). If none, `event_date` = the date of the first snapshot that shows it, and the signal is flagged `undated`.

## AI extraction schema (optional step)

Only when a rule needs text understanding (a review mentioning the problem, a job post for a role phrased differently). Uses the provider and model the user connected; there is no default. Without one, these rules stay unknown and the report says so.

```json
{ "type": "object", "required": ["matches", "quote"],
  "properties": {
    "matches": { "type": ["boolean", "null"] },
    "quote": { "type": "string" },
    "event_date": { "type": ["string", "null"], "format": "date" } } }
```

`matches = null` or an empty quote means unknown: the signal is not stored, and never counts against the account.

## Freshness and intent (same formula as lead-scoring timing)

```
age_days   = today - event_date
freshness  = max(0, 1 - age_days / max_age_days)      (no max_age_days: 1)
signal_pts = weight x freshness                       (weight from score_signal)
intent     = min(100, sum over distinct score_signal of the best signal_pts of that score_signal)
```

- Several observations of the same `score_signal` for one account count once (the freshest).
- An expired signal (freshness 0) stays in history, adds 0, and is not alerted.
- Missing information never lowers intent: a source that failed or a field that is unknown adds nothing and removes nothing; the report lists it.
- Without `score_signal` (standalone or declined): the user ranks the signals; rank r of n gets `n - r + 1` points, scaled so the weights share 100 per segment.

*Ex, local services: rule "review mentions cleanliness" weight 40, max 60 days, seen 15 days ago: 40 x 0.75 = 30. Rule "new location" weight 35, max 120 days, seen 30 days ago: 35 x 0.75 = 26.25. Intent = 56.25.*

## Alert rule

Alert when `intent >= alert_threshold` (default 50) and the account was not alerted for the same `score_signal` in the last `max_age_days`. One alert per account per run, listing its signals with evidence links. Never contact the account from this skill.
