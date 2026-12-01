# CX Studio Workflow Gates

Stage-by-stage verification gates uniting outside-in customer discovery, service blueprinting, recovery engineering, and measurement.

## Gate 1 — Experience Promise & Peak-End Lock (`cx-discover-envision`)
Before drawing any operational lane, verify:
- [ ] **3-Level CX Scope Defined:** Interaction touchpoints, end-to-end journey (across channels), and long-term relationship goal are stated.
- [ ] **Scenario & Persona Coverage:** Primary scenario plus non-standard/ineligible user paths reach a clear outcome (no dead ends).
- [ ] **Hygiene vs. Signature Peaks:** Routine stages are marked `hygiene` (target: lowest possible effort); at most 1–2 stages are marked `signature-peak`; the final core stage is designed as a `positive-ending`.
- [ ] **Explicit Experience Promise:** One crisp statement defines what the customer can always count on (e.g., speed, transparency, signature warmth).

## Gate 2 — Seam-Free Service Blueprint (`service-blueprint-brainstorm`)
Before exporting operational docs, verify:
- [ ] **Back-End Silos Hidden:** Separate internal databases/departments never force the customer to repeat info or manually bridge channels.
- [ ] **Wait Engineering Applied:** Every stage with expected wait > 10s defines `waitDesign` (`occupiedStrategy`, `explanationCopy`, `completionFeedback`). Pre-process queues acknowledge arrival immediately.
- [ ] **Scenario Fork Accuracy:** Mutually exclusive entry or mid-journey branches use separate `customerFlows` entries with `connectorBefore` (`"or"` / `"↓ branch"`), never false sequential steps.
- [ ] **Closed-Loop Redesign:** Every As-Is bottleneck or failure mode is mitigated inside actual To-Be stage steps and `inventoryMapping`—not merely written as an unimplemented footnote.

## Gate 3 — Recovery Playbooks & Balanced Measurement (`cx-recover-measure`)
Before final HTML sign-off, verify:
- [ ] **Low-Effort Recovery:** No recovery path forces channel switching, repeated explanations, or multi-agent handoffs.
- [ ] **Speed + Compensation:** Every critical failure stage carries an empowered frontline `recoveryPlaybook` (trigger, fast response SLA, recovery action, compensation/goodwill boundary, follow-up for review-exposed channels).
- [ ] **4 Core Service KPIs + Outcome Metrics:** Scorecard includes baselines/targets for **cost per transaction**, **user satisfaction (CSAT)**, **completion rate**, and **digital take-up** (when digital applies), paired with **CES** and/or **NPS** / retention.
- [ ] **Drop-Off Research Loop:** Quantitative funnel drop-off stages map directly to qualitative user research questions in `validationPlan`.

## Gate 4 — Technical Parity & Visual Verification
- [ ] Multi-locale bundles (`vi` + `en`, or other pairs) maintain exact parity across `stages`, `actors`, `inventoryCatalog`, `failPoints`, `cxScorecard`, and `validationPlan`.
- [ ] `render_blueprint.py <data.json> <out.html> --verify` exits `0` cleanly.
