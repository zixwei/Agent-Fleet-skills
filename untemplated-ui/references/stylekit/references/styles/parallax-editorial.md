<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/parallax-editorial
Markdown : https://www.stylekit.top/api/styles/parallax-editorial/md
Registry : https://www.stylekit.top/r/parallax-editorial.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Parallax Editorial (视差杂志)

> Editorial layout with physical depth. On warm paper, foreground text and background layers scroll at different rates to build real parallax; sticky image-text interlock, chapter numbers and drop caps turn long-form into a paced turn of the page.

**Slug**: `parallax-editorial`
**Type**: layout
**Keywords**: parallax editorial, magazine layout website, parallax scrolling, editorial design, scroll depth effect, drop cap typography, sticky sections, long-form article design, print-inspired web design, layered scrolling

---

## Design Philosophy

The parallax-editorial creed: scrolling is turning pages, and depth is the fourth dimension of the layout. When foreground and background move at different rates, a flat page finally gains the thickness of paper — the reader doesn't swipe across a screen, they move through a stack of spreads sliding out of register.

Core principles:
- Depth is hierarchy: background slow, foreground fast. The rate difference itself reads as importance — near things lead, far things lag
- Typography before parallax: parallax is the stage, not the star. The type must stand on its own first — serif display headings, a comfortable measure (65-75 characters), clear chapter structure
- Sticky interlock: an image pins while text scrolls over it, or the reverse — image and text meshing like a magazine spread
- Editorial signals: chapter numbers, drop caps, hanging punctuation, column rules — these are magazine grammar, not decoration
- Restrained accent: brick red #B3401F only for drop caps, chapter numbers, pull quotes and links; body copy stays near-black ink
- Rhythm and rest: generous whitespace is the breath. Parallax passages must alternate with quiet text-only passages or the eye tires

Design principles:
- Performance line: parallax uses transform: translate3d (compositor layer) only, rAF-throttled, never mutating top/margin in a scroll handler
- Accessibility line: under prefers-reduced-motion all layers drop to zero rate difference and become a normal static layout; reading order never changes
- Depth discipline: at most three parallax rate tiers per viewport, more turns muddy
- Responsive: on mobile, weaken or disable parallax (performance + motion sickness) while keeping the typography and sticky structure

---

## Do's

- Warm paper base #F5F0E6 with near-black ink body #1A1712 for a printed feel
- Serif display face for headlines (e.g. Fraunces / Playfair), sans or same-family for body
- Parallax layers via transform: translate3d(0, scrollProgress * rate, 0) — small rate for background, larger for foreground
- Sticky image-text interlock: position: sticky pins the image layer while text scrolls in the adjacent column
- Number chapters with large serif figures and a thin top rule to build magazine structure
- Drop caps: float the paragraph's first letter, scale it 3-4 lines tall, brick red #B3401F
- Keep the measure at 65-75 characters per line, line-height 1.6-1.75
- Brick red #B3401F only on drop caps, chapter numbers, pull quotes and links; keep the rest ink
- rAF-throttle all parallax and ship a prefers-reduced-motion zero-rate fallback

## Don'ts

- Never mutate top/margin/height in a scroll handler (layout thrash) — parallax is transform-only
- Never exceed three parallax rate tiers per viewport (muddy depth)
- Never let parallax overpower reading: body copy is never the parallax subject, measure stays under 75 chars
- Never keep heavy parallax on mobile (perf + motion sickness) — weaken or disable it
- Never use multiple accents or flood brick red as a surface color
- Never omit the prefers-reduced-motion fallback
- Never use cold or pure-white backgrounds (kills the warm paper feel)

---

## AI Rules

