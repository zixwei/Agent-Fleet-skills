---
name: content-engine
description: Turn the messaging framework, personas, real objections and proof points into an editorial calendar and inbound and social content drafts (posts, articles, newsletters, videos scripts) per persona and buying stage, every claim tied to a proof point, queued for approval and published only through the tool the user chooses. Use when the user wants a content plan, an editorial calendar, LinkedIn or blog posts, a newsletter, inbound content, or content that answers objections, or when `messaging-framework` routes here.
---

# Content engine

Turns "what we say and to whom" into content the buyers recognise: a plan per persona and buying stage, a calendar with a cadence the team can hold, and drafts written in the buyers' own words, each claim backed by a proof point. Nothing is published until the user approves it, and in Runbase each piece is tracked against the leads it brings.

Do not write generic content. Every piece names this business's buyer, answers one of their pains, jobs or objections, and cites a proof the reader can check. A post that would fit any competitor is rewritten.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

## Step 1: read what is known

Never re-ask what is already known.

This skill creates only `content_calendar` and `content_item`. It reads everything else from the skill that owns it, with `objects.get` and `records.search`, and the notes with `notes.get`:

| Object | Owner | Fields read |
|---|---|---|
| `gtm_context` | `gtm-strategy` | `offer`, `problem`, `buying_mode`, `sales_cycle_days`, `team_capacity`, `competitors` |
| `segment` | `gtm-strategy` | `name`, `priority`, status `active` |
| `persona` | `persona-builder` | `key`, `name`, `segment`, `role`, `pains`, `triggers`, `vocabulary`, `avoid_words`, `channels`, status not `retired` |
| `objection` | `persona-builder` | `key`, `persona`, `objection`, `category`, `answer`, `answer_proven`, `quote`, `confidence` |
| `proof_point` | `positioning` | `key`, `value`, `proof`, `source`, `status`, `strength` |
| `message_pillar` | `messaging-framework` | `key`, `kind`, `segment`, `claim`, `persona`, `proof_point`, `strength`, `scored` |
| `message` | `messaging-framework` | `key`, `segment`, `persona`, `angle`, `hook`, `pillar`, `proof_point`, `cta`, status `winner` or `testing` first |
| `job` | `jobs-to-be-done` | `key`, `statement`, `segment`, `persona`, `triggers`, `quotes`, `confidence` (optional) |
| `channel` | `channel-strategy` | `key`, `name`, `status`, `cadence`, `weekly_hours`, `segment` (optional) |

- **Runbase mode**: read the table above for the target segment (`persona.segment`, `message_pillar.segment` and `job.segment` equal the exact `segment.name`). If `message_pillar` has no `segment` field (built by an earlier `messaging-framework` version), select pillars with `records.search` on `key` starts_with `{segment slug}.` (segment slug = kebab-case(`segment.name`)) instead, and say once that `messaging-framework` should be rerun; a missing `proof_point` field on it stays unknown. If one is missing, stop and say which skill to run first: no `gtm_context` or active `segment`, run `gtm-strategy`; no `persona`, run `persona-builder`; no `proof_point`, run `positioning`; no `message_pillar`, run `messaging-framework`. Never create these objects here. If the user declines, go on in the standalone mode for the missing part (ask it in step 2, store nothing for it). `job`, `objection` and `channel` are optional: without them, say once which skill adds them (`jobs-to-be-done`, `persona-builder`, `channel-strategy`) and go on. A field missing on an existing object (a workspace built by an earlier version) is unknown, never false: name the owner skill to rerun, never add it here. If `content_item` already has records, this is a rerun: summarise the calendar in 3 lines (planned, waiting for approval, published, leads) and ask only what to add.
- **Standalone mode**: read `gtm-plan.md`, `personas.md`, `positioning.md`, `messaging-framework.md`, `jobs.md` and `channels.md` if they are in the conversation or the folder, or a pasted brief. Reuse their keys.

If neither the offer nor a target segment is known, route to `gtm-strategy` first (in either mode).

