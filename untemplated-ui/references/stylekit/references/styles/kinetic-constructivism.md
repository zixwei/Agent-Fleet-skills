<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/kinetic-constructivism
Markdown : https://www.stylekit.top/api/styles/kinetic-constructivism/md
Registry : https://www.stylekit.top/r/kinetic-constructivism.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Kinetic Constructivism (动力学构成主义)

> Constructivism set in motion. On bone-white paper, solid geometric primitives — discs, triangles, squares and thick diagonal bars in red, blue and yellow — are not placed but engineered to move along axes: discs orbit, triangles swing like pendulums, blocks march to a beat. The kinematics descend from El Lissitzky and Rodchenko posters; the rhythm comes from the machine itself.

**Slug**: `kinetic-constructivism`
**Type**: visual
**Keywords**: kinetic constructivism, constructivist design, motion graphics, animated geometry, El Lissitzky, Rodchenko, soviet poster, bauhaus geometry, diagonal composition, mechanical motion, flat color blocks, geometric animation, landing page

---

## Design Philosophy

The kinetic-constructivist creed: geometry is not static ornament — it is a machine. Constructivism treats the canvas as engineering: the diagonal is a vector of force, the circle is an axis of rotation, the triangle is a wedge in motion. When those primitives actually move, the poster becomes the machine: every disc orbits, every diagonal drives forward.

Core principles:
- Primitives are parts: only the most basic geometry (circle, triangle, square, thick bar, arc), assembled like machine components; no illustration, no photography
- Motion is structure: animation is not garnish but the externalization of compositional relationships — discs orbit and spin, triangles swing, squares march to a beat, diagonal blocks sweep in
- Three colors, one ink, one paper: constructivist red #E0231B, ultramarine blue #1C4A87, chrome yellow #F4B301, on warm ink #17130E and bone paper #EFE9DC — never a fourth hue
- The diagonal is the main axis: organize key compositions along -30deg / -45deg diagonals for tension and direction; orthogonal layout is reserved for the stable scaffold
- Hard edges, zero radius: every edge is a knife-cut straight line, flat solid fills, no gradients, no shadows, no glow
- Mechanical easing: entrances use expo-out (fast start, slow settle), loops use linear or stepped gear motion, rebounds use restrained back — never a cutesy bounce

Design principles:
- Performance line: animate transform / opacity only; all geometric motion via transform (translate / rotate / scale), never triggering reflow
- Accessibility line: under prefers-reduced-motion every loop settles into its constructivist end-state; the frame remains a complete constructivist poster with zero information loss
- Rhythm line: only one group of primitives leads the motion per viewport while the rest holds a static scaffold, avoiding the cheap look of everything moving at once
- Typography: ultra-bold uppercase sans-serif headlines + tabular numeric labels; the type blocks are themselves part of the composition and may rotate along the diagonal

---

## Do's

- Set the page on bone paper #EFE9DC with warm ink #17130E for a printed-poster feel
- Use only three accents — constructivist red #E0231B, ultramarine #1C4A87, chrome yellow #F4B301 — never a fourth
- Use only basic primitives: circle, triangle, square, thick diagonal bar, arc — flat fills, hard edges, zero radius
- Organize key compositions along -30deg / -45deg diagonals with rotated type blocks and color bands for directional tension
- Make primitives genuinely move mechanically: discs orbit/spin, triangles swing, squares march, diagonal blocks sweep
- Entrances use expo-out (cubic-bezier(0.16,1,0.3,1), 0.6-0.9s); rotation loops use linear or steps() for a gear feel
- Headlines in ultra-bold uppercase sans (Archivo/Anton family, wght 800-900) + tabular numeric labels
- Every animation ships a prefers-reduced-motion fallback that settles on the complete constructivist end-state

## Don'ts

- Never use rounded corners, shadows (md+), gradients, glow or blur — constructivism is knife-cut hard edges and flat color
- Never introduce a fourth hue, never use low-saturation pastels, never muddy the primaries
- Never let illustration, photography or 3D skeuomorphism steal the stage from geometry — primitives are the protagonist
- Never use cutesy bouncy easing or dragging loops over 1.2s
- Never let every primitive move at once (keep a static scaffold; one dominant motion at a time)
- Never animate top/left/width/height (layout thrash) — geometric motion uses transform only
- Never skip the prefers-reduced-motion fallback

---

## AI Rules

