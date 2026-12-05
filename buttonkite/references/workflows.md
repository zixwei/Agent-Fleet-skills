# Workflows

Use the scope that matches the request and load only the references needed for the change.

## Design

Design an interface or flow with a product-specific visual direction.

1. Identify the audience, entry point, primary task, and existing visual language.
2. Define the first view, reading order, primary action, product-specific visual direction, layout at narrow and wide widths, and states that materially change the flow.
3. Deliver the requested design artifact with component and interaction details. Where a mockup is requested and tooling is available, inspect the rendered result and refine it.

Use the task-specific reference from SKILL.md. Default to [Visual direction](visual-direction.md) when it fits the task.

## Build

Implement or refactor a frontend feature through its actual entry point.

1. Trace the entry point and keep the requested stack. For a plain HTML page start with Static delivery. For a focused CSS change start with CSS layout. For component work start with Component architecture.
2. Choose component boundaries and owners for user input, persisted data, and pending operations. Implement the journey and handle its relevant interruptions and failures.
3. Run repository checks and exercise the implementation in the browser when available. Fix observed defects before handoff.

Use the task-specific reference from SKILL.md. Default to [Component architecture](component-architecture.md) when it fits the task.

## Refine

Improve the visual hierarchy, responsiveness, and interaction finish of an existing interface.

1. Capture the affected screen, content and viewport. Identify the primary task, the existing visual language, and the most visible friction.
2. Improve the smallest set of hierarchy, spacing, type, copy, or interaction decisions that addresses the friction. Preserve the actual flow, state, and semantics.
3. Compare at matched viewport sizes and states. Check narrow layout, keyboard interaction, and reduced motion when affected.

Use the task-specific reference from SKILL.md. Default to [Visual direction](visual-direction.md) when it fits the task.

## Review

Review a frontend change for correctness, UX, accessibility, and regressions.

1. Trace how the change is reached and how its states move through the UI. Inspect related consumers, error paths, and the supported input methods affected by the change.
2. Report observed issues in priority order with affected users or conditions, code or browser evidence, and a concrete correction.
3. Keep the review read-only unless implementation was requested. State the scope of verification and which paths remain unverified.

Use the task-specific reference from SKILL.md. Default to [Interface audit](interface-audit.md) when it fits the task.

## Performance

Profile a frontend bottleneck and verify the effect of a targeted fix.

1. Name the affected action or load phase and choose a representative baseline. For React or Next.js start with React performance. For other browser work start with Performance.
2. Trace network, JavaScript, layout, paint, and memory only as relevant to the symptom. Apply the smallest fix that addresses the observed bottleneck if implementation was requested.
3. Repeat the scenario under comparable conditions. Report measured impact separately from hypotheses, and verify correctness and input responsiveness.

Use the task-specific reference from SKILL.md. Default to [Performance](performance.md) when it fits the task.
