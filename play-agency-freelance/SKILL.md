---
name: play-agency-freelance
description: Run the whole GTM chain for an agency or a freelancer selling projects or retainers - pick one niche from past clients and case studies, case-study-led positioning, an audit or teardown as the value asset, and outreach to companies showing the need - by calling gtm-strategy with agency presets and routing through the existing skills in order. Use when the user runs an agency, a studio, a consultancy or works freelance and wants a predictable pipeline, or when gtm-strategy matches the play-agency-freelance play.
---

# Play: agency and freelance

A ready-to-run GTM strategy for agencies, studios, consultants and freelancers who sell projects or retainers. It picks one niche, positions on case studies, offers a free audit or teardown, and reaches out to companies that show the need now.

This play is a conductor, not a new engine. It owns no object and copies no skill logic: it runs `gtm-strategy` with agency presets, then each skill of the chain in order, pre-filling the answers each skill would ask with the defaults of this model. Every skill keeps its own questions, formulas, dry runs and cost gates. The play only proposes defaults, explains why, and tracks progress.

The play is about the user's business model (they sell services), not their clients' sector. Their niche can be B2B SaaS companies, local businesses, e-commerce brands or anything else, and the presets adapt to it.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

## Step 0: check the fit and read what exists

The play fits when the user sells their own time or team's work as projects or retainers, the deal is closed after a call or a proposal, and referrals are the main or only channel. It does not fit a product with a self-serve price (use `play-b2b-saas` or the custom plan), or a marketplace of freelancers. A business that delivers a recurring physical service to local customers (cleaning, maintenance, landscaping, care) goes to `play-local-services`, even with yearly contracts, site visits and word-of-mouth sales: say so in one line and stop. This play is for project or retainer work sold as expertise (design, marketing, development, consulting, bookkeeping).

Read, never create (each object belongs to the skill named; read with `objects.get` and `records.search`, notes with `notes.get`):

| Object | Owner | Read for |
|---|---|---|
| `gtm_context` | `gtm-strategy` | `company`, `offer`, `acv`, `motion`, `play`, `team_capacity`, `monthly_budget` |
| `segment` | `gtm-strategy` | the niches, `priority`, `status` |
| `gtm_plan` | `gtm-strategy` | items and `status`, to skip what is done |
| `icp`, `positioning`, `proof_point`, `channel`, `value_asset`, `lead_query`, `watchlist`, `lead_score`, `campaign`, `sequence` | their own skills (see [references/chain.md](references/chain.md)) | whether that step already ran for the niche |

- `gtm_context` exists and `motion` or `offer` says the user sells a product, not a service: say the play does not fit in one line, and offer the custom plan of `gtm-strategy`.
- An object of a later step is missing: that step has not run. Do not create it; the play runs its owner skill when the chain reaches it.
- Rerun: `records.search` on `play_run` with `play` = `play-agency-freelance` and `segment` = the exact `segment.name` of the niche. If it returns records, show the steps done, the current step and the blocked ones in 3 lines, and resume at the first step not `done`.

## Step 1: intake, in one message

Ask only what is missing, numbered, with an example for each. These answers feed the presets; each skill still asks its own gaps.

1. **What you sell and how**: service, project price, retainer price, sales cycle. *Ex: "CRO and landing pages, projects from 8k EUR, retainers 4k EUR per month, 2 to 6 weeks" (agency), "freelance bookkeeping for restaurants, 300 EUR per month" (freelance, local clients).*
2. **Your last 10 clients**: type of company, size, sector, what you did, the project value, and whether they renewed or referred you. A CRM export or an invoice list is fine. *Ex: "6 SaaS 20-200 people on paid ads, 2 Shopify stores, 2 one-offs".*
3. **Case studies you can publish**: client (or anonymised), the measured result, the date, and where a prospect can check it. *Ex: "signup rate 2.1 % to 3.4 % for a SaaS, public on our site" or "none written yet".*
4. **Capacity**: how many new clients you can take per month, and hours per week for prospecting. *Ex: "2 new clients a month, 5 hours a week".*
5. **Goal**: the target with a date. *Ex: "4 qualified calls per week by March" or "fill 3 retainer slots by June".*
6. **Who you lose to**: other agencies, freelancers, in-house hires, or doing nothing.

