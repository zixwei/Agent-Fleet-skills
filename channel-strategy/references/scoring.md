# Channel scoring rules

The agent fills the inputs from the context; the code below decides the score. Show the table with one reason per score.

## The five criteria (1 to 5)

| Criterion | Key | 5 means | 1 means |
|---|---|---|---|
| Fit with deal size | `acv_fit` | Expected cost per customer is under a third of the ceiling | Expected cost per customer is above the ceiling |
| Fit with sales cycle | `cycle_fit` | The channel's usual touch count and pace match the cycle | The channel cannot sustain the cycle (one-shot ad for a 6-month deal) |
| ICP reachability | `reach` | The ICP is listed, searchable or gathered there, in the needed volume | The ICP is not there, or only a handful |
| Team capacity | `capacity` | The current team can run it at the target volume with its hours and skills | Needs a hire or skills the team lacks |
| Time to results | `speed` | First qualified conversations within 2 weeks | Nothing measurable before 6 months |

Cost ceiling per customer = `acv` / 3 (see gtm-strategy diagnosis). Without an `acv`, `acv_fit` is unknown. Expected cost per customer: use the user's past cost per customer from step 2 question 6 when present; otherwise the catalogue range, labelled as an assumption; otherwise leave `acv_fit` unknown.

## Formula

```
known      = criteria with a score (never default an unknown to 1)
base       = (acv_fit * 2 + reach * 2 + cycle_fit + capacity + speed) over known criteria
max        = the same weights * 5 over known criteria
score      = round(100 * base / max)                # 0 to 100
proof      = +10 if the channel already produced a customer for this user, +5 if it produced replies or leads, 0 otherwise
final      = min(100, score + proof)                # rank on final
confidence = known count / 5                         # 1.0 = all criteria known
gate       = "blocked" if acv_fit = 1 or reach = 1, else "ok"
```

Ranking: drop `blocked` channels, sort by `final` desc, then `confidence` desc. Keep the top 2 or 3. A channel with `confidence` under 0.6 can be kept only as a test, labelled so.

Unknown never counts as false: it leaves the weight out of both `base` and `max` and lowers `confidence` instead of the score. Each unknown becomes a hypothesis with how to test it.

## Worked examples (no proof bonus)

| Business | Channel | acv_fit | reach | cycle_fit | capacity | speed | Score |
|---|---|---|---|---|---|---|---|
| B2B SaaS, 9k EUR/yr, demo 6 weeks | Signal-based outbound | 5 | 4 | 4 | 3 | 4 | 83 |
| B2B SaaS, 9k EUR/yr | Paid search | 2 | 3 | 3 | 4 | 4 | 60 |
| Local cleaning company, 3k EUR/yr per office | Google Maps profile and reviews | 5 | 5 | 5 | 4 | 3 | 91 |
| Local cleaning company | LinkedIn content | 3 | 2 | 3 | 2 | 1 | 46 |
| Agency, 25k EUR projects | Partners (tool vendors) | 5 | 3 | 4 | 4 | ? | 80, confidence 0.8 |
| Ecommerce app, 600 EUR/yr | App store listing | 5 | 5 | 5 | 5 | 3 | 94 |
| Ecommerce app | Cold outbound | 1 | 4 | 3 | 3 | 4 | blocked |
