# Counting accounts

Free counts first, paid counts last. Scraping runs only through the Runbase Apify connector (`node.apify.run_actor`, then `node.apify.get_dataset_items` on `defaultDatasetId`), with the Apify token the user stored under a secret name they chose. In the standalone mode, give the same input JSON for the user to run on apify.com.

The field names below are the ones these actors documented when this skill was written. Before a run, read the actor's input schema (its Apify page, Input tab, or the typed form of the `input` field in the Runbase step) and adapt the names if they changed. Prices change too: read the actor's current price on its page and state it in the dry run.

## Which method, by business

| Business | Segment | Method | Why |
|---|---|---|---|
| Local services (cleaning company) | medical practices in two cities | statistic (business register by activity code), Maps sample to measure reach | the register counts every practice; Maps shows which ones have a website or phone |
| B2B SaaS (scheduling software) | restaurant groups with 5+ sites | Maps per city, grouped by brand (same name or same domain on 5+ places) | groups are not in registers as groups |
| Agency (paid ads) | ecommerce stores of a niche | Google Search footprint queries, distinct domains | stores are found by what they publish |
| Ecommerce (B2B supplies) | independent hair salons | statistic, Maps sample for the independent share | chains show up as one name on many places |

## Free sources

- **Public statistics**: business registers and censuses of establishments by activity code (national statistics offices, chambers of commerce, trade associations). Cite the publisher, the table, the code used and the year.
- **Existing `lead_query`** records on the same segment and location: `results - junk - duplicates` is a count already paid for. If `results` = `max_results`, it is a lower bound.
- **CSV**: a directory export or a list the user owns. Dedupe it on the domain, else on name and city, before counting.

## Revenue and traffic tiers

Maps, Google Search and website analysis never return revenue or traffic. When the ICP filter that decides the segment is a revenue, order-volume or traffic tier (for example "stores with 500k+ USD monthly revenue"), take its share from:

- a CSV export of a store-list or company-data tool that has a revenue or traffic estimate column, the user's own account (cite the tool and the export date); or
- a cited statistic on the tier distribution (publisher, table, year).

Without either, the filter gets share 1 ("not applied"), and the report states that SAM is an upper bound that hides the tier: it counts every account of the segment, not only the ones the ICP targets.

## Google Maps: `compass/crawler-google-places`

```json
{
  "searchStringsArray": ["dentiste"],
  "locationQuery": "Lyon, France",
  "maxCrawledPlacesPerSearch": 500,
  "language": "fr",
  "skipClosedPlaces": true
}
```

One count = one search string x one location. Fields used: `title`, `website`, `phone`, `city`, `categoryName`, `permanentlyClosed`, `placeId`.

**Sample, then extrapolate** for a large area: count 3 to 5 locations of different sizes (one large city, one mid-size, one small town), then:

`density = sum(accounts in sample) / sum(population of sample locations)`
`tam_accounts = density x population of the TAM area`

Show the density of each sample location; if the highest is more than 3 times the lowest, set confidence `low` and say density varies too much to extrapolate. A count whose `results` reached `max_results` is a lower bound (`capped`): split the location (districts) or raise the max.

## Google Search: `lofomachines/google-serp-scraper`

```json
{
  "queries": ["site:myshopify.com \"soin visage\""],
  "country": "fr",
  "language": "fr",
  "maxResults": 100
}
```

- **Footprint count**: run 3 to 5 footprint variants (a platform domain, a phrase the platform shows, a product word); `accounts` = distinct domains across them. Always a lower bound: say so.
- **Directory total**: a query that finds a directory or association page stating its own total ("1,240 member agencies"). Read the total once; cite the page and date.
- Never use the "about N results" figure of a search engine: it is not a count.

## Website analysis: `api_harbor/website-intelligence`

Only to measure an ICP share on a sample (for example the share of stores on a given platform, or of clinics with an online booking widget). Input: a list of 50 to 100 website URLs already found (check the field name in the input schema). `share = matching / analysed`; a site the actor could not read is excluded from both numbers, never counted as not matching.

## Junk and dedupe (before counting)

- Drop closed places, directories, marketplaces, social profiles and aggregators as domains.
- Dedupe within a segment on the domain, else on `name|city` slugs.
- `accounts = results - junk - duplicates`.

## Cost in the dry run

`estimated cost = sum(max results per count) x price per result + start fee x number of runs`

State the price used and where it comes from. Over the cap, drop sample locations first (keep at least 3), then lower `max results`, and say what was cut.
