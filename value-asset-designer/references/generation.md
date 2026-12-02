# Generating the inputs: Apify actors, dry run, standalone

Scraping runs only through the Runbase Apify connector: `node.apify.run_actor` (`actorId`, `input` as an object, `apiKey`, `waitForFinishSecs` up to 60) starts an actor, `node.apify.get_dataset_items` (`datasetId` = the run's `defaultDatasetId`, `limit`, `offset`) reads the results. A run still `RUNNING` is read in a later step, never started again. In `workflows.dry_run`, `run_actor` returns a null output: pin it with `definition.pins = { run: { output: { defaultDatasetId: "sample", status: "SUCCEEDED" } } }` so `get_dataset_items` gets a `datasetId`.

`apiKey` is the **name** of the workspace secret that holds the user's Apify token, never the token. The user picks the name (for example `apify_growth`) and stores the token with `secrets.set`; there is no fixed secret name.

The input keys below are the ones these actors documented when this skill was written. Before a run, read the block schema (`blocks.schema` on `node.apify.run_actor`) and the actor's Input tab, and adapt the names if they changed.

## Website analysis: `api_harbor/website-intelligence`

For `audit`, `teardown`, `benchmark` of sites: pages, tech, forms, tags, prices shown.

```json
{ "urls": ["https://prospect.example/", "https://prospect.example/pricing"] }
```

Volume = prospects x URLs per prospect. Keep URLs per prospect to the pages the sections read (often 1 or 2).

## Google Maps and reviews: `compass/crawler-google-places`

For `review_audit` and local `benchmark`: rating, reviews count, latest reviews, nearby places of the same category.

```json
{
  "searchStringsArray": ["Cabinet medical Dr Martin"],
  "locationQuery": "Lyon, France",
  "maxCrawledPlacesPerSearch": 1,
  "maxReviews": 50,
  "language": "fr"
}
```

For the nearby peers, one search on the category and the prospect's city with `maxCrawledPlacesPerSearch: 6` and `maxReviews: 0`. Volume = places + reviews when the actor bills reviews.

## Google Search: `lofomachines/google-serp-scraper`

For a `benchmark` or `mini_report` on who ranks for the buyer's queries.

```json
{ "queries": ["plombier urgence lyon"], "country": "fr", "language": "fr", "maxResults": 10 }
```

One query serves every prospect of the same city and category: run it once per segment and location, not per prospect.

## Dry run, in code

```
volume[actor]  = runs[actor] x results_per_run[actor]
cost[actor]    = volume[actor] x unit_price[actor] + runs[actor] x start_fee[actor]
cost_per_asset = sum(cost) / prospects
```

Read each unit price on the actor's Apify page and state it; if you cannot read it, ask the user to paste it. Show: actor, input, runs, results per run, unit price, cost, then the cost per asset against the budget. Over budget: lower `maxReviews`, URLs or queries, and say what was cut. Wait for an explicit yes.

Worked example (local services, 5 test practices): Maps 5 runs x (1 place + 50 reviews) + 5 peer runs x 6 places = 285 results; SERP 1 query x 10 results. With the prices read on the actor pages, show both lines, the total and the cost per asset, then ask.

## Standalone mode

Without Runbase there is no connector. Give the user, per actor, the id and the input JSON filled with their 5 test prospects. They open the actor on apify.com, paste the JSON in the Input tab, click Start, export the dataset as CSV and paste it back. Or they paste a CSV from any tool. Parse it in code; a column you cannot map stays unknown, and a section whose inputs are unknown is dropped for that prospect.
