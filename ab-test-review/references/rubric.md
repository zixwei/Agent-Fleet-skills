# Rubric

Seven dimensions of a test: a map of what a design or readout has to settle. In design help, treat the "Solid" column as the list of things the doc should cover. In a review, walk the dimensions to make sure nothing important is skipped, then report only what matters as findings — the review does not include a table of marks.

The three columns describe what each dimension looks like when it is a problem, when it has gaps, and when it is solid.

## Dimensions

| Dimension | Problem | Gaps | Solid |
|---|---|---|---|
| **Decision & hypothesis** | "Let's test X." No decision attached; nobody asked whether a test is needed. | Hypothesis and a measurable success criterion; the decision it informs is named. | Causal hypothesis with the expected mechanism; actions on win / loss / flat with an owner; a stated reason this needs an experiment rather than existing data, a prior test, or simply shipping a reversible change. |
| **Comparison design** | Arms loosely described; unit of randomization unstated or mismatched with how the treatment is delivered. | Exact difference between arms stated; unit fits the treatment; assignment mechanism described. | One isolated difference (or a bundle acknowledged as a bundle); unit chosen with interference in mind (network effects, shared resources, the same user in both arms); eligibility and triggering defined; unit of analysis aligned with unit of randomization. |
| **Metrics** | No primary metric, several "primary" metrics, or one the treatment cannot plausibly move. | One primary metric tied to the decision; some guardrails. | Primary metric is the business outcome, or a proxy chosen because the outcome is not detectable here and shown to track it; guardrails with thresholds; a rule for trade-offs between metrics (OEC or explicit); the window in which the outcome is measured. |
| **Power & duration** | No sizing; "run for two weeks". | Sample size and duration estimated; MDE named. | MDE tied to the smallest effect that would change the decision; variance taken from real data at the randomization unit; duration covers weekly cycles, novelty or primacy effects, and outcome maturity; variance reduction (CUPED, stratification) where sample is scarce. |
| **Data validity & analysis** | Exposure not logged or assumed; "check significance"; analysis chosen after seeing results. | Exposure logged; SRM check planned or run; test statistic and interval method named. | Analysis plan fixed before results; SRM and A/A or pre-period balance evidence; filters symmetric across arms; bots and outliers handled; peeking policy (fixed horizon or sequential) stated and followed; multiple metrics and segments handled; variance method matches the design (clustered units, ratio metrics). |
| **Risk & operations** | Launch and stop improvised; treatment risks unmentioned. | Ramp plan; someone is watching; main failure modes named. | Cost of each mistake direction considered; ramp with health gates; pre-committed stop / extend / kill rules with an owner; mid-test changes logged; interactions with concurrent tests considered. |
| **Readout & decision** *(results review)* | Point estimate and a p-value, or a win declared with no validity checks. | Intervals and validity checks reported; a recommendation is made. | Readout follows the plan and discloses deviations; surprises investigated before being believed; practical significance separated from statistical; segments treated as exploratory unless pre-declared; the population and time window the result holds for are stated; long-term effect addressed where it could differ from the short-term one. |

When a test has features covered by `constrained-designs.md`, fold them into the relevant row (usually Comparison design or Data validity & analysis) rather than adding a row.

## What is expected when

| Mode | Dimensions that should be solid |
|---|---|
| Idea | Decision & hypothesis; a first guess at the arms, the unit, and the primary metric; a rough feasibility read on sample size. |
| Design review | Everything except Readout & decision. |
| Results review | Everything. Rows about planning are judged on whether the plan existed and was followed; if no design was available, judge what the results show and say what could not be assessed. |

A doc that explicitly defers something with a named owner and deadline ("stopping rule to be agreed with the platform team before ramp to 50%") has addressed it; judge the deferral on whether it is credible.
