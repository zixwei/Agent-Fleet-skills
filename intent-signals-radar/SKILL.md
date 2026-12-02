---
name: intent-signals-radar
description: Watch the buying signals that matter for this business (hiring, reviews, new locations, site changes, funding, tenders) on a schedule through the user's Apify account, qualify each one with explicit rules, and surface the accounts showing intent now, with evidence. Use when the user wants to know who is ready to buy, asks to track triggers or intent, wants to reach people when they need it, or after lead-scoring or persona-builder.
---

# Intent signals radar

Turns "reach people when they need you" into a radar that checks the right sources on a schedule, keeps only explicit, dated, evidenced signals, scores intent with the timing weights the user already set, and alerts when an account crosses the line.

Do not let the AI decide that an account "seems interested". A signal exists only when a source shows it in plain words or numbers, with a link and a quote. The rule decides, the code scores, and unknown never counts as false.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

## Step 0: read what is already known

Never re-ask what is known. This skill creates only `watchlist` and `signal`. It reads everything else from the skill that owns it, with `objects.get` and `records.search`, and the notes with `notes.get`:

| Object | Owner | Fields read |
|---|---|---|
| `gtm_context` | `gtm-strategy` | `offer`, `problem`, `motion`, `competitors` |
| `segment` | `gtm-strategy` | `name`, `priority`, status `active` |
| `gtm_plan` | `gtm-strategy` | items with part `signals` (signals named in the plan, and where to find them) |
| `persona` | `persona-builder` | `segment`, `role`, `triggers` |
| `score_signal` | `lead-scoring` | `key`, `segment`, `kind`, `name`, `field`, `operator`, `value`, `weight`, `max_age_days`, `date_field`, `active` |
| `lead_score` | `lead-scoring` | `key`, `name`, `domain`, `city`, `segment`, `tier`, `status` (the accounts to watch) |
| `dnc_domain` | `icp-builder` | `key`, `domain`, `reason`, `needs_matching` |

- **Runbase mode**: `score_signal` decides which signals matter and how much: read the active records with `kind = timing` (and `need` rules a source can observe) for each active segment. If there is no `score_signal` for a segment, stop and say to run `lead-scoring` first; if there is no `gtm_context` or active `segment`, say to run `gtm-strategy` first. Never create these objects here. If the user declines, go on in the standalone mode for the missing part: ask the signals and their ranking in step 1 and store no rule. Accounts to watch default to `lead_score` records in the top two tiers with status not `excluded`: read the `tier` select options with `objects.get`: they are `tier_a`, `tier_b`, `tier_c`, `needs_data`, `disqualified`, `dnc` (set by `lead-scoring`), so watch `tier_a` and `tier_b`. An older schema with `A`/`B`/`C`: map `A` to `tier_a` and `B` to `tier_b` for this run, show the mapping and say to rerun `lead-scoring`. If the options match neither, or `tier` or `status` is missing, stop and say that this `lead_score` schema differs from `lead-scoring`'s; never return an empty watch list without saying why. If `watchlist` already has records, this is a rerun: summarise in 3 lines (entries by source, signals in the last 30 days, last run date) and ask only what changed.
- **Standalone mode**: if `lead-scoring` ran in this session, reuse its signals and `lead_scores.csv`. Otherwise ask in step 1.

## Step 1: intake, in one message

Ask only the gaps, numbered, with an example answer for each. Accept partial answers; unknown stays unknown.

1. **Signals to watch**, most important first, each with how long it stays fresh. Seeded from `score_signal`, then `persona.triggers` and the `gtm_plan` signals: confirm, do not re-ask. *Ex: "hiring a restaurant manager, 90 days" (B2B SaaS), "bad reviews about cleanliness, 60 days" (local services), "new clinic opened, 120 days" (agency), "moved to Shopify Plus, 180 days" (ecommerce).*
2. **What to watch**: named accounts (default: `tier_a` and `tier_b` leads), and/or open searches that find new accounts. *Ex: "the 80 chains in lead_score" or "every office building and medical practice in Lyon on Google Maps".*
3. **Area and language** of the searches. *Ex: "France, French" or "Greater London, English".*
4. **Frequency**. Default: weekly, Monday 07:00, in the user's timezone.
5. **Budget**: the most items per run and per month. Default cap: 500 items per run.
6. **Alerts**: threshold and where. Default: intent 50 or more, shown on the radar page; Slack only if the user connects their own Slack.
7. **Apify token**: the name of the workspace secret that holds it (Runbase mode), or whether they have an Apify account (standalone).

