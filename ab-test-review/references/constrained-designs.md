# Constrained Designs

Read this when the test departs from individually randomized, code-delivered, quickly measured: cluster or switchback randomization, a quasi-experiment, outcomes that take weeks to mature, or a treatment delivered by people or AI agents (sales or support scripts, outreach campaigns, an AI assistant versus a human).

These are still controlled experiments. Judge them on whether the constraint is named and designed around, not on failing to be a textbook web test. Fold what you find into the regular rubric rows.

## Choice of control

- "The current approach" answers the usual question: is the new thing better than what we do today.
- A deliberately conservative control (the proven option) makes sense when the treatment's downside is plausible and costly. The doc should say that this is why.
- A per-test control is enough for a per-test decision. A missing global or long-term holdout matters only when the team makes cumulative claims ("our changes added X% this year") that only a holdout could support.
- Unequal splits are fine when the power math is done at the actual split.
- Watch for a strawman control (an outdated or weakened version of current practice) and for a control that quietly receives part of the treatment.

## Cluster and switchback randomization

- When the treatment is delivered through a shared unit (store, region, team, agent, time slot), randomize that unit, or name the contamination path and monitor it.
- Clustering shrinks the effective sample. Power and variance are computed at the cluster level; row-level analysis of clustered delivery produces false precision; when the conclusion depends on it, that is a top-level finding.
- With few clusters, stratify or pair on strong predictors of the outcome.
- Switchback (alternating periods) suits shared-capacity settings such as marketplaces and queues. Check the period length against carryover from the previous period.

## Quasi-experiments

When randomization is not possible, the fallback is judged on its honesty.

- Pre/post needs an argument about seasonality, mix shift, and concurrent changes, ideally with a comparison group (difference-in-differences) and evidence of parallel pre-trends.
- Geo or site splits need evidence the groups were comparable before.
- Matched cohorts need the matching variables, the unmatched remainder, and the residual-confounding caveat stated.
- The readout carries a visible caveat about causal strength. A pre/post delta presented with the confidence of a randomized test is a top-level finding.

## Delayed outcomes

- The outcome window is defined in the design (e.g. retention at day 30, repayment within 60 days) and the readout waits for it.
- Early proxies may guide in-flight monitoring but do not replace the primary outcome in the readout unless the design said so.
- Units that entered late have immature outcomes; use maturity-aligned cohorts or consistent truncation.
- Check for treatments that shift timing rather than totals: pulling conversions forward looks like uplift in a short window.

## Treatments delivered by people or AI agents

- **Fidelity.** Was the treatment delivered as designed? Sample calls, messages, or transcripts per arm on a schedule.
- **Contamination.** If the same staff deliver both arms, habits leak across. Randomize staff or teams, or monitor the leak.
- **Versioning.** For an AI treatment, model and prompt versions are logged per interaction. A mid-test prompt rewrite is a treatment change; a large one may mean restarting the test.
- **Fair comparison.** Both arms face the same case mix and routing. Sending the easy cases to one arm is a validity defect.
- **Fallback.** What happens when the AI fails mid-interaction, and does the fallback move the user into the other arm's experience?
- **Quality and compliance as guardrails.** Complaint and escalation rates and, in regulated channels, disclosure and contact rules. A compliance breach is a top-level finding regardless of uplift.
- **Human factors.** Staff and users behave differently early on (Hawthorne, novelty); differing incentives or enthusiasm between the teams running each arm confound the comparison.
