---
name: design-md-sap
description: Sap DESIGN.md design specification: An analysis of SAP's design language — an enterprise system that keeps almost everything on white and spends its structure on two greys and one blue. The chrome is deliberately quiet, a 60px light-... Use when building a UI in the Sap style.
---

# Sap DESIGN.md

Design specification for Sap, from VoltAgent/awesome-design-md. Drop it into a project and let a coding agent generate a matching UI.

## The specification

See `DESIGN.md` in this directory. In short: An analysis of SAP's design language — an enterprise system that keeps almost everything on white and spends its structure on two greys and one blue. The chrome is deliberately quiet, a 60px light-grey bar over a product tab rail, so the page reads as an application frame rather than a marketing surface. Depth comes from broad flat bands rather than shadow, corners stay at 8px on controls and 12px on media, and the brand's own variable typeface carries a 350-to-700 weight range that lets a 15px list item and a 15px nav link read as different classes of text at the same size.

## How to use

1. Read `DESIGN.md` in this directory (colors, typography, layout, components, must-do rules).
2. Apply its tokens and rules to the interface being built: palette, type scale, spacing, radius, component patterns.
3. Follow the must-do rules and the AI prompt guide in the file; do not mix in another brand's tokens.

## Source

- Upstream: https://github.com/VoltAgent/awesome-design-md (`design-md/sap/DESIGN.md`)
- License: MIT
- Note: the library already has a different skill named `design-md` (google-labs-code/skills, teaches how to create DESIGN.md files). This entry is the Sap brand specification itself, not that skill.