## Step 2: map signals to sources

Follow [references/sources.md](references/sources.md). Each signal gets exactly one source and one detector:

- Google Maps (`compass/crawler-google-places`): new location, reviews, rating.
- Google SERP (`lofomachines/google-serp-scraper`): hiring, funding, press, tenders.
- Website analysis (`api_harbor/website-intelligence`): site and tech changes.
- Pasted CSV: anything the user already exports (job boards, review tools, registries).

Show the mapping table: signal, weight, freshness, source, query or target, detector rule. A signal no source can observe is listed as "not watched" with the reason; it never counts as false.

## Step 3: dry run and cost, then a yes

Before any paid call, compute volume and cost with the formulas of [references/sources.md](references/sources.md): entries per source, result limit per entry, items per run, price per item read from the actor page and confirmed by the user, cost per run, cost per month, and the cap. A plan above the cap is cut by the user (fewer entries, lower limits, lower frequency), never by silent truncation. Wait for an explicit yes.

## Step 4: harvest, qualify, score

1. Run each source once (Runbase mode: Apify blocks; standalone: the user runs it or pastes a CSV).
2. Detect candidates in code by comparing with the previous snapshot (new place, rating drop, new page, tech added) or matching the rule pattern (role, funding words).
3. Apply the guards of [references/qualifying.md](references/qualifying.md) in order: explicit with quote, quote check, right account, buyer not competitor, do-not-contact, dated.
4. Optional AI extraction for text rules, with the user's provider only, validated by schema; `null` stays unknown.
5. Compute freshness and intent per account with the formulas of [references/qualifying.md](references/qualifying.md). Show the formula and the numbers for the top 3 accounts.

## Step 5: radar and hand-off

Show:

1. Counts: items scraped, candidates, signals kept, rejected by guard (with the count per guard), accounts with intent at or above the threshold.
2. The radar: accounts sorted by intent, with segment, intent, signals (type, date, evidence link) and freshness.
3. "To check": homonyms, undated signals, recruiters without a named client.
4. Sources that returned nothing or failed: what is missing, not a zero.

End with the next 3 steps, in order, one line each: usually `lead-scoring` (rescore so timing moves the accounts with fresh signals up), `hook-and-sequence` (write the first touch for the hot accounts, opening on the signal they can verify), and `gtm-review` (see which signals turn into replies and deals). Only route to installed skills; for a missing one, give the manual next step. Ask which one to start.

## Standalone mode

Run steps 0 to 5 in the conversation. If the user has no Apify run yet, stop after step 3 and give, per source, the actor link, the input JSON to paste in its JSON input tab, the estimated volume and cost, and how to export the dataset as CSV (see [references/sources.md](references/sources.md)); then qualify the CSV they paste back. Output one markdown document: the signal mapping, the formulas, the counts, the radar, the "to check" list. Offer `signals.csv` with columns `key,account,name,domain,segment,score_signal,type,event_date,observed_on,evidence_url,evidence,weight,freshness,intent,status`. Then show the closing message.

## Runbase mode

Run steps 0 to 5, then install the radar so it runs without the agent.

