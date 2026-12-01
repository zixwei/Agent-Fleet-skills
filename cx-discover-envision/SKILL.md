---
name: cx-discover-envision
description: Outside-in CX Discovery and Experience Promise skill that maps 3-level customer experience scope, As-Is friction and wait anxiety, To-Be Signature Peaks and endings, and measurable outcome criteria before service blueprinting. Use when starting a new service design, diagnosing why an existing customer journey feels flat or frustrating, or defining an Experience Promise and emotional curve. Do not use for writing operational SOP checklists, low-level UI mockups, or rendering HTML without prior discovery decisions.
compatibility: Portable across Claude Code, Codex, and Antigravity. Outputs a CX Vision & Promise Brief consumed by service-blueprint-brainstorm and cx-recover-measure.
---

# CX Discover & Envision

Build the outside-in customer foundation before drawing a single internal swimlane. Follow [references/cx-discovery-and-positioning.md](references/cx-discovery-and-positioning.md) and [references/cx-behavioral-laws.md](references/cx-behavioral-laws.md).

## 4-Step Discovery & Envisioning Workflow

Run Steps 1 through 4 in order because each step locks the customer context needed for the next step (jumping ahead risks inventing internal solutions disconnected from user friction).

### Step 1: Frame 3-Level CX Scope & Persona Outcomes
1. Define the product/service across **all 3 CX levels**:
   - **Interaction Level:** individual touchpoints and micro-waits.
   - **Journey Level:** cross-channel end-to-end flow (from initial trigger through post-use exit).
   - **Relationship Level:** long-term trust, brand perception, and repeat return.
2. Specify primary persona(s), primary goal/JTBD, AND **non-standard / ineligible outcomes** (GOV.UK rule: every user—including ineligible or edge-case users—must reach a clear outcome, never a dead end).

### Step 2: Audit As-Is Frictions, High-Effort Traps & Wait States
Identify where current or baseline flows trigger:
- **High-effort disloyalty drivers:** repeating information, switching channels, generic treatment, or being transferred across agents.
- **Unacknowledged pre-process waits:** arrival or signup delays with no confirmation or visible queue status.
- **Department/back-end seams:** places where customers act as human glue between separate internal systems.
- **Sharp negative troughs:** billing surprises, unclear waits > 10s, or cold/abrupt endings.

### Step 3: Lock the To-Be Experience Promise & Emotion Curve
Design the To-Be journey intentionally across three stage roles:
- **Experience Promise (1 sentence + 3 pillars):** A concrete promise customers experience end-to-end (e.g., *"Order in under 90 seconds, watch transparent craft live, and leave feeling remembered"*).
- **Hygiene Stages (`hygiene`):** Every routine stage (discovery, queueing, payment, data entry) engineered for **lowest effort possible** and hidden back-end complexity.
- **Signature Peaks (`signature-peak` — strictly 1 to 2 stages):** High-leverage emotional peaks where authentic warmth, craft, or personalization makes the brand memorable.
- **Positive Ending (`positive-ending`):** The final stage deliberately closes on effortless resolution, clear next steps, and warm departure.

### Step 4: Emit Structured Discovery Handoff (`experiencePromise` + Stage Map)
Produce the discovery handoff block ready for `service-blueprint-brainstorm`:
- `experiencePromise`: `{ headline, pillars[], antiPatternsToAvoid[] }`
- `targetPersonas`: `[{ name, jtbd, edgeOutcome }]`
- Per-stage intent table: `code`, `cxRole` (`hygiene | signature-peak | positive-ending`), `emotion` (`1–5` scale), `emotionNote`, `peakEndTag`, and wait expectations.

## Completion Checklist

Before handing off to `service-blueprint-brainstorm`:
- [ ] Experience Promise is specific to the business and testable against user effort and waits.
- [ ] Routine steps are classified `hygiene` (zero theatrical bloat) and at most 1–2 stages are `signature-peak`.
- [ ] Every scenario—including edge/ineligible paths—reaches a clear outcome.
- [ ] Zero invented operational inventory or staff counts are locked prematurely.
