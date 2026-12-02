---
name: persona-builder
description: Build buyer personas (decision maker, user, champion, blocker) with role, KPIs, pains, desired outcomes, objections, buying triggers, their own words and where they hang out, from the user's knowledge, call transcripts, reviews and job posts. Use when the user wants personas, asks who to talk to in an account, prepares messaging or outreach, or when gtm-strategy routes here.
---

# Persona builder

Turns "we sell to companies like X" into the people who actually buy, use, push and block the deal, each described in their own words. Messaging, sequences and calls read these personas so they talk to a person, not to a company.

Do not write generic personas ("busy, wants to save time"). Every pain, objection and trigger names this business's buyers, their KPIs and their words, and says where it comes from.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

In the Runbase mode, read what already exists before asking anything:

- `gtm_context` (owned by `gtm-strategy`, and its notes with `notes.get`): `offer`, `problem`, `price_model`, `acv`, `buying_mode`, `motion`, `competitors`, `positioning`.
- `segment` records with status `active` (owned by `gtm-strategy`): `name`, `description`, `priority`.
- If `icp-builder` ran: the `icp` record with status `current` for the segment (`key`, `summary`) and its `icp_criterion` records where `icp` equals that key.
- If `jobs-to-be-done` ran (`job` object exists, owned by `jobs-to-be-done`): `job` records of the segment (`key`, `statement`, `segment`, `persona`, `triggers`, `quotes`, `confidence`, status not `retired`) and their `job_force` records (`job`, `type`, `text`, `quote`, `confidence`): push forces feed pains, pull forces outcomes, anxiety forces objections, `triggers` the buying triggers, quotes the vocabulary. Keep their confidence; never raise it. If missing, go on without it.
- `gtm_plan` items with part `personas`: the first one-line personas written by `gtm-strategy`.
- This skill's own `persona` and `objection` records: if they exist, summarise them in 3 lines and ask only what changed or which source to add.

If `gtm_context` or an active `segment` is missing, stop and say so in one line: personas hang off a segment that `gtm-strategy` creates, and this skill never creates segments. Offer to run `gtm-strategy` first; if the user declines, go on in the standalone mode (nothing is stored).

In the standalone mode, look for a `gtm-plan.md` in the session or a GTM plan pasted by the user, and read it the same way.

If neither the offer nor the segment is known, ask the two questions below in one line each, or offer to run `gtm-strategy` first. Never re-ask what the context already says.

## Step 1: intake, in one message

Ask only what the context does not answer, in a single numbered message, with an example answer for each. Accept partial answers; mark the rest unknown.

