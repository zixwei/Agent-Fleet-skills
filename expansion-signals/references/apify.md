# External sources through Apify: actors, inputs, cost

Scraping runs only through the Runbase Apify connector: `node.apify.run_actor` (`actorId`, `input` as an object, `apiKey`, `waitForFinishSecs` up to 60) starts an actor, `node.apify.get_dataset_items` (`datasetId` = the run's `defaultDatasetId`, `limit`, `offset`) reads the results. No other scraper, no direct HTTP call to a website. A run still `RUNNING` is read in a later step, never started again.

## The Apify token

`apiKey` is the **name** of the workspace secret that holds the user's Apify token, never the token. The user picks the name and stores the token with `secrets.set` (or Settings > Credentials), or picks an existing secret from `secrets.list`. Never propose or write a fixed secret name, never ask for the token value in the chat.

## Live input schema

Before writing an input, call `blocks.schema` (`type: "node.apify.run_actor"`, `field: "input"`, `input: { actorId, apiKey }`) and fill only the fields it lists; read `workflows.guide` for the block rules. It needs the user's secret to exist. Without it, mark the input as unverified in the `health_rule` note, say so, and validate it only through `workflows.validate` and `workflows.dry_run` once the secret exists. The inputs below are the ones documented when this skill was written; adapt the names if they changed. Always set the actor's result limit field.

In `workflows.dry_run`, `run_actor` returns a null output: pin it with `definition.pins = { run: { output: { defaultDatasetId: "sample", status: "SUCCEEDED" } } }` (`run` is the step id) so `get_dataset_items` gets a `datasetId`.

## Google Maps: `compass/crawler-google-places`

Reviews, rating and new locations of customers that have a public place.

```json
{
  "searchStringsArray": ["Burger Co"],
  "locationQuery": "France",
  "maxCrawledPlacesPerSearch": 30,
  "maxReviews": 0,
  "language": "fr"
}
```

One search per brand finds its places (new location = a place id not in the last snapshot). Set `maxReviews` above 0 only when a review rule is active, and keep it low (10 to 20 newest).

## Google SERP: `lofomachines/google-serp-scraper`

Hiring and news for one customer.

```json
{ "queries": ["\"Burger Co\" (hiring OR recrute) manager"], "country": "fr", "language": "fr", "maxResults": 10 }
```

Group several customers in one run (one query each) to pay one start fee.

## Website analysis: `api_harbor/website-intelligence`

Tech and page changes on the customer's site (competitor tool added, new store or language).

```json
{ "urls": ["https://burger-co.example/"] }
```

Monthly is enough for most rules.

## Volume and cost (dry run, in code)

Never quote a price from memory: read each actor's price on its Apify Store page (per 1,000 results, per place, per run, plus a start fee or platform usage when billed), state the date read, and ask the user to confirm.

```
items_per_run[actor] = sum over due accounts of the actor's result limit
cost_per_run[actor]  = items_per_run[actor] x price_per_item[actor] + runs[actor] x start_fee[actor]
runs_per_month       = 30 / scrape_frequency_days
cost_per_month       = sum(cost_per_run) x runs_per_month
```

Show a table: actor, accounts, result limit, items per run, price per item (date read), cost per run, cost per month, and the cap (default 500 items per run, set by the user). A plan over the cap is cut by the user (fewer accounts, lower limits, lower frequency), never truncated silently. Wait for an explicit yes, and ask again when volume or price changes by more than 20 %.

## Never pay twice

- An account is scraped by an actor at most once within `scrape_frequency_days` (`account_health.last_scraped`).
- Only customers with a public place, domain or brand get the matching actor; others are "not watched" for that family.
- A `health_signal` with the same key is never stored twice.

## Standalone mode: run it yourself

Without Runbase there is no connector. Give the user, per actor:

1. The actor URL (`https://apify.com/<actor id>`) and that they need their own Apify account.
2. The input JSON filled with their customers, each value you could not confirm marked "check this field name in the Input tab".
3. The estimated volume and cost from the formulas above.
4. How to export: Start, then export the dataset as CSV and paste it back.

Or they paste a CSV from any tool. Map its columns in code; an unmapped column stays unknown.
