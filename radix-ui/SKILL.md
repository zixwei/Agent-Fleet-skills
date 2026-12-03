---
name: radix-ui
description: "Radix Primitives is a low-level, accessible UI component library for building design systems and web apps. Use when the user needs unstyled, accessible primitives (dialog, dropdown, tooltip, tabs, etc.) as the base layer of a design system, or wants to adopt them incrementally."
license: MIT
metadata:
  repository: "https://github.com/radix-ui/primitives"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03)."
---

# Radix Primitives

An open-source, low-level UI component library with a focus on accessibility, customization, and developer experience. Components ship unstyled — you bring the styling (e.g. Tailwind CSS) — and Radix handles the hard parts: keyboard navigation, focus management, ARIA attributes, and positioning.

## What problem it solves

- Accessible interactive components (dialogs, popovers, dropdown menus, tooltips, tabs, accordions, and more) without rebuilding focus/ARIA behavior by hand.
- Base layer for a design system, or incremental adoption one component at a time.

## How the agent uses it

1. Install the individual component package the project needs (one package per primitive), e.g.:

```bash
npm install @radix-ui/react-dialog
npm install @radix-ui/react-dropdown-menu
npm install @radix-ui/react-tooltip
```

(The README's own install block is for developing the Radix repo itself with pnpm — do not use it for consuming the library.)

2. Import the primitive, compose it with the project's own styled elements, and follow the per-component docs at https://www.radix-ui.com/primitives/docs.
3. Releases/changelog: https://www.radix-ui.com/primitives/docs/overview/releases.

## Key facts

- Unstyled by design: styling is the consumer's job.
- Maintained by WorkOS; community on Discord (https://discord.com/invite/7Xb99uG) and X (@radix_ui).

## Source

- Upstream: https://github.com/radix-ui/primitives
- Docs: https://www.radix-ui.com/primitives/docs
- License: MIT, Copyright © 2022-present WorkOS