```
# Parallax Editorial Design System

You are an expert frontend developer specializing in parallax editorial layout. Generate all code strictly following these specifications.

## Style Identity
- **Name**: Parallax Editorial
- **Essence**: Scrolling is turning pages; depth is the layout's fourth dimension
- **Mood**: Printed, considered, literary, cinematic long-form
- **Inspiration**: Magazine spreads, longform scrollytelling features, printed editorial typography

---

## Forbidden

| Pattern | Reason |
|---------|--------|
| Mutating top/margin/height in a scroll handler | Layout thrash; parallax is transform: translate3d only |
| More than 3 parallax rate tiers per viewport | Muddy depth |
| Parallax overpowering readability | Body copy is never the parallax subject; measure stays under 75ch |
| Heavy parallax on mobile | Performance and motion sickness — weaken or disable |
| Multiple accents / brick-red surfaces | One accent; brick is a signal, not a fill |
| Cold or pure-white backgrounds | Kills the warm paper feel |
| Missing prefers-reduced-motion fallback | Accessibility is non-negotiable |

## Required

### Paper and Ink
- Background #F5F0E6 (warm paper), deep paper #EBE3D3
- Body #1A1712 (near-black ink), secondary rgba(26,23,18,0.7)
- The one accent #B3401F (brick red): drop caps, chapter numbers, pull quotes, links
- Sand #C9BBA0 for dividers / secondary decoration

### Type
Serif display face for headings (Fraunces or Playfair Display recommended):
```html
<link rel="stylesheet" href="https://fonts.loli.net/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..600&display=swap" />
```
Headings font-family: "Fraunces", Georgia, serif; body same-family or a humanist sans.
(fonts.googleapis.com works too; loli.net mirrors it for CN access.)

### Parallax Engine (signature, rAF-throttled)
Tag each layer with data-parallax="rate" (0.1-0.5); one shared rAF loop updates them:
```js
let ticking = false;
function onScroll() {
  if (ticking) return; ticking = true;
  requestAnimationFrame(() => {
    const y = window.scrollY;
    document.querySelectorAll("[data-parallax]").forEach((el) => {
      const rate = parseFloat(el.dataset.parallax);
      el.style.setProperty("--pe-y", `${-y * rate}px`);
    });
    ticking = false;
  });
}
window.addEventListener("scroll", onScroll, { passive: true });
```
```css
[data-parallax] { transform: translate3d(0, var(--pe-y, 0), 0); will-change: transform; }
```
Background layers small rate (0.1-0.2), foreground large (0.35-0.5).

### Sticky Interlock
Two-column grid; the image column is position: sticky; top: 0; height: 100vh while the text column flows normally — a pin-and-scroll mesh.

### Editorial Typography Grammar
- Chapters: large serif numerals (text-4xl+) with a thin top rule (border-t)
- Drop caps: .pe-dropcap with ::first-letter float, scaled 3-4 lines, brick red
- Measure: body max-width 65-75ch, line-height 1.6-1.75
- Pull quotes: large italic serif with a left brick rule

### GSAP Recipe (preferred when gsap is available)
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);
gsap.utils.toArray("[data-parallax]").forEach((el) => {
  gsap.to(el, {
    yPercent: () => -30 * parseFloat(el.dataset.parallax) * 5,
    ease: "none",
    scrollTrigger: { trigger: el, start: "top bottom", end: "bottom top", scrub: true },
  });
});
```

### Reduced Motion
```css
@media (prefers-reduced-motion: reduce) { [data-parallax] { transform: none !important; } }
```
All layers drop to zero rate difference; the layout becomes static and reading order is unchanged.

## Self-Verification Checklist

- [ ] Warm paper base, ink body, single brick-red accent
- [ ] Parallax is transform: translate3d + rAF-throttled only
- [ ] No more than 3 rate tiers per viewport
- [ ] Body measure 65-75ch with serif headings / chapter numbers / drop caps
- [ ] Sticky image-text interlock present
- [ ] prefers-reduced-motion zero-rate fallback
- [ ] Parallax weakened or disabled on mobile
```

---

## Colors

- **Primary**: `#1A1712`
- **Secondary**: `#F5F0E6`
- **Accent**: `#B3401F`, `#2E2A22`, `#C9BBA0`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#1A1712]/20`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-[0_24px_60px_rgba(26,23,18,0.12)]`
- Hover: `hover:shadow-[0_30px_70px_rgba(26,23,18,0.16)]`

### Interaction
- Transition: `transition-colors duration-300 ease-out`


- Hover Opacity: `hover:text-[#B3401F]`
- Active: `active:opacity-80`
- Focus: `focus:shadow-none`

### Typography
- Heading: `font-serif text-[#1A1712]`
- Body: `text-[#1A1712]/75 leading-relaxed`
- Mono: `font-mono text-[#1A1712]/55`
- Hero size: `text-6xl md:text-8xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-base md:text-lg`
- Small: `text-sm`

### Spacing
- Section: `py-20 md:py-32`
- Container: `px-6 md:px-8`
- Card: `pt-5`
- Gap: `gap-4` / `gap-8` / `gap-12`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `bg-white`
- `bg-black`
- `bg-slate-900`
- `bg-gray-900`
- `bg-gradient-to-r`
- `from-indigo-600`
- `via-purple-600`
- `to-pink-500`
- `font-sans`

---

## Components

### Button

Editorial link-button with brick underline sweep

