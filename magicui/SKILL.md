---
name: magicui
description: "Magic UI is a UI library of animated components and effects for design engineers. Use when the user wants animated, copy-paste UI effects (bento grids, animated text, borders, etc.) in a React app instead of building the animation by hand."
license: MIT
metadata:
  repository: "https://github.com/magicuidesign/magicui"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03)."
---

# Magic UI

UI Library for Design Engineers: animated components and effects you can copy and paste into your apps. Free and open source. It is a **copy-paste library, not an npm dependency** — you copy a component's code into your project and own it.

## What problem it solves

- Polished animated UI (grids, animated text, shimmering borders, magnetic buttons, and similar effects) without writing the animation code from scratch.
- Design-engineer workflow: take the effect, adapt it to the project's design tokens, keep it.

## How the agent uses it

1. Browse the components and docs at https://magicui.design/docs — pick the effect that matches the need.
2. Copy the component code into the project (following that component's docs page) and install whatever dependency that component page lists (typically Tailwind CSS / Framer Motion-based; check the page, do not guess).
3. Adapt colors, sizes, and timing to the project; the copied code is the project's to modify.
4. Contributing guide: https://github.com/magicuidesign/magicui/blob/main/CONTRIBUTING.md. Community: Discord via http://magicui.design/discord.

## Key facts

- Copy-paste model (like shadcn-style registries): there is no `npm install magicui` step in the README.
- Do not present Magic UI as a component framework — it is a collection of individual animated components/effects.

## Source

- Upstream: https://github.com/magicuidesign/magicui
- Docs: https://magicui.design/docs
- License: MIT