```
# Kinetic Constructivism Design System

You are an expert frontend developer specializing in kinetic constructivism. Generate all code strictly following these specifications.

## Style Identity
- **Name**: Kinetic Constructivism
- **Essence**: geometric primitives are machine parts; motion is the externalization of compositional relationships — the poster moves
- **Mood**: rational, forceful, industrial, propaganda-poster directional tension
- **Inspiration**: El Lissitzky, Alexander Rodchenko, Varvara Stepanova Soviet constructivist posters; Bauhaus geometry; the primitive-in-motion origins of motion graphics

---

## Forbidden

| Pattern | Reason |
|---------|--------|
| Rounded corners / shadows / gradients / glow / blur | Constructivism is knife-cut hard edges + flat fills; any softening kills the industrial feel |
| A fourth hue / low-sat pastels / muddied primaries | Only red, blue, yellow + ink + paper; color is a structural signal, not atmosphere |
| Illustration / photography / 3D skeuomorphism | Basic primitives are the protagonist; anything else steals the stage |
| Cutesy bouncy easing / loops over 1.2s | Breaks the mechanical rhythm; use expo-out entrances, linear or stepped loops |
| Every primitive moving at once | Keep a static scaffold; one dominant motion at a time |
| Animating top/left/width/height/margin | Layout thrash; only transform and opacity may animate |
| Missing prefers-reduced-motion fallback | Accessibility is non-negotiable |

## Required

### The Frame (paper, ink, three colors)
- Background #EFE9DC (bone paper), body #17130E (warm ink)
- Three accents: constructivist red #E0231B, ultramarine #1C4A87, chrome yellow #F4B301
- Flat fills, hard edges (rounded-none), key blocks get a 2px or 4px ink stroke

### Primitive Library (only these)
Disc, triangle, square, thick diagonal bar, arc / concentric ring. Assemble like machine parts; no other shapes.

### Diagonal Composition
Organize key compositions along -30deg or -45deg diagonals; headline type blocks may rotate -3deg to -6deg; color bands cut in along the diagonal. Orthogonal grids only for the stable scaffold.

### Mechanical Motion (signature)
```css
@keyframes kc-spin   { to { transform: rotate(360deg); } }          /* gear self-rotation, linear */
@keyframes kc-orbit  { to { transform: rotate(360deg); } }          /* parent rotates, child rides the rim */
@keyframes kc-pendulum { 0%,100%{transform:rotate(-24deg)} 50%{transform:rotate(24deg)} } /* pendulum, ease-in-out */
@keyframes kc-march  { to { transform: translateX(24px); } }        /* squares march, steps(3) */
@keyframes kc-sweep  { from{transform:translateX(-110%) skewX(-12deg)} to{transform:translateX(0) skewX(-12deg)} }
```
- Orbit: outer div runs kc-orbit (rotate 360deg linear), a child disc sits on the top rim -> a circle orbiting a circle
- Spin: a disc / radial burst runs kc-spin, linear, for a gear feel
- Pendulum: a triangle / thick bar with transform-origin:top center runs kc-pendulum, ease-in-out
- March: a row of squares runs kc-march, steps(3) alternate, for mechanical stepping
- Entrance: color/type blocks use expo-out (cubic-bezier(0.16,1,0.3,1), 0.6-0.9s)

### Easing
- Entrance: cubic-bezier(0.16,1,0.3,1) (expo-out, fast start slow settle)
- Rotation / orbit loops: linear (constant gear speed)
- Pendulum: ease-in-out
- Rebound (restrained): cubic-bezier(0.34,1.4,0.64,1); never an exaggerated >1.56 overshoot

### Typography
```html
<link rel="stylesheet" href="https://fonts.loli.net/css2?family=Archivo:wght@700;800;900&family=Space+Mono&display=swap" />
```
Headline stack: font-family: "Archivo", "Anton", "Helvetica Neue", ui-sans-serif, sans-serif; ultra-bold (800-900), uppercase, tracking-tight.
Labels / numbers: font-family: "Space Mono", ui-monospace, monospace; uppercase, letter-spacing 0.2-0.3em, tabular-nums.

### Rhythm
- One dominant motion per viewport; the rest holds a static scaffold
- Entrances 0.6-0.9s; hover feedback 0.3-0.4s; loops 3-12s (bigger wheels turn slower)

### Reduced Motion
```css
@media (prefers-reduced-motion: reduce) {
  .kc-spin, .kc-orbit, .kc-pendulum, .kc-march { animation: none !important; }
}
```
Every loop settles into its constructivist end-state; the frame stays a complete poster.

### animejs Recipe (optional, project ships animejs@4)
```js
import { animate, stagger } from "animejs";
animate(".kc-square", {
  translateX: [0, 24],
  ease: "steps(3)",
  loop: true,
  alternate: true,
  duration: 900,
  delay: stagger(120),
});
```

## Self-Verification Checklist

- [ ] Paper ground, ink type, only red/blue/yellow
- [ ] Only circle/triangle/square/diagonal/arc, hard edges, zero radius, flat fills
- [ ] Key composition on the diagonal, headline blocks rotated
- [ ] Primitives genuinely move mechanically (orbit/spin/pendulum/march), not static mockups
- [ ] Only transform / opacity animate
- [ ] One dominant motion per viewport
- [ ] prefers-reduced-motion fallback settling on the constructivist end-state
```

