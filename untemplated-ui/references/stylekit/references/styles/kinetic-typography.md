<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/kinetic-typography
Markdown : https://www.stylekit.top/api/styles/kinetic-typography/md
Registry : https://www.stylekit.top/r/kinetic-typography.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Kinetic Typography (动力学排印)

> Type is the interface. On an ink-black stage the variable font itself becomes the animation: letters arrive one by one, weights breathe, widths stretch with scroll velocity. Motion belongs to the words alone, and a single signal orange points the way.

**Slug**: `kinetic-typography`
**Type**: visual
**Keywords**: kinetic typography, animated typography, text animation, variable fonts, staggered text reveal, marquee text, big type, scroll-driven animation, motion design, type-driven layout, landing page

---

## Design Philosophy

The kinetic creed: words are not placed, they enter. When type is the only protagonist, motion stops being decoration and becomes tone of voice — weight is volume, width is breath, stagger is punctuation.

Core principles:
- Type is the interface: no illustration, no icon salad; hierarchy is carried entirely by extreme contrast of size, weight and width (12px annotations share the stage with 12vw headlines)
- The variable font is the engine: animate font-variation-settings wght and wdth axes, not positions and colors — a native motion no other style owns
- Choreography rule: one dominant motion per viewport; while letters stagger in, everything else holds still
- Mask entrances: text rises from an overflow mask (translateY 110% → 0) like an actor stepping from behind a curtain — never a flat fade
- One signal color: #FF4D00 appears only on primary CTAs, key words and hover feedback, never as a surface
- Motion is physics: expo-out easing cubic-bezier(0.22,1,0.36,1), fast start, slow settle; 30-50ms stagger builds the wave

---

## Do's

- Stage the page on near-black ink #0B0B0C with warm bone text #F4F1EB for maximum contrast
- Load a variable font (e.g. Anybody, wght 100-900 + wdth 50-150) as the display face
- Mask entrances for headlines: overflow-hidden wrapper, inner element animates translateY(110%) to 0, staggered 30-50ms per char/word
- One easing everywhere: expo-out cubic-bezier(0.22,1,0.36,1), 0.7-0.9s
- Animate font-variation-settings: weight breathing 300-800, width stretching 100-150 with scroll velocity
- Extreme size contrast: 11-12px uppercase tracked labels against clamp(3rem,10vw,9rem) tracking-tight headlines
- Seamless CSS marquee (duplicate content, translateX -50% loop), pause on hover
- Signal orange #FF4D00 only on primary CTAs, key words and hover states
- Every animation ships a prefers-reduced-motion fallback that lands on the static end state

## Don'ts

- Never animate layout properties (top/left/width/height) — transform/opacity/font-variation-settings only
- Never run multiple dominant motions in one viewport (choreography: one protagonist at a time)
- Never let images or illustration steal the stage from type (imagery is texture at most)
- Never use more than one accent, never flood signal orange as a surface color
- Never substitute a flat opacity fade for a mask rise
- Never drag animations past 1.2s or use linear easing
- Never skip the prefers-reduced-motion fallback

---

## AI Rules

```
# Kinetic Typography Design System

You are an expert frontend developer specializing in kinetic typography. Generate all code strictly following these specifications.

## Style Identity
- **Name**: Kinetic Typography
- **Essence**: Type is the interface; the variable font is the animation engine
- **Mood**: Confident, rhythmic, editorial-brutalist, stage-like
- **Inspiration**: Motion posters, title sequences, Studio Dumbar-school type experiments

---

## Forbidden

| Pattern | Reason |
|---------|--------|
| Animating top/left/width/height/margin | Layout thrash; only transform, opacity, font-variation-settings may animate |
| Multiple dominant motions per viewport | Choreography rule: one protagonist at a time |
| Images/illustration competing with type | Type owns the stage; imagery is texture at most |
| More than one accent; orange surfaces | #FF4D00 is a signal, never a fill |
| Opacity-only fades for entrances | Mask rises are the signature; flat fades are forbidden |
| Animations over 1.2s or linear easing | Kills the snap; use expo-out under 0.9s |
| Missing prefers-reduced-motion fallback | Accessibility is non-negotiable |

## Required

### Stage
- Background #0B0B0C (near-black ink), raised surface #141416
- Text #F4F1EB (warm bone), secondary rgba(244,241,235,0.55)
- The one accent #FF4D00: primary CTAs, key words, hover feedback only

### Variable Font Engine
```html
<link rel="stylesheet" href="https://fonts.loli.net/css2?family=Anybody:wdth,wght@50..150,100..900&display=swap" />
```
Display stack: font-family: "Anybody", Archivo, ui-sans-serif, sans-serif
(fonts.googleapis.com works too; loli.net mirrors it for CN access)

### Mask Rise Entrance (signature)
```html
<span class="block overflow-hidden">
  <span class="inline-block" style="transform: translateY(110%); animation: kt-rise 0.9s cubic-bezier(0.22,1,0.36,1) both; animation-delay: calc(var(--i) * 40ms)">Word</span>