## Step 2: intake, in one message

Ask only the gaps, in a single numbered message, with an example answer for each. Accept partial answers; mark the rest unknown, never invent them.

1. **Channels and formats**: where the content runs. *Ex: "LinkedIn posts from the founder and a monthly newsletter" (B2B SaaS), "Google Business posts and Instagram" (local services), "case-study articles on our blog" (agency), "Instagram reels and product emails" (ecommerce).*
2. **Capacity**: hours per week the team can write, record or review. *Ex: "3 h per week", "one afternoon a month".*
3. **Horizon and start date**: how many weeks to plan. *Ex: "4 weeks from Monday".* Default: 4 weeks.
4. **Voice**: who signs (founder, brand, an expert) and 1 or 2 pieces they like. *Ex: "the owner, plain and direct, like our Google replies".*
5. **Raw material**: call notes, reviews, support tickets, FAQs, customer emails. Quote them verbatim, never paraphrase them into marketing language.
6. **Publishing**: by hand, or through a tool the user already uses (a scheduler, a CMS, a newsletter tool, a social API). No tool is assumed; "by hand" is valid.
7. **Lead goal**: what a reader should do next. *Ex: "book a demo", "ask for a quote", "subscribe", "buy with code".*

## Step 3: the content plan

Use [references/plan.md](references/plan.md) for the stage map, the formats and the scoring.

1. **Topics**: build candidate topics from the inputs, one per source, each tagged with its source: a persona pain or trigger, a `job` statement, an `objection` (category and answer), a `message_pillar` claim. Each topic gets a `persona`, a `stage` (`awareness`, `consideration`, `decision`), an `angle` (from `message.angle`: pain, outcome, proof, alternative, trigger, risk) and the `proof_point` it rests on.
2. **Score in code**, never by feel, with the formula in the reference: `topic_score = proof_score x 2 + source_score + stage_gap`. Unknown inputs leave the score empty and the topic `scored = false`, listed after the scored ones, never ranked as 0.
3. **Coverage**: each persona gets at least one topic per stage over the horizon; objections with `confidence` proven or likely feed the `decision` stage first.
4. **Cadence**: pieces per week = what fits the stated capacity with the hours per format in the reference, capped by `channel.cadence` when known. Never plan more than the capacity; say what was cut.

## Step 4: drafts

For each planned piece, write a draft in the persona's `vocabulary`, never using its `avoid_words`, with:

- **Title or hook** (under 15 words for social, under 70 characters for an article title), **body** at the format length in the reference, **CTA** matching the lead goal.
- **Claims**: list every factual claim in the draft with the `proof_point.key` it rests on. A claim with no proof point, or one whose proof point is `unproven`, is removed or rewritten as an opinion or a question.
- **Link**: the CTA link carries `utm_source={channel}&utm_medium=content&utm_campaign={segment slug}&utm_content={content_item.key}`, so leads trace back to the piece.

Run these checks in code-like order on every draft and fix any that fails (details in the reference):

