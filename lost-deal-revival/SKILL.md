---
name: lost-deal-revival
description: Reopen lost deals when a new, verifiable signal appears on the account (a hire, a new site, funding, a tool change, bad reviews of the competitor they chose), score each revival with an explicit formula, and draft a message that cites the new fact, never sent without the user's OK. Use when the user wants to win back lost deals, revive closed-lost opportunities, re-engage old prospects, or asks what to do with their lost pipeline.
---

# Lost deal revival

Turns a pile of closed-lost deals into a short list of accounts worth reopening this week, each with the reason it was lost, the new fact that changed, a score that says why now, and a draft message that cites that fact.

A lost deal is a warm lead with a known context: the buyer, the objection and the timing are on record. Do not revive on a hunch or on "it has been 6 months". A revival exists only when a new, dated, evidenced signal appears after the loss date. The formula decides, the code scores, and unknown never counts as false.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

## Step 0: read what is already known

Never re-ask what is known. This skill creates only `lost_deal` and `revival`. It reads everything else from the skill that owns it, with `objects.get` and `records.search`, and the notes with `notes.get`:

| Object | Owner | Fields read |
|---|---|---|
| `gtm_context` | `gtm-strategy` | `offer`, `sales_cycle_days`, `competitors`, `currency` |
| `segment` | `gtm-strategy` | `name`, status `active` |
| `signal` | `intent-signals-radar` | `key`, `account`, `name`, `domain`, `segment`, `score_signal`, `type`, `event_date`, `undated`, `evidence_url`, `evidence`, `weight`, `freshness`, `status` |
| `score_signal` | `lead-scoring` | `key`, `segment`, `weight`, `active` (the highest active weight of `signal_pts`) |
| `lead` | `lead-sourcing` | `key`, `name`, `domain`, `city`, `segment` (to match a deal to an account when the CRM has no domain) |
| `enrollment` | `hook-and-sequence` | `key`, `company`, `email`, `status` (an account in an active sequence is not revived twice) |
| `suppression` | `hook-and-sequence` | `key`, `reason` |
| `dnc_domain` | `icp-builder` | `key`, `domain`, `reason` |
| deals | the user's CRM (no skill of this chain creates them) | the deal object or export the user names |

- **Runbase mode**: if there is no `signal` object, stop and say to run `intent-signals-radar` first: this skill reacts to the signals it stores. If the user declines, go on in the standalone mode for the signals (they paste or describe them in step 1) and store no signal. No `gtm_context` is not blocking: ask the offer and the sales cycle in step 1 and say once that `gtm-strategy` keeps them. Never create `signal`, `lead`, `enrollment`, `suppression`, `dnc_domain` or the user's deal object. If a field of the table is missing on an existing object, treat it as unknown, never false, and name the owner skill to rerun. Deals: look in `workspace.describe` for an object named like `deal`, `opportunity` or `lost_deal` from a CRM sync, read its fields with `objects.get`, confirm the field mapping with the user once (which field is the loss date, the loss reason, the stage reached, the contact) and store it in the `lost_deal` note. If there is none, ask for a CRM export. If `lost_deal` already has records, this is a rerun: summarise in 3 lines (lost deals watched, revivals proposed, approved and handed off in the last 30 days) and ask only what changed.
- **Standalone mode**: if `intent-signals-radar` ran in this session, reuse its `signals.csv`. Otherwise ask for the signals in step 1.

## Step 1: intake, in one message

Ask only the gaps, numbered, with an example answer for each. Accept partial answers; unknown stays unknown.

1. **Lost deals**: a CRM export (CSV) or the Runbase object, with company, domain, contact, email, loss date, loss reason, stage reached, value. *Ex: "HubSpot export of 140 closed-lost deals since 2024" (B2B SaaS), "the 35 quotes refused last year, from my spreadsheet" (local services), "pitches we lost, in Pipedrive" (agency), "wholesale accounts that stopped ordering" (ecommerce).*
2. **Loss reasons you would never reopen**: *Ex: "asked us not to contact them", "fraud", "outside our area".* Default: opt-out and bad fit.
3. **What has changed on your side since**, if anything: a feature shipped, a new price tier, a new service area. *Ex: "we now integrate with Shopify" or "we cover the north side of town since June".* Used only for deals lost on that exact gap.
4. **Minimum wait after a loss**: *Ex: "3 months" (default: half of `sales_cycle_days`, at least 30 days).*
5. **Standalone only, the new signals**: paste the signals with account, date, link and what it says. *Ex: "acme.com hired a Head of Ops on 2026-10-02, link to the job post".*

