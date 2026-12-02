# Revival messages

A revival message reopens a known conversation because something verifiable changed. It never pretends the first conversation did not happen, and never reproaches the prospect for the loss.

## Structure (under 90 words)

1. **Hook, under 25 words**: the new fact, dated, as the prospect can check it at `evidence_url`.
2. **Bridge, one line**: why that fact changes the reason they said no.
3. **What changed on our side**, optional: only the change the user confirmed, only if it answers the loss reason.
4. **Ask**: low commitment, one question.

## By loss category

| Category | Bridge idea |
|---|---|
| timing, no_decision | "When we spoke in {month}, it was not the moment. With {fact}, it may be now." |
| budget | "Budget was the blocker in {month}; {fact} may change that." |
| competitor | "You chose {competitor} in {month}. {fact}: if it is working, ignore this." |
| price | "Price was the issue. We now have {new tier, confirmed by the user}." |
| product_gap | "You needed {gap}. It shipped in {month}." |

## Check, in code

Fail on the first broken rule; return `pass` otherwise:

- the draft is 90 words or more, or the hook is 25 words or more;
- a banned word: revolutionary, game-changer, best-in-class, seamless, leverage, synergy, cutting-edge, unlock, supercharge, just checking in, circling back, quick question, plus the user's own list;
- a number not found in the allowed set: the signal `evidence`, the `lost_deal` record, the user's step 1 answers, the day, month number and year of `signal.event_date` and `lost_deal.lost_on`, and the template's fixed call length `15` (a hyphenated form such as `15-minute` counts as its number);
- a capitalised name not found in the prospect's name, company, contact, competitor, the evidence, the user's answers, or the month names (in the draft's language) of `signal.event_date` and `lost_deal.lost_on`; the first word of a sentence and "I" are not names;
- no `evidence_url`.

A draft that fails twice is replaced by the plain template:

```
Subject: {company} and {fact short}
Hi {first name}, I saw {fact} ({month}). When we spoke in {lost month}, {loss reason in their words} was the blocker. Is it worth a fresh 15-minute look?
```

## Examples

- **B2B SaaS**: "Hi Marta, saw the ops manager job post on your site this week, which mentions replacing your scheduling tool. In March you went with another tool; if it is working, ignore this. Worth comparing notes for 15 minutes?"
- **Local services**: "Hello Mr Dubois, congratulations on the new office on Rue Pasteur. In May the monthly cleaning quote felt high for one site; with two, the per-site price drops. Shall I send an updated quote?"
- **Agency**: "Hi Leo, congrats on the seed round announced on October 3. When we pitched in June, budget was on hold. Open to a 15-minute refresh of the plan?"
- **Ecommerce**: "Hi Sana, saw your second shop opening in Lyon. Your last wholesale order was in 2025; want this season's catalogue with the new minimums?"
