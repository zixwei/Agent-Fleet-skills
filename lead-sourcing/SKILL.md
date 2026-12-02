---
name: lead-sourcing
description: Build lead lists that match the ICP from the sources that fit the business (Google Maps, Google Search, websites, CSV), deduplicated against existing leads and the do-not-contact list, with the yield of every query recorded so the user sees which sources pay off. Use when the user wants leads, prospects, a list of companies to contact, more pipeline, or after icp-builder.
---

# Lead sourcing

Turns the ICP into a list of companies to contact: picks the sources that fit this business, runs the searches, removes junk, duplicates and do-not-contact entries, and records what every query brought. Rerun, and only new companies are added.

Do not source by guesswork ("restaurants in France"). Every query comes from an ICP criterion or a segment, every lead says which query found it, and every query keeps its yield, so the user stops paying for searches that bring nothing new.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

## Step 0: read what is already known

Never re-ask what is known. Read only the fields present: a missing field (no `motion`, no `segment.description`) stays unknown, and is never asked again if another field already answers it. This skill creates only `lead` and `lead_query`. It reads everything else from the skill that owns it, with `objects.get` and `records.search`, and the notes with `notes.get`:

| Object | Owner | Fields read |
|---|---|---|
| `gtm_context` | `gtm-strategy` | `offer`, `motion`, `monthly_budget`, `currency` |
| `segment` | `gtm-strategy` | `name`, `description`, `priority`, status `active` |
| `icp` | `icp-builder` | `key`, `segment`, `status` `current`, `summary` |
| `icp_criterion` | `icp-builder` | `icp`, `category`, `field`, `operator`, `value`, `active` (to build queries and filters) |
| `dnc_domain` | `icp-builder` | `key`, `domain`, `name`, `city`, `reason` |
| `channel` | `channel-strategy` | `key`, `weekly_target` when it exists (the weekly volume to source) |

- **Runbase mode**: no `gtm_context` or active `segment`: stop and say to run `gtm-strategy`. No `current` icp for the segment: stop and say to run `icp-builder`. Never create these objects here. If the user declines, go on in the standalone mode for the missing part (ask the criteria in step 1, store nothing for them). No `dnc_domain` records: say once that customers and open deals will not be excluded, and ask for a list to paste or to run `icp-builder`. If `lead_query` already has records, this is a rerun: show the yield table of the existing queries (step 6) in a few lines and ask only what changed (new area, new query, pause a query).
- **Standalone mode**: if the user ran `icp-builder` in this session, reuse its `icp.md` and `dnc_domains.csv`. Otherwise ask the criteria in step 1.

## Step 1: intake, in one message

Ask only the gaps, numbered, with an example answer for each. Accept partial answers; unknown stays unknown.

1. **What a target company is**, in the words people search for. *Ex: "independent bakeries" (local services), "B2B SaaS companies hiring a RevOps manager" (B2B SaaS), "Shopify fashion stores" (ecommerce), "dental clinics with 3+ chairs" (agency selling to clinics).*
2. **Where**: cities, regions or countries, by priority. *Ex: "Lyon, then Grenoble and Saint-Etienne" or "France and Belgium".*
3. **How many leads** you want now, and per week after that. *Ex: "300 now, 50 per week".* Default: the `channel.weekly_target` when it exists.
4. **Budget cap** per run for paid scraping, in your currency. *Ex: "20 EUR per run, 60 per month".* Default: the equivalent of 10 USD per run in `gtm_context.currency` (ask the currency when it is unknown), nothing scheduled until you say yes.
5. **Lists you already have**: a CSV export, a directory, a trade-show list to import instead of or before scraping.
6. **Your Apify token** in Runbase mode: the name of the workspace secret that holds it (you choose the name). No Apify account: CSV import only, or the standalone mode.

## Step 2: pick the sources

Use [references/sources.md](references/sources.md). Score each candidate source for this segment, in code, and show the table:

`source score = coverage (0-3) + data quality (0-3) + cost (0-3)`, each with a one-line reason. Keep the top 1 or 2 with a score of 5 or more.

