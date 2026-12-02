# Sequences: shape, volume and examples

## Shape

3 to 5 touches over 2 to 3 weeks, one angle for the whole sequence. Each touch has one job.

| Step | Day | Channel | Job |
|---|---|---|---|
| 1 | 0 | email | hook + body + CTA from the `message` |
| 2 | 2 | linkedin | invitation, no pitch, no link (manual task) |
| 3 | 5 | email | one proof from the `proof_point` the message cites, same CTA |
| 4 | 9 | linkedin | short message if the invitation was accepted (manual task) |
| 5 | 14 | email | break-up: one line, easy "not now" reply |

Drop LinkedIn steps when the persona's `channels` does not list LinkedIn or the user does not use it. Local services often swap LinkedIn for a phone call or a visit task (touch channel `phone` or `visit`, a manual task like LinkedIn, with a short script checked by `checkTouch`); ecommerce B2B buyers often answer email only.

## Lengths

- Subject: under 6 words, lowercase, no clickbait. *Ex: "lyon site schedule", "june inspection".*
- Email 1: under 90 words including the hook. Follow-ups: under 60 words. Break-up: under 30 words.
- One CTA per email, the one from the `message`.

## Volume and timing (code)

```
due_at(step) = enrolled_at + step.day, moved to the next sending day if needed
new_per_day  = max(0, daily_cap - follow_ups_due_today)
days_to_done = ceil(prospects / max(1, average new_per_day)) + last_step_day
emails_total = prospects_with_email x email_steps
cost         = emails_total x cost_per_email   (unknown cost stays unknown)
```

Follow-ups always come first, so a sequence never stalls halfway for prospects already contacted. When `new_per_day` is 0 for 3 sending days in a row, say the cap is too low for the list and propose a higher cap or a smaller list.

Starting caps when the user has none (they must still confirm): 20 to 30 cold emails per sending address per day, 10 to 15 LinkedIn invitations per day. Lower for a new domain or address.

## Stop conditions

An enrollment stops (remaining touches `skipped`) when:

- a reply is logged (any outcome, `not_now` included);
- the contact unsubscribes, bounces or complains (also added to `suppression`);
- the contact becomes a customer or is in another active sequence;
- the user stops it.

## Examples

- **B2B SaaS**, ops directors of restaurant chains, angle `trigger`: 4 touches (email, LinkedIn, email with proof "cut scheduling from 6 h to 40 min at 3 chains", break-up), cap 30 a day.
- **Local services**, dental clinics, angle `risk`: 3 emails plus a phone task on day 7, cap 20 a day, Tuesday to Thursday mornings.
- **Agency**, founders of seed-stage SaaS, angle `pain`: email, LinkedIn invitation, LinkedIn message, email break-up; LinkedIn tasks done by the founder by hand.
- **Ecommerce** (B2B wholesale), shop owners, angle `outcome`: 3 emails over 10 days, sample offer as CTA, cap 40 a day.
