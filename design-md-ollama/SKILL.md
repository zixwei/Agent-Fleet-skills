---
name: design-md-ollama
description: Ollama DESIGN.md design specification: | An almost defiantly minimal documentation-first system that treats the home page like a Markdown README — paper-white canvas, 36px center-aligned heading, a single black pill CTA, an inline termi... Use when building a UI in the Ollama style.
---

# Ollama DESIGN.md

Design specification for Ollama, from VoltAgent/awesome-design-md. Drop it into a project and let a coding agent generate a matching UI.

## The specification

See `DESIGN.md` in this directory. In short: | An almost defiantly minimal documentation-first system that treats the home page like a Markdown README — paper-white canvas, 36px center-aligned heading, a single black pill CTA, an inline terminal install snippet, and a hand-drawn llama mascot as the only ornamental element. No gradient, no hero photography, no marketing pyrotechnics. The chrome is a tiny utility palette of pure black, pure white, and three neutral grays; every interactive element is fully rounded into a pill (`{rounded.full}`); typography is SF Pro Rounded for headings paired with system sans for body and ui-monospace for code. Pricing tiers, FAQs, and "your data stays yours" guarantees all sit on the same flat canvas inside thin-border cards — the system is the documentation, and the documentation is the system.

## How to use

1. Read `DESIGN.md` in this directory (colors, typography, layout, components, must-do rules).
2. Apply its tokens and rules to the interface being built: palette, type scale, spacing, radius, component patterns.
3. Follow the must-do rules and the AI prompt guide in the file; do not mix in another brand's tokens.

## Source

- Upstream: https://github.com/VoltAgent/awesome-design-md (`design-md/ollama/DESIGN.md`)
- License: MIT
- Note: the library already has a different skill named `design-md` (google-labs-code/skills, teaches how to create DESIGN.md files). This entry is the Ollama brand specification itself, not that skill.