- Local businesses with a storefront (restaurants, trades, clinics, gyms): **Google Maps** first (`compass/crawler-google-places`).
- Companies found by what they publish (SaaS, agencies, online stores, niche directories): **Google Search** (`lofomachines/google-serp-scraper`), with search operators from the reference.
- **Website analysis** (`api_harbor/website-intelligence`) is not a source: it checks the websites of leads already found (CMS, store platform, booking widget, contact page) to fill the ICP fields. Run it only on leads where those fields carry weight.
- **CSV import** for any list the user already owns (directory export, trade-show list, marketplace listing).

Sources with no connector in Runbase (LinkedIn, job boards) are not scraped by this skill: say so and offer the CSV import of an export the user makes.

## Step 3: build the queries

One query = one source x one search x one location. Build them from the segment and the ICP criteria (an `industry in [...]` criterion gives one search per value; a `city` criterion gives the locations). Give each a key: `{segment slug}:{source}:{slug of search}|{slug of location}`, where every slug is kebab-case: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`. *Ex: `independent-bakeries:google_maps:boulangerie|lyon`, `shopify-fashion:google_serp:site-myshopify-com-robe|france`.*

Show the list of queries with their actor input (see the reference) and max results each. Start with a test wave of 2 or 3 queries before the full list.

## Step 4: dry run and cost, then a yes

Before any paid run, show:

- Queries in this wave, max results per query, the total max results.
- **Estimated cost** = `sum(max results) x price per result` + `start fee x queries`, using the actor's current price on its Apify page (ask the user to confirm it if you cannot read it); state the price used.
- Expected new leads, when past yields exist: `sum(max results x query yield)`, else "unknown until the test wave".
- The cap. If the estimate exceeds the cap, cut max results or queries until it fits, and say what was cut.

Wait for a yes. No yes, no run. Never rerun a query on the same day with the same input: the results are already there.

## Step 5: clean, dedupe, gate

Follow [references/cleaning.md](references/cleaning.md), in code:

1. **Normalise**: domain (lowercase, no scheme, no `www.`, no path), name, city, phone, category.
2. **Junk filter**: drop directories, marketplaces, social profiles and aggregators as domains (list in the reference), closed places, results with neither a domain nor a city. Count each reason.
3. **Lead key**: the bare domain (lowercase, no scheme, no `www.`, no path), else `name:<slug of name>|<slug of city>`, where a slug is kebab-case: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`; the same rule as `dnc_domain.key` and `lead_score.key`, so a key matches across skills exactly. *Ex: `boulangerie-martin.fr`, `name:cabinet-dr-martin|lyon`.*
4. **Dedupe**: merge duplicates within the run on the key; then compare with the existing `lead` records: a known key is a duplicate (update `last_seen_on`, never re-create it).
5. **Do-not-contact gate**: exact key match with `dnc_domain` = excluded, never stored as a lead, counted. Near match (same name slug, other city; or same domain root) = stored with status `to_check`.
6. **ICP filter**: apply only the criteria whose field the source returns (category, city, rating, reviews count); a criterion on an unknown field never excludes a lead.

## Step 6: yield per query

For every query run, in code:

- `results` = items returned; `junk`, `duplicates`, `dnc` = the counts of step 5; `new` = leads added.
- `yield` = `new / results` (null when `results` = 0); `cost_per_new` = `cost / new` (null when `new` = 0).
- **Verdict**, first rule that applies, in this order: 1. `pause` when yield < 0.05 on this run and the previous one (the query is exhausted); 2. `widen` when results < 50 % of max results (the area or search is too narrow); 3. `keep` when yield >= 0.2; 4. `watch` otherwise. *Ex: 4 results of 10 with yield 0.4 is `widen`, not `keep`.*

Show the table: query, results, junk, duplicates, dnc, new, yield, cost per new, verdict. Then the 10 first new leads.

## Step 7: hand off

End with the next 3 steps, in order, one line each: usually `lead-scoring` (rank the new leads against the ICP and pick an angle), `hook-and-sequence` (write the first touch for the top tier), and the next query wave (widen or pause queries by verdict). Only route to installed skills; for a missing one, give the manual next step. Ask which one to start.