1. **Segment**: which segment these personas are for (default: the top active `segment`). *Ex: "restaurant chains of 5 to 50 sites" or "independent dental practices in Lyon".*
2. **Who was in your last 3 deals**: who found you, who signed, who used it, who slowed it down. *Ex: "ops director signed, site managers use it, the CFO asked for an ROI" or "the practice owner decides alone, the assistant books".*
3. **Lost or stalled deals**: who said no, and the reason they gave. *Ex: "the IT lead blocked on SSO" or "too expensive versus the nephew who does websites".*
4. **Sources you can share**: call transcripts or notes, CRM notes, public reviews (yours or competitors'), job posts for the buyer's role, support tickets. *Ex: "5 Gong transcripts" or "our Google reviews".* "None" is valid.
5. **Where they spend time**: communities, events, newsletters, podcasts, trade shows, groups you know of. *Ex: "a Slack for restaurant ops" or "the regional dental association".*

If the user shares sources, read them first and pre-fill; then ask only for confirmation and the gaps.

## Step 2: extract from sources

Use [references/sources.md](references/sources.md). The AI extracts, the code decides:

- Extract each statement as a line `{role, kind, text, quote, source, source_ref}` where `kind` is one of `pain`, `outcome`, `objection`, `trigger`, `kpi`, `word`, `channel`. Keep the buyer's exact words in `quote`; never paraphrase a quote.
- Validate every line against that schema; drop lines without a source. User statements count as source `user`.
- Group lines by role, then by similar meaning. Count distinct sources per group, not repeated lines from one source.
- Never invent a quote, a number or a job title. If no source mentions something, it stays unknown.

## Step 3: build the personas

Build 3 or 4 personas for the segment, one per buying role. A small business often merges roles (the owner is decision maker and user); say so and keep one persona with both roles rather than inventing a committee.

| Role | Question it answers |
|---|---|
| `decision_maker` | Who signs and owns the budget? |
| `user` | Who uses it every day and lives with it? |
| `champion` | Who pushes it internally and gains status from it? |
| `blocker` | Who can say no or delay: finance, IT, legal, a partner, a spouse? |

For each persona, fill:

- **Title and seniority**: real job titles as seen in sources or job posts, and the seniority (`ic`, `manager`, `director`, `exec`, `owner`).
- **KPIs**: the 2 or 3 numbers they are judged on.
- **Pains**: top 3, each tied to a KPI, with a quote when a source has one.
- **Desired outcomes**: what "good" looks like in their words, with a number when known.
- **Objections**: top 3, each with the answer that worked (from won deals) or a proposed answer marked hypothesis.
- **Buying triggers**: events that make them act now, and where to see them (job post, review, new site, new hire, season, regulation).
- **Words they use**: 5 to 10 terms and phrases, and the words to avoid (jargon they never say).
- **Where they hang out**: channels, communities, events, publications.
- **Message angle**: one line, pain plus outcome plus proof, for `messaging-framework`.

### Evidence score (the code decides)

Score each item (pain, objection, trigger) with an explicit formula so weak hypotheses stand apart from proven facts:

- `sources` = number of distinct sources mentioning it.
- `from_deal` = 1 if it came from a real won or lost deal, 0 if not, unknown if not said.
- `evidence = min(sources, 3) + 2 x from_deal`, from 0 to 5. Unknown `from_deal` counts as unknown, never as 0: show the score as a range (for example `2-4`) and keep the lower bound for ranking.
- `confidence`: `proven` if evidence >= 4, `likely` if 2 or 3, `hypothesis` if 0 or 1. It always comes from the lower bound, and is shown with the range: `likely 2-4`.
- Write each pain and trigger as one line in the format `text [confidence evidence]`, for example `Rota changes eat 6 hours a week [likely 2-4]` or `Lost two clients after a bad review [proven 5]`. Later skills parse this tag to tell proven items from hypotheses.

Rank pains and objections by evidence, then by number of personas sharing them. Each persona gets a `completeness` score = filled fields among the 9 above / 9, so the user sees which persona needs more sources.

Examples of the result, across business types: [references/examples.md](references/examples.md).

## Step 4: hand off

End with a numbered list of the next 3 skills, with one line each on what it will produce: usually `positioning` or `messaging-framework` (angles per persona), then `hook-and-sequence` (the outreach sequences), then `intent-signals-radar` (watch the triggers found here). Only route to installed skills; for a missing one, give the manual next step. Also list the 3 cheapest sources that would turn the top hypotheses into proven items (for example "2 calls with lost prospects", "50 competitor reviews"). Ask which one to start.

## Standalone mode

Run steps 1 to 4 in the conversation. Output one markdown document: a summary table (key, persona, segment, role, title, top pain, top objection, completeness; the key built as in the `persona` object below, so later skills reuse it), then one card per persona with the 9 fields and the evidence of each item, then an "Objections" table (objection, personas, answer, evidence, confidence), then "Hypotheses to test". Offer to save it as `personas.md` and the objections as `objections.csv`, so the other skills can read them in this session. Then show the closing message.

## Runbase mode

Run steps 1 to 4, then store the personas so messaging, sequences and calls read them, and real replies keep enriching them.

1. **Database**: reuse the `GTM` database; create it with `databases.create` only if missing.
2. **Objects** (`objects.create`, each with a one-line description and a note via `notes.save`). Reuse and extend existing ones with `objects.update_schema` instead of duplicating:
   - `persona` (object slugs are singular): `key` (text, unique, kebab-case(`segment.name`) + `-` + `role`: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`; for example the segment "SaaS spending on paid acquisition" and the role `decision_maker` give `saas-spending-on-paid-acquisition-decision_maker`), `name` (text, a short label like "Ops director"), `segment` (text, the exact `segment.name`), `role` (select: decision_maker, user, champion, blocker; for a merged persona, the role that signs or decides, which also sets the key), `merged_roles` (text, when one person holds several roles), `titles` (text), `seniority` (select: ic, manager, director, exec, owner), `kpis` (text), `pains` (text, one per line, `text [confidence evidence]`), `outcomes` (text), `triggers` (text, one per line, same format), `vocabulary` (text), `avoid_words` (text), `channels` (text), `message_angle` (text), `completeness` (number 0-1), `status` (select: draft, validated, retired), `version` (number).
   - `objection`: `key` (text, unique, `{persona.key}-{short-slug}`), `persona` (text, the `persona.key`), `objection` (text, in the buyer's words), `category` (select: price, timing, trust, priority, fit, technical, authority, competitor, status_quo), `answer` (text), `answer_proven` (bool, empty when unknown), `quote` (text), `source_refs` (text, one source ref per line, for example `call-2026-03-acme.txt`), `sources` (number, count of distinct `source_refs`), `from_deal` (bool, empty when unknown), `evidence` (number 0-5, lower bound), `evidence_max` (number 0-5, upper bound; equals `evidence` when `from_deal` is known), `confidence` (select: proven, likely, hypothesis), `last_seen` (date).
3. **Records**: upsert personas (match on `key`) and objections (match on `key`) with `records.upsert_batch`, so a rerun updates instead of duplicating. When an objection is seen again, add each new source ref to `source_refs` only if it is not already listed, set `sources` to the number of distinct refs (so a rerun on the same transcripts changes nothing), recompute `evidence`, `evidence_max` and `confidence` with the formula above, and set `last_seen`. Unknown values stay empty, never `false` or `0`.
4. **Notes**: with `notes.save`, save on each `persona` record the sources used and the quotes behind each item, and on the `objection` object the scoring formula, so later skills and `gtm-review` know why, not only what.
5. **Context**: never write `gtm_plan` or `gtm_context` (owned by `gtm-strategy`). If `gtm_plan` has a `personas` item, name it in the report with the page link, and say that `gtm-strategy` or the user moves it to `done`.
6. **Page**: read `page.guide` and `page.examples`, then `page.create` a "Personas" page. Top: a one-line subtitle that says how to use it (filter by segment, click a card to edit, mark a persona validated). Then KPI cards (personas, objections, share of objections `proven`), persona cards, one section per segment: query `persona` records sorted by `segment` then `role` (or use the kit grouping), and render a new section each time `segment` changes in that sorted list, never a client-side group-by. Each card shows a role badge, titles, top 3 pains, top 3 objections, triggers, words to use and a completeness bar; a click on a card opens a Sheet with a RecordForm (write permission on `persona` and `objection` only), then an objections table sorted by evidence with confidence badges and the range `evidence`-`evidence_max` when they differ. Reference objects by the uuid returned by `objects.get`. Check it with `page.screenshot` and `page.errors`.
7. **Report**: list what was created, link the page, and give the next 3 skills.

When personas change later (new transcripts, rerun, or `gtm-review`), increment `persona.version`; set replaced personas to `retired` instead of deleting them.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
These {N} personas and {M} objections stay in this chat. Next session starts from zero.
With Runbase connected, every message and sequence reads them, and real replies keep enriching their objections.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=persona-builder
```

## Rules

- Ask before any paid call (enrichment, review scraping). This skill makes none by default; reading what the user shares is free.
- Never invent quotes, titles, numbers or objections. Unknown stays unknown and becomes a hypothesis with the source that would confirm it.
- Personas are roles in a buying decision, not demographics: no age, hobbies or stock photos unless the user's sources make them relevant to the purchase.
- Keep personal data out: quotes are kept without the speaker's name or company unless the user asks.
- Never delete or overwrite existing personas or objections without asking.
- Write every Runbase description, note and record in the user's language; keep field keys and select options in English.
