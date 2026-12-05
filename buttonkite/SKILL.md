---
name: buttonkite
description: Design, build, polish, audit, or optimize web interfaces in plain HTML, CSS, vanilla JavaScript, or existing frameworks such as React. Use for UI/UX, responsive layouts, design systems, components, state, accessibility, motion, or performance.
metadata:
  author: Bes-js
  author-url: https://github.com/Bes-js
---

# Buttonkite

## Choose one starting reference

Read the task and affected files first. For a clearly scoped task, choose the closest row below and read only that reference, starting with the relevant heading. Finish that pass before opening more guidance. Open another reference only to resolve a specific decision the first one leaves open. Broad tasks can use the [workflows](references/workflows.md) reference to plan their phases.

Preserve the requested stack, entry point, existing contracts, and keyboard flow. Use native controls where they fit. Complete the actual user path, including reachable failures. Keep reports proportional to the task and cite evidence for each finding.

## References

| Task | First read |
| --- | --- |
| Plain HTML/CSS page with optional JS, offline handoff, or static hosting | [Static delivery](references/static-delivery.md), starting with Single-file page for standalone work |
| Audit an interface or inspect reported issues | [Interface audit](references/interface-audit.md), starting with Source review |
| React/Next.js load or input performance | [React performance](references/react-performance.md) |
| Focused CSS or responsive fix | [CSS layout](references/css-layout-and-styling.md) |
| Document structure, native forms, or navigation | [Semantic HTML](references/semantic-html.md) |
| DOM events, fetch, or vanilla JS behavior | [Vanilla JavaScript](references/vanilla-javascript.md) |
| Visual design or refinement | First run `node scripts/search.mjs "<product and mood>" --design-system` (80 styles, 200 product rules, 150 palettes, 71 font pairs stay on disk; about 500 tokens come back). Then [Visual direction](references/visual-direction.md) |
| Tokens, themes, or visual-system consistency | [UI and design systems](references/ui-and-design-systems.md) |
| Component APIs | [Component architecture](references/component-architecture.md) |
| React implementation or typing | [React and TypeScript](references/react-and-typescript.md) |
| State ownership, requests, or synchronization | [State and data](references/state-and-data.md) |
| Streaming, offline, or transactions | [Product flows](references/product-flows.md) |
| Motion | [Motion](references/motion.md) |
| Accessibility implementation | [Accessibility](references/accessibility.md) |
| Browser performance beyond React | [Performance](references/performance.md) |
| Explicit test planning or blocked verification | [Verification](references/verification.md) |

## Look up, don't recall

Query the local data instead of guessing: `node scripts/search.mjs "<topic>" --domain ux|stack|react|chart|motion|icon` (120 UX rules, 150 stack notes for Tailwind, Next.js, React, Vue, Svelte, Astro, Angular, shadcn, plain CSS and Nuxt, 60 React performance rules, 25 charts, 20 motion patterns, 40 icon metaphors). Each answer is a few lines.

## Verify the result

`node scripts/lint-html.mjs <file>` checks static markup and CSS in seconds. `node scripts/check-page.mjs <url or file>` adds browser evidence (overflow at 320, 768 and 1280, tap targets, focus, console errors) but needs Playwright; if it is missing, ask the user and report the page as source-checked only.

Run the relevant checks at the requested entry point. When rendering is available, exercise the changed flow at meaningful sizes and verify the result the user sees, such as the count of visible rows after filtering. Distinguish source, simulation, and browser evidence.
