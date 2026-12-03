---
name: penpot
description: "Penpot is the open-source design platform (design + prototyping) for product teams. Use when the user wants to design UI, build a design system with design tokens/components/variants, self-host a Figma alternative, or connect design work to code via its API/MCP server."
license: MPL-2.0
metadata:
  repository: "https://github.com/penpot/penpot"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03)."
---

# Penpot

Penpot is the open-source design platform for teams that build digital products at scale — design and prototyping in the browser, with full ownership of the design infrastructure (self-hostable, no vendor lock-in).

## What problem it solves

- A Figma-style design tool that is open source and deployment-agnostic: use the hosted SaaS or deploy it on your own servers (Docker, Kubernetes, Elestio, and others — see https://penpot.app/self-host).
- Designs expressed as code: works with open standards (SVG, CSS, HTML, JSON), so developers can read Inspect output (SVG/CSS/HTML) directly.
- Design systems at scale: native Design Tokens, Components, and Variants as a single source of truth between design and development.
- Responsive from the start: CSS Grid and Flex Layout behave like real code.
- AI and automation: an MCP server enables multi-directional design↔code workflows, plus an open API and plugin system.

## How the agent uses it

Penpot is a **platform, not a code library** — there is no npm package to install. The agent's job is usually to:

1. Point the user to the right surface: web app at https://design.penpot.app, self-hosting guide at https://penpot.app/self-host, user guide at https://help.penpot.app/user-guide/, learning center at https://penpot.app/learning-center.
2. For design-system work, steer toward Design Tokens / Components / Variants rather than one-off screens.
3. For automation or AI workflows, use the MCP server (https://penpot.app/penpot-mcp-server) and the open API (access tokens, webhooks) documented at https://help.penpot.app/mcp/.
4. For self-hosting questions, use the technical guide: https://help.penpot.app/technical-guide/getting-started/.

## Key facts

- Real-time collaboration; browser-based or self-hosted.
- Inspect mode gives ready-to-use SVG, CSS, and HTML.
- Community: https://community.penpot.app/.
- Paid tier exists (Penpot Enterprise: SSO, admin console, advanced governance) — the core platform is open source; do not sign up or pay for anything without the user's explicit approval.

## Source

- Upstream: https://github.com/penpot/penpot
- Website: https://penpot.app/
- License: MPL-2.0