---

## Colors

- **Primary**: `#EFE9DC`
- **Secondary**: `#17130E`
- **Accent**: `#E0231B`, `#1C4A87`, `#F4B301`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#17130E]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-transform duration-300 ease-[cubic-bezier(0.16,1,0.3,1)]`


- Hover Opacity: `hover:text-[#E0231B]`
- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_0_0_3px_#E0231B]`

### Typography
- Heading: `font-extrabold uppercase text-[#17130E] tracking-tight leading-[0.9]`
- Body: `text-[#17130E]/80`
- Mono: `font-mono uppercase tracking-[0.25em] text-[#17130E]/60 tabular-nums`
- Hero size: `text-[clamp(3rem,11vw,9rem)]`
- H1: `text-5xl md:text-7xl`
- H2: `text-3xl md:text-5xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-sm md:text-base`
- Small: `text-[11px]`

### Spacing
- Section: `py-20 md:py-28`
- Container: `px-6 md:px-10`
- Card: `p-6`
- Gap: `gap-3` / `gap-6` / `gap-10`

### Forbidden Classes
- `rounded-md`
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
- `bg-gradient-to-b`
- `from-indigo-600`
- `via-purple-600`
- `to-pink-500`
- `blur-sm`
- `blur-md`
- `blur-lg`
- `drop-shadow-lg`
- `drop-shadow-xl`
- `ease-linear`

---

## Components

### Button

Hard-edged block button; a red panel wipes across on the diagonal on hover

```tsx
<button className="group relative overflow-hidden
  px-7 py-3.5
  bg-[#17130E] text-[#EFE9DC]
  uppercase tracking-[0.12em] text-sm font-extrabold
  border-2 border-[#17130E] rounded-none
  transition-colors duration-300 ease-[cubic-bezier(0.16,1,0.3,1)]
  hover:text-[#EFE9DC]
  active:scale-[0.98]
">
  <span className="absolute inset-0 bg-[#E0231B] -translate-x-full -skew-x-12
    group-hover:translate-x-0 transition-transform duration-400 ease-[cubic-bezier(0.16,1,0.3,1)]" />
  <span className="relative z-10">Build Forward</span>
</button>
```

### Card

Numbered constructivist card with a thick top rule and a spinning corner disc

```tsx
<article className="group relative bg-[#EFE9DC] border-2 border-[#17130E] rounded-none p-6 overflow-hidden">
  <span className="absolute top-0 left-0 right-0 h-2 bg-[#1C4A87]" />
  <span className="absolute -right-6 -top-6 w-16 h-16 rounded-full bg-[#F4B301] border-2 border-[#17130E]
    [transform-origin:center] group-hover:[animation:kc-spin_1.2s_linear_infinite]" />
  <span className="block font-mono text-xs text-[#E0231B] tabular-nums mb-4">01</span>
  <h3 className="text-2xl font-extrabold uppercase text-[#17130E] tracking-tight leading-none mb-3">
    Motion Is Structure
  </h3>
  <p className="text-sm text-[#17130E]/70 leading-relaxed max-w-xs">
    The disc does not decorate — it turns. Every part carries a force.
  </p>
</article>
```

### Input

Boxed field whose red baseline bar drives in from the left on focus

```tsx
<label className="group block">
  <span className="block font-mono text-[11px] uppercase tracking-[0.25em] text-[#17130E]/60 mb-2
    group-focus-within:text-[#E0231B] transition-colors duration-300">
    Your Name
  </span>
  <div className="relative">
    <input type="text" placeholder="Type here"
      className="w-full bg-transparent py-3 px-3 text-lg text-[#17130E] placeholder-[#17130E]/30
        border-2 border-[#17130E] rounded-none focus:outline-none" />
    <span className="absolute bottom-0 left-0 h-1 w-full bg-[#E0231B] origin-left scale-x-0
      group-focus-within:scale-x-100 transition-transform duration-400 ease-[cubic-bezier(0.16,1,0.3,1)]" />
  </div>
</label>
```

