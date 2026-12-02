# Data per prospect and cost

Scraping runs only through the Runbase Apify connector: `node.apify.run_actor`, then `node.apify.get_dataset_items` on its `defaultDatasetId`, with `apiKey` set to the name of the secret the user chose. In the standalone mode, give the same input JSON for the user to run on apify.com.

Field names below are the ones these actors documented when this skill was written. Before a run, read the actor's input schema (its Apify page, Input tab, or the typed form of the `input` field in the Runbase step) and adapt them if they changed. Prices change too: read the current price on the actor page and state it in the dry run.

## Where each input comes from

Check in this order and stop at the first hit:

1. `lead.attributes` or `lead_score.attributes` (already paid for by `lead-sourcing` or `lead-enrichment`).
2. The user's own data (a CSV, their CRM export, what the prospect told them).
3. An actor below, only if the design weights this input.

| Input type | Example by business | Actor |
|---|---|---|
| Website stack, tags, widgets, contact page | ecommerce: store platform and checkout app; B2B SaaS: tools in use | `api_harbor/website-intelligence` |
| Listing rating, review count, categories, competitors nearby | local services: clinic rating vs 5 nearest clinics | `compass/crawler-google-places` |
| Who ranks or is cited for a search | agency: is the agency listed for "seo agency Lyon"; SaaS: who ranks for the buyer's problem | `lofomachines/google-serp-scraper` |

## Website analysis: `api_harbor/website-intelligence`

Input: the list of website URLs (check the field name), batches of up to 100.

```json
{ "urls": ["https://example-store.com", "https://example-clinic.fr"] }
```

Skip a lead with `website_checked_on` in the last 30 days or with status `excluded`.

## Google Maps: `compass/crawler-google-places`

For a benchmark against nearby competitors: one query per prospect category and city, shared by every prospect of that city.

```json
{
  "searchStringsArray": ["dental clinic"],
  "locationQuery": "Lyon, France",
  "maxCrawledPlacesPerSearch": 50,
  "language": "en",
  "skipClosedPlaces": true
}
```

Fields used: `title`, `website`, `totalScore`, `reviewsCount`, `categoryName`, `city`, `placeId`.

## Google SERP: `lofomachines/google-serp-scraper`

For a visibility check: one query per tracked search, shared by every prospect of the same segment and city when possible.

```json
{
  "queries": ["seo agency lyon", "best shopify agency france"],
  "country": "fr",
  "language": "fr",
  "maxResults": 10
}
```

Fields used: `url` (domain), `title`, position. A prospect absent from the results is `not_found` for that query, which is a real result; a query that failed is `unknown`.

## Cost in the dry run

```
estimated cost = sum over runs of (max results x price per result) + start fee x number of runs
```

Share runs across prospects (one Maps query per city and category, one SERP query per search phrase) before counting. State the prices used and where they come from. If the estimate exceeds the cap, lower max results, drop the lowest-tier prospects first (`tier_b` before `tier_a`), and say what was cut.

## Never pay twice

A run's key is `{actor}.{hash of the input}`. Before a run, look for the same key within 30 days (in `asset_instance.inputs` sources, or the run list of the workflow) and reuse its dataset instead.
