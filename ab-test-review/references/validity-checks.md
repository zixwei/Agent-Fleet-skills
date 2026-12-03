# Validity Checks

Use this to find what could make the test give a confident wrong answer. Check the design's claims and, when results exist, the actual logs, queries, and numbers. Levels are defined in SKILL.md. In a design review, apply each item as "does the plan prevent this?"; in a results review, as "is there evidence this did not happen?".

## Checklist

**Assignment**
- Random at the stated unit, by a verifiable mechanism (hash, platform record) rather than a hand-split list.
- Observed arm ratio matches the designed split (SRM); a mismatch is explained before any result is read.
- No unit lands in both arms: same user across devices, accounts, or sessions.
- Arms were comparable before the test (A/A or pre-period balance), especially when the sample is small.

**Population and exposure**
- The analysed population is defined the same way in both arms — everyone assigned (intent-to-treat), or everyone triggered by a condition that does not depend on the arm.
- Triggering is used where only part of the traffic can see the change; otherwise the effect is diluted and the test is underpowered for no reason.
- Filters, exclusions, joins, and data loss are symmetric; drop rates are compared across arms.
- Bots, internal traffic, and extreme outliers are handled by a rule set before results.
- No filter applied after assignment depends on behaviour the treatment can change ("clean sessions", "active users", "answered calls", "completed onboarding"). Compare the share removed from each arm.

**Metrics the treatment distorts**
- The denominator or the analysed set of the primary metric is not itself moved by the treatment. A rate per issued loan when the treatment changes who gets a loan, a share of balance when the treatment raises balances, a conversion among users who tapped when the treatment changes who taps — each can improve with no real gain. Ask for a version computed per randomized unit, and treat the conditional one as diagnostic.
- The treatment does not change how the metric is measured (a faster voice shortens the window in which an early hang-up is counted; a new screen fires different events).
- A treatment that only moves an action later in time is not judged on a window that ends before the action can happen.

**Interference**
- Units in different arms cannot affect each other through a shared resource: marketplace supply, inventory, ad budget, social graph, rankings trained on both arms, a shared support queue.
- No overlap with a concurrent test that changes the same surface or metric.

**Time**
- Duration covers full weekly cycles and is not picked to end on a good day.
- Novelty and primacy effects are considered: does the effect hold when early days or pre-existing users are separated out?
- The outcome has had time to mature for every unit counted; late entrants are truncated consistently.
- Nothing external hit the arms asymmetrically (release, outage, campaign, holiday).

**Proxy metrics**
- Deciding on a proxy is legitimate when the business outcome cannot be detected at a feasible sample size (money collected after a change of wording, retention after a small UI tweak). Before recommending that a test "measure the real outcome", estimate what effect on it this sample could detect and whether the treatment could plausibly produce one. If not, do not ask for it as a success criterion.
- When the decision rests on a proxy, look for three things instead: the doc says so plainly; there is some evidence the proxy tracks the outcome (history, a prior test); and the outcome is still reported with its interval as a bound on large harm.
- The treatment can break the link between proxy and outcome: more promises that are kept less often, more clicks that convert less, more sign-ups that churn faster. Ask for the conversion from proxy to outcome by arm as a diagnostic.

**Analysis**
- Fixed-horizon or sequential — stated in advance and followed. Stopping early on a good p-value under a fixed-horizon plan invalidates the result.
- Variance is computed at the randomization unit. Page-view or order-level tests on user-level randomization, and ratio metrics, need the delta method, bootstrap, or user-level aggregation.
- Many metrics or segments looked at: a hierarchy, a correction, or an explicit "exploratory" label. A significant segment in a flat test is a hypothesis, not a result.
- A segment result that reverses the overall result is checked for mix differences (Simpson's paradox).
- "No effect" is claimed only when the interval excludes effects that would matter for the decision. The same applies to guardrails: "no significant harm" passes a guardrail only if the test could have detected harm of the size that matters.
- A decision framed as "not worse than X" is analysed as non-inferiority: the margin, the confidence level, and the action for an inconclusive result are stated. When part of the test arm never receives the treatment, the all-assigned estimate is diluted toward zero, which favours "not worse". Ask for the delivery rate by arm, and keep two questions apart: the effect of being assigned and the effect of actually receiving the treatment. Comparing those who received it with the control is biased, because who receives it depends on behaviour after assignment — treat such a comparison as a diagnostic only. If the decision needs the effect of receiving, it takes a method with its assumptions stated (for example, scaling the all-assigned effect by the delivery rate); otherwise say that this effect is not established.
- A rule like "if any balance check differs significantly, the result is invalid" is sized for the number of checks: with twenty checks at 5%, a healthy split fails it about two times in three.
- A surprising result is checked for bugs before it is believed.

**Treatment**
- What was delivered is what was designed, and it did not change mid-test; if it did, the change is logged and its impact assessed.
- The control is what users get today. A control that was altered for the test (an option removed, a step added) answers a different question.
- What is recommended for rollout is what was tested.

**Internal consistency**
- Text, diagrams, and the sizing table describe the same test: same trigger, same arms and split, same population, same window.
- Metric levels in the control arm are in line with history, and funnel steps are monotonic. A control that looks nothing like last month is a reason to check the data before reading the effect.

## Design versus results

When both a design and results are available, differences between them are findings in either direction:

- The readout leads with a metric other than the declared primary, or a metric keeps its name but changes its definition.
- The recommendation contradicts the decision rule the design wrote down.
- The test stopped earlier or ran longer than planned, with no pre-committed rule covering it.
- The analysed population, exclusions, or segments differ from the plan.
- The unit of analysis differs from the unit of randomization.
- A check, arm, or guardrail the design promised is absent from the readout.
- A guardrail crossed its threshold with no recorded response.
- The analysis applied something sensible the design never mentioned (capping, a maturity window, an exclusion). Fine if disclosed; ask for it to be written into the plan next time.

A change the conclusion leans on is a top-level finding even when it cannot be shown that it was made after seeing the data; one that does not affect the conclusion is a note.

With no design at all, the reviewer cannot tell planned analysis from choices made after seeing the data. Say this once, as a finding sized to how much the decision depends on it, and list the assumptions inferred. A scrappy first test is not faulted for lacking a polished doc; a test carrying a large decision with its metric and stopping rule only in someone's memory is.

## Cheap fixes worth suggesting

- One paragraph: the decision, the hypothesis, and what happens on win / loss / flat.
- A metric table: primary, guardrails with thresholds, measurement window.
- Power math at the randomization unit; a spreadsheet is enough.
- An SRM check and a one-day dry run of exposure logging before ramp.
- A stopping rule: fixed horizon or sequential, plus kill criteria with an owner.
- Three to five segments declared up front; everything else labelled exploratory.
- The readout date put in the calendar at design time, set by outcome maturity.
- The plan saved somewhere findable before launch. A one-page plan written before results beats a perfect doc written after.

## Order of fixes

1. Anything that makes the comparison invalid.
2. The link to the decision: hypothesis, primary metric, actions per outcome, whether a test is needed.
3. Power, duration, and outcome maturity.
4. Logging verification and a fixed analysis plan.
5. Guardrails, stopping rules, ownership.
6. Polish.
