# Classifying a reply

The AI extracts, the code decides. Rules run first; the AI is called only for what the rules leave open, and only with the provider the user chose. Its output is validated against a schema, then code turns it into a class.

## Classes

| Class | Meaning | Stops the enrollment | `reply_outcome` written to `enrollment` |
|---|---|---|---|
| `interested` | Wants a call, a quote, a demo, a price, more info | yes, `replied` | `positive` |
| `objection` | Pushes back with a reason (price, timing, tool in place, fit, trust) | yes, `replied` | `neutral` |
| `referral` | Points to someone else ("talk to Marta, she runs ops") | yes, `replied` | `neutral` |
| `not_now` | Not now, come back later, with or without a date | yes, `replied` | `not_now` |
| `unsubscribe` | Asks to stop, remove, not be contacted, or is hostile | yes, `unsubscribed` | `negative` |
| `bounce` | Delivery failure (mailer-daemon, address not found) | yes, `bounced` | empty |
| `out_of_office` | Automatic absence reply | no | empty |
| `needs_review` | Rules and AI disagree, or confidence is too low | no, until the user picks a class | empty |

One reply gets one class. When a reply holds two (an objection and a referral), the stronger one wins in this order: `unsubscribe`, `bounce`, `interested`, `referral`, `objection`, `not_now`, `out_of_office`.

## Step 1: rules (code, no AI)

Lowercase the subject and body, remove accents, then test in this order. The first match decides, and its rule id is stored in `rule_hit`. Patterns are examples: show them to the user, add their language and their words, and store the final list in the note on `reply`.

```js
const RULES = [
  { id: "bounce", cls: "bounce", from: /mailer-daemon|postmaster/, text: /(delivery (status notification|has failed)|address not found|undeliverable|user unknown|non remis)/ },
  { id: "ooo", cls: "out_of_office", text: /(out of (the )?office|on (annual )?leave|absent until|auto(matic)?[- ]?reply|reponse automatique|en conges|absent(e)? jusqu)/ },
  { id: "stop", cls: "unsubscribe", text: /(unsubscribe|remove me|stop (emailing|contacting)|do not (contact|email)|not interested, stop|desinscri|ne plus (me )?contacter|retirez[- ]moi)/ },
];

function classifyByRules(reply) {
  const text = norm(`${reply.subject ?? ""}\n${reply.text}`);
  const from = norm(reply.from ?? "");
  for (const r of RULES) {
    if ((r.from && r.from.test(from)) || r.text.test(text)) return { cls: r.cls, rule_hit: r.id };
  }
  return null; // open: go to step 2
}
const norm = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
```

Rules only decide the classes that cost the most when wrong (an unsubscribe missed means mailing someone who said stop). Everything else goes to step 2.

## Step 2: extraction (AI, user-chosen provider)

No default provider. In the conversation, the agent itself reads the reply. In a Runbase workflow, the AI block uses only the provider and model the user named in the intake; if none is named, the workflow stops at `needs_review` and the user classifies on the page.

Ask for this JSON, nothing else:

```json
{
  "intent": "interested | objection | referral | not_now | unsubscribe | out_of_office | other",
  "confidence": 0.0,
  "quote": "the sentence of the reply that shows the intent, copied verbatim",
  "objection_text": "the objection in the prospect's words, or null",
  "objection_category": "price | timing | trust | priority | fit | technical | authority | competitor | status_quo | null",
  "referral_name": "name or null",
  "referral_email": "email or null",
  "return_date": "YYYY-MM-DD or null"
}
```

## Step 3: decision (code)

```js
function decide(rules, ai, reply, threshold = 0.7) {
  if (rules) return { cls: rules.cls, reason: `rule ${rules.rule_hit}` };
  if (!ai) return { cls: "needs_review", reason: "no AI provider chosen" };
  const allowed = ["interested", "objection", "referral", "not_now", "unsubscribe", "out_of_office"];
  if (!allowed.includes(ai.intent)) return { cls: "needs_review", reason: `AI intent ${ai.intent}` };
  // The quote must be in the reply: an invented quote means an invented class.
  if (!ai.quote || !norm(reply.text).includes(norm(ai.quote).trim())) return { cls: "needs_review", reason: "quote not found in reply" };
  if (typeof ai.confidence !== "number" || ai.confidence < threshold) return { cls: "needs_review", reason: `confidence ${ai.confidence ?? "unknown"}` };
  if (ai.intent === "referral" && !ai.referral_name && !ai.referral_email) return { cls: "needs_review", reason: "referral without a name or email" };
  if (ai.return_date && !/^\d{4}-\d{2}-\d{2}$/.test(ai.return_date)) ai.return_date = null; // unknown, not false
  return { cls: ai.intent, reason: `AI ${ai.confidence}: "${ai.quote}"` };
}
```

- `threshold` defaults to 0.7; the user can change it, and the value is stored in the note on `reply`.
- A missing value (no confidence, no return date) is unknown: it sends the reply to review, it never counts as "no".
- `needs_review` replies never touch the enrollment. The user picks the class on the page or in the chat; the skill then applies it as if the rules had decided, with `class_reason` = `user`.

## Matching the reply to an objection

For a reply of class `objection`, compare `objection_text` with the `objection` records of the prospect's persona (owner `persona-builder`). Match in code: normalise both texts, and take the record whose `category` equals `objection_category` and whose `objection` shares the most words of 4 letters or more with `objection_text`. A match needs at least 2 shared words; otherwise the objection is new: store its text in `new_objection` and list it for `persona-builder`. Never create or edit an `objection` record.

## Examples

| Business | Reply | Class | Why |
|---|---|---|---|
| B2B SaaS | "We signed with another scheduling tool in January, renewal is in December." | `not_now` | return date 2026-12-01 found; an objection with a date is a not_now |
| Local services | "How much for a weekly clean of a 200 m2 office?" | `interested` | asks for a price |
| Agency | "Not me, Paul Leroy handles our paid ads." | `referral` | name given |
| Ecommerce | "Please remove me from your list." | `unsubscribe` | rule `stop` |
| Any | "I am on leave until 12 May, limited access to email." | `out_of_office` | rule `ooo` |
