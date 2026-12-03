---
name: recharts
description: "Recharts is a chart library built with React and D3. Use when the user needs charts (line, bar, area, pie, etc.) in a React app, declared as composable React components over SVG."
license: MIT
metadata:
  repository: "https://github.com/recharts/recharts"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03)."
---

# Recharts

A **Redefined** chart library built with React and D3. The main purpose: write charts in React applications without pain. Principles: simply deploy with React components; native SVG support, lightweight with minimal dependencies; declarative components.

## What problem it solves

- Charts as React components: each piece (chart, axis, tooltip, grid, line) is an independent, composable component — no imperative chart-config objects.
- Native SVG rendering, so charts scale crisply and style with CSS.

## How the agent uses it

```sh
# latest stable (react-is must match the installed react version)
npm install recharts react-is
```

Deno: `deno add recharts react-is`. A UMD build is also available on unpkg (`window.Recharts`).

Basic example — a line chart is composed from separate components:

```jsx
<LineChart width={400} height={400} data={data}>
  <XAxis dataKey="name" />
  <Tooltip />
  <CartesianGrid stroke="#f5f5f5" />
  <Line type="monotone" dataKey="uv" stroke="#ff7300" />
  <Line type="monotone" dataKey="pv" stroke="#387908" />
</LineChart>
```

Docs: https://recharts.github.io. Interactive examples (Storybook): https://recharts.github.io/en-US/storybook. Wiki: https://github.com/recharts/recharts/wiki. All development happens on the `main` branch; the latest release and storybook reflect the `release` branch.

## Key facts

- React only; charts render as SVG.
- Composability is the core idea: build a chart by combining axis, grid, tooltip, and series components.

## Source

- Upstream: https://github.com/recharts/recharts
- Docs: https://recharts.github.io
- License: MIT, Copyright (c) 2015-2026 Recharts Group