---

## Component Recipes


### Button

Hard-edged constructivist block button with mechanical press

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, ink, outline

### Card

Boxed constructivist card with a thick top color rule

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: red, blue, yellow

### Input

Boxed field whose red baseline drives in on focus

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default

---

## Example Prompts


### Constructivist Machine Landing Page

A propaganda-poster landing page where the geometry truly moves

```
Create a kinetic constructivism landing page with:
1. Frame: #EFE9DC bone paper, #17130E ink, three accents #E0231B / #1C4A87 / #F4B301 only
2. Load Archivo (wght 700-900) + Space Mono from fonts.loli.net
3. Hero on a diagonal: an orbiting red disc (parent div rotate 360deg 12s linear, child disc on the rim), a blue triangle swinging like a pendulum (transform-origin top center, rotate -24deg..24deg ease-in-out), a rotated headline block with one word on a yellow slab tilted -3deg
4. A row of squares marching with steps(3) between sections
5. Numbered feature cards: thick ink border, top color rule, a corner disc that spins on hover
6. Diagonal sweep entrances for color panels (translateX -110% skewX -12deg -> 0)
7. All motion via transform/opacity only; expo-out cubic-bezier(0.16,1,0.3,1) entrances; linear loops; prefers-reduced-motion settles everything on the constructivist end-state
```

### Kinetic Geometry Poster Wall

A portfolio hero carried by diagonal composition and mechanical loops

```
Create a constructivist portfolio hero with:
1. Bone paper #EFE9DC, ink #17130E, red/blue/yellow accents only, flat fills, hard edges
2. A large concentric-ring arc in the corner slowly spinning (kc-spin 18s linear)
3. Project rows as huge uppercase Archivo headlines; on hover a red diagonal bar sweeps across (translateX -110% skewX -12deg -> 0) and a mono index number in Space Mono slides in
4. A pendulum triangle pinned to the top-right, swinging ease-in-out
5. Section labels in tabular-nums Space Mono, uppercase, tracked 0.25em
6. Everything transform/opacity only; one dominant motion per viewport; full prefers-reduced-motion fallback
```

---

## Global CSS

```css
/* Kinetic Constructivism - geometry as a machine */

:root {
  --kc-paper: #EFE9DC;
  --kc-ink: #17130E;
  --kc-red: #E0231B;
  --kc-blue: #1C4A87;
  --kc-yellow: #F4B301;
  --kc-ease: cubic-bezier(0.16, 1, 0.3, 1);   /* expo-out: fast start, slow settle */
  --kc-back: cubic-bezier(0.34, 1.4, 0.64, 1); /* restrained mechanical rebound */
}

/* Gear rotation: constant angular velocity */
@keyframes kc-spin { to { transform: rotate(360deg); } }

/* Orbit: parent rotates, child rides the rim */
@keyframes kc-orbit { to { transform: rotate(360deg); } }

/* Pendulum: a triangle/bar swinging about its anchor */
@keyframes kc-pendulum {
  0%, 100% { transform: rotate(-24deg); }
  50% { transform: rotate(24deg); }
}

/* March: squares stepping across on a beat */
@keyframes kc-march {
  0% { transform: translateX(0); }
  100% { transform: translateX(24px); }
}

/* Diagonal sweep entrance: a color panel drives in along the diagonal */
@keyframes kc-sweep {
  from { transform: translateX(-110%) skewX(-12deg); }
  to { transform: translateX(0) skewX(-12deg); }
}

/* Block rise entrance for headline slabs */
@keyframes kc-rise {
  from { transform: translateY(40px); opacity: 0; }
  to { transform: translateY(0); opacity: 1; }
}

.kc-spin { animation: kc-spin 4s linear infinite; }
.kc-orbit { animation: kc-orbit 12s linear infinite; }
.kc-pendulum { transform-origin: top center; animation: kc-pendulum 3.4s ease-in-out infinite; }
.kc-march { animation: kc-march 0.9s steps(3) infinite alternate; }

@media (prefers-reduced-motion: reduce) {
  .kc-spin, .kc-orbit, .kc-pendulum, .kc-march { animation: none !important; }
  .kc-rise { animation: none !important; opacity: 1; transform: none; }
}
```
