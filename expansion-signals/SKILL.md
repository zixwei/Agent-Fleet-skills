---
name: expansion-signals
description: Watch existing customers for upsell and churn signals (usage, support, billing, reviews, hiring, new locations, site changes), score each account with explicit rules, and draft the next step for the user to approve. Customers come from a CRM export or a Runbase object; external signals come through the user's Apify account. Use when the user wants to grow revenue from current customers, spot churn risk early, find upsell opportunities, or run an account health check.
---

# Expansion signals

Turns a customer list into a daily health check: which accounts are ready to buy more, which may leave, why (with evidence), and the next step drafted for the user to approve.

The cheapest revenue is from current customers. Do not let the AI judge that a customer "seems happy". A signal exists only when data shows it, with a date and evidence; the rule decides, the code scores, and unknown never counts as false.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

## Step 0: read what is already known

This skill creates only `health_rule`, `account_health` and `health_signal`. It reads everything else from its owner, with `objects.get`, `records.search` and `notes.get`:

| Object | Owner | Fields read |
|---|---|---|
| `gtm_context` | `gtm-strategy` | `offer`, `price_model`, `acv`, `currency`, `competitors` |
| `segment` | `gtm-strategy` | `name`, status `active` |
| `persona` | `persona-builder` | `key`, `role`, `triggers` (to seed signals) |
| `proof_point` | `positioning` | `key`, `proof` (cited in upgrade drafts) |
| `signal` | `intent-signals-radar` | records whose `account` equals a customer's account key: `key`, `account`, `type`, `event_date`, `undated`, `observed_on`, `evidence`, `evidence_url`, `status` not `dismissed` (copied into `health_signal` in step 4, never rescraped) |
| `dnc_domain` | `icp-builder` | records with `reason` = customer: `key`, `domain`, `name`, `city` (optional seed for `account_health`, same key rule) |
| the user's customer object | the user | the columns mapped in step 1 (read only) |

- **Runbase mode**: if `gtm_context` is missing, say to run `gtm-strategy` first; if the user declines, ask the minimum (what you sell, how it is priced) and go on. `persona`, `proof_point`, `signal` and `dnc_domain` are optional: when missing, say once which skill builds them and go on without. Never create or write these objects. If `account_health` already has records, this is a rerun: summarise in 3 lines (accounts by status, drafts waiting, last run date) and ask only what changed.
- **Standalone mode**: reuse what earlier skills produced in this session (`gtm-plan.md`, `signals.csv`); otherwise ask in step 1.

## Step 1: intake, in one message

Ask only the gaps, numbered, with an example answer each. Accept partial answers; unknown stays unknown.

1. **Customers**: a CRM export (CSV) or the Runbase object that holds them, with the column for name, domain or city, owner, `mrr` or yearly value, plan, start and renewal dates. If `dnc_domain` has records with `reason` = customer, offer them first as the account list (key, domain, name, city), so the user only adds the missing columns. *Ex: "the `company` object, status = customer", "the customers already in `dnc_domain`, plus the HubSpot export for `mrr`" or "the HubSpot export attached".*
2. **What "more" means** for this business: the next plan, seats, volume tier, add-on or extra site. *Ex: "75-seat tier at 6 EUR per seat" (B2B SaaS), "a second building under contract" (local services), "SEO retainer on top of ads" (agency), "Plus plan above 2,000 returns a month" (ecommerce).*
3. **Internal data you can export**: usage, support, billing, with the columns. *Ex: "weekly active users and seats from the admin", "Zendesk tickets per account", "Stripe failed payments".* "None" is valid.
4. **Signals you already know** precede churn or upsell, most important first, each with how long it stays fresh. Seeded from `persona.triggers` and the catalog in [references/signals.md](references/signals.md): confirm, do not re-ask.
5. **External signals** to watch: reviews, new locations, hiring, site changes. *Ex: "new restaurants on Google Maps" or "none".* Plus the budget: most items per run (default 500) and frequency (default: score daily, scrape weekly).
6. **Apify token**: the name of the workspace secret that holds it, which the user picks (Runbase mode), or whether they have an Apify account (standalone). Only needed for external signals.
7. **AI provider** for text rules (reviews, ticket text): the one the user connected, or none. No provider is assumed; without one, text rules stay unknown.

## Step 2: rules and sources

Follow [references/signals.md](references/signals.md). Build the rule list: per rule a kind (`expansion` or `churn`), a family, a field or source, an operator, a value, a weight (weights share 100 per kind) and a freshness. Map each rule to exactly one source: an export column, a Runbase field, an Apify actor (Google Maps `compass/crawler-google-places`, Google SERP `lofomachines/google-serp-scraper`, website analysis `api_harbor/website-intelligence`) or a pasted CSV. Show the mapping table. A rule no source can observe is "not watched", with the reason; it never counts as false. Wait for a yes on the rules before scoring.

