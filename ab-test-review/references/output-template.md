# Output Template

For design reviews and results reviews. Idea mode and design help are conversational and do not use this template.

The review has two parts. The **summary** is everything a busy reader needs: they can act on it without reading further. The **details** are for whoever wants to check a specific point or fix it.

```markdown
## Review: <test name>

### Summary

**Verdict:** <verdict> — <one clause: what it means here>
**Why:** <at most two sentences>
**Top fix:** <the single most valuable next action>
**Decision supported now:** <results review only: what the team can and cannot conclude today>

**Findings**
1. [<level>] <the problem in one line, in plain words>
2. [<level>] ...

### Details

**1. <same claim>** (<page / section / table>)
<at most four sentences: what the document says, what goes wrong, the number that proves it>
Fix: <what to do or the exact wording to put in the document, with numbers; options if the author has to choose>

**2. ...**

**Also noted**
- <one line each: remaining real problems first, then polish>

**What is already good**
- <specific choice> — <the risk it removes>

**Questions for the authors**
- <something the reviewer could not determine from the material>

**Reviewed:** <what was looked at; what was missing or unreadable; which numbers were recomputed and matched; assumptions made>
```

## Rules

**Summary.** It must stand on its own and fit on one screen — about 150 words. Its findings list holds the detailed findings; if more are listed under "Also noted", the last line of the list says so ("plus four smaller items below"). The verdict is one sentence; a condition that could change it goes in the same sentence, not in extra ones. Each finding is one line that a reader understands without the details: say what is wrong, not which section it is in. No numbers beyond the one or two that carry the point, no page references, no fixes other than the top one. Order findings by importance; the level tag uses the level names for this mode from SKILL.md.

**Details.** One entry per summary finding, under the same number, in the same order. Nothing appears in the details that is not in the summary. Each entry is at most four sentences plus the fix line: what the document says, what goes wrong because of it, and the one number that proves it if there is one. Leave out:
- a second or third reason that leads to the same fix;
- anything already said in the summary;
- how you checked it, and reassurance ("the test can still be saved");
- a neighbouring problem attached to this one — it is either its own finding or not worth including.

The test for every sentence: could the author carry out the fix without it? If yes, cut it.

**Write for someone who has to act on it.** The reader is an analyst or a developer, not a statistician, and may not have the document's decision rule in their head. For every finding:
- The one-line claim — in the summary and as the heading in the details — says what will go wrong, in words anyone on the team understands. No abbreviations or terms of art there (MDE, CI, SRM, ITT, non-inferiority, power), unless the reviewed document itself uses them as names. "A harmless voice would be rejected in one test out of five", not "the margin equals the MDE"; "the test is too small to notice a 2-point drop in promises", not "the guardrail is underpowered".
- In the paragraph, the plain statement comes first; a technical term may follow it when the author will need it to look something up.
- The fix is the thing to do tomorrow, not a direction to think in. Where the document needs new wording, give the wording, with a number in it: "ship only if the lower bound of the 95% interval for the difference is above −2 pp", not "set a margin and test against the interval".
- When the fix depends on a choice only the author can make, offer two or three options and what each costs, instead of leaving the choice unstated.
- If you had to write "and" between two different problems, they are two findings. Two rules that fail for opposite reasons are not one finding.
- A concern goes to questions for the authors only when nothing in the material points to it — you are asking because you cannot tell. When the document itself shows the reason for concern (two differently named scenario versions, a figure that does not add up, a step described two ways), it is a finding, conditional if its severity depends on what the authors confirm.

**Size.** Detail about five findings, most important first. One root cause is one finding; do not pack several separate problems into one to fit. Two things override the limit:
- Every top-level finding (blocks launch / invalidates) is listed and detailed, however many there are.
- Nothing real is dropped silently. Middle-level findings beyond the five go under "Also noted", one line each, saying what is wrong without the full write-up. Polish goes there too, after the real problems. Keep that list to about seven lines; if more remain, end it with how many were left out and of what kind, so the reader can ask for them.

At most three good points and three questions, one line each. No preface before the heading and no closing summary.

**Language.** Write everything in the language the user is working in — headings, labels, level names, and the verdict itself. Nothing from the template stays in English in a non-English review. Use the same translation for a term throughout.

**Evidence.** Every entry in the details points to where in the material it comes from. Recomputations that merely confirm the document go in the "Reviewed" line, not in a finding.

**The "Reviewed" line.** Two sentences at most: what was read and what could not be, then what was recomputed and whether it matched ("sizing table and all MDEs reproduce"). Do not list each recomputed figure.

**Consistency.** The top fix, the findings, and their fixes must agree with each other: do not recommend in one place what another place argues against.

**Generic gaps are not main findings.** "No SRM check planned" or "no peeking policy stated" belongs under "Also noted" unless something specific in this test makes it likely to bite. Main findings are problems of this test, not items missing from a template.

**Check your numbers before sending.** Go through the finished review and compare every figure you quote with its source: the right row and column, the point estimate rather than an interval bound, the right arm, the right unit (percent or percentage points). Re-run any probability or sample size you state. Whenever you quote two values and the change between them, compute the change from those two values yourself — do not copy a percentage from a nearby column. A review that misquotes the document loses the author's trust in the rest of it.

**Results reviews.** Gaps in the original design that no longer change anything (no stopping rule for a test that has finished) are not findings. Collect them in one last line: "For the next test: …".

**Good points and questions.** Only choices that reduce real risk — "randomizing by account closes the leak through repeat visits", not "thorough doc" — and never something a finding contradicts. Questions are for facts the reviewer could not determine; anything the reviewer can conclude is a finding, and a question must not restate one.