Unknown stays unknown. No case study is a valid answer: the play then plans the first one (step 3).

## Step 2: pick one niche (code decides)

Group the last clients by niche = sector x company type x the service bought. For each niche, compute from the user's answers only, with [references/presets.md](references/presets.md):

- `clients` = clients in the niche; `wins` = clients who renewed, bought again or referred; `proofs` = published case studies with a measured result.
- `niche_value` = the average project value of the niche's clients (question 2); `monthly_capacity` = new clients per month (question 4) x project price (question 1; the retainer price for retainer work).
- `capacity_fit` = 1 when `niche_value` <= `monthly_capacity`, 0 when above, unknown when either input is missing.
- `niche_score` = `clients` x 1 + `wins` x 2 + `proofs` x 3 + `capacity_fit` x 2.
- A field the user did not answer is unknown: it adds 0 and the niche is flagged `incomplete`, never scored as a no.

Show the table with the score and one line of reason per niche. Propose the top niche as the one starting segment; ties go to the niche with more `proofs`. Fewer than 3 clients in total: say the niche is a hypothesis and keep at most 2 candidates for `gtm-strategy` to score. The user confirms or picks another.

## Step 3: run the chain

Run each step in order. For each one: say what the step does and its preset in two lines, run the owner skill with the preset as its pre-filled answers, let that skill ask its own gaps and confirm its own costs, then mark the step with the done check of [references/chain.md](references/chain.md). Skip a step whose done check already passes for the niche. A skill that is not installed: give the manual next step from [references/chain.md](references/chain.md) and go on.

1. **`gtm-strategy`**: presets `motion` = sales_led, `buying_mode` = demo (call then proposal), `play` = `play-agency-freelance`, the niche of step 2 as the first segment, the competitors from question 6.
2. **`icp-builder`**: criteria from the `wins` of the niche; disqualifiers from the clients who did not renew; current clients go into the do-not-contact list.
3. **`positioning`**: case-study-led. The proof points are the case studies of question 3, with the source a prospect can check. No case study: `positioning` marks the value `unproven`, and the play adds a `gtm_plan` follow-up through `gtm-strategy` to write the first case study.
4. **`channel-strategy`**: presets referrals (asked for actively), outbound email and LinkedIn on the niche, and a partner channel (adjacent agencies, tool vendors). Content only when the user already publishes.
5. **`value-asset-designer`**: candidate types `teardown` and `audit` first, then `benchmark`; the skill scores them with its own formula.
6. **`lead-sourcing`**: sources by niche (see presets): Google Search and websites for online companies, Google Maps for local ones, the user's CSV for referrals and past leads.
7. **`intent-signals-radar`**: signals that show the need for the service now (see presets), qualified by the skill's own rules.
8. **`lead-enrichment`**, then **`lead-scoring`**: fit from the ICP, need and timing from the signals.
9. **`value-asset-outreach`**: one teardown or audit per shortlisted prospect.
10. **`campaign-hypotheses`** then **`hook-and-sequence`**: 2 campaigns at most, angle `proof` (a case study in the niche) against angle `trigger` (the signal); every touch is approved by the user.
11. **`reply-handler`**, **`gtm-dashboard`** and **`gtm-review`**: replies, the funnel to calls and proposals, and a weekly review that shows which niche brings clients.

Pause between steps when a skill asks for a paid call, a token or an approval. The play never makes a paid call itself.

## Standalone mode

