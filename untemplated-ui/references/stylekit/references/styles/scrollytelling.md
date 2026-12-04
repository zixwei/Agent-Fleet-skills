<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/scrollytelling
Markdown : https://www.stylekit.top/api/styles/scrollytelling/md
Registry : https://www.stylekit.top/r/scrollytelling.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Scrollytelling (滚动叙事)

> Scrolling is the narrative timeline. A sticky canvas pins to the viewport while text steps scroll past it, each step triggering a state change — numbers count, shapes morph, layers light up. Information reveals frame by frame with reading progress, like a New York Times data feature.

**Slug**: `scrollytelling`
**Type**: layout
**Keywords**: scrollytelling, scroll-driven storytelling, scroll animation, sticky scroll, data journalism, narrative visualization, scroll-triggered reveal, long-form feature, interactive story, reading progress bar, stepper layout

---

## Design Philosophy

The scrollytelling creed: scrolling is playback, not browsing. As the reader scrolls down they aren't turning pages — they're driving a timeline. Every scroll position maps to a frame of the story; the sticky canvas is the stage and the text steps are the narration.

Core principles:
- Scroll is the scrubber: page height is story duration. The reader sets their own pace, fast-forward or rewind at will
- Sticky canvas + stepped text: one visualization pins to the viewport (position: sticky) while text steps scroll over it; each step entering view flips the canvas state via IntersectionObserver
- One focus per step: each step reveals exactly one new thing — a number, a line, a highlight. Overload kills narrative tension
- State is discrete: the canvas switches between a few explicit states (step 0/1/2/3…), not a continuous scrub. Discrete states read better, maintain better, and are far more accessible
- Data is the protagonist: charts, maps, animated numbers are the content, not decoration. Type serves the data
- Restrained palette: dark base + one lead accent (signal blue #2F6FED) + one alert contrast (vermilion #E8503A); more turns to noise

Design principles:
- Performance line: transition canvas states with transform/opacity, never recompute layout in a scroll handler; trigger with IntersectionObserver, not offsetTop reads in a scroll listener
- Accessibility line: under prefers-reduced-motion transitions complete instantly (no tweening), every step's text is always readable and the canvas end-state is reachable; reading order equals DOM order
- Mobile: pin the canvas to the top or a half-screen, text below — never let the canvas crowd out the words
- Honest numbers: count-up animation is only presentation; the real values must live in the DOM for screen readers and search engines

---

## Do's

- Dark base #0E1116 with warm white text #F7F5F0 for a longform-feature immersion (or invert: light base, dark type)
- One sticky canvas — position: sticky; top: 0; height: 100vh — pinned while text steps scroll over it
- Use IntersectionObserver to detect each step entering view and switch the canvas to its discrete state
- Reveal one focus per step: a single number, line, or highlighted layer
- Animate numbers with count-up, but write the real value into the DOM for screen readers and SEO
- Transition canvas states with transform/opacity only, 0.5-0.8s ease-out
- Signal blue #2F6FED marks the current focus; vermilion #E8503A only for contrast/alerts
- Give each step block generous space (at least 60-80vh) so the reader and the canvas transition have time
- Under prefers-reduced-motion make transitions instant and numbers jump to final value; reading order unchanged

## Don'ts

- Never read offsetTop/getBoundingClientRect in a scroll handler for continuous scrub (jank) — trigger discrete states with IntersectionObserver
- Never cram multiple new facts into one step (narrative tension collapses)
- Never animate layout properties on canvas states (top/width/height) — transform/opacity only
- Never let a count-up animation be the only source of a number (screen readers / SEO can't read it)
- Never let the canvas crowd out text on mobile
- Never use more than two accent colors
- Never omit the prefers-reduced-motion instant fallback

---

## AI Rules

```
# Scrollytelling Design System

You are an expert frontend developer specializing in scrollytelling (scroll-driven data narrative). Generate all code strictly following these specifications.

## Style Identity
- **Name**: Scrollytelling
- **Essence**: Scrolling is playback; a sticky canvas + stepped text drive a data story
- **Mood**: Editorial, journalistic, considered, data-forward
- **Inspiration**: NYT / The Pudding / Reuters Graphics scroll-driven features

---

## Forbidden

| Pattern | Reason |
|---------|--------|
| Reading offsetTop/getBoundingClientRect in a scroll handler for continuous scrub | Jank; trigger discrete states with IntersectionObserver instead |
| Multiple new facts per step | Narrative tension collapses |
| Animating layout props on canvas states (top/width/height) | Use transform/opacity only |
| Count-up as the only source of a number | Screen readers and SEO can't read it |
| Canvas crowding out text on mobile | Text must stay readable |
| More than two accent colors | Turns to noise |
| Missing prefers-reduced-motion instant fallback | Accessibility is non-negotiable |

## Required

### Palette
- Dark base #0E1116, raised surface #1C2530, text #F7F5F0 (may invert to light)
- Lead accent signal blue #2F6FED (current focus)
- Alert contrast vermilion #E8503A (contrast/alerts only)

### Core Structure: Sticky Canvas + Stepped Text
Two overlaid parts:
1. A sticky canvas: position: sticky; top: 0; height: 100vh, holding the visualization (chart/map/numbers/layers)
2. A column of step blocks: each min-height 80vh, in normal document flow
Either overlay the transparent text steps above a low-z canvas, or split into two columns (canvas sticky on one side, text scrolling the other).

### Step Triggering (signature, IntersectionObserver)
```js
const steps = document.querySelectorAll("[data-step]");
const io = new IntersectionObserver((entries) => {
  entries.forEach((e) => {
    if (e.isIntersecting) setCanvasState(Number(e.target.dataset.step));
  });
}, { rootMargin: "-45% 0px -45% 0px", threshold: 0 });  // fire when a step is centered
steps.forEach((s) => io.observe(s));
```

### Canvas State Switching
- Discrete states 0/1/2/3…, one focus each
- Layers cross-fade via .st-layer[data-active] controlling opacity/transform
- Number count-up: rAF tween from old to new, but keep the real end value in the DOM

### Honest Numbers
```html
<span aria-label="1,240 people">
  <span data-count-to="1240" aria-hidden>0</span>
</span>
```

### React Implementation Notes
- useRef for canvas state, useState for current step
- Build the IntersectionObserver in useEffect, disconnect in cleanup
- reduced-motion: detect with matchMedia; if set, zero transition duration and jump numbers to final

### GSAP Recipe (preferred when gsap is available)
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);
ScrollTrigger.create({ trigger: ".st-canvas", pin: true, start: "top top", end: "+=300%" });
gsap.utils.toArray("[data-step]").forEach((el, i) => {
  ScrollTrigger.create({ trigger: el, start: "top center", onEnter: () => setState(i), onEnterBack: () => setState(i) });
});
```

### Typography
- Numbers/headlines in a grotesque sans (Archivo / Inter) for a data feel
- Step titles text-2xl~3xl bold, body max-width 40ch for stepped reading
- Chapter/step numbers in monospace + signal blue

## Self-Verification Checklist

- [ ] Dark base + one signal blue + one vermilion, no more than two accents
- [ ] Canvas is sticky-pinned while text steps scroll over it
- [ ] Steps trigger discrete states via IntersectionObserver, not continuous scroll scrub
- [ ] One focus revealed per step
- [ ] Count-up real values live in the DOM for screen readers
- [ ] Canvas transitions use transform/opacity only
- [ ] prefers-reduced-motion instant fallback present
```

---

## Colors

- **Primary**: `#0E1116`
- **Secondary**: `#F7F5F0`
- **Accent**: `#2F6FED`, `#E8503A`, `#1C2530`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-white/10`
- Radius: `rounded-md`

### Shadow
- Small: `shadow-[0_1px_2px_rgba(0,0,0,0.4)]`
- Medium: `shadow-[0_4px_16px_rgba(0,0,0,0.5)]`
- Large: `shadow-[0_16px_48px_rgba(0,0,0,0.6)]`
- Hover: `hover:shadow-[0_8px_28px_rgba(47,111,237,0.25)]`

### Interaction
- Transition: `transition-all duration-200 ease-out`


- Hover Opacity: `hover:bg-[#2560d4]`
- Active: `active:scale-[0.98]`
- Focus: `focus-visible:ring-2 focus-visible:ring-[#2F6FED]/50 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0E1116]`

### Typography
- Heading: `font-bold text-[#F7F5F0] tracking-tight`
- Body: `text-[#F7F5F0]/70 leading-relaxed`
- Mono: `font-mono text-[#2F6FED] uppercase tracking-widest`
- Hero size: `text-5xl md:text-7xl`
- H1: `text-4xl md:text-5xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base md:text-lg`
- Small: `text-sm`

### Spacing
- Section: `py-20 md:py-28`
- Container: `px-6 md:px-8`
- Card: `py-4 pl-6`
- Gap: `gap-4` / `gap-8` / `gap-12`

### Forbidden Classes
- `bg-white`
- `bg-gray-100`
- `bg-gradient-to-r`
- `from-indigo-600`
- `via-purple-600`
- `to-pink-500`
- `rounded-full`
- `duration-1000`

---

## Components

### Button

Signal-blue step button with focus ring

```tsx
<button className="inline-flex items-center gap-2
  px-5 py-2.5 rounded-md
  bg-[#2F6FED] text-white font-semibold text-sm
  hover:bg-[#2560d4] active:scale-[0.98]
  focus:outline-none focus-visible:ring-2 focus-visible:ring-[#2F6FED]/50 focus-visible:ring-offset-2 focus-visible:ring-offset-[#0E1116]
  transition-all duration-200
">
  Next chapter
  <span aria-hidden>&darr;</span>
</button>
```

### Card

Step narration block with index and current-step accent

```tsx
<div className="relative pl-6 border-l-2 border-[#2F6FED] py-4">
  <span className="absolute -left-[9px] top-5 w-4 h-4 rounded-full bg-[#2F6FED] ring-4 ring-[#0E1116]" />
  <span className="font-mono text-xs uppercase tracking-widest text-[#2F6FED]">Step 02</span>
  <h3 className="text-2xl font-bold text-[#F7F5F0] mt-2 mb-2">The line crosses zero</h3>
  <p className="text-[#F7F5F0]/70 leading-relaxed max-w-md">
    As you reach this step, the chart above highlights the moment the trend flips.
  </p>
</div>
```

### Input

Dark-field input with blue focus ring

```tsx
<label className="block">
  <span className="block text-sm text-[#F7F5F0]/60 mb-1.5">Jump to year</span>
  <input type="number" placeholder="2024"
    className="w-full px-4 py-2.5 rounded-md
      bg-[#1C2530] border border-white/10
      text-[#F7F5F0] placeholder-[#F7F5F0]/30
      focus:outline-none focus:border-[#2F6FED] focus:ring-2 focus:ring-[#2F6FED]/30
      transition-all duration-200" />
</label>
```

---

## Component Recipes


### Button

Signal-blue step button with a visible focus ring

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, alert, ghost

### Card

Step narration block with index and current-step accent rail

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: step, surface

### Input

Dark-field input with a blue focus ring

**Parameters**:
- `fullWidth` (boolean): Full Width

**Variants**: default, ghost

---

## Example Prompts


### Data Story Feature

A scroll-driven data-journalism feature

```
Create a scrollytelling data feature with:
1. Dark base #0E1116, warm white #F7F5F0 text, signal blue #2F6FED lead accent, vermilion #E8503A for one alert moment
2. A sticky canvas (position: sticky; top:0; height:100vh) holding an SVG line chart
3. 5 text steps (each min-height 80vh) that, via IntersectionObserver with rootMargin -45% 0px -45%, switch the chart between discrete states: draw the line, highlight a peak, flip to a second series, mark the crossover in vermilion, show the final annotation
4. A count-up number in step 3 whose real value lives in the DOM (aria-label) for screen readers
5. A top reading-progress bar driven by scroll
6. All canvas transitions transform/opacity only, 0.6s; prefers-reduced-motion makes them instant and numbers jump to final
7. Mobile: canvas pinned to top half, steps below
```

### Product How-It-Works Scroll

A stepped scroll page explaining how a product works

```
Create a scrollytelling how-it-works page with:
1. Dark #0E1116 stage, #F7F5F0 type, signal blue #2F6FED focus accent
2. A sticky product diagram (SVG layers) pinned center-viewport
3. 4 steps that light up one diagram layer each via IntersectionObserver, dimming the rest, with a blue focus ring on the active part
4. Each step: a monospace "STEP 0N", a bold title, and body copy capped at 40ch
5. Discrete state switching (data-active on .st-layer), transform/opacity transitions at 0.6s ease-out
6. reduced-motion: instant layer swaps, no tween
7. Honest: any figures animated with count-up also present the real value in text
```

---

## Global CSS

```css
/* Scrollytelling Global Styles */

:root {
  --st-base: #0E1116;
  --st-surface: #1C2530;
  --st-paper: #F7F5F0;
  --st-signal: #2F6FED;
  --st-alert: #E8503A;
  --st-ease: cubic-bezier(0.22, 1, 0.36, 1);
}

/* The pinned stage */
.st-sticky {
  position: sticky;
  top: 0;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Step narration blocks — give each room to breathe */
.st-step {
  min-height: 80vh;
  display: flex;
  align-items: center;
}

/* Canvas layers cross-fade / slide between discrete states (transform+opacity only) */
.st-layer {
  transition: opacity 0.6s var(--st-ease), transform 0.6s var(--st-ease);
  will-change: opacity, transform;
}
.st-layer[data-active="false"] { opacity: 0; }
.st-layer[data-active="true"] { opacity: 1; }

@media (prefers-reduced-motion: reduce) {
  .st-layer { transition: none; }
}
```
