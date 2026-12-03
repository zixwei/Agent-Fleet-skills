---
name: floating-ui
description: "Floating UI is a small library for positioning floating elements (tooltips, popovers, dropdowns, menus) anchored to another element while avoiding viewport collisions. Use when building tooltips, popovers, dropdowns, or any anchored floating UI, including accessible interactions in React."
license: MIT
metadata:
  repository: "https://github.com/floating-ui/floating-ui"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03)."
---

# Floating UI

A small library that helps you create "floating" elements such as tooltips, popovers, dropdowns, and more. It is the successor to Popper. Two main features:

1. **Anchor positioning**: anchor a floating element (e.g. a tooltip) to another element (e.g. a button) while keeping it in view as best as possible by avoiding collisions.
2. **User interactions for React**: hooks and components for composing interactions to create accessible floating UI components.

## What problem it solves

- Absolute positioning near viewport edges causes clipping (collisions) — Floating UI repositions (flip/shift) so the floating element stays visible.
- Interactive floating elements raise tricky accessibility issues — the React package provides tested interaction hooks.

## How the agent uses it

Install the package for the project's platform:

```shell
npm install @floating-ui/dom          # vanilla JS (web)
npm install @floating-ui/react        # React: positioning + interactions
npm install @floating-ui/react-dom    # React: positioning only (smaller)
npm install @floating-ui/react-native # React Native
npm install @floating-ui/vue          # Vue
npm install @floating-ui/core         # custom platform (e.g. Canvas/WebGL)
```

Then either follow the tutorial — build a basic tooltip at https://floating-ui.com/docs/tutorial — or go straight to the API docs: `computePosition` at https://floating-ui.com/docs/computePosition, React docs at https://floating-ui.com/docs/react. Migration from Popper v2: https://floating-ui.com/docs/migration.

## Key facts

- Low-level primitives, not pre-styled components: you build the tooltip/popover UI; Floating UI handles positioning and interaction.
- CDN builds are documented at https://floating-ui.com/docs/getting-started#cdn.

## Source

- Upstream: https://github.com/floating-ui/floating-ui
- Docs: https://floating-ui.com
- License: MIT