```tsx
<button className="group relative inline-flex items-center gap-2
  font-serif text-[#1A1712] text-lg
  transition-colors duration-300
  hover:text-[#B3401F]
">
  <span>Read the chapter</span>
  <span className="inline-block w-8 h-px bg-[#B3401F] origin-left scale-x-100 group-hover:scale-x-150 transition-transform duration-300" />
</button>
```

### Card

Chapter card with serif number and top rule

```tsx
<article className="border-t border-[#1A1712]/20 pt-5">
  <span className="font-serif text-4xl text-[#B3401F] leading-none">03</span>
  <h3 className="font-serif text-2xl text-[#1A1712] mt-3 mb-2">The Register Shift</h3>
  <p className="text-[#1A1712]/70 leading-relaxed max-w-prose">
    When foreground and background slide out of register, the page gains the thickness of paper.
  </p>
</article>
```

### Input

Underline field on paper with brick focus rule

```tsx
<label className="block">
  <span className="block font-serif text-sm text-[#1A1712]/60 mb-1.5 italic">Your email</span>
  <input type="email" placeholder="reader@paper.press"
    className="w-full bg-transparent py-2.5 text-lg text-[#1A1712] placeholder-[#1A1712]/30
      border-b border-[#1A1712]/25
      focus:outline-none focus:border-[#B3401F]
      transition-colors duration-300" />
</label>
```

---

## Component Recipes


### Button

Editorial serif link-button with a brick underline sweep

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, link, quiet

### Card

Chapter card with serif number and top rule

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: chapter, inset

### Input

Paper underline field with a brick focus rule

**Parameters**:
- `fullWidth` (boolean): Full Width

**Variants**: default, boxed

---

## Example Prompts


### Parallax Longform Feature

A magazine longform feature with depth

```
Create a parallax editorial longform feature page with:
1. Warm paper #F5F0E6, ink #1A1712 body, single brick-red #B3401F accent
2. Load Fraunces serif from fonts.loli.net for headings and pull quotes
3. Hero: three parallax layers via transform translate3d — a giant faint background year (rate 0.15), a brick vertical rule (rate 0.4), and static foreground title
4. Chapters numbered with large serif figures and a thin top rule; first paragraph of each uses a brick drop cap
5. One sticky interlock section: an image column pinned while the text column scrolls beside it
6. Body measure capped at 68ch, line-height 1.7
7. Single rAF scroll loop drives all [data-parallax] layers; prefers-reduced-motion sets transform:none and parallax weakens on mobile
```

### Parallax Brand Story

A chaptered brand-narrative landing page

```
Create a parallax editorial brand story landing page with:
1. Paper #F5F0E6 stage, ink type, brick #B3401F for chapter numbers and links only
2. Fraunces serif headings; humanist sans body at 70ch measure
3. Four chapters, each with a serif index (01-04), top rule, drop-cap opening paragraph
4. Two sticky interlock sections alternating image-left / image-right, images pinned while copy scrolls
5. A background sand-colored layer drifting at rate 0.12 behind the whole page
6. Pull quote with a left brick rule and large italic serif
7. rAF-throttled parallax, transform-only, reduced-motion static fallback, parallax disabled under 768px
```

---

## Global CSS

```css
/* Parallax Editorial Global Styles */

:root {
  --pe-ink: #1A1712;
  --pe-ink-soft: rgba(26, 23, 18, 0.7);
  --pe-paper: #F5F0E6;
  --pe-paper-deep: #EBE3D3;
  --pe-brick: #B3401F;
  --pe-sand: #C9BBA0;
  --pe-measure: 68ch;
}

body {
  background: var(--pe-paper);
  color: var(--pe-ink);
}

/* Parallax layers: JS sets --pe-y from scroll progress * rate; transform-only */
[data-parallax] {
  transform: translate3d(0, var(--pe-y, 0), 0);
  will-change: transform;
}

/* Drop cap */
.pe-dropcap::first-letter {
  float: left;
  font-family: var(--font-serif), Georgia, serif;
  font-size: 3.6em;
  line-height: 0.82;
  padding: 0.05em 0.12em 0 0;
  color: var(--pe-brick);
  font-weight: 600;
}

/* Comfortable measure for body copy */
.pe-measure {
  max-width: var(--pe-measure);
}

/* Column rule between text blocks */
.pe-rule {
  border-top: 1px solid rgba(26, 23, 18, 0.2);
}

@media (prefers-reduced-motion: reduce) {
  [data-parallax] {
    transform: none !important;
  }
}
```
