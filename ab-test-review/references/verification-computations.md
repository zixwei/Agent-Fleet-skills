# Verification Computations

When the artifacts contain checkable numbers, recompute instead of trusting. A claim contradicted by its own numbers is the strongest finding class a review can produce — it needs no appeal to authority and cannot be argued away. Run a scratch script (Python is fine) whenever the arithmetic is nontrivial; a finding built on a recomputation states the inputs, the method, and the result.

## Discipline

- Compute only from numbers actually present in the artifacts. Never invent an input; a missing input becomes a question for authors, not a guess.
- State assumptions next to each result: two-sided alpha 0.05, equal split, normal approximation, intent-to-treat — whatever the computation leaned on. Label approximations as approximations.
- Judge against the design's declared statistical framework. Fixed-horizon math applies to fixed-horizon plans; if the platform declares sequential or always-valid statistics, in-flight looks are legal there — do not flag them from a fixed-horizon lens.
- Use the alpha, power, sidedness, and MDE the document declares. Call a test underpowered only against its own declared MDE or a threshold the document's decision depends on, not against an effect size of your choosing.
- When a formula or table does not reproduce at first, check what its symbols mean (per arm or total, absolute or relative) and try the other plausible readings before reporting a contradiction. If one reading reproduces it, say which.
- For a number read from a chart or screenshot, quote numerator and denominator where visible and check the rate against them. Do not use an interval bound as the point estimate.
- For a ratio of sums (share of balance overdue, revenue per order), a proportion formula can overestimate or underestimate the sample needed. Use the variance of the numerator and denominator and their covariance at the randomization unit, for example with the delta method, or resample at that unit. If the necessary inputs are missing, say that power cannot be verified from the available material.
- Rounding disagreements are not findings. A recomputation matters when it changes the decision, the severity, or the honesty of a claim.
- A recomputation that confirms the claim is worth a few words in the "Reviewed" line, not a section or a finding.

## Core Checks

Run whichever of these the available numbers permit:

- **SRM (sample ratio mismatch).** Chi-square goodness-of-fit of observed arm counts against the designed split. `scipy.stats.chisquare([n_a, n_b], f_exp=[N*r, N*(1-r)])`. Test against the split the design declared, not the one the readout assumes. p < 0.001 is an unhandled SRM if the readout proceeded anyway, and invalidates the result. Between 0.001 and 0.01, ask what investigation happened.
- **Power and MDE.** From baseline rate, per-arm N, and alpha, recompute the detectable effect: MDE ≈ (z_α/2 + z_β) · sqrt(2·p·(1−p)/n) for proportions, at the unit the design randomizes. Compare with the claimed power or MDE. An underpowered test presented as proof of "no effect" invalidates that conclusion. Do the same for guardrails: what size of harm could this sample have detected?
- **CI and p-value consistency.** Recompute the standard error where the inputs allow. An interval and a p-value can be checked against each other only when they answer the same question: the same quantity, the same null value (zero, or a non-inferiority margin), the same sidedness, the same method and adjustments. When they do, a 95% two-sided interval excludes the null exactly when the two-sided p-value is below 0.05, up to rounding; a mismatch means one of them is wrong. When they do not, check each on its own terms instead of reporting a contradiction.
- **Cluster design effect.** For clustered delivery, effective N = N / (1 + (m−1)·ICC) where m is average cluster size. If ICC is unreported, do not invent one — show the power surviving at labeled sensitivity values (e.g., ICC 0.01 and 0.05) and ask which the team believes.
- **Multiplicity expectation.** With k independent cuts at alpha, roughly k·α significant results are expected by chance. Twenty segments at 0.05 buy one free "win"; say so when a readout celebrates its one significant cut.
- **Maturity arithmetic.** Cohort entry dates plus the outcome window against the readout date: what share of units had immature outcomes at readout, and are they handled per the design (truncation, maturity-aligned cohorts) or silently included.
- **Margin-based decisions.** When the rule is "ship if the interval stays below X", compute the chance of each outcome (ship / inconclusive / do not ship) at a few plausible true effects. A rule that mostly lands on "inconclusive" needs an action for that case.
- **Excluded units.** When some units were dropped or never assigned, bound the damage: how different would they have to be to change the sign of the result?
- **Control versus history.** Compare control-arm levels with the baselines quoted in the design, and check that each funnel step is no larger than the one before it.
- **Many checks at once.** With k independent checks at alpha, the chance that at least one fails by luck is 1 − (1 − α)^k.
- **Reconciliation.** Totals and rates should reproduce each other across tables and slides: arm Ns consistent between the SRM table and the results table, rate × denominator ≈ reported count, segment rows summing to the topline population. Numbers that do not reconcile are a finding even when no single number is provably wrong.

## Reporting

Phrase the finding with its inputs, like other evidence references:

- `readout.pptx` slide 3 reports 50,412 vs 48,919 exposures at a designed 50/50 split — chi-square SRM p ≈ 2e-6; the result cannot be trusted until the imbalance is explained.
- `design.md:22` claims 80% power at a 2pp MDE; from the stated 18% baseline and 4,100 per arm, the approximate detectable effect at 80% power and two-sided alpha 0.05 is 2.38pp. The planned sensitivity is overstated. To assess a "no effect" conclusion, check whether the observed interval excludes effects large enough to change the decision.
- `results.xlsx` arm totals (61,240) do not reconcile with the exposure log summary in slide 2 (58,003); the 3,237-unit gap is unexplained and could hide an asymmetric filter.

Classify each confirmed contradiction per the severity definitions in SKILL.md; a computation that only narrows uncertainty goes to questions for the authors.

## When Not To Compute

- Verification is spot-checking claims, not redoing the analysis. If the checks suggest the analysis itself is untrustworthy, recommend a reanalysis as a fix with an owner — do not build a parallel pipeline inside the review.
- No checkable numbers means skip silently. The absence of numbers is itself a finding only where the number is load-bearing (a readout with no arm counts anywhere cannot support an SRM claim, and says so once).
