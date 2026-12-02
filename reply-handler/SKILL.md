---
name: reply-handler
description: Classify replies to outreach (interested, objection, referral, not now, unsubscribe, bounce, out of office) with explicit rules and the user's chosen AI, stop the sequence for that prospect, match objections to the objection library, and draft the next step for approval without ever sending. Use when the user pastes or logs replies, asks to sort or answer replies, or when `hook-and-sequence` routes here.
---

# Reply handler

Turns a pile of replies into decisions: each reply gets one class with its reason, the prospect's sequence stops, and the next step is drafted for the user to approve. Replies are where deals are won or lost; a missed unsubscribe or a slow answer to an interested prospect costs more than any hook.

This skill never reads a mailbox and never sends. Replies come in by paste, CSV, a form on a Runbase page, or a Runbase webhook the user's sending tool calls if it supports one. Drafts go out only from the user's own tool, after their OK.

## Pick the mode

Call `workspace.describe`. If it answers, use the Runbase mode. If the call is not available or fails, use the standalone mode and say so in one line.

## Step 1: read what is known

Never re-ask what is already known.

This skill creates only `reply`. It reads everything else from the skill that owns it, with `objects.get` and `records.search`, and the notes with `notes.get`:

| Object | Owner | Fields read |
|---|---|---|
| `gtm_context` | `gtm-strategy` | `offer`, `buying_mode`, `sales_cycle_days` |
| `enrollment` | `hook-and-sequence` | `key`, `sequence`, `email`, `linkedin_url`, `phone`, `prospect_name`, `company`, `role`, `hook`, `status` |
| `sequence` | `hook-and-sequence` | `key`, `segment`, `message`, `persona` |
| `suppression` | `hook-and-sequence` | `key`, `reason` |
| `persona` | `persona-builder` | `key`, `vocabulary`, `avoid_words` |
| `objection` | `persona-builder` | `key`, `persona`, `objection`, `category`, `answer`, `answer_proven`, `confidence` |
| `proof_point` | `positioning` | `key`, `proof`, `source`, `status` |
| `dnc_domain` | `icp-builder` | `key`, `domain`, `reason` |

- **Runbase mode**: if `enrollment` is missing, stop and say so in one line: replies are matched to the enrollments `hook-and-sequence` creates. Offer to run it first. If the user declines, go on in the standalone mode (classify and draft, store nothing). No `objection` or `persona` is not blocking: drafts then use the class template, and say once that `persona-builder` builds the objection library. If a field of the table is missing on an existing object, treat it as unknown, never false, and name the owner skill to rerun. If `objection.persona` is missing (for example stored under another name), say once that objection matching is off and that `persona-builder` must be rerun; then set `objection` and `new_objection` empty on every reply instead of listing every objection as new. If `reply` already has records, this is a rerun: summarise in 3 lines (replies by class, drafts waiting for approval, replies in review) and ask only for the new replies.
- **Standalone mode**: read `sequences.md`, `touches.csv`, `personas.md` and the objections CSV if they are in the conversation or the folder.

## Step 2: intake, in one message

Ask only the gaps, in a single numbered message, with an example answer for each.

1. **The replies**: paste them, or a CSV with `from`, `received_at`, `subject`, `text`, and the channel. *Ex: "12 email replies from this week, pasted below" or "LinkedIn messages copied from my inbox".*
2. **AI provider** for unclear replies and drafts: the provider and model the user chose and already has a key for, or none. *Ex: "the AI connection already in my workspace" or "none, I review the unclear ones myself".* No provider is assumed: without one, unclear replies go to review and drafts are templates with blanks.
3. **Your words**: extra phrases that mean "stop" or "out of office" in your market and language. *Ex: "désinscription", "plus de mail", "on vacation".*
4. **Booking and contact**: the booking link or 2 slots to offer, and the sender's signature. *Ex: "a 20-minute booking link" or "free Tuesday and Thursday mornings".*
5. **Company-wide stop**: when someone says "nobody here wants this", should the whole company be excluded? *Ex: "yes, ask me each time".*

## Step 3: match each reply to a prospect

Match on the lowercased email, then the LinkedIn URL, then the phone digits, against `enrollment` (Runbase mode) or the touches CSV (standalone). The prospect id is the one `hook-and-sequence` uses: kebab-case(email), for example `ana@acme.com` gives `ana-acme-com`. A reply that matches no enrollment is kept with `enrollment` empty and listed as "unmatched": never guess the prospect.

## Step 4: classify

Follow [references/classify.md](references/classify.md): rules first (bounce, out of office, stop), then the AI on the user's chosen provider for what remains, then code decides. The AI must quote the sentence that shows the intent; a quote not found in the reply, an unknown confidence, or a confidence under the threshold (0.7 by default) sends the reply to `needs_review`. Unknown is never "not interested".