## Standalone mode

Run steps 0 to 7 in the conversation. There is no Apify run without Runbase: for each query, give the exact actor and input JSON from [references/sources.md](references/sources.md), and how to run it on apify.com (open the actor, paste the JSON in the Input tab, Start, then export the dataset as CSV), with the dry run of step 4. Or accept a CSV the user pastes or exports from any tool. Then clean, dedupe and gate the CSV (steps 5 and 6) and output one markdown document: the sources table, the queries, the yield table, the counts by reason, and `leads.csv` with columns `key,name,domain,city,country,phone,category,rating,reviews_count,segment,source,lead_query,source_url,status`. Then show the closing message.

## Runbase mode

Run steps 0 to 7, then store the leads and queries so the sourcing keeps running.

1. **Database**: reuse the `GTM` database; create it with `databases.create` only if it does not exist.
2. **Connection**: the user stores the Apify token with `secrets.set` under a name they pick, or picks an existing secret listed by `secrets.list`. Pass that name as `apiKey` in every Apify step; never assume a fixed name.
3. **Objects** (`objects.create`, each with a one-line description and a note via `notes.save`). Reuse and extend existing ones with `objects.update_schema`; never duplicate:
   - `lead_query`: one record per query. Fields: `key` (text, unique, from step 3), `segment` (text, the exact `segment.name`), `source` (select: google_maps, google_serp, csv), `actor` (text, the Apify actor id, empty for csv), `search` (text), `location` (text), `input` (text, the actor input JSON, shown to the user only: the workflow never passes it as is), `max_results` (number), `price_per_result` (number, the actor price used in step 4, in `gtm_context.currency`), `start_fee` (number, per run), `run_cap` (number, the budget cap per run from step 1, same value on every query), `status` (select: active, paused), `schedule` (select: manual, weekly, monthly), `last_run_on` (date), `last_run_id` (text, the Apify run id), `ingested_run_id` (text, the last run id whose dataset was ingested), `runs` (number), `results` (number), `junk` (number), `duplicates` (number), `dnc` (number), `new` (number), `yield` (number), `cost` (number), `cost_per_new` (number), `verdict` (select: keep, widen, watch, pause). Counts are those of the last run; the totals per run go in the note.
   - `lead`: one record per company. Fields: `key` (text, unique, the lead key of step 5), `name` (text), `domain` (text), `city` (text), `country` (text), `address` (text), `phone` (text), `category` (text), `rating` (number), `reviews_count` (number), `segment` (text, the exact `segment.name`), `source` (select: google_maps, google_serp, csv, paste), `lead_query` (text, the `lead_query.key` that first found it, empty for a paste), `source_url` (text), `attributes` (text, JSON of the other fields returned, website analysis included), `website_checked_on` (date), `first_seen_on` (date), `last_seen_on` (date), `status` (select: new, to_check, excluded).
