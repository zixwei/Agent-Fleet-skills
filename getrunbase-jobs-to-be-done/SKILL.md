---
name: jobs-to-be-done
description: Extract the jobs customers hire the product for (job statements, the four forces push, pull, anxiety and habit, and the triggering moments) from call transcripts, interviews and reviews, scored by evidence. Use when the user wants the real buying reasons behind the features, shares interviews, calls or reviews to analyse, prepares personas or messaging, or asks why customers switch.
---

# Jobs to be done

Turns raw customer words (calls, interviews, reviews) into the jobs people hire the product for: what progress they want, what pushed them off the old way, what pulled them to this one, what almost stopped them, and the moment it all tipped. Personas, messaging and signals read these jobs so they speak to the real reason people buy, not to the feature list.

Do not write generic jobs ("save time", "grow the business"). Every job names a situation, a motivation and an outcome from this business's customers, with the quotes and sources behind it.

## Step 1: read the context

Call `workspace.describe` to pick the mode (Runbase mode if it answers; otherwise standalone, said in one line).

This skill creates only `job` and `job_force`. It reads everything else from the skill that owns it, with `objects.get` and `records.search`, and the notes with `notes.get`:

| Object | Owner | Fields read |
|---|---|---|
| `gtm_context` | `gtm-strategy` | `offer`, `problem`, `buying_mode`, `competitors`, and the unknowns in its note |
| `segment` | `gtm-strategy` | `name`, `priority`, status `active` |
| `persona` | `persona-builder` | `key`, `segment`, `role`, status not `retired` (optional: to tag who holds each job) |

- **Runbase mode**: if `gtm_context` or an active `segment` is missing, stop and say so in one line: jobs hang off a segment that `gtm-strategy` creates, and this skill never creates segments. Offer to run `gtm-strategy` first; if the user declines, go on in the standalone mode (nothing is stored). `persona` is optional: without it, jobs are not tagged by persona. `gtm-strategy` keeps one `gtm_context` record; if there are several (a workspace shared across businesses), list their `company` values and ask which one, never pick silently. A rerun is scoped by segment: count `job` records where `segment` = the chosen `segment.name`. If there are some, summarise that segment's top 3 jobs in 3 lines and ask only which new sources to add; a segment with no `job` record gets the full intake.
- **Standalone mode**: read `gtm-plan.md` or `personas.md` if they are in the conversation or the folder. Reuse their segment names and persona keys.

Never re-ask what the context already says.

## Step 2: intake, in one message

Ask only the gaps, in a single numbered message, with an example answer for each. Accept partial answers; mark the rest unknown.