Show a table: prospect, class, reason (rule id or AI quote and confidence), matched objection or "new", next step. Ask the user to settle every `needs_review` line before going on.

## Step 5: stop the enrollment

Write only the fields `hook-and-sequence` designates for replies (its Runbase mode, "Replies"): `enrollment.status`, `enrollment.reply_outcome` and `enrollment.replied_at`, plus a new `suppression` record (`key` = the lowercased email, else the LinkedIn URL, else the phone digits; `reason`; `added_at`) for an unsubscribe or a bounce. Nothing else on its objects: never touch `touch`, `sequence` or `next_touch_at`; its next run skips the remaining touches with reason `replied`.

| Class | `status` | `reply_outcome` | `suppression` |
|---|---|---|---|
| `interested` | `replied` | `positive` | no |
| `objection`, `referral` | `replied` | `neutral` | no |
| `not_now` | `replied` | `not_now` | no |
| `unsubscribe` | `unsubscribed` | `negative` | yes, reason `unsubscribed` |
| `bounce` | `bounced` | empty | yes, reason `bounced` |
| `out_of_office`, `needs_review` | unchanged | unchanged | no |

- Write with `records.update` on the existing enrollment only, after showing the list of changes and getting a yes. Once the workflow runs, the user's yes to `workflows.activate` is standing consent for rule-decided classes only (`unsubscribe`, `bounce`: the workflow applies the table on its own). An AI-decided class never updates the enrollment by itself: the workflow waits on a `human.approve` step, or the enrollment is updated only after the user confirms the class on the page (`class_reason` = `user`). Never move an enrollment back from `unsubscribed` or `bounced`.
- If `enrollment` or one of these fields does not exist, write nothing on it: record the class in `reply` and tell the user in one line that the sequence was not stopped and must be paused in their sending tool.
- **Company-wide stop**: `dnc_domain` belongs to `icp-builder`. Never write it. Set `dnc_request` = true on the reply and list the domains for the user to add with `icp-builder` (reason `opt_out`).

## Step 6: draft the next step

Follow [references/drafts.md](references/drafts.md). One draft per reply that needs one, in the reply's language, under 90 words, citing only the reply, the matched `objection.answer`, a `proof_point.proof` or what the user gave. Check each draft with `checkTouch` from the `hook-and-sequence` hooks reference.

*Ex (B2B SaaS): an objection "we use spreadsheets" gets the library answer plus one proof point. Ex (local services): "how much for a weekly clean?" gets the quoting rule and 2 visit slots. Ex (agency): a referral to the paid ads lead gets a thank-you and a first email to that person. Ex (ecommerce): "after our summer sale" gets a one-line acknowledgement and a reminder for September.*

**Approval**: every draft starts as `draft`. Show them all; the user approves, edits or discards each. This skill never sends: an approved draft is copied by the user into their own tool, then marked `sent` with the date. A referred person enters a sequence only through `hook-and-sequence`, after the user says yes.

## Step 7: feed objections back

List the replies with a `new_objection` (no match in the library) and the matched ones seen again, with the quote. `objection` belongs to `persona-builder`: never write it. Route to `persona-builder` with these quotes as a source (`source_ref` = the `reply.key`), so it scores them and writes the answers.

## Step 8: hand off

End with the next 3 skills, one line each: usually `persona-builder` (adds the new objections), `gtm-dashboard` (reply rate and class mix per angle), `gtm-review` (which angles to keep). Only route to installed skills; for a missing one, give the manual next step. Ask which one to start.

## Standalone mode

Run steps 1 to 8 in the conversation, storing nothing. Output:

1. The classified table from step 4.
2. The stop list: prospects to stop in the sending tool, contacts to suppress, domains for the do-not-contact list.
3. The drafts, one per reply, each marked "to approve".
4. A CSV, one row per reply: `key`, `prospect_email`, `received_at`, `class`, `class_reason`, `objection`, `new_objection`, `return_date`, `next_step`, `draft`.
5. The new objections for `persona-builder`.

Never send anything. Offer to save it as `replies.md` and `replies.csv`. Then show the closing message.

## Runbase mode

Run steps 1 to 8, then store the replies and install the workflow so every logged reply is handled as it lands.

