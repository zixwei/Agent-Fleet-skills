# Sources: Apify actors, inputs and cost

Every scrape goes through the Runbase Apify connector: the blocks `node.apify.run_actor` and `node.apify.get_dataset_items`. No other scraper, no direct HTTP call to a website.

## The Apify token

The user stores their Apify API token as a workspace secret, under any name they choose (Settings > Credentials, or `secrets.set`). The skill never proposes or writes a fixed secret name. List the names with `secrets.list`, ask which one holds the Apify token, and write that name in the `apiKey` input of every Apify step. If none exists, ask the user to create one and to tell you its name. Never ask for the token value in the conversation.

## The three actors

| Actor | Use for | Signals it can show |
|---|---|---|
| `compass/crawler-google-places` | Places on Google Maps for a search and an area, with reviews | new location, review volume or rating change, reviews that mention the problem, closed or opened place |
| `lofomachines/google-serp-scraper` | Google results for a query | hiring (job posts), funding or press news, tenders, new pages indexed on a domain |
| `api_harbor/website-intelligence` | One website: tech, pages, contact, widgets | site change: tech added or removed, new careers, franchise or pricing page, booking or checkout widget added |

Before writing the input of an actor, get its live input schema with the MCP tool blocks.schema (`type: "node.apify.run_actor"`, `field: "input"`, `input: { actorId, apiKey }`), and fill only the fields it lists. blocks.schema needs the user's Apify secret to exist first (`secrets.list`; otherwise it refuses with "choose the API key secret of this step"). Without the secret, store `actor_input` with `"_unverified": true` noted in the watchlist note (not in the JSON sent to the actor), say so to the user, and validate it only through `workflows.validate` and `workflows.dry_run` once the secret exists. Never present guessed field names as verified: actors change their inputs. Always set the actor's own result limit field (for example a maximum number of places, results or pages) to the per-run cap.

### Query examples by business type

- **B2B SaaS** (shift scheduling for restaurant chains): SERP `"restaurant manager" jobs "{chain name}"` for hiring; Maps `"{chain name}"` in the country for new locations; website intelligence on the chain sites for a new careers page.
- **Local services** (commercial cleaning, Lyon): Maps `offices` and `medical practices` in Lyon with the newest reviews, for reviews that mention dirty premises; Maps for places opened in the area.
- **Agency** (paid ads for clinics): website intelligence on the watched clinics for a booking widget or ad pixel removed; SERP `"{clinic}" opening` for new sites.
- **Ecommerce tool** (returns software for Shopify brands): website intelligence for a platform migration or a new checkout app; SERP `"{brand}" raises` for funding.

## Volume and cost (dry run)

Never quote a price from memory. For each actor, read its current pricing on its Apify Store page (price per 1,000 results, per place, or per run, plus platform usage when the actor bills compute) and ask the user to confirm it. Then compute in code:

```
items_per_run   = sum over watchlist entries of the actor's result limit for that entry
cost_per_run    = items_per_run x price_per_item   (+ start fee per run when the actor has one)
cost_per_month  = cost_per_run x runs_per_month   (weekly = 4.3, daily = 30)
```

Show a table: source, entries, result limit per entry, items per run, price per item (with the date read), cost per run, cost per month, and the cap. Default cap: 500 items per run across all sources; the user can change it. A run whose `items_per_run` is above the cap is refused before any call, not truncated silently.

Wait for an explicit yes before the first paid run, and again when the volume or the price changes by more than 20 %.

## Never pay twice

- One watchlist entry is scraped at most once per run and never twice inside its `frequency_days`.
- An account already in `signal` with the same `score_signal` and the same `event_date` is not stored again (the `key` is unique).
- Website intelligence runs only on entries whose last check is older than `frequency_days`.

## Standalone mode: run it yourself

Without Runbase, give the user, per source:

1. The actor URL on apify.com (`https://apify.com/<actor id>`), and that they need their own Apify account.
2. The input JSON to paste in the actor's JSON input tab, built from the actor's Input tab fields, with the result limit set. Mark every value you could not confirm from the actor page as "check this field name in the Input tab".
3. The estimated volume and cost, computed as above.
4. How to export: the dataset as CSV, then paste it back here.

The user can also paste any CSV they already have (a job board export, a review export, a list of new businesses). Map its columns as in [qualifying.md](qualifying.md).