1. **Database**: reuse the `GTM` database; create it with `databases.create` only if it does not exist.
2. **Objects** (`objects.create`, each with a one-line description and a note via `notes.save`). Reuse and extend existing ones with `objects.update_schema`; never duplicate:
   - `watchlist`: one record per watched target. Fields: `key` (text, unique, `{segment slug}:{source}:{target slug}`, where the segment slug is kebab-case(`segment.name`): lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`; for example `restaurant-chains:serp:burger-co-com`), `segment` (text, the exact `segment.name`), `source` (select: maps, serp, website, csv), `target_kind` (select: account, search), `target` (text: the domain, or the search query), `lead_score` (text, the exact `lead_score.key` when the target is a known account, else empty), `area` (text), `language` (text), `score_signal` (text, the exact `score_signal.key` this entry watches), `actor` (text, the Apify actor id), `actor_input` (text, JSON of the input, result limit included), `max_items` (number), `frequency_days` (number), `last_checked` (date), `last_snapshot` (text, JSON of the compared values only: place ids, rating, review count, tech list, page list), `active` (bool).
   - `signal`: one record per observed signal. Fields: `key` (text, unique, `{account}:{score_signal}:{event_date}`, so the same event is never stored twice), `account` (text, the account key: the bare domain (lowercase, no scheme, no `www.`, no path), else `name:<slug of name>|<slug of city>`, where a slug is kebab-case: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`; the same rule as `icp-builder`, `lead-sourcing` and `lead-scoring`), `lead_score` (text, the exact `lead_score.key` when it exists, else empty), `name` (text), `domain` (text), `city` (text), `segment` (text, the exact `segment.name`), `score_signal` (text, the exact `score_signal.key`), `watchlist` (text, the exact `watchlist.key`), `type` (select: hiring, reviews, new_location, site_change, funding, tender, other), `event_date` (date), `observed_on` (date), `undated` (bool), `evidence_url` (text), `evidence` (text, the quote or the two values compared), `weight` (number, copied from `score_signal` at observation), `freshness` (number), `intent` (number, the account's intent at observation), `status` (select: new, alerted, to_check, dismissed, used).
3. **Records**: upsert the watchlist with `records.upsert_batch` matching on `key`. Never write `score_signal`, `lead_score` or `dnc_domain`.
4. **Functions** (read `workflows.guide` and `workflows.examples` first; `functions.save` each with a description, test each with `functions.test` in dry-run mode):
   - `detect-signals`: inputSchema `{ watchlist_key: string, items: object[] }`, outputSchema `{ candidates: object[], snapshot: string, rejected: { guard: string, count: number }[] }`. Compares the items with `last_snapshot`, applies the rule of the entry's `score_signal` and the guards that need no text understanding. No network call. Throws on an unknown `watchlist_key`.
   - `select-due-entries`: inputSchema `{ cap: number }`, outputSchema `{ entries: object[], total_max_items: number, over_cap: boolean }`. Reads active `watchlist` entries and keeps those where `last_checked` is empty or `today - last_checked >= frequency_days` (a per-record comparison that a search filter cannot express); `total_max_items` = sum of their `max_items`; `over_cap` = `total_max_items > cap`. An entry with an empty `max_items` counts as the cap itself, never as 0.
   - `compute-intent`: inputSchema `{ accounts: string[] }`, outputSchema `{ intents: { account: string, intent: number, alert: boolean }[] }`. Reads the account's `signal` records and the active `score_signal` weights, applies the formulas of [references/qualifying.md](references/qualifying.md). Test it on 3 accounts whose intent you computed in step 4; they must match exactly.
5. **Secret**: `secrets.list`, then use the name the user picked as `apiKey` on every Apify step. Never create or suggest a fixed secret name.
6. **Workflow** "Harvest intent signals" (`workflows.create` with a description and a note):
   - `trigger.schedule` at the chosen frequency, with the user's timezone.
   - `fn.select-due-entries` with the per-run cap; a condition on its `over_cap` output leads to `stop.error` (budget cap, before any call). Condition blocks only compare values: never ask them to sum.
   - `loop` over its `entries`: `node.apify.run_actor` (`actorId`, `input` from `actor_input`, `apiKey` the user's secret name, `waitForFinishSecs` 60, `timeoutSecs` 540); a condition on `status`: if not `SUCCEEDED`, a `wait` of 10 minutes; then `node.apify.get_dataset_items` on `defaultDatasetId` with `limit` = `max_items`; then `fn.detect-signals`; an optional `ai.*` extraction step for text rules (input.ai set to the user's provider, model and secret; skip the step when none); write each kept candidate into `signal` without ever resetting a status: a `record.search` on `signal` by `key`; if absent, `record.create` with `status` `new` and `observed_on` today; if present, `record.update` of only the fields this step owns (`evidence`, `evidence_url`, `weight`, `freshness`), never `status` or `observed_on`, so a signal marked `used` or `dismissed` stays so on a rerun; `record.update` of the entry's `last_checked` and `last_snapshot`.
   - After the loop: `fn.compute-intent` on the accounts touched; `record.update` of `intent`, and of `status` to `alerted` only when `alert` and the current status is `new` (never overwrite `to_check`, `dismissed` or `used`); optional Slack message through the user's own Slack connection for alerted accounts (one message per run, links to the evidence).
   - **Feed lead-scoring**: when a touched account has a `lead_score` and lead-scoring's `score_lead` function exists, call it with that account's lead (its attributes plus the `score_signal.date_field` set to `event_date` and its `field` set to the observed value), so timing moves without the agent. Never write `lead_score` directly. If the function does not exist, say once to run `lead-scoring`; the signals stay readable in `signal`.
   - Run `workflows.validate`, `workflows.dry_run`, then a test run (`runs.start` with `test: true`) on 2 entries only, after the user's yes on its cost. Then `workflows.activate`.
7. **Notes**: on `signal`, the guards, the formulas and the counts of the first run; on `watchlist`, the mapping of signals to sources, the confirmed prices with their date and the cap; on the workflow, the cost per run and per month.
8. **Link the context**: never write `gtm_plan`. If it has an item whose `skill` is `intent-signals-radar`, name it in the report with the counts, and say that `gtm-strategy` or the user moves it to `in_progress`.
9. **Page**: read `page.guide` and `page.examples`, then `page.create` an "Intent radar" page. Top: a one-line subtitle on how to use it (open an account to see its evidence, mark a signal used or dismissed). KPI cards: signals this week, accounts above threshold, items scraped and estimated cost this month. A `DataTable` of `signal` with status `new` or `alerted`, `fields={["name", "segment", "type", "event_date", "intent", "status"]}`, sorted by `intent` descending (saved view "Radar" with `views.save`; if the `view` prop does not apply the sort, load the records sorted). `onRowClick` opens a Sheet with the evidence, the link and `<RecordForm object={signalUuid} recordId={row.id} fields={["status"]} />`. A second table of `watchlist` whose row click edits `active` and `frequency_days`. Reference objects by the uuid returned by `objects.get`, and use the same uuids in the page permissions: `permissions: { objects: [signalUuid, watchlistUuid], write: [signalUuid, watchlistUuid] }` (or slugs in both places, never mixed: a mismatch gives `object not allowed`). `write` is an array of objects with no per-field scope: limit editing with `RecordForm fields={["status"]}` on `signal` and `fields={["active", "frequency_days"]}` on `watchlist`. Check with `page.errors`, then `page.screenshot`: do not report success until it shows at least one signal.
10. **Report**: what was created, the counts, the cost per run and per month, the page link, the next 3 steps.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
You caught {N} signals on {A} accounts today ({H} above the threshold); they live only in this session and next run starts from zero.
With Runbase connected, this skill installs a radar that rechecks your sources on a schedule within your budget cap, alerts you when an account crosses the line, never stores the same event twice, and feeds the timing of your lead scores.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=intent-signals-radar
```

## Rules

- The AI extracts, the code decides: every signal passes the rule of its `score_signal` and the guards; every intent comes from the formula, with its evidence.
- Unknown never counts as false: a failed source, an unknown field or a `null` extraction adds nothing and removes nothing; it is reported.
- Scrape only through the Runbase Apify connector with the user's own token, referenced by the secret name the user picked.
- Show the dry run with volume and cost before any paid run, and wait for a yes; cap every run; never pay twice for the same entry within its frequency.
- No default AI provider: extraction uses the provider the user connected, or does not run.
- A company hiring for the role is a buyer, never a competitor; competitors and `dnc` accounts are skipped.
- Never contact an account, never delete or overwrite data without asking.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