</span>
```
```css
@keyframes kt-rise { to { transform: translateY(0); } }
```

### Weight Breathing
```css
@keyframes kt-breathe {
  from { font-variation-settings: "wght" 300; }
  to { font-variation-settings: "wght" 800; }
}
.kt-breathe { animation: kt-breathe 2.4s ease-in-out infinite alternate; }
```
Apply to ONE key word per viewport.

### Scroll-Velocity Width Stretch (advanced, JS)
```js
let last = scrollY, vel = 0;
(function tick() {
  vel = vel * 0.9 + Math.abs(scrollY - last) * 0.1; last = scrollY;
  el.style.fontVariationSettings = `"wght" 700, "wdth" ${Math.min(150, 100 + vel * 2)}`;
  requestAnimationFrame(tick);
})();
```

### GSAP Recipe (preferred when gsap is available)
```js
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText } from "gsap/SplitText";
gsap.registerPlugin(ScrollTrigger, SplitText);
const split = SplitText.create(".headline", { type: "chars" });
gsap.from(split.chars, {
  yPercent: 110, stagger: 0.04, duration: 0.9, ease: "expo.out",
  scrollTrigger: { trigger: ".headline", start: "top 80%" },
});
```

### Marquee
Duplicate strip content twice inside a track; animate track translateX(-50%) linear infinite 24s; pause on hover.

### Type Scale
- Labels: 11-12px, uppercase, letter-spacing 0.2-0.3em
- Body: 15-16px, line-height 1.6
- Headlines: clamp(3rem, 10vw, 9rem), letter-spacing -0.02em, line-height 0.95

### Rhythm
- One easing: cubic-bezier(0.22,1,0.36,1)
- Entrances 0.7-0.9s; hover 0.3-0.5s; stagger 30-50ms per char, 80-120ms per line

### Reduced Motion
```css
@media (prefers-reduced-motion: reduce) {
  .kt-line > span, .kt-breathe, .kt-marquee-track { animation: none; transform: none; }
}
```
Everything lands on its static end state; zero information loss.

## Self-Verification Checklist

- [ ] Ink stage, bone type, single orange signal
- [ ] Headlines use mask rise + stagger, never flat fades
- [ ] Only transform/opacity/font-variation-settings animate
- [ ] One dominant motion per viewport
- [ ] prefers-reduced-motion fallback present
- [ ] expo-out easing everywhere
```

---

## Colors

- **Primary**: `#0B0B0C`
- **Secondary**: `#F4F1EB`
- **Accent**: `#FF4D00`, `#141416`, `#8A857B`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#F4F1EB]/20`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-all duration-500 ease-[cubic-bezier(0.22,1,0.36,1)]`