1. **Segment**: which segment to analyse (default: the top active `segment`). *Ex: "independent gyms" or "Shopify stores selling skincare".*
2. **Sources**: paste or attach call transcripts, interview notes, sales or support notes, reviews (yours or competitors'), churn survey answers. *Ex: "6 discovery call transcripts" or "our 120 Google reviews".* At least 3 distinct sources are needed; with fewer, say the output is a hypothesis list.
3. **Outcome of each source** if known: won, lost, churned, active customer, or prospect. *Ex: "calls 1 to 4 won, 5 lost to a spreadsheet".* Unknown is fine.
4. **What they used before**: the old way or competitor customers left, if known. *Ex: "Excel and WhatsApp" or "a local agency".*
5. **Review source** (Runbase mode only, optional): a public Google Maps listing (yours or a competitor's) whose reviews to pull with the user's own Apify token. *Ex: "our 3 clinics" or "the top 2 competitors in Bordeaux".* "No" is valid.

Interview guide for users who have no transcripts yet: [references/interview.md](references/interview.md).

### Pull reviews with Apify (optional, paid)

Only in Runbase mode, only if the user named listings in question 5. Apify is not an OAuth connection: the blocks take `apiKey`, the name of a workspace secret. List the names with `secrets.list`, ask which one holds the Apify token (never propose a fixed name, never ask for the value), and put that name in `apiKey`. No such secret: ask the user to create one, or to paste reviews instead. Follow [references/sources.md](references/sources.md):

1. Build the run: `node.apify.run_actor` (actorId `compass/google-maps-reviews-scraper`), input fields read from the MCP tool blocks.schema, the actor's own result cap set; then `node.apify.get_dataset_items` on `defaultDatasetId` in a later step.
2. Show the estimate: listings, max reviews per listing (default 100, 300 per run), the cost from the actor's current price. Run `workflows.validate` and `workflows.dry_run` (pin the run step's output, the dry run returns null).
3. Wait for a yes. Never pull a listing already pulled in the last 30 days (a `source_refs` starts with its `review-{place-slug}-` prefix), never pay twice for the same review.
4. Keep only reviews with text; store each as source ref `review-{place-slug}-{review-id}`.

## Step 3: extract (the AI extracts)

Use [references/forces.md](references/forces.md). The AI provider is the one the user chose and connected; there is no default. In standalone mode the agent itself reads the sources.

- Extract each statement as a line `{kind, text, quote, source_ref, outcome}` where `kind` is one of `situation`, `motivation`, `outcome`, `push`, `pull`, `anxiety`, `habit`, `trigger`, `alternative`. Keep the customer's exact words in `quote`; never paraphrase a quote.
- Validate every line against that schema; drop lines without a `quote` or `source_ref`. User statements count as source `user`.
- Never invent a quote, a number, a name or a moment. What no source says stays unknown.

## Step 4: build the jobs (the code decides)

Group the lines into 3 to 6 jobs. A job statement follows: **When** {situation}, **I want to** {motivation}, **so I can** {outcome}. It names no product and no feature.

Examples across business types:

- B2B SaaS (scheduling): "When a manager quits mid-season, I want to rebuild next week's rota in minutes, so I can open every site without overtime."
- Local services (plumber): "When water is leaking under the sink on a Sunday, I want someone I trust at my door within 2 hours, so I can stop the damage before it reaches the neighbours."
- Agency: "When the board asks why pipeline dropped, I want a report I can defend, so I can keep my budget next quarter."
- Ecommerce (skincare): "When my skin reacts to a new product, I want a routine a real person checked, so I can stop guessing and wasting money."

For each job, attach its forces (push, pull, anxiety, habit), its triggering moments, the alternatives it competes with, and the persona holding it (when `persona` exists).

### Evidence score

Score every job and every force with an explicit formula, the same scale as `persona-builder`:

- `sources` = number of distinct `source_ref` mentioning it (repeated lines from one source count once).
- `from_deal` = 1 if at least one source is a won, lost or churned deal, 0 if all known sources are prospects or reviews without a deal, unknown if any outcome is unknown and none is a deal.
- `evidence = min(sources, 3) + 2 x from_deal`, from 0 to 5. Unknown `from_deal` is never 0: `evidence` is the lower bound (`from_deal` = 0), `evidence_max` the upper bound (`from_deal` = 1).
- `confidence` from the lower bound: `proven` if >= 4, `likely` if 2 or 3, `hypothesis` if 0 or 1. Show it with the range: `likely 2-4`.

Rank jobs by `evidence`, then `sources`. A job is `primary` when it has the highest `evidence` of the segment (ties: most sources); there is one primary job per segment.

**Switch balance** per job, to see what wins deals and what loses them: progress is push + pull, resistance is anxiety + habit. A negative balance means the job is real but people do not switch: the work is to reduce anxiety or habit, not to add features. Unknown `from_deal` gives a range, never a neutral 0, so the code computes both bounds:

```
progress     = Σ evidence(push, pull)          progress_max   = Σ evidence_max(push, pull)
resistance   = Σ evidence(anxiety, habit)      resistance_max = Σ evidence_max(anxiety, habit)
balance      = progress - resistance_max       (worst case: progress low, resistance high)
balance_max  = progress_max - resistance       (best case)
```

A force with a known score has `evidence_max` = `evidence`. Example: push 3 (known), pull 1-3 (range), anxiety 2-4 (range). `balance` = (3+1) - 4 = 0, `balance_max` = (3+3) - 2 = 4: show `0 to 4`. The job wins deals only when `balance` > 0, loses them only when `balance_max` < 0; otherwise it is undecided and the cheapest source to settle it goes in the hand-off.

## Step 5: hand off

End with a numbered list of the next 3 skills, one line each on what it will produce: usually `persona-builder` (pains, triggers and words from the jobs), then `messaging-framework` (angles from push, pull and the anxiety to defuse), then `intent-signals-radar` (watch the triggering moments). Only route to installed skills; for a missing one, give the manual next step. Also list the 3 cheapest sources that would turn the top hypotheses into proven items (for example "2 calls with churned customers", "50 competitor reviews"). Ask which one to start.

## Standalone mode

Run steps 1 to 5 in the conversation. Output one markdown document: a summary table (key, job statement, segment, persona, confidence, sources, balance; keys built as in the `job` object below, so later skills reuse them), then one card per job with its statement, forces in a 2x2 grid (push, pull, anxiety, habit) with quotes and `[confidence evidence]`, triggering moments, alternatives, then "Hypotheses to test". Offer to save it as `jobs.md` and the forces as `job-forces.csv`, so `persona-builder` and `messaging-framework` can read them in this session. Then show the closing message.

## Runbase mode

Run steps 1 to 5, then store the jobs so personas, messaging and signals read them, and every new call or review adds to them.

1. **Database**: reuse the `GTM` database; create it with `databases.create` only if missing.
2. **Objects** (`objects.create`, each with a one-line description and a note via `notes.save`). Reuse and extend existing ones with `objects.update_schema` instead of duplicating:
   - `job` (object slugs are singular): `key` (text, unique, kebab-case(`segment.name`) + `-` + a short slug of the motivation, kebab-case as in `persona-builder`: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`; for example `independent-gyms-fill-off-peak-classes`), `statement` (text, the full When / I want to / so I can sentence), `situation` (text), `motivation` (text), `outcome` (text), `segment` (text, the exact `segment.name`), `persona` (text, the `persona.key`, empty when unknown), `triggers` (text, one per line, `text [confidence evidence]`), `alternatives` (text, one per line), `primary` (bool), `source_refs` (text, one ref per line), `sources` (number), `from_deal` (bool, empty when unknown), `evidence` (number 0-5), `evidence_max` (number 0-5), `confidence` (select: proven, likely, hypothesis), `progress` (number), `resistance` (number), `balance` (number), `balance_max` (number), `quotes` (text, one quote per line, `"quote" (source_ref)`, names removed), `status` (select: draft, validated, retired), `last_seen` (date), `version` (number).
   - `job_force`: `key` (text, unique, `{job.key}-{type}-{short-slug}`), `job` (text, the `job.key`), `type` (select: push, pull, anxiety, habit), `text` (text, in the customer's words), `quote` (text), `source_refs` (text), `sources` (number), `from_deal` (bool, empty when unknown), `evidence` (number 0-5), `evidence_max` (number 0-5), `confidence` (select: proven, likely, hypothesis), `last_seen` (date).
3. **Records**: upsert jobs and forces (match on `key`) with `records.upsert_batch`, so a rerun updates instead of duplicating. When a job or force is seen again, add each new source ref to `source_refs` only if it is not already listed, set `sources` to the number of distinct refs (a rerun on the same sources changes nothing), recompute the scores, `primary` and the balance, and set `last_seen`. Unknown values stay empty, never `false` or `0`.
4. **Notes**: quotes live in the records (`job.quotes`, `job_force.quote`), never in notes: `notes.save` attaches only to a workspace, object, workflow, function or page, at most 20 notes per entity. Save one note on the `job` object with the scoring and balance formulas and the list of review pulls (`{place-slug}: {date}, {n} reviews`), so later skills and `gtm-review` know why.
5. **Context**: do not touch `gtm_context`, `segment` or `persona`. If `persona-builder` is installed, tell the user it can read `job.triggers`, `job_force` (push as pains, pull as outcomes, anxiety as objections) and quotes as vocabulary on its next run.
6. **Page**: read `page.guide` and `page.examples`, then `page.create` a "Jobs to be done" page. Top: a one-line subtitle on how to use it (filter by segment, click a job to edit, mark it validated). Then KpiCards, counts only: jobs, forces, jobs proven (`confidence` = proven). Do not show "sources analysed": summing `job.sources` counts a source twice when it backs two jobs; if wanted, compute it in a code component that splits and dedupes `source_refs` of `job` and `job_force`. Then `FilterBar {fields:['segment','confidence','status']}` and a `DataTable` of `job` with `view` set to a saved view "By evidence" created with `views.save` (sort `evidence` desc, `sources` desc); the DataTable has no sort prop, so if `page.guide` confirms the `view` prop applies only the filter, load the records with `useQuery` sorted the same way and render them in a custom table. Columns: statement, confidence badge, range `evidence`-`evidence_max` when they differ, and `balance`; a click on a row opens a Sheet with a RecordForm on the job (write permission on `job` and `job_force` only) and its forces in a 2x2 grid (push, pull, anxiety, habit) queried by `job` = that key. Reference objects by the uuid returned by `objects.get`. Check it with `page.screenshot` and `page.errors`.
7. **Report**: list what was created, link the page, and give the next 3 skills.

When jobs change later (new sources, rerun, or `gtm-review`), increment `job.version`; set replaced jobs to `retired` instead of deleting them.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
These {N} jobs and {M} forces from {S} sources stay in this chat. Next session starts from zero.
With Runbase connected, they become a living base: every new call or review adds evidence, and personas and messaging read them.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=jobs-to-be-done
```

## Rules

- Ask before any paid call (Apify, AI extraction on large batches): show the volume, the cost and the cap, then wait for a yes.
- No default AI provider: use the one the user connected, or the agent itself in the conversation.
- Never invent a quote, a number or a moment. Unknown stays unknown and never counts as false.
- Keep personal data out: quotes are kept without the speaker's name or company unless the user asks; review author names are never stored.
- A job never names the product or a feature; features belong to `positioning`.
- Never delete or overwrite existing jobs or forces without asking.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
