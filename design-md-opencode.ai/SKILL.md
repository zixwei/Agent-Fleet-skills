---
name: design-md-opencode.ai
description: Opencode.ai DESIGN.md design specification: | A terminal-native marketing system rendered entirely in Berkeley Mono — every word on the page, from the hero headline down to the footer fine print, is monospaced. The page itself reads like a m... Use when building a UI in the Opencode.ai style.
---

# Opencode.ai DESIGN.md

Design specification for Opencode.ai, from VoltAgent/awesome-design-md. Drop it into a project and let a coding agent generate a matching UI.

## The specification

See `DESIGN.md` in this directory. In short: | A terminal-native marketing system rendered entirely in Berkeley Mono — every word on the page, from the hero headline down to the footer fine print, is monospaced. The page itself reads like a manpage or a static-site README: warm cream canvas (`#fdfcfc`), nearly-black ink (`#201d1d`), 4px-radius rectangles for the few interactive elements, and bracketed `[+]`/`[-]` ASCII markers used as bullets. The brand's only "visual moment" is a single dark hero card that mocks up the OpenCode TUI itself — black background, monospaced terminal output, ASCII pipe characters, and a wordmark rendered as block-pixel ASCII. Every section sits as a hairline-bordered text block on the cream canvas with no shadows, no gradients, no decorative imagery, and no non-monospaced character anywhere in the system.

## How to use

1. Read `DESIGN.md` in this directory (colors, typography, layout, components, must-do rules).
2. Apply its tokens and rules to the interface being built: palette, type scale, spacing, radius, component patterns.
3. Follow the must-do rules and the AI prompt guide in the file; do not mix in another brand's tokens.

## Source

- Upstream: https://github.com/VoltAgent/awesome-design-md (`design-md/opencode.ai/DESIGN.md`)
- License: MIT
- Note: the library already has a different skill named `design-md` (google-labs-code/skills, teaches how to create DESIGN.md files). This entry is the Opencode.ai brand specification itself, not that skill.
