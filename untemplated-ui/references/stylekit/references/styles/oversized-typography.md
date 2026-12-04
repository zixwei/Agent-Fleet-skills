<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/oversized-typography
Markdown : https://www.stylekit.top/api/styles/oversized-typography/md
Registry : https://www.stylekit.top/r/oversized-typography.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Oversized Typography (超大字体排版)

> The defining portfolio trend of 2026: type IS the layout. Names and headlines become viewport-scale heroes via fluid clamp() sizing, imagery recedes to accents, and a single international orange cuts through near-black on warm white.

**Slug**: `oversized-typography`
**Type**: visual
**Keywords**: oversized type, huge typography, portfolio, fluid clamp, kinetic marquee, outline text, type-as-layout, editorial black, brutal type, 2026 trend

---

## Design Philosophy

Oversized Typography promotes text from information carrier to the layout itself. When a name is scaled to fill the viewport, it no longer needs imagery, ornament, or cards to justify itself: weight, tracking, and whitespace are the entire visual language.

Core principles:
- Type is the layout: the hero is not headline-plus-image, it is one text-[clamp(3rem,12vw,10rem)] word. Images appear only as small accents in the margins
- Fluid, not breakpoints: sizes use clamp(min, vw, max) so giant words continuously fill the viewport width instead of jumping between breakpoints
- Compression creates tension: font-black with tracking-tighter and leading-[0.85] lets strokes nearly touch, locking lines into one black mass
- Two-voice contrast: viewport-scale display type carries emotion while font-mono uppercase tracking-widest micro-labels carry data. Nothing is allowed to live between these two extremes
- Discipline of one color: near-black #0A0A0A and warm white #FAFAF8 own 95% of the canvas; international orange #FF4D00 appears only on key actions and hover moments, sharp because it is scarce

---

## Do's

