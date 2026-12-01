---
name: service-blueprint-brainstorm
description: CX-first interactive Service Blueprinting skill that transforms customer discovery and an Experience Promise into a structured end-to-end blueprint, closed-loop failure mitigations, operational inventory, and a portable Light-Theme-only CX Handbook HTML via render_blueprint.py. Use when mapping customer flows, Physical/Digital Evidence, Frontstage/Backstage/Support lanes, Off-peak vs. Peak durations, and inventory. Do not use for skipping discovery when customer goals are unknown, or for visual UI styling outside service journeys.
compatibility: Portable across Claude Code, Codex, and Antigravity on macOS, Linux, and Windows. Pairs with cx-studio, cx-discover-envision, and cx-recover-measure. Requires Python 3.9+ for scripts/render_blueprint.py.
version: "1.2.0" # x-release-please-version
license: MIT
---

# Service Blueprint Brainstorm (CX-First Edition)

Turn an Experience Promise and customer journey into an operationally grounded, seam-free **Service Blueprint & CX Handbook** exported as a zero-dependency Light-Theme HTML artifact.

Consult:
- [references/cx-blueprinting-and-seams.md](references/cx-blueprinting-and-seams.md) — outside-in seam hiding, wait engineering, and closed-loop To-Be redesign rules.
- [references/design-rules-and-schema.md](references/design-rules-and-schema.md) — strict `Evidence` vs. `Inventory` separation, `customerFlows` branching rules, v1.1 core + optional v1.2 CX Handbook JSON schema, and color/parity contracts.

## When Not to Use

- Do not use to invent an Experience Promise before customer discovery is framed (`cx-discover-envision` owns discovery first).
- Do not use for isolated visual UI mockups or component styling with no multi-stage service journey.

## Interactive Workflow

### Phase 1: Confirm CX Brief & Experience Promise (Outside-In First)
Before locking stages or operational lanes, confirm (from user input or prior `cx-discover-envision` output):
1. **Product, Model & Peak Window:** Exact business model, location, Off-peak vs. Peak Hours context.
2. **Experience Promise & Scenarios:** 1-sentence Experience Promise, target personas (including non-standard/ineligible outcomes), and mutually exclusive entry scenarios (`connectorBefore`).
3. **CX Stage Roles:** Mark each stage as `hygiene` (minimize effort to zero friction), `signature-peak` (1–2 deliberate memorable highlights), or `positive-ending` (clean, warm closure), plus target emotional curve (`1–5`).

*Checkpoint:* Confirm stages, Peak-End allocation, and Experience Promise with the user before detailing operations.

### Phase 2: Co-Brainstorm Every Stage Outside-In
Build each stage from the customer downward:
1. **Customer Layer:** `goal`, `physicalEvidence`, `digitalEvidence` (only customer-perceived artifacts), `customerFlows` (sequential steps or forked branches via `"or"` / `"↓ branch"`), plus `emotion` (`1–5`), `emotionNote`, `peakEndTag`, and `waitDesign` (`preProcessAck`, `occupiedStrategy`, `explanationCopy`, `completionFeedback`).
2. **Line of Visibility & Frontstage:** Visible employee/UI actions (`frontstageSteps`) linked cleanly to `actors[]`.
3. **Line of Interaction & Backstage / Support:** Hidden prep, QA, and unified system orchestration (`backstageSteps`, `support`) so customers never bridge back-end silos or repeat info.
4. **Closed-Loop Bottleneck & Recovery Integration:** For every `failPoint` and Peak bottleneck (`isBottleneck: true`), integrate **concrete To-Be upgrades** directly into `frontstageSteps` / `backstageSteps` / `support` / `inventoryMapping` *and* attach an empowered frontline `recoveryPlaybook` (paired with `cx-recover-measure`).
5. **Strict Operational Inventory:** Populate `inventoryCatalog` (unique IDs such as `"inv-01"`) and stage `inventoryMapping` with realistic consumables, equipment, space, and IT tools—preserving the `Evidence` vs. `Inventory` distinction.

*Checkpoint:* Summarize bottlenecks, closed-loop To-Be fixes, `cxScorecard`, and `validationPlan` with the user (or ask clarifying questions if hardware/cost assumptions affect feasibility).

### Phase 3: Render & Verify Portable HTML Handbook
1. Write `<slug>.json` matching [references/design-rules-and-schema.md](references/design-rules-and-schema.md). (Use single-locale object or multi-locale `{ "defaultLang": "...", "locales": { ... } }`.)
2. Render and validate with the bundled script:
   ```bash
   python3 scripts/render_blueprint.py <input.json> <output.html> --verify
   ```
3. Run the automated test suite after any template or script edits:
   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts/tests -v
   ```

## Hard Quality Rules

- **No Dark-Mode Contamination:** `blueprint-template.html` is strictly `color-scheme: light`. Never add dark-mode overrides or external CDN dependencies.
- **No Unwired Fail-Point Fixes:** Never describe a mitigation or recovery idea in `failPoints[]` without wiring its operational steps, actor owner, and inventory items into the To-Be stages.
- **Ask Rather Than Invent Capex:** Do not fabricate expensive CapEx hardware (e.g., extra espresso groups, custom kiosks) without user confirmation. Offer operational/queueing options cleanly.
- **Mandatory Verification:** Always finish by running `render_blueprint.py <input.json> <output.html> --verify` and confirming exit code `0`.

## Handoff

After verification passes, hand off the verified HTML and blueprint JSON to `cx-recover-measure` (if recovery playbooks or KPI scorecard fields were not yet attached) or present the completed To-Be CX Handbook alongside its `--verify` exit status.