Run steps 0 to 3 in the conversation. Each skill runs in its own standalone mode and writes its markdown file (`gtm-plan.md`, `icp.md`, `positioning.md`...); the next skill reads the files of this session. Output a play summary at the end: the niche table of step 2, the chosen niche, one line per step (done, skipped with the reason, or next), and the next action. Then show the closing message.

## Runbase mode

Run steps 0 to 3. Each skill stores its own objects, workflows and pages. The play stores only its progress.

1. **Database**: reuse the `GTM` database (created by `gtm-strategy`); if it is missing, the first step of the chain creates it.
2. **Object** `play_run`, shared by the four plays (`play-b2b-saas`, `play-ecommerce`, `play-agency-freelance`, `play-local-services`): one record per play x segment x step. Exception to the one-owner rule, stated the same way in the four plays: no play owns `play_run`; any of them creates it when it is missing, always with the identical schema below. Call `objects.get` on `play_run` first:
   - Missing: create it with `objects.create` in the GTM database (a one-line description and a note via `notes.save`), with exactly the fields below.
   - Present: never recreate it and never change a field. An older `play_run` that lacks a field below gets only that field with `objects.update_schema`; never rename, retype or remove a field.
   - Each play writes only the records whose `play` is its own name, never another play's records.
   - Fields: `key` (text, unique, `{play}.{segment slug}.{step:02}`; the segment slug is kebab-case(`segment.name`): lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`; for example `play-agency-freelance.saas-on-paid-ads.03`), `play` (text, the play name), `segment` (text, the exact `segment.name`), `step` (number), `skill` (text, the skill names of the step, comma-separated), `optional` (bool), `presets` (text, the presets the user confirmed for the step), `output_object` (text), `done_check` (text, the object and filter counted), `records_count` (number, empty when unknown), `status` (select: todo, in_progress, done, skipped, blocked, unknown), `reason` (text, why blocked, skipped or unknown), `started_at` (date), `done_at` (date), `checked_at` (date).
3. **Records**: after the niche is confirmed, upsert the 11 steps of `play_run` with status `todo` with `records.upsert_batch` (match on `key`). Update each step as it runs. A step is `done` only when its done check in [references/chain.md](references/chain.md) passes (run with `records.search`), never on the agent's word. A check that cannot run (object missing, read failed) leaves the step as it is: unknown never counts as done or not done.
4. **Niche scores**: save the table of step 2 in `presets` of the step 1 `play_run` record of this niche; the niche itself lives in `segment`, owned by `gtm-strategy`.
5. **Page**: read `page.guide` and `page.examples`, then `page.create` an "Agency play" page: a subtitle saying the next step to run, KPI cards for steps by status, the `play_run` records with `play` = `play-agency-freelance`, sorted by `step`, with their status, records count and reason (read only; no write permission: only the agent sets `status`, after the done check), and a link list to the pages the chained skills created. Reference objects by the uuid returned by `objects.get`. Check with `page.screenshot` and `page.errors`.
6. **Workflows**: the play installs none. The chained skills install theirs (sourcing, signals, sequences, replies, weekly review); list them in the report.
7. **Report**: the niche, the steps done, the workflows running, the page link, and the next step.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
You ran the play once: {N} niches scored, {M} steps done for "{niche}", {P} prospects reached. It all lives only in this chat.
With Runbase, it runs every week: new companies showing the need, teardowns sent, replies sorted, and the review shows which niche brings clients.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=play-agency-freelance
```

## Rules

- One niche at a time. A second niche starts only when the first has a `gtm-review` verdict.
- Never duplicate a skill's logic, formulas or objects: pass presets, let the skill decide.
- Never create an object another skill owns. Missing owner object: name the owner skill and run it; if the user declines, go on in the standalone mode for that step.
- No default AI provider and no default data provider: the chained skills ask the user to choose.
- Ask before any paid call; the play makes none itself.
- Never invent a case study, a client or a result. No proof stays no proof.
- Never delete or overwrite existing data without asking.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
