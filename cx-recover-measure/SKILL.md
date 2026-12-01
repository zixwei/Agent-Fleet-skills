---
name: cx-recover-measure
description: Service Recovery Playbook and CX Measurement skill that designs low-effort frontline failure recovery protocols, Service Recovery Paradox safeguards, four core service KPIs, outcome metrics, and drop-off-driven validation loops. Use when converting blueprint fail-points into actionable recovery workflows or building a CX measurement and continuous-improvement plan. Do not use for initial persona discovery or generic software unit-testing plans.
compatibility: Portable across Claude Code, Codex, and Antigravity. Outputs recoveryPlaybook, cxScorecard, and validationPlan JSON fields rendered by service-blueprint-brainstorm.
---

# CX Recover & Measure

Prevent service failures from escalating into public negative reviews and high-effort disloyalty while wiring real KPI feedback into continuous redesign. Follow [references/cx-recovery-and-metrics.md](references/cx-recovery-and-metrics.md).

## When Not to Use

- Do not use for initial persona discovery or Experience Promise framing (`cx-discover-envision` owns that step).
- Do not use for standalone software unit-testing plans divorced from customer failure recovery and service KPIs.

## 3-Step Recovery & Measurement Workflow

### Step 1: Design Empowered, Low-Effort Recovery Playbooks (`recoveryPlaybook`)
For every `failPoint` and bottleneck stage in the blueprint, attach a concrete recovery protocol built around three constraints:
1. **Speed + Early Compensation (SRP Rule):** High recovery performance (fast acknowledgment + calibrated fix/goodwill in early recovery stages) lifts post-recovery loyalty; delayed or defensive recovery causes a **double negative effect**.
2. **Zero High-Effort Recovery Handoffs (CEB 96% vs. 9% Rule):** Never force a distressed customer to switch channels, repeat their issue, follow generic scripts, or bounce across multiple agents. Give the frontline owner clear autonomy to resolve on first contact.
3. **Public Review Channel Protection (Online Context):** When digital/delivery reviews are exposed publicly, require proactive outreach and remediation before frustration spills onto review platforms.

Output per critical stage:
- `trigger`: exact observable failure condition.
- `owner`: empowered single role responsible for first-contact resolution.
- `sla`: response target (e.g., `<= 60s on-site`, `<= 15m async`, `instant in-app fallback`).
- `action`: step-by-step fix preserving dignity and context.
- `compensation`: clear, proportional make-good boundary (e.g., instant remake + priority pass, auto-credit, live concierge assist).

### Step 2: Build the Core CX Scorecard (`cxScorecard`)
Always pair GOV.UK's **4 Core Service KPIs** with emotional/loyalty outcome metrics—never report isolated vanity metrics:
1. **Completion Rate:** % of started customer journeys finishing cleanly (overall and per stage).
2. **User Satisfaction (CSAT):** Post-journey and post-recovery satisfaction score.
3. **Cost per Transaction:** Operational / support cost per completed outcome (ensuring delight stays sustainable).
4. **Digital Take-up:** % of users choosing self-serve / digital channels over manual offline channels (when multi-channel applies).
5. **Customer Effort Score (CES) & Relationship Metrics (NPS / Repeat / Churn):** Measure perceived ease at friction-prone steps and overall relationship retention.

### Step 3: Wire Stage Drop-Offs to Targeted User Research (`validationPlan`)
Map every stage with predicted friction or high `maxPeak` dwell to a validation loop:
- `stage`: stage code (`S1`, `S5`, etc.).
- `dropOffSignal`: observable quantitative indicator of abandonment, rework, or wait spike.
- `researchQuestion`: targeted qualitative question for user interviews, usability sessions, or post-exit intercepts explaining *why*.
- `reviewCadence`: operational cadence to feed insights back into blueprint updates.

## Completion Checklist

- [ ] Every blueprint `failPoint` maps to a low-effort, single-owner `recoveryPlaybook`.
- [ ] `cxScorecard` tracks all 4 Core Service KPIs plus CES and NPS/Retention.
- [ ] `validationPlan` links quantitative drop-off signals directly to qualitative research questions.

## Handoff

Pass the validated `recoveryPlaybook`, `cxScorecard`, and `validationPlan` JSON blocks back to `service-blueprint-brainstorm` so `render_blueprint.py` renders and verifies the complete To-Be CX Handbook HTML.
