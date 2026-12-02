# Apify sources, volume and cost

Every scrape in this skill goes through the Runbase Apify connector: `node.apify.run_actor` starts an actor and waits up to 60 seconds, `node.apify.get_dataset_items` reads the results from `defaultDatasetId`. If the run status is still `RUNNING`, read the dataset in a later step (a wait block, then `get_dataset_items`), never by starting the actor again.

Both blocks take `apiKey`: the **name** of the workspace secret that holds the user's Apify token, never the token. Ask the user which name to give it (for example `apify_token_marketing`), store the token with `secrets.set` under that name, and pass that name in every step. There is no fixed secret name.

## The three actors

| Source | Actor id | Use it for | Unit of volume |
| --- | --- | --- | --- |
| Google Maps | `compass/crawler-google-places` | local competitors: rating, review count, categories, opening hours, website, latest reviews | places (plus reviews if asked) |
| Google SERP | `lofomachines/google-serp-scraper` | who ranks on the buyer's queries, competitor ads and pages that appear | result pages |
| Website analysis | `api_harbor/website-intelligence` | a competitor's site: pages, prices, offers, tech, text to compare over time | analysed URLs |

The exact input keys of each actor can change. Before building a step, list the Apify block inputs with `blocks.list` and read the actor's input fields from the block's dynamic form (the connector loads them once `actorId` and `apiKey` are set). The JSON below is indicative: check every key against the actor page before a paid run.

### Indicative inputs

Google Maps, one search per competitor name and city:

```json
{
  "searchStringsArray": ["Rapid Plomberie", "plombier urgence"],
  "locationQuery": "Lyon, France",
  "maxCrawledPlacesPerSearch": 10,
  "language": "fr",
  "maxReviews": 20
}
```

Google SERP, the buyer's own queries:

```json
{
  "queries": ["shift scheduling software restaurants", "planday alternative"],
  "countryCode": "us",
  "languageCode": "en",
  "maxPagesPerQuery": 1
}
```

Website analysis, the pages that matter (home, pricing, the main offer page):

```json
{
  "urls": ["https://competitor.example/pricing", "https://competitor.example/"]
}
```

## Dry run before any paid run

Compute the volume in code, then the cost with the unit prices read from each actor's Apify page (price per result or per run, plus compute units if the actor bills them). Never guess a price: if it is not visible, ask the user to read it on apify.com and paste it.

```
maps_volume    = maps_searches x maxCrawledPlacesPerSearch   (+ places x maxReviews if billed per review)
serp_volume    = queries x maxPagesPerQuery
website_volume = competitors x urls_per_competitor
cost           = sum(volume x unit_price) for each source used
```

Show a table: source, actor, inputs, volume, unit price, cost, total. Set a spend cap per run with the user (default proposal: the total of this dry run, rounded up). Wait for an explicit yes. A run whose estimate exceeds the cap is not started.

Never pay twice for the same thing: dedupe searches, queries and URLs before the run, and skip a URL already analysed today.

Worked example (local services, 4 competitors in one city): 4 Maps searches x 10 places = 40 places; 6 SERP queries x 1 page = 6 pages; 4 competitors x 2 URLs = 8 URLs. With unit prices read on the actor pages, the agent shows the three lines and the total, then asks.

## Standalone mode

Without Runbase there is no connector. Give the user, per source, the actor id, the input JSON filled with their competitors and queries, and the volume and cost table. They paste the JSON in the actor's Input tab on apify.com, run it, export the dataset as CSV and paste it back (or the file). Parse the CSV in code; columns you cannot map stay unknown.

The user can also skip Apify and paste their own CSV or notes (pricing pages, G2 or Google reviews, win/loss notes). Same parsing, same rules.
