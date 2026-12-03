---
name: dnd-kit
description: "dnd-kit is the modern toolkit for building drag and drop interfaces (lists, grids, multiple containers, sortable, 2D). Use when the user needs drag and drop in a web app — Vanilla JS, React, Vue, Svelte, or Solid — with keyboard support and accessibility built in."
license: MIT
metadata:
  repository: "https://github.com/clauderic/dnd-kit"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03)."
---

# dnd-kit

A modern, lightweight, performant, accessible, and extensible drag and drop toolkit for the web. Layered architecture: a framework-agnostic core (`@dnd-kit/abstract`), a DOM implementation (`@dnd-kit/dom`), and thin adapters for each framework.

## What problem it solves

- Drag and drop for lists, grids, multiple containers, nested contexts, variable-sized items, virtualized lists, and 2D games — without hand-rolling pointer handling.
- Multiple input methods out of the box: pointer, mouse, touch, and keyboard sensors.
- Accessibility: keyboard support, sensible default ARIA attributes, customizable screen-reader instructions and live regions.
- Extensibility: custom sensors, collision detection algorithms, key bindings, animations, transitions, and styles.

## How the agent uses it

1. Pick the quickstart for the project's framework at https://dndkit.com (Vanilla, React, Vue, Svelte, Solid) and install the matching packages, e.g. `@dnd-kit/dom` plus the framework adapter (`@dnd-kit/react`, `@dnd-kit/vue`, `@dnd-kit/svelte`, `@dnd-kit/solid`).
2. For sortable interfaces, use the sortable layer built on the core: `@dnd-kit/dom/sortable`.
3. Other packages as needed: `@dnd-kit/abstract` (core), `@dnd-kit/collision` (collision detection), `@dnd-kit/geometry` (geometry utilities), `@dnd-kit/helpers`, `@dnd-kit/state` (reactive state management).
4. Full documentation, API reference, guides, and interactive examples: https://dndkit.com.

(The README's `bun install` / `bun run build` block is for developing the dnd-kit monorepo itself, not for consuming it.)

## Key facts

- Framework-agnostic core with thin per-framework adapters — the same concepts apply across frameworks.
- Performance is a design goal (silky-smooth animations on large lists).

## Source

- Upstream: https://github.com/clauderic/dnd-kit
- Docs: https://dndkit.com
- License: MIT
