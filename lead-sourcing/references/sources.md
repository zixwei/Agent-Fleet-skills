# Sources and actor inputs

Scraping runs only through the Runbase Apify connector (`node.apify.run_actor`, then `node.apify.get_dataset_items` on `defaultDatasetId`), with the Apify token the user stored under a secret name they chose. In the standalone mode, give the same input JSON for the user to run on apify.com.

The field names below are the ones these actors documented when this skill was written. Before a run, read the actor's input schema (its Apify page, Input tab, or the typed form of the `input` field in the Runbase step) and adapt the names if they changed. Prices change too: read the actor's current price on its page and state it in the dry run.

## Score the sources

Score each source 0 to 3 on each line, for this segment. Keep the top 1 or 2 with a total of 5 or more.

| Line | 0 | 3 |
|---|---|---|
| Coverage | the targets are rarely listed there | most targets are listed there |
| Data quality | no domain, no city, no field the ICP checks | domain, city and at least one ICP field |
| Cost | over 0.05 per result, or mostly junk | under 0.01 per result, little junk |

Examples:

| Business | Target | Best source | Why |
|---|---|---|---|
| Local services (cleaning company) | offices and medical practices in one city | Google Maps | every practice has a listing with address, phone and website |
| B2B SaaS (scheduling software) | restaurant groups with 5+ sites | Google Maps, then Google Search for the group website | Maps finds the sites, Search finds the group behind them |
| Agency (paid ads) | ecommerce stores of a niche | Google Search with operators | stores are found by what they publish, not by a place |
| Ecommerce (B2B supplies) | independent hair salons | Google Maps | salons are local and listed, with ratings |

## Google Maps: `compass/crawler-google-places`

Input:

```json
{
  "searchStringsArray": ["boulangerie"],
  "locationQuery": "Lyon, France",
  "maxCrawledPlacesPerSearch": 100,
  "language": "fr",
  "skipClosedPlaces": true
}
```

One query = one search string x one location. Split a large country into cities or regions: one search returns at most a few hundred places per location.

Fields used from each item: `title` (name), `website` (domain), `phone`, `address`, `city`, `countryCode`, `categoryName` (category), `totalScore` (rating), `reviewsCount`, `url` (source_url), `placeId`, `permanentlyClosed`. Keep the rest in `attributes`.

## Google Search: `lofomachines/google-serp-scraper`

One query = one search phrase x one country and language, with a max number of results. Typical input (check the names in the input schema):

```json
{
  "queries": ["site:myshopify.com \"robe\" \"livraison offerte\""],
  "country": "fr",
  "language": "fr",
  "maxResults": 100
}
```

Useful search operators, by business:

- Online stores on a platform: `site:myshopify.com "<product word>"`, or a phrase the platform shows (`"Powered by Shopify"`).
- B2B companies by use case: `"<job title>" "<city>" inurl:careers` or `"<tool name>" "case study"`.
- Agencies and freelancers: `"<service>" agency "<city>" -jobs -indeed`.
- Niche directories as seeds: `"<category>" directory "<region>"`: run once, then import the directory listing as a CSV instead of scraping it page by page.

Fields used from each organic result: `url` (domain and source_url), `title` (name, cleaned of the page title suffix), `description` (kept in `attributes`). A result is a page, not a company: the domain is the lead.

## Website analysis: `api_harbor/website-intelligence`

Not a source: it fills ICP fields on leads that have a domain (CMS, store platform, analytics and ads tags, booking or checkout widget, contact page, emails shown, social links). Input: the list of website URLs (check the field name in the input schema), in batches of up to 100.

Run it only on leads where an ICP criterion checks one of these fields with a weight, never on a lead checked in the last 30 days (`website_checked_on`), never on an excluded lead. Store the returned fields in `lead.attributes`; `lead-scoring` reads them.

## Cost in the dry run

`estimated cost = sum(max results per query) x price per result + start fee x number of runs`

State the price used and where it comes from. If the estimate exceeds the cap, lower `max results` or drop the lowest-priority queries, and say what was cut.

## CSV import

Any list the user owns: a directory export, a trade-show list, a marketplace listing, a LinkedIn or job board export they made themselves. Map its columns to the `lead` fields, show the mapping, compute the key, then clean it like any other source with `source` = `csv`. One CSV = one `lead_query` with `source` = `csv`, so its yield is tracked too.