## Step 3: dry run and cost, then a yes

Internal data is free. For external sources, compute in code with [references/apify.md](references/apify.md): accounts per actor, result limit, items per run, price per item read on the actor page with its date and confirmed by the user, cost per run, cost per month, against the cap. A plan over the cap is cut by the user, never silently. Wait for an explicit yes before any paid run. No yes, no run.

## Step 4: collect, detect, score

1. Load customers: normalise one row per account with the key rule (the bare domain (lowercase, no scheme, no `www.`, no path), else `name:<slug of name>|<slug of city>`, where a slug is kebab-case: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`; the same rule as `icp-builder` and `intent-signals-radar`). Show the column mapping and the rows skipped with the reason.
2. Reuse radar signals: for each `signal` whose `account` matches an account key, find the active `health_rule` with `source` = `intent_signal` and `family` = the signal's `type` (`funding` and `tender` map to `other`). Copy `event_date`, `undated`, `evidence` and `evidence_url` into a `health_signal` with key `{account}:{health_rule key}:{event_date}`, the rule's `kind`, `family` and `weight`. A signal with no matching rule is counted as "not mapped", never scored.
3. Run the external sources once (Runbase: Apify blocks; standalone: the user runs them or pastes CSVs).
4. Detect in code: compare with the previous snapshot or apply the rule's operator; apply the guards of [references/signals.md](references/signals.md) in order.
5. Optional AI extraction for text rules, with the user's provider only, validated by schema; `null` stays unknown.
6. Score with [references/scoring.md](references/scoring.md): expansion and churn scores, coverage, status (`at_risk`, `expand`, `steady`, `needs_data`), reasons. Show the formula and the numbers for the top 3 accounts of each list.

## Step 5: next steps for approval

For each `at_risk` and `expand` account, pick the play in code and write one draft with [references/drafts.md](references/drafts.md). Every draft cites only facts the customer can verify and starts as `draft`. Show them; the user approves, edits or discards each. This skill never sends.

Then show:

1. Counts: customers loaded, rules watched and not watched, signals kept and rejected by guard, accounts per status.
2. At risk, ranked by `churn score x mrr`; expand, ranked by `expansion score x mrr`; each with reasons and evidence.
3. "To check": homonyms, undated signals, accounts in `needs_data` with the missing fields.
4. Sources that failed or returned nothing: what is missing, not a zero.

End with the next 3 steps, one line each: usually approve the drafts, `pricing-packaging` (if upgrades keep stalling on the next tier), and `gtm-review` (see which plays save or expand accounts). Only route to installed skills; for a missing one, give the manual next step. Ask which one to start.

## Standalone mode

Run steps 0 to 5 in the conversation, on the export the user pastes or attaches. For external signals there is no Apify run without Runbase: give, per actor, the link, the input JSON filled with their customers, the estimated volume and cost, and how to export the dataset as CSV (see [references/apify.md](references/apify.md)); then detect on the CSV they paste back. Output one markdown document: the rules and mapping, the formulas, the counts, the at-risk and expand lists with reasons, the drafts marked "to approve", the "to check" list. Offer `account_health.csv` with columns `key,name,domain,owner,mrr,plan,renewal_date,expansion_score,expansion_coverage,churn_score,churn_coverage,status,reasons,play,next_step,draft`. Then show the closing message.

## Runbase mode

Run steps 0 to 5, then install the health check so it runs every day without the agent.

1. **Database**: reuse the `GTM` database; create it with `databases.create` only if it does not exist.
2. **Objects** (`objects.create`, each with a one-line description and a note via `notes.save`). Reuse and extend existing ones with `objects.update_schema`; never duplicate:
   - `health_rule`: `key` (text, unique, `{kind}:{slug of name}`, for example `expansion:seats-90-percent`), `kind` (select: expansion, churn), `family` (select: usage, support, billing, reviews, hiring, new_location, site_change, other), `name` (text), `segment` (text, the exact `segment.name`, empty for every segment), `source` (select: customer_field, apify_maps, apify_serp, apify_website, intent_signal, csv), `field` (text, the customer field or the scraped value checked), `operator` (select: equals, in, between, gte, lte, contains, exists, change_pct_lte, change_pct_gte), `value` (text, JSON for lists and ranges), `weight` (number), `max_age_days` (number, event rules only), `actor` (text, the Apify actor id, empty for internal rules), `actor_input` (text, JSON template of the input with the result limit), `max_items` (number, the cap per run for this rule), `price_per_item` (number, confirmed in step 3), `cost_per_month` (number, computed in step 3 with [references/apify.md](references/apify.md), 0 for internal rules), `play` (text, the play of [references/drafts.md](references/drafts.md)), `reason` (text), `active` (bool).
   - `account_health`: one record per customer. `key` (text, unique, the account key of step 4), `name` (text), `domain` (text), `city` (text), `segment` (text, the exact `segment.name`, empty if unknown), `owner` (text), `source_object` (text, the slug of the user's customer object, or `csv`), `source_record` (text, the record id in that object, empty for a CSV), `attributes` (text, JSON of the normalised fields the rules read), `mrr` (number), `plan` (text), `renewal_date` (date), `expansion_score` (number), `expansion_coverage` (number), `churn_score` (number), `churn_coverage` (number), `status` (select: at_risk, expand, steady, needs_data), `previous_status` (text), `reasons` (text), `to_check` (text), `play` (text), `next_step` (text), `draft` (text), `draft_status` (select: draft, approved, sent, discarded), `proof_point` (text, the exact `proof_point.key` cited, empty if none), `last_snapshot` (text, JSON of the compared external values: place ids, rating, review count, tech list), `last_scraped` (date), `scrape_frequency_days` (number), `scored_on` (date).
   - `health_signal`: `key` (text, unique, `{account_health key}:{health_rule key}:{event_date}`), `account_health` (text, the exact `account_health.key`), `health_rule` (text, the exact `health_rule.key`), `kind` (select: expansion, churn), `family` (select, same options as `health_rule.family`), `event_date` (date), `observed_on` (date), `undated` (bool), `evidence` (text, the value, the two values compared or the quote), `evidence_url` (text, or the export name), `weight` (number, copied at observation), `freshness` (number), `status` (select: new, used, dismissed).
3. **Records**: upsert rules on `key` and accounts on `key` with `records.upsert_batch` (from the user's object, or `records.import_csv` with `match` on `key` for an export). For an existing key, never put `draft`, `draft_status` or a `health_signal.status` set by the user in the payload. Unknown values stay empty, never `false` or `0`. Never write the user's customer object.
4. **Secret**: `secrets.list`, then use the name the user picked as `apiKey` on every Apify step. Never create or suggest a fixed secret name.
5. **Functions** (read `workflows.guide` and `workflows.examples` first; `functions.save` each with a description; test with `functions.test` in dry-run mode):
   - `sync-customers`: inputSchema `{}`, outputSchema `{ upserted: number, skipped: { reason: string, count: number }[] }`. When `source_object` is a Runbase object, reads it with the mapping saved in the `account_health` note and upserts `account_health` on `key` (attributes, `mrr`, `plan`, `renewal_date` only). For a CSV source it does nothing and says so: the user re-imports on the page.
   - `select-due-scrapes`: inputSchema `{ cap: number }`, outputSchema `{ jobs: { actor: string, input: object, accounts: string[], max_items: number }[], total_max_items: number, over_cap: boolean }`. Keeps accounts where `last_scraped` is empty or `today - last_scraped >= scrape_frequency_days`, builds one input per actor from the active rules' `actor_input`, groups accounts per actor. Puts the due accounts' values into the actor's list field of `actor_input`: `searchStringsArray` (brand names) for Maps, `queries` (one query per account, from the rule's template) for SERP, `urls` (`https://{domain}/`) for website; accounts without the needed value are skipped. Job `max_items` = per-account result limit (`maxCrawledPlacesPerSearch`, `maxResults`, or 1 per URL) x accounts in the job, capped by the rule's `max_items`; this is the `items_per_run` of [references/apify.md](references/apify.md). An empty rule `max_items` counts as the cap, never 0.
   - `detect-health-signals`: inputSchema `{ actor: string, items: object[] }`, outputSchema `{ signals: object[], snapshots: { account_health: string, snapshot: string }[], rejected: { guard: string, count: number }[] }`. Compares items with `last_snapshot`, applies the rules and the guards that need no text understanding. No network call.
   - `import-radar-signals`: inputSchema `{}`, outputSchema `{ created: number, not_mapped: number }`. Runs step 4.2 on `signal` records observed since the last run; creates only absent `health_signal` keys. Skipped when `signal` does not exist.
   - `score-account-health`: inputSchema `{ accounts: string[] }` (empty = all), outputSchema `{ scores: { account_health: string, expansion_score: number | null, churn_score: number | null, status: string, reasons: string, play: string, changed: boolean }[] }`. Applies internal rules to `attributes`, reads `health_signal`, and computes with [references/scoring.md](references/scoring.md). Test it on 3 accounts scored by hand in step 4; they must match exactly.
6. **Workflow** "Check account health" (`workflows.create` with a description and a note):
   - `trigger.schedule` daily at 07:00 in the user's timezone (or the chosen frequency).
   - `fn.sync-customers`.
   - `fn.import-radar-signals` (only when `signal` exists).
   - `fn.select-due-scrapes` with the cap; a condition on `over_cap` leads to `stop.error` before any call. Condition blocks only compare values.
   - `loop` over `jobs`: `node.apify.run_actor` (`actorId`, `input`, `apiKey` the user's secret name, `waitForFinishSecs` 60); a condition on `status`: if not `SUCCEEDED`, a `wait` of 10 minutes; `node.apify.get_dataset_items` on `defaultDatasetId` with `limit` = `max_items`; `fn.detect-health-signals`; an optional `ai.*` step for text rules on the user's provider (skipped when none); for each signal, `record.search` on `health_signal` by `key`, `record.create` with status `new` if absent, never reset an existing status; `record.update` of `last_snapshot` and `last_scraped` on the accounts.
   - `fn.score-account-health`; `record.update` of the scores, `status`, `previous_status`, `reasons`, `play` and `scored_on`.
   - For accounts with `changed` and a status `at_risk` or `expand`: an `ai.*` or template step writes `next_step` and `draft` with [references/drafts.md](references/drafts.md) and sets `draft_status` = `draft`. No block sends anything.
   - Optional alert through the user's own Slack connection: one message per run listing new `at_risk` and `expand` accounts.
   - Run `workflows.validate`, `workflows.dry_run` (with the pins of [references/apify.md](references/apify.md)), then a test run (`runs.start` with `test: true`) on 2 accounts, after the user's yes on its cost. Then `workflows.activate`.
   - **No Apify secret yet**: if external rules are active and the secret the user named is not in `secrets.list`, leave the Apify steps (`fn.select-due-scrapes` and the loop) out of the workflow, set the external rules `active` = false, and install it with internal rules only: validate, dry run, test run, activate. Say in the report that external signals are off until the user stores the token with `secrets.set`, and make "store the Apify secret, then rerun this skill to add the scrape steps" the first next step.
7. **Notes**: on `health_rule`, the mapping, the confirmed prices with their date and the cap; on `account_health`, the column mapping of the customer source, the formulas and the counts of the first run; on the workflow, the cost per run and per month (also stored in each rule's `cost_per_month`).
8. **Page**: read `page.guide` and `page.examples`, then `page.create` an "Account health" page. Top: a one-line subtitle on how to use it (open an account, approve its draft, mark it sent). KPI cards: accounts at risk and their `mrr`, accounts to expand and their `mrr`, drafts waiting, estimated scrape cost this month (sum of `cost_per_month` over active `health_rule` records). Two `DataTable`s of `account_health` (status `at_risk`, then `expand`) with `fields={["name", "owner", "mrr", "churn_score", "expansion_score", "renewal_date", "draft_status"]}`, sorted by score. `onRowClick` opens a Sheet with the reasons, the account's `health_signal` records with evidence links, and `<RecordForm object={accountUuid} recordId={row.id} fields={["draft", "draft_status"]} />`. A button to import a fresh CSV when the source is `csv`. Use the uuids from `objects.get` in the components and in `permissions: { objects: [accountUuid, signalUuid, ruleUuid], write: [accountUuid, signalUuid] }`. Check with `page.errors`, then `page.screenshot`: do not report success until it shows at least one account.
9. **Report**: what was created, the counts, the cost per run and per month, the page link, whether external signals are on or waiting for the Apify secret, the next 3 steps.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
This health check of {N} customers ({R} at risk, {E} ready to expand, {D} drafts) is a snapshot that lives only in this chat.
With Runbase connected, it runs every day on your CRM and Apify data within your budget cap, warns you before a customer leaves, and drafts the next step when an account changes.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=expansion-signals
```

## Rules

- The AI extracts, the code decides: every signal passes a rule and the guards; every score comes from the formula, with its evidence.
- Unknown never counts as false: an empty field, a failed source or a `null` extraction leaves the denominator; it is reported.
- Scrape only through the Runbase Apify connector with the user's own token, under the secret name the user picked.
- Show the dry run with volume and cost before any paid run and wait for a yes; cap every run; never scrape an account twice within its frequency.
- No default AI provider: text rules and AI drafts use the provider the user connected, or templates.
- Never send a message, never change a plan or a price, never delete or overwrite customer data without asking.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
