---
name: lucide
description: "Lucide is an open-source icon library (1600+ vector SVG icons) with official packages for JS, React, Vue, Svelte, Solid, Preact, Angular, Astro, and more. Use when the user needs an icon in UI, a consistent icon set across a project, or an SVG icon file."
license: ISC
metadata:
  repository: "https://github.com/lucide-icons/lucide"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03)."
---

# Lucide

Lucide is an open-source icon library providing 1600+ vector (SVG) icons for digital and non-digital projects (a fork of Feather Icons). One consistent style across the whole set; official packages for every major framework plus a static SVG package.

## What problem it solves

- A single consistent icon set instead of mixing icons from different styles.
- Framework-native usage: tree-shakeable per-icon imports, no icon font, no sprite sheet management.

## How the agent uses it

1. Browse/search icons at https://lucide.dev/icons/ and read the usage guide at https://lucide.dev/guide/.
2. Install the package for the project's framework:

```bash
npm install lucide-react        # React
npm install lucide              # vanilla JS
npm install @lucide/vue         # Vue
npm install @lucide/svelte      # Svelte
npm install lucide-solid        # Solid
npm install lucide-static       # raw SVG files
```

(Full package list: `lucide`, `lucide-react`, `@lucide/vue`, `@lucide/svelte`, `lucide-solid`, `lucide-preact`, `lucide-react-native`, `@lucide/angular`, `@lucide/astro`, `@lucide/hono`, `lucide-static`.)

3. Import the named icon and use it as a component, e.g. `import { Search } from 'lucide-react'`.
4. There is also a Figma plugin for designers: https://www.figma.com/community/plugin/939567362549682242/Lucide-Icons.

## Key facts

- Lucide does **not** accept brand logos and does not plan to — do not ask for or expect brand icons from it.
- Free for commercial and personal use.

## Source

- Upstream: https://github.com/lucide-icons/lucide
- Icons and guide: https://lucide.dev
- License: ISC
