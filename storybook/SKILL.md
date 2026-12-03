---
name: storybook
description: "Storybook is the frontend workshop for building, testing, and documenting UI components in isolation. Use when setting up Storybook in a project, writing stories for components, running story tests, or letting an agent reuse the project's components via Storybook skills/tools."
license: MIT
metadata:
  repository: "https://github.com/storybookjs/storybook"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03 from the `next` branch, the repo default)."
---

# Storybook

Storybook is a frontend workshop for building UI components and pages in isolation. Thousands of teams use it for UI development, testing, and documentation. A component's "stories" capture its states and edge cases; stories double as tests and documentation.

## What problem it solves

- Develop a component without the whole app: render it alone, mock hard-to-reach states as stories.
- Test and document from the same artifact: stories run as tests (including accessibility checks) and render as docs.
- Agent workflows: Storybook skills teach an agent to reuse existing components, write stories for what it builds, test via stories, and publish a visual review.

## How the agent uses it

Set up in an existing project:

```sh
npm create storybook@latest
```

(Or paste `Set up Storybook for me with npm create storybook@latest and follow its instructions precisely` into an agent. Other package managers and manual setup: https://storybook.js.org/docs/get-started/install.)

Install Storybook's own agent skills in a project:

```sh
npx storybook automigrate skills
```

Then the agent works through the `storybook tools` CLI:

| Command | What it does |
| --- | --- |
| `storybook tools docs list` | List all components and docs entries |
| `storybook tools docs show` | Show a component's props and usage examples |
| `storybook tools stories changed` | List stories that are new, modified, or affected by uncommitted changes |
| `storybook tools test run` | Run story tests, with accessibility checks if set up |
| `storybook tools review create` | Publish a review of the stories a change affects |

Docs: https://storybook.js.org/docs. Tutorials: https://storybook.js.org/tutorials/. Showcase: https://storybook.js.org/showcase. Connecting an agent: https://storybook.js.org/docs/ai/connect. An MCP addon (`code/addons/mcp/`) serves the same tools from the dev server instead of the CLI. Published Storybooks (via Chromatic) also expose an MCP server at the published URL + `/mcp`.

## Key facts

- Supported frameworks include React, Next.js, TanStack, Vue, Angular, Svelte, Web Components, and community frameworks.
- Addons extend Storybook (docs, controls, a11y, etc.); see the docs for the addon catalog.

## Source

- Upstream: https://github.com/storybookjs/storybook
- Website/docs: https://storybook.js.org
- License: MIT