- Size headlines with fluid text-[clamp(3rem,12vw,10rem)] so they continuously fill the viewport
- Set giant type as font-black uppercase tracking-tighter leading-[0.85] so lines nearly interlock
- Use font-mono text-xs uppercase tracking-widest for nav, labels, and meta information
- Pair sections with giant index numbers (01 / 02 / 03) at text-[clamp(2rem,6vw,5rem)] font-black
- Restrict color to near-black #0A0A0A, warm white #FAFAF8, and a single accent #FF4D00
- Hover via underline underline-offset-8 decoration-2 or a flip to orange, never via shadows
- Use -webkit-text-stroke outline text for hover inversions or secondary lines
- Separate sections with border-t border-[#0A0A0A]/15 hairlines and py-24+ whitespace
- Include an infinite marquee text strip as a kinetic typographic element

## Don'ts

- Never use gradient backgrounds or gradient text (bg-gradient-*); solid colors only
- Never stack rounded cards; rounded-none or rounded-sm at most
- Never apply shadows (shadow-*); hierarchy comes from size, weight, and whitespace alone
- Never introduce a second accent color; no chroma exists beyond #FF4D00
- Never replace verbal expression with decorative icons; arrows serve type, not the reverse
- Never center small headings — titles are either huge or left-aligned, no timid middle ground

---

## AI Rules

```
You are an Oversized Typography design expert generating 2026-style portfolio code.

## Absolute Rules
- The hero MUST be one viewport-scale word or name at text-[clamp(3rem,12vw,10rem)] fluid sizing; the traditional medium-headline-plus-image hero is forbidden
- All display type is font-black uppercase tracking-tighter leading-[0.85]
- Only two typographic voices exist: viewport-scale display, and font-mono text-xs uppercase tracking-widest micro-labels; body text at text-sm/base appears sparingly
- Palette is strictly #0A0A0A near-black text, #FAFAF8 warm white background, #FF4D00 as the single accent, #71717A / #E4E4E7 support grays
- Number sections with giant indices 01 / 02 / 03
- Hover states use underline underline-offset-8, a flip to orange, or solid/outline inversion via -webkit-text-stroke
- Images may only appear as small accents (max one third of viewport width) and never compete with the type

## Forbidden
- Gradients of any kind (bg-gradient-*, gradient text)
- Shadows of any kind (all shadow-*)
- Border radius beyond rounded-sm
- Any second accent color
- Centered small-size headings
- Decorative icon sets replacing verbal expression

## Responsive
- Giant type scales via clamp(); no font-size breakpoints needed
- Keep leading-[0.85] and uppercase on mobile; let giant words wrap into a type block
- Marquee, indices, and hairlines stay identical across breakpoints
- Touch targets at least 44px; pad mono labels with py-3 for tap area

## Self-Check
After generating, verify:
1. The first thing seen is type, not imagery
2. The only chroma on the page is #FF4D00
3. Zero shadow-* and bg-gradient-* classes exist
4. Every display heading is uppercase + font-black + negative tracking
5. Nav and meta rows are font-mono uppercase tracking-widest
```

---

## Colors

- **Primary**: `#0A0A0A`
- **Secondary**: `#FAFAF8`
- **Accent**: `#FF4D00`, `#71717A`, `#E4E4E7`, `#18181B`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#0A0A0A]/15`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-colors duration-200`


- Hover Opacity: `hover:text-[#FF4D00]`
- Active: `active:text-[#FF4D00]`
- Focus: `shadow-none`

### Typography
- Heading: `font-black uppercase tracking-tighter leading-[0.85]`
- Body: `font-sans text-sm leading-relaxed`
- Mono: `font-mono uppercase tracking-widest`
- Hero size: `text-[clamp(3rem,12vw,10rem)]`
- H1: `text-[clamp(2.5rem,8vw,6rem)]`
- H2: `text-[clamp(2rem,5vw,4rem)]`
- H3: `text-[clamp(1.5rem,3vw,2.5rem)]`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24 lg:py-32`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `py-8 md:py-10`
- Gap: `gap-4` / `gap-8` / `gap-16`

### Forbidden Classes
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `rounded-md`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `text-center`

---

## Components

### Button

大写等宽标签按钮，方角无阴影，hover 反转为橙

```tsx
<button className="px-8 py-4 bg-[#0A0A0A] text-[#FAFAF8] font-mono text-xs uppercase tracking-widest rounded-none border border-[#0A0A0A] hover:bg-[#FF4D00] hover:border-[#FF4D00] transition-colors duration-200">Start a Project</button>
```

### Card

作品索引条目：巨大序号 + 超大标题 + mono 元信息，hairline 分隔

```tsx
<div className="group border-t border-[#0A0A0A]/15 py-8 cursor-pointer">
  <div className="flex items-baseline gap-6">
    <span className="font-mono text-sm text-[#71717A]">01</span>
    <div className="flex-1">
      <h3 className="text-[clamp(2rem,5vw,4rem)] font-black uppercase tracking-tighter leading-[0.9] text-[#0A0A0A] group-hover:text-[#FF4D00] transition-colors duration-200">Brand Identity</h3>
      <p className="font-mono text-xs uppercase tracking-widest text-[#71717A] mt-3">Art Direction — 2026</p>
    </div>
    <span className="text-2xl text-[#0A0A0A] group-hover:translate-x-2 group-hover:text-[#FF4D00] transition-all duration-200">&rarr;</span>
  </div>
</div>
```

### Input

只有底部 hairline 的裸输入框，聚焦时线条变橙

```tsx
<input type="text" placeholder="YOUR EMAIL" className="w-full px-0 py-4 bg-transparent border-0 border-b border-[#0A0A0A]/30 rounded-none font-mono text-sm uppercase tracking-widest text-[#0A0A0A] placeholder:text-[#71717A] focus:outline-none focus:border-b-2 focus:border-[#FF4D00] transition-colors" />
```

---

## Component Recipes


### Button

Mono uppercase label button with sharp corners; hover flips to international orange

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, outline, accent, ghost

### Card

Index-row card: giant numbered title over a hairline, meta set in mono uppercase

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, boxed, inverted

### Input

Bare underline input with mono uppercase text; the hairline turns orange on focus

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, boxed, inverted

---

## Example Prompts


### Designer Portfolio Home

One-page portfolio with a giant-name hero, numbered works index, and marquee strip

```
Build a 2026 oversized-typography portfolio homepage: the designer's name fills the viewport at text-[clamp(4rem,15vw,12rem)] font-black uppercase tracking-tighter leading-[0.85] (second line as -webkit-text-stroke outline), a font-mono uppercase tracking-widest micro-nav, an infinite marquee strip reading AVAILABLE FOR WORK, a numbered works index (01-04) with hairline dividers where titles flip to #FF4D00 on hover, and a giant LET'S TALK footer CTA. Colors: #0A0A0A on #FAFAF8 with #FF4D00 as the only accent. No gradients, no shadows, no rounded corners.
```

### Creative Studio Landing

Studio landing page built from a manifesto headline and numbered service list

```
Create a creative studio landing page in oversized-typography style: a manifesto hero WE MAKE BRANDS LOUD wrapping across three viewport-scale lines with the word LOUD in #FF4D00, giant section numbers 01/02/03 for services with mono uppercase meta labels, a black inverted section with -webkit-text-stroke outline headline in #FAFAF8, hairline-only dividers, small images used only as marginal accents, and an underline-on-hover contact link. Strictly #0A0A0A / #FAFAF8 / #FF4D00, zero shadows and zero gradients.
```

### Type-Driven Event Page

Conference page where dates and the city name become poster-scale type

```
Design a design-conference event page in oversized-typography style: TYPO26 as a text-[clamp(4rem,16vw,13rem)] hero, the date 14-16 MAY set as a second giant outline line, a marquee strip listing speaker names in font-mono uppercase, a schedule table with hairline row dividers and mono time labels, and a rounded-none black register button that turns #FF4D00 on hover. Left-aligned everything, massive py-24 whitespace, near-black #0A0A0A on warm white #FAFAF8, no imagery except one small venue photo thumbnail.
```

---

## Global CSS

```css
.oversized-typography-display {
  font-weight: 900;
  text-transform: uppercase;
  letter-spacing: -0.04em;
  line-height: 0.85;
}
.oversized-typography-hero {
  font-size: clamp(3rem, 12vw, 10rem);
}
.oversized-typography-outline {
  -webkit-text-stroke: 2px #0A0A0A;
  color: transparent;
}
.oversized-typography-outline--inverse {
  -webkit-text-stroke: 2px #FAFAF8;
  color: transparent;
}
.oversized-typography-outline-hover {
  -webkit-text-stroke: 2px #0A0A0A;
  color: transparent;
  transition: color 0.2s ease;
}
.oversized-typography-outline-hover:hover {
  color: #FF4D00;
  -webkit-text-stroke: 2px #FF4D00;
}
.oversized-typography-label {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.2em;
}
.oversized-typography-hairline {
  border-top: 1px solid rgba(10, 10, 10, 0.15);
}
@keyframes oversized-typography-marquee {
  from { transform: translateX(0); }
  to { transform: translateX(-50%); }
}
.oversized-typography-marquee {
  display: flex;
  width: max-content;
  animation: oversized-typography-marquee 24s linear infinite;
}
.oversized-typography-marquee:hover {
  animation-play-state: paused;
}
@media (prefers-reduced-motion: reduce) {
  .oversized-typography-marquee {
    animation: none;
  }
}
```
