# Drafting the next step

One draft per classified reply. Drafts are never sent by this skill: the user approves, edits or discards each one, then sends it from their own mailbox or tool.

## Next step per class

| Class | Next step | Draft |
|---|---|---|
| `interested` | Book the call or send what was asked | Short answer to the exact question, 2 time slots or the booking link the user gave, no new pitch |
| `objection` | Answer once, with proof | The `answer` of the matched `objection` record, rewritten in 3 to 5 sentences, plus one `proof_point` if the record cites one; for a new objection, a holding answer the user completes |
| `referral` | Thank, then contact the referred person | A one-line thank-you to the prospect, and a draft first email to the referred person that names who referred them; the referred person is added to a sequence only through `hook-and-sequence`, after the user says yes |
| `not_now` | Come back at the date | A one-line acknowledgement, and a reminder on `return_date` (unknown date: ask the user, never guess) |
| `unsubscribe` | Stop, confirm if the law or the user requires it | A one-line confirmation, or no draft if the user prefers silence |
| `bounce` | Find another contact | No draft; list the company for `lead-enrichment` |
| `out_of_office` | Wait | No draft; the sequence goes on |

## Draft rules

- Under 90 words, in the language of the reply, in the persona's vocabulary (`persona.vocabulary`, `persona.avoid_words`).
- Cite only what the prospect wrote, the `objection.answer`, a `proof_point.proof` or what the user gave. No invented name, number, client or date: check it with `checkTouch` from `hook-and-sequence` references (allowed sources: the reply, the answer, the proof point, the sender identity).
- No pressure, no fake urgency, no "just following up".
- The draft is written by the agent in the conversation, or by an AI block with the provider the user chose. Without a provider, the draft is the template of the class with blanks for the user.

## Examples

- **B2B SaaS, objection "we already use spreadsheets"**: "Fair point, spreadsheets work until the third site. {proof_point: Fresh Bowl cut weekly scheduling from 5 hours to 40 minutes after their 4th site.} Worth 20 minutes to see if you are there yet?"
- **Local services, interested**: "Thanks Sophie. A weekly clean of 200 m2 is quoted after a 15-minute visit. Tuesday 10:00 or Thursday 14:00?"
- **Agency, referral**: to the prospect "Thanks Marc, I will reach out to Paul." To Paul: "Marc Dubois suggested I contact you about your paid ads..."
- **Ecommerce, not now**: "Understood, I will come back after your summer sale, early September."
