---
name: tailwindcss
description: "Tailwind CSS is a utility-first CSS framework for rapidly building custom user interfaces. Use when styling a web UI with utility classes, setting up Tailwind in a project, or answering how Tailwind classes map to CSS."
license: MIT
metadata:
  repository: "https://github.com/tailwindlabs/tailwindcss"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03); the README itself contains no install commands, so setup follows the official docs."
---

# Tailwind CSS

A utility-first CSS framework for rapidly building custom user interfaces. Instead of writing custom CSS classes, you compose small single-purpose utility classes directly in your markup (layout, spacing, color, typography, responsive variants, and more).

## What problem it solves

- Styling without leaving the markup: no separate stylesheets full of one-off class names for most UI work.
- Consistent design tokens (spacing scale, colors, breakpoints) enforced by the framework's defaults.
- Fast iteration: change a class, see the result — no naming or cascade debugging for routine styling.

## How the agent uses it

1. Read the official docs first for the project's stack: https://tailwindcss.com — installation differs by framework/bundler (Vite, Next.js, PostCSS, CLI, CDN playground), and the README points to the docs rather than giving one install command.
2. Apply utility classes in markup (e.g. layout, padding, color, `md:`/`lg:` responsive prefixes, `hover:`/`focus:` state variants).
3. For project-specific tokens (brand colors, fonts), extend the theme in the project's Tailwind configuration/CSS entry per the docs — do not invent a config file the project's setup does not use.
4. Community help and discussion: https://github.com/tailwindlabs/tailwindcss/discussions.

## Key facts

- Utility-first, not component-first: Tailwind provides the styling primitives; component structure stays in the app's own code.
- Do not confuse with Tailwind UI / component libraries built on top of it — this skill is the framework itself.

## Source

- Upstream: https://github.com/tailwindlabs/tailwindcss
- Docs: https://tailwindcss.com
- License: MIT