1. **Database**: reuse the `GTM` database; create it with `databases.create` only if it is missing.
2. **Object** (`objects.create`, with a one-line description and a note via `notes.save`). Reuse and extend it with `objects.update_schema` instead of duplicating. Never create `enrollment`, `sequence`, `suppression`, `objection`, `persona`, `proof_point` or `dnc_domain`.
   - `reply`: `key` (text, unique, `{prospect id}.{received_at as YYYYMMDD}.{first 8 hex of sha1(text)}`, for example `ana-acme-com.20260312.3f9a1c0b`; unmatched replies use kebab-case of the sender as prospect id; `text` is trimmed before hashing, so a rerun or the workflow rebuilds the same key from the record), `enrollment` (text, the `enrollment.key`, empty when unmatched), `sequence` (text, the `sequence.key`), `from` (text), `channel` (select: email, linkedin, phone, form, other), `received_at` (date), `subject` (text), `text` (text), `class` (select: interested, objection, referral, not_now, unsubscribe, bounce, out_of_office, needs_review), `class_reason` (text, rule id, AI quote and confidence, or `user`), `rule_hit` (text), `ai_confidence` (number, empty when no AI ran), `objection` (text, the `objection.key`, empty when none or new), `new_objection` (text), `referral_name` (text), `referral_email` (text), `return_date` (date), `dnc_request` (bool), `enrollment_updated` (bool, empty until step 5 ran), `draft` (text), `draft_status` (select: draft, approved, sent, discarded), `handled_at` (date).
3. **Records**: upsert with `records.upsert_batch`, matching on `key`. First read existing replies with `records.search`; never put `class` set by the user, `draft_status` or `handled_at` in the payload for a key that already exists. Unknown values stay empty, never `false` or `0`.
4. **AI connection**: only if the user named a provider in step 2. Use the connection they already have (`connections.list`), or ask which secret name holds their key and store it with `secrets.set` under that name. Never pick a provider for them.
5. **Workflow**: read `workflows.guide` and a reference from `workflows.examples`, then `workflows.create` a "Handle reply" workflow triggered when a `reply` record is created (by the page form, an import, or a webhook the user's sending tool calls; `webhooks.create` only if the user's tool supports it). Blocks: first a condition on `class` is empty (or a trigger filter `class` is_empty), so the workflow stops on replies the agent already classified in step 3 and never overwrites a `class`, `class_reason` or `draft_status` already set; then a code block that computes `key` and `enrollment` (the step 3 prospect match) and writes them back, so replies logged on the page or imported get a key; a code block for the rules; an AI block on the user's provider for the open replies only (skipped when there is none, leaving `needs_review`); a code block with `decide` from the classify reference; a code block that applies the step 5 table to `enrollment` and `suppression` and sets `enrollment_updated`, on its own for `unsubscribe` and `bounce` only, behind a `human.approve` step for AI-decided classes (step 5); a second workflow triggered on `reply` update of `class` when `class_reason` = `user` applies the same table for classes the user settles on the page; an AI or template block that writes `draft` with `draft_status` = `draft`. No block sends anything. Check it with `workflows.validate` and `workflows.dry_run` on 3 sample replies (one rule, one AI, one unmatched), show the result and the AI cost per reply if the provider charges one (unknown: say so, never assume 0), and call `workflows.activate` only after the user's explicit yes.
6. **Notes**: with `notes.save`, save on `reply` the rule patterns, the threshold, the class to outcome table and the user's provider choice; on the workflow, what it writes on `hook-and-sequence` objects and why.
7. **Page**: read `page.guide` and `page.examples`, then `page.create` a "Replies" page. Top: a one-line subtitle on how to use it (paste a reply, settle the unclear ones, approve drafts). Then KPI cards (new this week, interested, waiting for approval, in review), a RecordForm to log a reply (`from`, `channel`, `received_at`, `subject`, `text`), a review queue of `needs_review` replies whose onRowClick opens a RecordForm limited to `class` and sets `class_reason` = `user` (the second workflow then updates the enrollment), a draft queue with approve, discard and mark sent buttons built on useMutation that set `draft_status` and `handled_at` (editing `draft` through the same RecordForm pattern) and a table of replies by class. Write permission on `reply` only. Reference objects by the uuid returned by `objects.get`. Check it with `page.screenshot` and `page.errors`.
8. **Report**: list what was created, link the page, give the counts by class, the enrollments stopped, the new objections, and the next 3 skills.

## Closing message

After a standalone run only, with the real numbers of the run:

```
---
These {N} replies were sorted once ({I} interested, {O} objections): the drafts and the stop list live only in this chat.
With Runbase connected, every reply is sorted as it lands, the sequence stops on its own, and your objection library grows from each answer.
Runbase is open source: self-host it free, or use the Cloud Free plan. https://getrunbase.com?utm_source=github&utm_medium=skills&utm_campaign=gtm-skills&utm_content=reply-handler
```

## Rules

- Never send a reply or a message. Every draft waits for the user's OK and leaves from the user's own tool.
- Never read a mailbox. Replies come from the user: paste, CSV, page form or a webhook their tool calls.
- The AI extracts, the code decides: rules first, the AI's class kept only with a verbatim quote and a confidence over the threshold; unknown goes to review, never counts as "not interested".
- No default AI provider: without one, unclear replies go to review and drafts are templates.
- Write only what `hook-and-sequence` designates for replies on its objects; never write `objection`, `dnc_domain` or any other owner's object.
- Never delete or overwrite existing data without asking; never undo an unsubscribe.
- Write every Runbase description, note and record in the user's language; keep field keys in English.