- Hover Opacity: `hover:text-[#F4F1EB]`
- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_0_0_2px_rgba(255,77,0,0.4)]`

### Typography
- Heading: `font-bold text-[#F4F1EB] tracking-tight leading-[0.95]`
- Body: `text-[#F4F1EB]/70`
- Mono: `font-mono text-[#F4F1EB]/50 uppercase tracking-[0.25em]`
- Hero size: `text-[clamp(3rem,10vw,9rem)]`
- H1: `text-5xl md:text-7xl`
- H2: `text-3xl md:text-5xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-sm md:text-base`
- Small: `text-[11px]`

### Spacing
- Section: `py-20 md:py-32`
- Container: `px-6 md:px-10`
- Card: `py-8 px-1`
- Gap: `gap-3` / `gap-6` / `gap-10`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `from-indigo-600`
- `via-purple-600`
- `to-pink-500`
- `duration-100`
- `duration-2000`
- `ease-linear`
- `italic`

---

## Components

### Button

Ink button with signal-orange fill wipe and weight shift on hover

```tsx
<button className="group relative overflow-hidden
  px-7 py-3.5
  bg-transparent border border-[#F4F1EB]/25
  text-[#F4F1EB] uppercase tracking-[0.15em] text-sm font-semibold
  transition-all duration-500 ease-[cubic-bezier(0.22,1,0.36,1)]
  hover:border-[#FF4D00] hover:text-[#0B0B0C]
  active:scale-[0.98]
">
  <span className="absolute inset-0 bg-[#FF4D00] translate-y-full group-hover:translate-y-0 transition-transform duration-500 ease-[cubic-bezier(0.22,1,0.36,1)]" />
  <span className="relative z-10">Enter Motion</span>
</button>
```

### Card

Numbered type card whose headline gains weight on hover

```tsx
<article className="group border-t border-[#F4F1EB]/15 py-8 px-1
  transition-colors duration-500 hover:border-[#FF4D00]
">
  <span className="block font-mono text-xs text-[#F4F1EB]/40 mb-4">01</span>
  <h3 className="text-3xl md:text-4xl text-[#F4F1EB] tracking-tight leading-none mb-3
    [font-variation-settings:'wght'_450]
    group-hover:[font-variation-settings:'wght'_800]
    transition-[font-variation-settings] duration-500 ease-[cubic-bezier(0.22,1,0.36,1)]
  ">
    Weight Is Volume
  </h3>
  <p className="text-[#F4F1EB]/55 text-sm max-w-sm leading-relaxed">
    The headline speaks louder as you approach. No color change, no shadow — just mass.
  </p>
</article>
```

### Input

Underline field whose baseline sweeps in signal orange on focus

```tsx
<label className="group block">
  <span className="block font-mono text-[11px] uppercase tracking-[0.25em] text-[#F4F1EB]/45 mb-2
    group-focus-within:text-[#FF4D00] transition-colors duration-300">
    Your Name
  </span>
  <div className="relative">
    <input type="text" placeholder="Type here"
      className="w-full bg-transparent py-3 text-xl text-[#F4F1EB] placeholder-[#F4F1EB]/25
        border-b border-[#F4F1EB]/20 focus:outline-none" />
    <span className="absolute bottom-0 left-0 h-px w-full bg-[#FF4D00] origin-left scale-x-0
      group-focus-within:scale-x-100 transition-transform duration-500 ease-[cubic-bezier(0.22,1,0.36,1)]" />
  </div>
</label>
```

---

## Component Recipes


### Button

Sharp uppercase button with signal-orange hover and press scale

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, ghost

### Card

Numbered editorial row whose headline gains weight on hover

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, raised

### Input

Bare underline field with orange focus baseline

**Parameters**:
- `fullWidth` (boolean): Full Width

**Variants**: default, boxed

---

## Example Prompts


### Kinetic Type Landing Page

A launch page where type is the only protagonist

```
Create a kinetic typography landing page with:
1. Stage: #0B0B0C background, #F4F1EB text, single #FF4D00 accent
2. Load variable font Anybody (wght 100-900, wdth 50-150) from fonts.loli.net
3. Hero: clamp(3rem,10vw,9rem) headline, each line rising from an overflow mask with 80ms stagger, one accent word running a wght 300-800 breathing loop
4. A full-width marquee strip of uppercase feature words, pause on hover
5. Numbered feature cards whose headlines jump from wght 450 to 800 on hover
6. CTA button with signal-orange fill wipe rising on hover
7. All easing cubic-bezier(0.22,1,0.36,1); only transform/opacity/font-variation-settings animate; prefers-reduced-motion lands everything on static end states
```

### Type-Driven Portfolio

An image-free portfolio carried entirely by type

```
Create a type-driven portfolio site with:
1. Ink stage #0B0B0C, bone type #F4F1EB, orange signal #FF4D00
2. Project list as huge headline rows (clamp 2.5rem-6rem): on hover the row's font-variation-settings width stretches wdth 100 to 130 and an orange index number slides in
3. Section headings enter with per-char mask rise, 40ms stagger, expo-out
4. A skills marquee strip between sections, opposite scroll directions on alternate strips
5. Footer contact line with a giant breathing "HELLO" (wght 300-800 loop)
6. GSAP ScrollTrigger optional recipe for scroll-scrubbed entrances; CSS fallback required
7. prefers-reduced-motion: all text static at final weights
```

---

## Global CSS

```css
/* Kinetic Typography Global Styles */

:root {
  --kt-ink: #0B0B0C;
  --kt-ink-raised: #141416;
  --kt-bone: #F4F1EB;
  --kt-signal: #FF4D00;
  --kt-muted: rgba(244, 241, 235, 0.55);
  --kt-ease: cubic-bezier(0.22, 1, 0.36, 1);
  --kt-duration: 0.9s;
  --kt-stagger: 40ms;
}

/* Mask-rise entrance: wrap each line in .kt-line, put text in a child span */
.kt-line {
  overflow: hidden;
  display: block;
}
.kt-line > span {
  display: inline-block;
  transform: translateY(110%);
  animation: kt-rise var(--kt-duration) var(--kt-ease) both;
}

@keyframes kt-rise {
  to { transform: translateY(0); }
}

/* Variable-font weight breathing */
@keyframes kt-breathe {
  from { font-variation-settings: "wght" 300; }
  to { font-variation-settings: "wght" 800; }
}
.kt-breathe { animation: kt-breathe 2.4s ease-in-out infinite alternate; }

/* Seamless marquee: duplicate the strip content twice inside .kt-marquee-track */
.kt-marquee { overflow: hidden; white-space: nowrap; }
.kt-marquee-track {
  display: inline-flex;
  animation: kt-marquee 24s linear infinite;
}
.kt-marquee:hover .kt-marquee-track { animation-play-state: paused; }
@keyframes kt-marquee {
  to { transform: translateX(-50%); }
}

@media (prefers-reduced-motion: reduce) {
  .kt-line > span { animation: none; transform: none; }
  .kt-breathe { animation: none; font-variation-settings: "wght" 700; }
  .kt-marquee-track { animation: none; }
}
```