4. **Records**: upsert with `records.upsert_batch`, matching on `key` for both objects. Never overwrite a field the user edited with an empty value: omit absent fields from the upsert data (a Maps item without phone or address sends no `phone` or `address` key), so they stay null, never `''`; never change `status` once the user moved it. Import a CSV with `records.import_csv` matching on `key` (compute the key column first).
5. **Function**: read `workflows.guide` and `workflows.examples`, then `functions.save` an `ingest-leads` function (function names are kebab-case). inputSchema: `{ query: string, items: object[], cost?: number }`. outputSchema: `{ results, junk, duplicates, dnc, new: number, yield: number | null, verdict: string }`. It runs steps 5 and 6 with the rules of the references: normalise, filter junk, build keys, dedupe against `lead`, gate against `dnc_domain`, upsert the new leads (absent fields omitted, never sent as empty strings), and update the `lead_query` counts and verdict. It throws an error (never returns `{ ok: false }`) when the query key does not exist. Test it with `functions.test` in dry-run mode on 10 items whose counts you computed in step 5; they must match exactly.
6. **Workflows** (`workflows.create`, each with a description and a note):
   - **Run lead queries**: manual trigger (and a schedule only if the user said yes to it, with the monthly cost estimate). Reads active `lead_query` records due by `schedule`, then a condition step before the loop checks the cap: `sum(max_results x price_per_result) + start_fee x queries` over the due queries, against the smallest `run_cap` among them (all read from those `lead_query` records); over the cap, it stops and runs nothing. Then, for each query, `node.apify.run_actor` with `actorId`, `input`, `apiKey` (the secret name picked in step 2), `waitForFinishSecs: 60`; stores `last_run_id`. `input` must be an object, not the `input` text field: read the schema of `node.apify.run_actor` with the blocks schema tool (and the actor input fields its `schemas` lists), then build the object from `search`, `location` and `max_results` with the field names of [references/sources.md](references/sources.md). A templated JSON string passes `dry_run` but fails at run time.
   - **Collect query results**: a schedule every 15 minutes, because Apify has no webhook trigger in Runbase and a long run outlives the 60 s wait. It reads `lead_query` records where `last_run_id` is not empty and differs from `ingested_run_id`, then `node.apify.get_dataset_items` on the run's `defaultDatasetId` (limit 1000, page with `offset`), then `fn.ingest-leads`, then sets `ingested_run_id` = `last_run_id` only after the function succeeds. A run still `RUNNING` is read on the next pass; an ingested run is never read twice.
   - **Check new lead websites** (optional, only if website fields carry ICP weight and the user said yes): on `lead` created with a `domain`, batches `node.apify.run_actor` on `api_harbor/website-intelligence`, skipping leads with `website_checked_on` in the last 30 days, under the same cap.
   - Read the Apify node inputs in the nodes reference or `workflows.guide` first. Run `workflows.validate`, then `workflows.dry_run`, then `workflows.activate`.
7. **Notes**: on `lead_query`, the source scores, the price used, the cap, and the yield of each run; on `lead`, the junk list, the key rule and the counts by reason.
8. **Link the context**: never write `gtm_plan` (owned by `gtm-strategy`). If it has an item whose `skill` is `lead-sourcing`, name it in the report with the new leads count, and say that `gtm-strategy` or the user moves it to `in_progress`.
9. **Page**: read `page.guide` and `page.examples`, then `page.create` a "Lead sources" page. Top: a one-line subtitle on how to use it (pause a query that stopped paying off, open a lead to check it). KPI cards: leads total, new this week, average yield, cost per new lead. A `DataTable` of `lead_query` with `fields={["key", "results", "new", "yield", "cost_per_new", "verdict", "status"]}`, whose `onRowClick` opens a Sheet with `<RecordForm object={queryUuid} recordId={row.id} fields={["status", "schedule", "max_results"]} />`. A `DataTable` of `lead` filtered on status `new` and `to_check` and on `segment` in the segments sourced and `lead_query` not empty, so it shows only the leads of this skill (not pasted leads). Leads open read-only. Reference objects by the uuid from `objects.get`, in the components and in the page permissions: `permissions.objects` and `permissions.write` are arrays of the same uuids, e.g. `{ objects: [queryUuid, leadUuid], write: [queryUuid] }`. Slugs in the permissions with uuids in a `DataTable` render "object not allowed: <uuid>". Check with `page.errors`, then `page.screenshot`: do not report success until it shows at least one query row.
10. **Report**: what was created, the yield table, the cost spent, the page link, the next 3 steps.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
These {N} leads (from {Q} queries, {D} duplicates removed) live only in this session. Next run starts from zero.
With Runbase connected, your queries rerun on schedule, only new leads are added, and you see which sources pay off.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=lead-sourcing
```

## Rules

- Scraping goes only through the Runbase Apify connector with the user's own token, named by the user. No other scraper, no default provider.
- Show the dry run, the cost and the cap before any paid run, and wait for a yes. Never pay twice for the same query input on the same day or the same website within 30 days.
- The code decides: keys, junk, dedupe, gate, yield and verdicts follow the formulas above, with counts. Unknown never counts as false: a lead is never excluded on a field the source did not return.
- Never store a `dnc_domain` exact match as a lead. Never edit `dnc_domain`, `icp` or `icp_criterion` here.
- Never contact a lead, never delete or overwrite data without asking.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
