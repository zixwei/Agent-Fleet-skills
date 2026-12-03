# Consolidated Review

Independent reviews of the same document agree on the main problem and differ on the rest: which secondary findings they include, how they rank them, and sometimes the numbers they quote. Consolidating several runs gives fuller coverage and exposes numbers worth rechecking. It costs about four times a single review, so it is never the default.

## When this applies

Only when the user asks for it in their own words. Two ways in:

- **The user brings the reviews.** They attach or paste two or more reviews of one test, with the document, and ask to combine, reconcile, or compare them.
- **The user asks for several runs.** They ask for a thorough or multi-run review: "run it three times and merge", "do a thorough review", "review this in several passes".

A plain "review this test" is a single review. Do not start several runs on your own judgment, however important the test looks. "Look at this very carefully, it matters" is still a request for one review — do it, and mention in one closing line that a multi-run review is available.

## Running several passes

Do this only if you can start independent sub-agents or parallel sessions. If you cannot, say so in one line, do a single review, and tell the user they can run the review again in separate conversations and bring the results back to be consolidated.

- Three runs unless the user names another number; five at most.
- Before starting, tell the user in one line that this takes several times longer than a normal review.
- Each run gets the document and the instruction to review it with this skill — nothing else. No run sees another run's output or your own impressions; independence is the point.
- Each run produces a normal review in the usual format.

## Consolidating

Work from the document, not from the reviews.

1. **Read the document first** and note what you see yourself, before reading any review.
2. **Group the findings by root cause** across all runs, including the "Also noted" items.
3. **Check every group against the document.** A finding raised by one run only gets extra scrutiny: keep it if the document supports it, drop it if the document contradicts it, however confidently it is stated. Agreement between runs is evidence, not proof — the runs share blind spots.
4. **Recompute every number that drives a finding.** Where runs give different figures for the same thing, find out which is right, or which assumption each depends on, and state the result once.
5. **Rank the surviving findings afresh** by what matters for the decision, and apply the verdict rule from SKILL.md to the merged set. The verdict is not a majority vote of the runs' verdicts.
6. **Write one review** in the usual format and within the usual size limits (`output-template.md`). The result should read like a single careful review, not like a digest of three.

Mark the consolidated review so the reader knows what it is:

- After the heading of each main finding, how many runs raised it: "(3 of 3)", "(1 of 3)".
- In the "Reviewed" line, that this is a consolidation of N independent runs.
- One last line, "Dropped on checking: …", naming anything a run asserted that the document does not support. Leave the line out if nothing was dropped.

If you add a finding that no run had, mark it "(new)".