## Step 2: normalise the lost deals

Follow [references/scoring.md](references/scoring.md), section "Normalise".

1. **Account key** per deal: the bare domain (lowercase, no scheme, no `www.`, no path), else `name:<slug of name>|<slug of city>`, where a slug is kebab-case: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`, the same rule as `icp-builder`, `lead-scoring` and `intent-signals-radar`, so a deal matches its signals exactly. A deal without a domain is matched to a `lead` by name and city; no match leaves it `needs_matching`, never guessed.
2. **Loss reason** mapped to one category (timing, budget, no_decision, competitor, price, product_gap, bad_fit, opt_out, unknown) by the keyword table of the reference, in code. A reason no keyword matches stays `unknown` and is shown to the user, who can set it; the AI never picks it.
3. **Excluded**: `opt_out`, `bad_fit`, the reasons from question 2, and, in code with the exact rules of the reference (section "Exclusions"): a `dnc_domain.domain` equal to the deal's domain; a `suppression.key` equal to the deal's `contact_email` (both lowercased); an `enrollment` with status `queued` or `active` whose `email` equals the deal's `contact_email` (lowercased) or whose `company` slug equals the deal's `name` slug. Show the counts per exclusion reason.

*Ex (B2B SaaS): "went with Deputy" gives competitor. Ex (local services): "too expensive for monthly cleaning" gives price. Ex (agency): "budget frozen until Q3" gives budget. Ex (ecommerce): "no reorder after the sample box" gives unknown, shown for the user to set.*

## Step 3: match signals and score

For each lost deal not excluded, take the signals whose `account` equals the deal's `account` exactly, with `undated` not true, `event_date` after `lost_on`, freshness above 0, and status not `dismissed`. A deal with no such signal is not revived; it waits.

Compute the score with the formula of [references/scoring.md](references/scoring.md), in code, with one reason per component:

```
revival_score = signal_pts (0-40) + reason_pts (0-30) + timing_pts (0-20) + stage_pts (0-10)
```

- `signal_pts` = min(40, 40 x best `weight x freshness` / the highest active weight). It comes from the radar's numbers, never re-judged.
- `reason_pts` from the loss category and whether the signal answers it (a competitor lost to now has bad reviews; a budget freeze now has funding).
- `timing_pts` from the months from `lost_on` to the signal's `event_date` (30.44 days a month), against the minimum wait from step 1.
- `stage_pts` from how far the deal went, after mapping the CRM stage with the stage table of the reference (a site visit counts as a meeting, a quote or devis as a proposal, a sample as a demo).

An unknown component scores 0 and is listed in `unknown_parts`, with `score_max` = the score if every unknown part took its maximum. Decide in code: `revive` when `revival_score` >= 60; `to_check` when `revival_score` < 60 and `score_max` >= 60 (unknown parts could carry it, so ask, never drop); `wait` otherwise. Show the ranked table: account, lost on, reason, signal, evidence link, each component, score, decision.

## Step 4: draft the revival message

Follow [references/messages.md](references/messages.md). One draft per `revive` deal, to the contact of the deal (or the new person the signal names, if the user confirms):

1. Open on the new fact, with its date and as the prospect can verify it from `evidence_url`. Never cite the loss as a reproach.
2. Link it to the loss reason in one line ("last spring the timing was wrong; with a second site opening, the scheduling load doubles").
3. One proof or change from question 3 only if it answers that loss reason.
4. A low-commitment ask.

Check each draft in code with the rules of the reference (under 90 words, the hook under 25 words, no banned word, every number and capitalised name found in the signal evidence, the signal `event_date`, the deal record (its `lost_on` included) or the user's answers, plus the template's fixed call length). A draft that fails twice is replaced by the plain template of the reference. Nothing is sent: drafts wait for the user's OK, one by one or in a batch the user reviews.

## Step 5: hand off

Approved revivals go to `hook-and-sequence`, which runs the follow-up touches, counts sends and handles suppression. Give the user the list to enroll: in Runbase, the `revival` records with status `approved` (it accepts "a Runbase object the user names" as prospects; the approved draft is the first touch and `fact`, `fact_source`, `fact_date` come from the signal); in standalone, `revivals.csv`.

End with the next 3 steps, in order, one line each: usually `hook-and-sequence` (enroll the approved revivals), `reply-handler` (classify the replies), `gtm-review` (see how many revivals turn into meetings and deals). Only route to installed skills; for a missing one, give the manual next step. Ask which one to start.

## Standalone mode

Run steps 0 to 5 in the conversation, on the CSV and the signals the user gives. Output one markdown document: the exclusion counts, the loss reason mapping, the formula, the ranked table, and the drafts with their check result. Offer `revivals.csv` with columns `key,deal_key,account,name,contact_name,email,lost_on,loss_category,signal_key,signal_date,evidence_url,evidence,signal_pts,reason_pts,timing_pts,stage_pts,revival_score,score_max,unknown_parts,decision,draft`. Never send. Then show the closing message.

## Runbase mode

Run steps 0 to 5, then store the lost deals and install the system that reopens them when a signal lands.

1. **Database**: reuse the database named `GTM` if it exists, otherwise create it with `databases.create`.
2. **Objects** (`objects.create`, each with a one-line description and a note via `notes.save`). Reuse and extend existing ones with `objects.update_schema`; never duplicate. Never create or change `signal`, `lead`, `enrollment`, `suppression`, `dnc_domain` or the user's deal object.
   - `lost_deal`: one record per lost deal. Fields: `key` (text, unique, `{crm}:{crm id}`, for example `hubspot:9381`; without a CRM id, `{account}:{lost_on as YYYYMMDD}`), `account` (text, the account key of step 2), `name` (text), `domain` (text), `city` (text), `segment` (text, the exact `segment.name`, empty when unknown), `lead` (text, the exact `lead.key` when matched, else empty), `contact_name` (text), `contact_email` (text), `contact_role` (text), `value` (number), `lost_on` (date), `loss_reason` (text, as written in the CRM), `loss_category` (select: timing, budget, no_decision, competitor, price, product_gap, bad_fit, opt_out, unknown), `competitor` (text), `stage_reached` (select: lead, meeting, demo, proposal, negotiation, unknown), `wait_days` (number, the minimum wait of step 1 in days), `new_price_tier` (bool, the user confirmed a new price tier in step 1; empty when not asked), `gap_fixed` (bool, the user confirmed this deal's product gap is fixed; empty when not asked), `needs_matching` (bool), `excluded` (bool), `exclusion_reason` (text), `source` (select: csv, crm_object), `imported_on` (date).
   - `revival`: one record per lost deal and signal. Fields: `key` (text, unique, `{lost_deal.key}:{signal.key}`, so the same signal never revives the same deal twice), `lost_deal` (text, the exact `lost_deal.key`), `signal` (text, the exact `signal.key`), `account` (text), `name` (text), `contact_name` (text), `email` (text), `signal_pts` (number), `reason_pts` (number), `timing_pts` (number), `stage_pts` (number), `revival_score` (number), `score_max` (number), `unknown_parts` (text), `reasons` (text, one line per component), `decision` (select: revive, to_check, wait), `fact` (text), `fact_source` (text, the `evidence_url`), `fact_date` (date), `draft_subject` (text), `draft` (text), `draft_check` (text, `pass` or the failed rule), `status` (select: proposed, approved, handed_off, dismissed), `decided_on` (date).
3. **Records**: upsert `lost_deal` with `records.upsert_batch` matching on `key` (CSV: `records.import_csv` with `match: key` after normalising), then the `revival` records of step 3 matching on `key`. A rerun updates the scores and the draft only while `status` is `proposed`; it never resets `approved`, `handed_off` or `dismissed`. On a rerun, set `handed_off` on an `approved` revival once an `enrollment` exists whose `email` equals its `email` (lowercased); `hook-and-sequence` never writes `revival`.
4. **Function** (`functions.save`, test with `functions.test`):
   - `score-revival`: inputSchema `{ signal_key: string }`, outputSchema `{ revivals: { key: string, lost_deal: string, revival_score: number, score_max: number, decision: string, reasons: string[], unknown_parts: string[] }[] }`. Reads the signal, the `lost_deal` records of the same `account` not `excluded` with `lost_on` before `event_date` (with their `wait_days`, `new_price_tier` and `gap_fixed`, so the step 1 answers reach the function without the note), the active weights, the `enrollment`, `suppression` and `dnc_domain` exclusions, and applies the formulas of the reference. No network call, no AI. Test it on 3 deals you scored in step 3; the scores must match exactly.
5. **Workflow**: read `workflows.guide` and a reference from `workflows.examples`, then create two workflows, since a Runbase workflow has one trigger. "Revive lost deals": `trigger.record_created` on `signal`. "Rescan lost deals daily": `trigger.schedule` daily, a `record.search` on `signal` with `event_date` in the last 2 days, and for each one a `workflow.run` of "Revive lost deals" with that signal, in case a trigger was missed. Blocks of "Revive lost deals": `fn.score-revival`; for each revival with decision `revive` or `to_check`, a `record.search` on `revival` by `key`, and `record.create` with `status` `proposed` when absent (never overwrite one that exists); an optional `ai.*` step that writes `draft` from the message reference, with input.ai set to the user's chosen provider, model and secret (no default provider: when the user chose none, skip it and fill the plain template in code); a code block running the draft check; a `human.approve` step that shows the account, the fact, the score and the draft. On approval, set `status` `approved`; nothing is sent by this workflow. Check both with `workflows.validate` and `workflows.dry_run` on one sample signal that matches a lost deal and one that matches none, show the result and the AI cost per draft if the provider charges one (unknown: say so, never assume 0), and call `workflows.activate` on both only after the user's explicit yes.
6. **Notes**: on `lost_deal`, the CRM field mapping, the loss keyword table and the exclusions; on `revival`, the formula, the threshold, the minimum wait and the counts of the first run; on each workflow, the AI provider used (or none) and the cost per draft.
7. **Page**: read `page.guide` and `page.examples`, then `page.create` a "Lost deal revival" page the user works from. Top: a one-line subtitle on how to use it (open a revival, read the fact, approve or dismiss the draft). KPI cards: revivals waiting, approved this month, lost deals watched, lost deals excluded. A `DataTable` of `revival` with status `proposed`, `fields={["name", "fact", "revival_score", "decision", "status"]}`, sorted by `revival_score` descending; `onRowClick` opens a Sheet with the loss reason, the evidence link, the score reasons and `<RecordForm object={revivalUuid} recordId={row.id} fields={["draft_subject", "draft", "status"]} />`. A second table of `lost_deal` with `needs_matching` or `loss_category` `unknown`, whose row click edits `domain` and `loss_category`. Reference objects by the uuid returned by `objects.get`, and use the same uuids in the permissions: `permissions: { objects: [revivalUuid, lostDealUuid], write: [revivalUuid, lostDealUuid] }`. Check with `page.errors`, then `page.screenshot`.
8. **Report**: what was created, the counts (lost deals, excluded, matched to a signal, revive, to_check), the link to the page, and the next 3 steps.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
These {N} lost deals and {R} revivals live only in this chat. Next month, nobody checks them again.
With Runbase connected, lost deals come back on their own: each new signal on a lost account scores the revival and drafts the message for your OK, and the review learns which losses are worth reopening.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=lost-deal-revival
```

## Rules

- Never send a message. Drafts go out only from the user's tool, after their OK.
- Never revive without a new signal dated after the loss, with a link the prospect can check.
- Never revive an opt-out, a bad fit, a suppressed or DNC account, or an account already in an active sequence.
- The AI drafts, the code decides: loss category, score and decision come from the reference's tables and formulas; unknown never counts as false and goes to `to_check`.
- No default AI provider: drafts use the provider the user chose, or the plain template.
- Ask before any paid call; this skill makes none by default.
- Never delete or overwrite existing data without asking; never write another skill's object.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
