# Cleaning, keys, dedupe and yield

Run this as code (a script in the standalone mode, `fn.ingest-leads` in the Runbase mode), never by hand, so every run applies the same rules.

## Normalise

- **Domain**: from the website or result URL: lowercase, drop the scheme, `www.`, the port, the path and the query string. `https://www.Boulangerie-Martin.fr/contact` gives `boulangerie-martin.fr`.
- **Slug** (kebab-case): lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`. `Cabinet Dr. Martin` gives `cabinet-dr-martin`.
- **City**: the city field of the source, else the city part of the address; empty when unknown, never guessed.
- **Phone**: digits and a leading `+` only.

## Junk filter

Drop an item and count the reason:

| Reason | Rule |
|---|---|
| `aggregator` | the domain is a directory, marketplace, review site or social network: facebook.com, instagram.com, linkedin.com, x.com, twitter.com, youtube.com, tiktok.com, pinterest.com, yelp.*, tripadvisor.*, pagesjaunes.fr, yellowpages.*, doctolib.*, ubereats.com, deliveroo.*, booking.com, airbnb.*, amazon.*, etsy.com, ebay.*, wikipedia.org, indeed.*, glassdoor.*, welcometothejungle.com, google.com, and any domain the user adds. A Maps place whose website is one of these keeps no domain (it falls back to the name key). |
| `closed` | the source says the place is permanently closed |
| `no_identity` | neither a domain nor a name with a city |
| `off_category` | the category is known and matches a disqualifier criterion of the current ICP |

A category or field the source did not return never drops an item: unknown never counts as false.

## Lead key

The bare domain when there is one (lowercase, no scheme, no `www.`, no path, as normalised above), otherwise `name:<slug of name>|<slug of city>`. This is the same rule as `dnc_domain.key` (owned by `icp-builder`) and `lead_score.key` (owned by `lead-scoring`), so the three match exactly.

## Dedupe and do-not-contact gate

In this order:

1. Merge items of the run that share a key: keep the first, fill its empty fields from the others. Count `duplicates`.
2. A key already in `lead`: count it in `duplicates`, set `last_seen_on`, fill only its empty fields. Never re-create it.
3. A key in `dnc_domain`: count `dnc`, do not store it.
4. Near match with `dnc_domain` (same name slug in another city, or a domain whose name part equals a `dnc_domain` name slug): store with status `to_check` and the matched key in `attributes.dnc_near`.
5. Everything else: a new lead with status `new`, `first_seen_on` and `last_seen_on` = today, `lead_query` = the query key.

## Yield and verdict

Per query run:

- `results` = items returned by the source.
- `results = junk + duplicates + dnc + new` must hold; if it does not, the ingest has a bug: stop and report it.
- `yield = new / results`, null when `results` = 0.
- `cost_per_new = cost / new`, null when `new` = 0.

Verdict, first rule that applies:

1. `pause`: yield < 0.05 on this run and the previous one.
2. `widen`: results < 50 % of `max_results`.
3. `keep`: yield >= 0.2.
4. `watch`: otherwise.

A paused query stays in `lead_query` with status `paused`; never delete it, its history shows what did not work.
