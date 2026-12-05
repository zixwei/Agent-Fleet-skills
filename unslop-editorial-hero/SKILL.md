---
name: unslop-editorial-hero
description: "Five-beat editorial landing page choreography and Three.js interactive architecture used on 7didan: strip AI-slop eyebrows/taglines, monumentally scale the subject and brand name, add a start-lights preloader, choreograph a dramatic 3D wake before UI enters, layer a velocity-driven liquid cursor reveal, and scrub scroll directly inside a Three.js visor portal."
---

# Unslop Editorial Hero & Interactive Architecture

Use this skill when transforming a generic AI-generated landing page into an editorial, interactive, production-grade web experience without visual bloat.

## Core Five-Beat Choreography

### 1. Strip the Slop — Make the Subject and Name Monumental
- Delete every eyebrow/kicker label above headings, redundant marketing taglines, generic twin-button hero stacks, and 4-column ticker strips.
- Keep navigation to a single minimal row: brand wordmark left, 3 plain links center, 1 solid accent CTA right.
- Render the brand name as a full-viewport-width monumental display lockup (e.g., an edge-to-edge `<svg viewBox>` geometric wordmark in a wide neo-grotesque display face such as `Unbounded`) behind the upper half of a single central hero subject.
- Anchor only minimal factual metadata in the bottom-left and bottom-right corners.

### 2. Start-Lights Preloader (Asset Warmup + Dramatic Tension)
- Cover the viewport with a matte obsidian overlay while `document.fonts.ready` resolves and initial 3D/media assets settle.
- Display 5 vertical machined signal-light pods (2 optical lenses each) that ignite sequentially `1 -> 5` in the brand's primary accent color as a bottom-left `tabular-nums` counter climbs `1 -> 100`.
- Trigger a simultaneous "lights out" beat before wiping the overlay away cleanly via `clip-path: inset(0 0 0 100%)` with exponential ease-out (`cubic-bezier(0.76, 0, 0.24, 1)`).
- Always bypass the preloader immediately when `prefers-reduced-motion: reduce` is active.

### 3. Dramatic Staggered Entrance ("Look Up" Before UI Enters)
- Never fade every element in at once.
- **Beat A (Wake):** As the preloader wipes away, only the canvas and central hero subject are visible. The central Three.js PBR subject pitches up from a bowed resting pose (`rotation.x = 0.58`, dim key light) into eye-level focus (`rotation.x = 0.05`, full studio key + accent rim flare).
- **Beat B (Reveal):** Only after the centerpiece settles (~360ms), sweep the monumental wordmark open via horizontal `clip-path` wipe, followed by the header and bottom-corner anchors.

### 4. Velocity-Driven Liquid Cursor Trail Reveal
- Layer an HTML5 `<canvas>` mask directly over the Three.js WebGL centerpiece.
- On `pointermove`, interpolate velocity-sized droplets along the pointer path with organic wobble and smooth surface-tension decay.
- Composite a hidden "live core / X-ray" layer through the liquid trail mask (`globalCompositeOperation = "destination-in"`) so hovering organically uncovers the illuminated interior beneath the resting matte monolith.

### 5. Scroll-Into-Visor Portal (Sticky 3D Dive)
- Wrap the hero in a `230vh` scroll track with a `sticky top-0 h-dvh overflow-hidden` stage.
- Scrub normalized scroll progress `p` (`0 -> 1`) via `requestAnimationFrame`:
  - `p: 0.0 -> 0.52`: Zoom the Three.js perspective camera (`camera.position.z`) directly into the centerpiece while outer typography drifts outward.
  - `p: 0.28 -> 0.70`: Expand a curved dark optical visor aperture (`clip-path: inset(... round ...)`) framed by top and bottom visor arches.
  - `p: 0.50 -> 1.00`: Reveal a Three.js 3D optical corridor (perspective floor grid, receding signal rings, additive data particles with pointer parallax) behind monumental `tabular-nums` product telemetry and primary CTAs.
- Provide a clean static stacked fallback for `prefers-reduced-motion: reduce`.

## Below-the-Fold Anti-Slop Rules
- Replace uniform 3-card grids with a **ruled editorial ledger** (`divide-y border-y`) aligning capability title, concise explanation, and technical spec horizontally.
- Replace uniform 6-card service grids with a **two-column interactive index** with uniform 1.75px-stroke SVG icons (`ArrowUpRightIcon`) — never Unicode arrows.
- Eliminate `feTurbulence` grain overlays, ghost cards (`border` + `shadow` on the same container), monospace costume on UI buttons, and `3px` colored left-border callouts.
- For embedded Operate-mode surfaces (chatbots, questionnaires, dashboards): keep restraint high, group starters cleanly (e.g., by language), promote multi-step flows to a focused centered workspace with a connected progress stepper, and provide quick-select preset chips alongside explicit `Unknown` handling.
