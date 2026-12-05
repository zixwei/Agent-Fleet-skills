---
name: hardware-retro
description: This skill should be used when the user asks for a "retro", "lessons learned", "post-mortem" or "what went wrong" after a board revision, an order, a bring-up, a firmware release or a field problem. It traces each problem to the earliest step that could have caught it and turns it into an automatic check, a rule, a question for the next interview or a recorded lesson.
---

# Retro: turn each problem into a check

A lesson that lives in someone's memory gets repeated. A retro is finished when every problem has a fix that works without anyone remembering it.

## Steps

1. **Collect the records, not the recollections.** Ticket results, review findings, ERC and DRC reports, bench logs and photos, rework notes, order and delivery messages, change records, this session. Ask the user for what happened off the screen.
   Done when each problem named below has at least one record behind it.

2. **List the problems.** For each: what happened, the evidence, what it cost (days, money, a respin), the phase where it was introduced and the phase where it was found.

3. **Find the escape point**: the earliest step that could have caught it. In order: interview, spec, calculation or simulation, build check, review, order check (stock, the fab's placement preview), bring-up plan, production test. The distance between "introduced" and "could have been caught" is what the fix closes.

4. **Choose the fix**, the cheapest lasting one first:

   | The problem was | Fix | Where it lives |
   |---|---|---|
   | checkable from the files (a pitch, a missing pull-up, a capacitor too far, a rotation, a track width) | an automatic check | a threshold for `board-review/scripts/kicad_review.py` in `boulder.toml`, an assert in the board's `placement.py`, a host test, a line in the build script |
   | a judgement (a layout choice, a part trade-off) | a rule with its reason | the project's review checklist or standing rules |
   | information nobody asked for (the loads were inductive) | a question | the project's question list for the next interview or questionnaire |
   | order or timing (ordered before the review, a long-lead part found late) | a gate | a ticket in the project's standard ticket set |
   | the tools (a version, a blocked download) | a setup note | the project README and the traps of the next handoff |
   | a one-off (a parcel lost) | a record only | the lessons file |

   A check beats a rule; a rule beats a note.

5. **Present** the problems, the most expensive first: problem, cause, escape point, proposed fix, where it goes, effort. Add two or three things that worked and should stay as they are.

6. **Apply what the user chooses** in the project: the configuration, the tests, the checklist; a ticket for the next revision when copper must change (`hardware-tickets`). Record every problem in `docs/lessons.md`: date, what happened, evidence, cause, fix, where it lives, status.
   A fix that belongs in a shared tool or in this plugin (a new review rule, a generator check, a template change) is written up as a proposal with its evidence for whoever maintains it; the installed plugin is a read-only copy.

7. **Close.** Done when every problem has a fix in place, a ticket for it, or a stated reason for leaving it.

## Tone

Describe steps and missing checks, not people. "The order went out before the review" names a missing gate; who clicked is not a finding.

## Next step

When this is done, say what comes next: changes that need copper become tickets for the next revision (`hardware-tickets`); a short `hardware-grilling` round covers what changed in the requirements.
