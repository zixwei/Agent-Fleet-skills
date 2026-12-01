---
name: cx-studio
description: End-to-end Customer Experience (CX) orchestrator that coordinates discovery, behavioral Peak-End and effort design, CX-first service blueprinting, service recovery playbooks, and balanced measurement to produce a complete To-Be CX Handbook HTML. Use when the user asks to design the best customer experience from scratch, audit and redesign an end-to-end journey, or chain discovery, service blueprinting, recovery, and metrics. Do not use for isolated UI styling tweaks or pure visual component mocks with no service journey.
compatibility: Portable across Claude Code, Codex, and Antigravity. Pairs with cx-discover-envision, service-blueprint-brainstorm, and cx-recover-measure. Requires Python 3.9+ when invoking render_blueprint.py.
---

# CX Studio — End-to-End Customer Experience Orchestrator

Design Customer Experiences that maximize loyalty, eliminate high-effort friction, and craft unforgettable Peak-End moments before locking internal operations.

## Core Design Equation

Every stage in a great Customer Experience balances two complementary empirical laws from [references/cx-behavioral-laws.md](references/cx-behavioral-laws.md):

1. **Remove Effort Across All Hygiene Stages (CES First):** 96% of high-effort interactions increase disloyalty vs. 9% for low-effort ones. Eliminate repeated information, channel switching, agent transfers, unexplained waits, and exposed back-end silos.
2. **Design 1–2 Signature Peaks + a Clean Positive Ending (Peak-End Rule):** Memory weights intense peaks and endings far more heavily than averages. Keep routine steps invisible and fast (`hygiene`) so energy and delight concentrate on 1–2 deliberate `signature-peak` stages and an effortless `positive-ending`.
3. **Design Failure Into the Blueprint (Service Recovery Paradox):** Pre-design fast response and frontline-empowered recovery at every failure risk point instead of writing reactive apologies.

## End-to-End 4-Stage Pipeline & Gates

Follow this ordered pipeline and pass every gate in [references/cx-workflow-gates.md](references/cx-workflow-gates.md):

| Stage | Owning Skill | Primary Objective | Gate to Advance |
|---|---|---|---|
| **1. Discover & Envision** | `cx-discover-envision` | Lock 3-level CX scope, To-Be Experience Promise, hygiene vs. 1–2 Signature Peaks + Ending, and As-Is friction audit. | User approves Experience Promise, peak stages, and persona outcome criteria (including ineligible/edge-case exits). |
| **2. CX-First Blueprint** | `service-blueprint-brainstorm` | Map Evidence, Customer Flows, Frontstage, Backstage, Support, Wait Psychology, and Inventory with seams hidden below the visibility line. | All actors, peak/peak-end tags, wait designs (`<= 0.1s / 1s / 10s`), and closed-loop To-Be fail-point fixes pass cross-checks. |
| **3. Recover & Measure** | `cx-recover-measure` | Attach frontline recovery playbooks (Speed + Compensation) and a balanced CX Scorecard + Drop-off Validation Plan. | Every `failPoint` has a concrete trigger, empowered owner, response SLA, and low-effort recovery; 4 Core Service KPIs + CES/CSAT/NPS are defined. |
| **4. Render & Verify** | `service-blueprint-brainstorm` | Export complete To-Be CX Handbook HTML via `render_blueprint.py` and run `--verify`. | `render_blueprint.py <data.json> <out.html> --verify` exits `0` with zero schema, actor, inventory, or parity errors. |

## Execution Rules

1. **Outside-In Before Inside-Out:** Never jump directly to internal staff lanes or inventory before locking the customer's To-Be **Experience Promise** and **Signature Peaks**.
2. **Evidence vs. Inventory Boundary:** What the customer perceives belongs in Physical/Digital Evidence; operational tools and consumables belong in Inventory Catalog (`inventoryCatalog`). Never invent unrequested hardware or pricing—surface trade-offs instead.
3. **Pre-Process Wait Protection:** Customers feel significantly higher anxiety waiting *before* service starts than during service, especially when unexplained. Every entry queue or loading step > 10s must include explicit acknowledgment, occupied wait value, or completion-time feedback because user attention drops after 10 seconds without feedback.
4. **Handoff Format Between Stages:** Pass structured JSON matching the CX Handbook Schema (`experiencePromise`, `stages[].cxRole`, `stages[].emotion`, `stages[].waitDesign`, `stages[].recoveryPlaybook`, `cxScorecard`, `validationPlan`) so `render_blueprint.py` renders all 4 interactive handbook tabs cleanly.

## Completion Criteria

A CX engagement is complete only when:
- All 3 specialized phases (`cx-discover-envision`, `service-blueprint-brainstorm`, `cx-recover-measure`) have passed their stage gates.
- Every bottleneck identified in As-Is discovery has an integrated To-Be fix inside both the stage flow (`frontstageSteps` / `backstageSteps` / `support` / `inventoryMapping`) and `recoveryPlaybook`.
- The generated standalone Light-Theme HTML passes `render_blueprint.py --verify` with zero errors.
