# Sources and extraction

Read the sources the user shares, in this order of value. Each one has a different bias: say which ones were used.

| Source | Best for | Bias to watch |
|---|---|---|
| Call transcripts and notes (won and lost) | Objections, words, triggers, who was in the room | Only deals that reached a call |
| CRM notes and lost reasons | Objections, blockers, timing | Written by the seller, short, often polite reasons |
| Public reviews of the user and competitors (G2, Capterra, Google, Trustpilot, app stores) | Pains, outcomes, words, switching triggers | Extremes: very happy or very angry |
| Job posts for the buyer's role | Titles, KPIs, tools, seniority, team size | Ideal role, not the real one |
| Support tickets and onboarding emails | User pains, words | Users, rarely decision makers |
| Communities, forums, subreddits, groups | Words, channels, pains | Vocal minority |
| The user's own knowledge | Everything | Their own assumptions: count it as one source |

## Extraction line

Each extracted line is validated against this schema; a line that does not match is dropped.

```json
{
  "role": "decision_maker | user | champion | blocker | unknown",
  "kind": "pain | outcome | objection | trigger | kpi | word | channel",
  "text": "short normalised statement",
  "quote": "exact words from the source, or empty",
  "source": "transcript | crm | review | job_post | support | community | user",
  "source_ref": "file name, URL or deal name",
  "from_deal": true
}
```

`from_deal` is `true` for a real won or lost deal, `false` for a source with no deal (a review, a job post), and absent when not known. Absent stays unknown in the score.

## Grouping

- Two lines are the same item when they describe the same cause, not only the same words ("too expensive" for a 3-person team and "no budget this quarter" are price and timing: two items).
- Count distinct `source_ref` per item. Ten quotes from one call count as one source.
- A role mentioned only by the user and by no other source stays a hypothesis.

## Objection categories

`price`, `timing`, `trust` (no proof, unknown vendor), `priority` (other projects first), `fit` (missing feature, wrong size), `technical` (integration, security, SSO), `authority` (not their decision), `competitor` (already using one), `status_quo` (spreadsheet, intern, do nothing).