1. Every claim maps to a `proof_point` with status proven or partial; no invented customer, number, quote or review.
2. Quotes come verbatim from the raw material or `objection.quote` / `job.quotes`, with names removed unless the user confirms consent.
3. Length within the format limit; no banned word (the persona's `avoid_words`, plus "revolutionary", "game-changer", "best-in-class", "seamless", "leverage", "synergy").
4. Names the buyer's pain, job or objection, not only the product.

A draft that fails a check twice stays `draft` with `check_failed` and the reason; it is never queued for approval.

## Step 5: approval and publishing

Nothing is published without the user's OK.

1. Every draft is `draft` until the user approves it (one by one, or by batch after reading 3). Editing an approved piece sends it back to `draft`.
2. Publishing by hand: approved pieces appear on the calendar with their due date; the user marks them `published` and pastes the URL.
3. Publishing through a tool: only the tool the user named in step 2, through a function (Runbase mode). Before the first real publish, show what will go out, where and when, and the tool's cost if any, and wait for a yes. A piece is published once: the function refuses a piece that already has a `published_url` or `provider_id`.

## Step 6: hand off

End with the next 3 skills in order, one line each: usually the Content page this skill creates (leads per piece; `gtm-dashboard` also shows them), `gtm-review` (keeps the topics that bring leads), and `messaging-framework` or `persona-builder` when content results contradict a pillar or reveal a new objection. Only route to installed skills; for a missing one, give the manual next step. Ask which one to start.

## Standalone mode

Run steps 1 to 6 in the conversation. Output one markdown document: the plan (topics with persona, stage, angle, proof point and score), the calendar table with columns `key, date, channel, format, persona, stage, title, proof_points, cta, status`, then each draft with its claims mapped to proof points, then a "Hypotheses to test" list (unproven claims cut, unknown pains, missing objections or jobs). Offer to save it as `content-plan.md` and the calendar as `content-calendar.csv`. Nothing is published. Then show the closing message.

## Runbase mode

Run steps 1 to 6, then store the calendar and the drafts so each piece is tracked to the leads it brings.

1. **Database**: reuse the `GTM` database; create it with `databases.create` only if it is missing.
2. **Objects** (`objects.create`, each with a one-line description and a note via `notes.save`). Reuse and extend existing ones with `objects.update_schema` instead of duplicating. Never create or change the objects of step 1.
   - `content_calendar` (one record per recurring slot): `key` (text, unique, `{channel slug}.{weekday}` with weekday `mon` to `sun`, for example `linkedin-founder.tue`), `channel` (text, the `channel.key` when it exists, otherwise the kebab-case channel name), `format` (select: post, article, newsletter, video, carousel, email, local_post), `weekday` (select: mon, tue, wed, thu, fri, sat, sun), `owner` (text, who signs), `hours` (number, per piece), `active` (bool).
   - `content_item`: `key` (text, unique, `{segment slug}.{date}.{content_calendar.key}`, segment slug = kebab-case(`segment.name`); for example `independent-gyms.2026-12-08.instagram.tue`), `content_calendar` (text, the `content_calendar.key`), `segment` (text, the exact `segment.name`), `persona` (text, the `persona.key`), `stage` (select: awareness, consideration, decision), `angle` (select: pain, outcome, proof, alternative, trigger, risk), `topic_source` (select: pain, trigger, job, objection, pillar), `job` (text, the `job.key`, empty when none), `objection` (text, the `objection.key`, empty when none), `message_pillar` (text, the `message_pillar.key`), `proof_point` (text, the main `proof_point.key`), `claims` (text, one per line, `claim => proof_point.key`), `topic_score` (number), `scored` (bool), `due_date` (date), `title` (text), `body` (text), `cta` (text), `link` (text, with the UTM of step 4), `status` (select: planned, draft, approved, scheduled, published, retired), `check_failed` (text), `published_url` (text), `provider_id` (text), `published_at` (date), `views` (number), `clicks` (number), `leads` (number), `lead_rate` (number, written by the "Content results" workflow: `leads / clicks` when `clicks` > 0 and `leads` is known, otherwise empty, never 0).
3. **Records**: upsert with `records.upsert_batch`, matching on `key`. Upsert overwrites every field sent, so first read existing `content_item` keys with `records.search`; never send `views`, `clicks`, `leads`, `published_url`, `provider_id`, `published_at` or `status` for an existing key. For an existing key whose `status` is not `planned`, send no content field either (`title`, `body`, `cta`, `claims`, `link`): the team may have edited it on the page. Upsert new keys only, or ask before rewriting an existing one. New keys get `views`, `clicks`, `leads` empty (unknown, not 0) and status `draft` (or `planned` when the body is not written yet).
4. **Publishing function** (only when the user named a tool): follow [references/publishing.md](references/publishing.md). Read `workflows.guide` and a reference from `workflows.examples`, then `functions.save` a function `publish-content` (kebab-case, verb first) that takes one approved `content_item` and calls the user's tool. Ask the user which name to give the secret, store their key with `secrets.set` under that name, and pass the name as the function's `key_secret` argument: never a fixed secret name. Test it with `functions.test { dryRun: true }`, then once for real to a private or draft destination after the user says yes. No AI provider is called by this function; if the user wants AI drafting in a workflow, they choose the provider and model, there is no default.
5. **Workflows**: read `workflows.guide` and `workflows.examples` first.
   - "Publish approved content" (only with a tool): trigger `trigger.record_updated` on `content_item` with `{ fields: ["status"] }`, filtered on `status` = `approved`; then `wait.until` the record's `due_date`; then a `record.search` block re-reads the piece with filter `key` = trigger key AND `status` = `approved` AND `due_date` <= today AND `published_url` is_empty AND `provider_id` is_empty (selection in blocks, never an AI block, never a cron reading a status). Connect its empty branch with `next.<id>.empty: []` (the piece was edited, published or retired while waiting: stop). Otherwise call `fn.publish-content`, write `scheduled` or `published`, `provider_id`, `published_url`, `published_at`; a failure keeps `approved` and writes `check_failed`, never a blind retry.
   - "Content results" (weekly): read the sources with `workspace.dependencies { entity: "*.utm_content" }`. For each object that has a `utm_content` field, a `record.search` with `utm_content` = `content_item.key` and a rollup count; `leads` = the sum over those objects. When several lead objects carry `utm_content`, ask once which ones count as leads (for example `lead` but not `newsletter_signup`) and store the list in the `content_item` note; never count one person twice when the user says two objects overlap. `record.update` writes `leads` only when at least one source exists; with no source, `leads` stays empty, never 0, and the user logs them on the page. The same run writes `lead_rate` = `leads / clicks` when `clicks` > 0 and `leads` is known, otherwise empty.
   Check each with `workflows.validate` and `workflows.dry_run`, show the dry run, and call `workflows.activate` only after the user's explicit yes.
6. **Notes**: save the plan reasoning (sources used, why each topic, cuts made for capacity) and a "Hypotheses to test" section on `content_item`, and the scoring, key and UTM rules on `content_calendar`.
7. **Page**: read `page.guide` and `page.examples`, then `page.create` one "Content" page the team works from. Top: a one-line subtitle on how to use it (approve a draft, mark a piece published, log leads). Then KPI cards (waiting for approval, published this month, leads, leads per piece), a `DataTable` of `content_item` sorted by `due_date` (or a week table; not the kit `Calendar` block on `due_date`, which renders blank), an approval queue of `draft` items (edit title, body, cta; claims and their proof points shown beside each), and a results table ranked by `leads` then `lead_rate`, grouped by `topic_source` and `persona`, so the team sees which topics bring leads. Write permission on `content_item` only (status, title, body, cta, published_url, views, clicks, leads). Reference objects by the uuid returned by `objects.get`. Check it with `page.screenshot` and `page.errors`; any error in the `page.screenshot` result (for example `block error: ...`) is a failure to fix, even when `page.errors` returns `[]`.
8. **Report**: list what was created, link the page, and give the next 3 skills.

A topic whose pieces beat the median `lead_rate` of the last 8 weeks on at least 3 pieces is reused first in the next plan; one with 3 pieces at 0 leads (known, not empty) is `retired`. Keep retired pieces so the history stays.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
These {N} drafts and the {W}-week calendar live only in this chat. Next session starts from zero.
With Runbase connected, each piece is tracked from approval to the leads it brings, so you see which topics and objections actually fill the pipeline.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=content-engine
```

## Rules

- Never publish without the user's OK; never publish the same piece twice.
- No paid call by default. A publishing tool or an AI provider is used only if the user chose it, after showing the cost.
- Never invent a customer, number, review or quote. Every claim rests on a proof point; unknown stays unknown.
- Fewer, sharper pieces: a cadence the team can hold beats a full calendar that dies in week 2.
- Never delete or overwrite existing data without asking; results fields are never reset.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
