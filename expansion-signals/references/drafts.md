# Next steps and drafts

One next step per flagged account (`at_risk` or `expand`), chosen by rule, drafted for the user to approve. Nothing is ever sent by this skill.

## Pick the play (code)

| status | top hit family | play | next step |
|---|---|---|---|
| `at_risk` | billing | `fix_billing` | short note on the failed payment, with the link to update the card |
| `at_risk` | usage | `re_onboard` | offer a 20-minute session on the feature they stopped using |
| `at_risk` | support | `escalate` | owner call within 48 h, acknowledge the open tickets by number |
| `at_risk` | reviews or site_change | `check_in` | call to ask how it is going, citing the observed change |
| `expand` | usage or billing | `upgrade` | propose the next plan, seats or volume tier, with the numbers |
| `expand` | new_location or hiring | `extend` | offer to set up the new site or team |
| `expand` | site_change | `add_on` | offer the add-on that fits the change (new store, new language) |

"Top hit family" = the family of the hit rule with the highest `weight x freshness`. The user can rename plays and next steps; the code still picks them.

## Draft rules

- In the customer's language, under 90 words, from the account owner.
- Cite only facts the customer can verify: their own usage numbers, their invoice, their ticket numbers, their public review or site. Never quote an internal score ("your churn risk is 72").
- Name no price or discount the user did not give. An upgrade draft states the plan or tier the user configured.
- A `proof_point.proof` (owner `positioning`) may be cited when its segment matches.
- No banned words from the `hook-and-sequence` hooks reference when it is installed; otherwise no "just checking in", "touch base", "quick question".

## Examples

- **B2B SaaS, `upgrade`**: "Hi Marta, your team now schedules 46 of the 50 seats in your plan, and Lyon 3 opened this month. Want me to move you to the 75-seat tier before the new managers start? I can do it today, no change to your setup."
- **Local services, `escalate`**: "Hello Mr Diaz, I saw the two complaints logged on 4 and 18 November for the 2nd floor. I would like to come by on Thursday to fix the schedule with you."
- **Ecommerce, `fix_billing`**: "Hi Sam, the November payment for your returns plan did not go through. You can update the card here: {billing link}. Your returns portal stays live meanwhile."

## Approval

Every draft starts with `draft_status` = `draft`. The user approves, edits or discards each one on the page or in the chat. An approved draft is copied by the user into their own tool, then marked `sent` with the date. A new draft for an account is written only when the status or the top hit changes, never on every run.
