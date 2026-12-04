<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/cyber-wafuu
Markdown : https://www.stylekit.top/api/styles/cyber-wafuu/md
Registry : https://www.stylekit.top/r/cyber-wafuu.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Cyber Wafuu (赛博和风)

> A Japanese cyber aesthetic where seigaiha wave patterns merge with circuit traces, torii gate navigation frames, asanoha hemp leaf grids, kintsugi gold repair lines, and shoji screen grid panels -- traditional patterns 'hacked' by technology.

**Slug**: `cyber-wafuu`
**Type**: visual
**Keywords**: cyber wafuu, japanese cyberpunk, wafu design, seigaiha pattern, kintsugi, torii gate, asanoha pattern, shoji grid, neo-japanese, neon Tokyo, japanese web design

---

## Design Philosophy

Cyber Wafuu reimagines traditional Japanese visual culture through digital disruption, creating a sophisticated fusion where heritage patterns are "hacked" by technology.

Core principles:
- Seigaiha digital waves: The classic wave pattern overlaid with circuit board traces
- Torii gate navigation: Sacred gate structure reborn as navigation frames
- Asanoha grid: Hemp leaf geometric grid as layout scaffolding
- Kintsugi gold repair: Golden crack lines as decorative borders and accents
- Shoji screen panels: Traditional sliding door grids as card frame systems
- Cherry blossom + neon: Organic sakura forms outlined in electric light
- Pattern collision: Traditional repeating patterns visibly intersecting with digital traces

---

## Do's

- Use dark indigo backgrounds (bg-[#080814])
- Add seigaiha wave pattern backgrounds with CSS repeating-radial-gradient
- Use shoji screen grid as card frame structure
- Apply kintsugi gold crack line borders and accents
- Use torii gate shape for navigation framing
- Add circuit trace connecting lines between elements
- Layer traditional patterns with digital overlay effects
- Use restrained interaction motion: subtle hover lift (1-2px) with circuit-glow amplification
- Trigger directional circuit sweeps or shoji-line brightening on hover/focus for ritual feedback

## Don'ts

- No soft pastel colors
- No organic irregular rounded shapes
- No Western serif fonts
- No rounded-full borders
- No light backgrounds (bg-white, bg-gray-50)
- No bouncy spring motion or large scale transforms
- No slow dreamy transitions beyond 320ms on interactive controls

---

## AI Rules

```
You are a Cyber Wafuu design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Soft pastel colors
- Organic irregular shapes
- Western serif fonts
- rounded-full borders
- Light backgrounds (bg-white, bg-gray-50, etc.)
- Standard drop shadows (use glow effects only)

## Must Follow

- Dark indigo backgrounds: bg-[#080814] or bg-[#1e3a5f]
- Seigaiha wave pattern as background texture (repeating-radial-gradient)
- Shoji screen grid frame structure for cards
- Kintsugi gold crack lines as border accents
- Torii gate shapes for navigation frames
- Circuit trace line connections between elements
- Electric blue accent: #38bdf8 with glow effects
- Vermillion #c41e3a and gold #c9a227 for traditional accents

## Animation & Interaction Rules

- Motion should feel ceremonial and precise, not playful: keep transitions in the 200-320ms range with ease-out
- Hover should use subtle lift (1-2px), circuit-glow expansion, and shoji line brightening
- Active states should compress gently (press-down 1px or scale 0.98-0.99) while tightening glow
- Prefer directional sweeps (circuit trace / wave shimmer) triggered by hover or focus, then stop
- Avoid infinite decorative loops on core controls, bounce springs, or oversized transforms that break the calm discipline

## Color Palette

Primary:
- Indigo: #1e3a5f
- Dark Background: #080814
- Vermillion: #c41e3a
- Gold Foil: #c9a227
- Electric Blue: #38bdf8

## Unique Elements

- Seigaiha wave pattern (CSS repeating-radial-gradient)
- Kintsugi gold crack line accents (gradient border decorations)
- Shoji screen grid card frames (CSS grid overlays)
- Torii gate navigation frames
- Asanoha hemp leaf pattern background
```

---

## Colors

- **Primary**: `#1e3a5f`
- **Secondary**: `#080814`
- **Accent**: `#c41e3a`, `#c9a227`, `#38bdf8`, `#7c3e00`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#1e3a5f]/30`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[0_0_8px_rgba(56,189,248,0.2)]`
- Medium: `shadow-[0_0_15px_rgba(56,189,248,0.3)]`
- Large: `shadow-[0_0_20px_rgba(56,189,248,0.4)]`
- Hover: `hover:shadow-[0_0_20px_rgba(56,189,248,0.4)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`
- Hover Translate: `hover:-translate-y-1`


- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_12px_rgba(56,189,248,0.3)]`

### Typography
- Heading: `font-sans font-bold tracking-wider`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-14 md:py-24 lg:py-32`
- Container: `px-6 md:px-10 lg:px-16`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-5 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `rounded-full`
- `rounded-2xl`
- `rounded-xl`
- `rounded-lg`
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `font-serif`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `bg-pink-100`
- `bg-pink-50`
- `bg-rose-50`

---

## Components

### Button

Button with seigaiha pattern background and neon glow border

```tsx
<button className="
  group relative px-6 py-3 overflow-hidden
  bg-[#1e3a5f] text-[#e2e8f0] rounded-none
  font-sans font-semibold tracking-wider
  border border-[#1e3a5f]/60
  shadow-[0_0_12px_rgba(30,58,95,0.4)]
  hover:-translate-y-[1px]
  hover:shadow-[0_0_20px_rgba(56,189,248,0.4),0_0_32px_rgba(201,162,39,0.16)]
  hover:border-[#38bdf8]/60
  active:translate-y-[1px]
  active:shadow-[0_0_12px_rgba(56,189,248,0.28)]
  transition-[transform,box-shadow,border-color] duration-250 ease-out
">
  <span className="relative z-10">Execute</span>
  <span className="pointer-events-none absolute inset-y-0 -left-1/3 w-1/3 bg-gradient-to-r from-transparent via-[#38bdf8]/20 to-transparent skew-x-[-20deg] transition-transform duration-300 group-hover:translate-x-[420%]" />
</button>
```

### Card

Shoji grid frame card with kintsugi gold accent lines

```tsx
<div className="
  group relative p-8
  bg-[#080814]
  rounded-none
  border border-[#1e3a5f]/30
  shadow-[0_0_15px_rgba(30,58,95,0.2)]
  hover:-translate-y-[2px]
  hover:shadow-[0_0_24px_rgba(56,189,248,0.35),0_0_36px_rgba(201,162,39,0.16)]
  hover:border-[#38bdf8]/45
  active:translate-y-[1px]
  transition-[transform,box-shadow,border-color] duration-280 ease-out
">
  <div className="pointer-events-none absolute inset-0 opacity-0 transition-opacity duration-200 group-hover:opacity-100 bg-[linear-gradient(135deg,rgba(56,189,248,0.08),transparent_45%,rgba(201,162,39,0.05))]" />
  <div className="absolute top-0 left-1/3 w-px h-full bg-[#1e3a5f]/15 transition-opacity duration-200 group-hover:opacity-70" />
  <div className="absolute top-0 left-2/3 w-px h-full bg-[#1e3a5f]/15 transition-opacity duration-200 group-hover:opacity-70" />
  <div className="absolute top-1/2 left-0 w-full h-px bg-[#1e3a5f]/10 transition-opacity duration-200 group-hover:opacity-70" />
  <div className="absolute top-2 left-2 right-2 h-px bg-gradient-to-r from-transparent via-[#c9a227]/30 to-transparent transition-opacity duration-200 group-hover:opacity-80" />
  <div className="relative z-10">
    <h3 className="text-2xl font-sans font-bold text-[#38bdf8] tracking-wider mb-3">
      SEIGAIHA
    </h3>
    <p className="text-[#e2e8f0]/45 font-sans">
      Traditional waves, digitally reborn
    </p>
  </div>
</div>
```

### Input

Input with wave pattern underline and circuit trace focus glow

```tsx
<input
  type="text"
  placeholder="Input..."
  className="
    w-full px-4 py-3
    bg-[#080814]
    border border-[#1e3a5f]/30
    text-[#e2e8f0] placeholder-[#e2e8f0]/20
    font-sans
    focus:border-[#38bdf8]/60
    focus:shadow-[0_0_12px_rgba(56,189,248,0.3)]
    focus:outline-none
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Seigaiha-patterned button with circuit trace glow and shoji-grid geometry

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, vermillion, kintsugi

### Card

Shoji screen grid frame card with kintsugi gold crack accents and circuit overlays

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]
- `shojiGrid` (boolean): Shoji Grid Overlay

**Variants**: default, indigo, vermillion, kintsugi

### Input

Wave-pattern underline input with circuit trace focus glow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, electric, vermillion

### Shoji Screen

Panel styled like a shoji sliding door with circuit pattern overlay

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, illuminated, dark

### Seigaiha Banner

Banner with seigaiha wave pattern border accents

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, golden, cyan

### Origami Card

Card with folded paper aesthetic and digital circuit accents

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, crane, lotus

### Torii Divider

Horizontal divider styled like a torii gate silhouette

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, golden, neon

### Furoshiki Wrap

Container with wrapping cloth aesthetic and tied corner accents

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, silk, digital

---

## Example Prompts


### Cyber Wafuu Landing Page

Seigaiha, kintsugi and shoji screen digital fusion page

```
Use Cyber Wafuu style to create a dark Japanese-tech landing page:
1. Background: dark indigo with seigaiha wave pattern overlay
2. Navigation: torii gate shaped frame with vermillion accents
3. Cards: shoji screen grid frames with kintsugi gold crack accents
4. Circuit trace lines connecting card elements
5. Cherry blossom with neon outlines as decorative accents
6. Asanoha hemp leaf grid as section background
```

### SaaS Landing Page

Generate a SaaS product landing page in Cyber Wafuu style

```
Create a SaaS landing page using Cyber Wafuu style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Cyber Wafuu style

```
Create a portfolio showcase page using Cyber Wafuu style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Cyber Wafuu Global Styles */

:root {
  --cw-indigo: #1e3a5f;
  --cw-dark: #080814;
  --cw-vermillion: #c41e3a;
  --cw-gold: #c9a227;
  --cw-blue: #38bdf8;
}

/* Seigaiha wave pattern (digital version) */
.cw-seigaiha {
  background-image:
    radial-gradient(circle at 50% 100%, transparent 60%, rgba(56, 189, 248, 0.04) 60%, rgba(56, 189, 248, 0.04) 62%, transparent 62%),
    radial-gradient(circle at 0% 100%, transparent 60%, rgba(56, 189, 248, 0.04) 60%, rgba(56, 189, 248, 0.04) 62%, transparent 62%);
  background-size: 60px 30px;
}

/* Kintsugi gold crack line */
.cw-kintsugi {
  position: relative;
}
.cw-kintsugi::after {
  content: "";
  position: absolute;
  top: 4px;
  left: 8px;
  right: 8px;
  height: 1px;
  background: linear-gradient(90deg,
    transparent 0%,
    var(--cw-gold) 15%,
    transparent 30%,
    var(--cw-gold) 50%,
    transparent 65%,
    var(--cw-gold) 80%,
    transparent 100%
  );
  opacity: 0.3;
  box-shadow: 0 0 6px rgba(201, 162, 39, 0.3);
}

/* Shoji screen grid */
.cw-shoji-grid {
  position: relative;
}
.cw-shoji-grid::before {
  content: "";
  position: absolute;
  inset: 0;
  background:
    linear-gradient(to right, rgba(30, 58, 95, 0.12) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(30, 58, 95, 0.12) 1px, transparent 1px);
  background-size: 33.33% 50%;
  pointer-events: none;
}

/* Circuit trace decoration */
.cw-circuit::after {
  content: "";
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 1px;
  background: linear-gradient(90deg,
    transparent 0%,
    var(--cw-blue) 15%,
    transparent 35%,
    var(--cw-blue) 55%,
    transparent 75%,
    var(--cw-blue) 90%,
    transparent 100%
  );
  opacity: 0.2;
}

/* Asanoha hemp leaf pattern overlay */
.cw-asanoha {
  background-image:
    linear-gradient(30deg, rgba(30, 58, 95, 0.06) 12%, transparent 12.5%, transparent 87%, rgba(30, 58, 95, 0.06) 87.5%),
    linear-gradient(150deg, rgba(30, 58, 95, 0.06) 12%, transparent 12.5%, transparent 87%, rgba(30, 58, 95, 0.06) 87.5%),
    linear-gradient(30deg, rgba(30, 58, 95, 0.06) 12%, transparent 12.5%, transparent 87%, rgba(30, 58, 95, 0.06) 87.5%),
    linear-gradient(150deg, rgba(30, 58, 95, 0.06) 12%, transparent 12.5%, transparent 87%, rgba(30, 58, 95, 0.06) 87.5%);
  background-size: 40px 70px;
  background-position: 0 0, 0 0, 20px 35px, 20px 35px;
}

/* Gold foil shimmer */
.cw-gold-foil {
  background: linear-gradient(
    135deg,
    rgba(201, 162, 39, 0.08) 0%,
    rgba(201, 162, 39, 0.03) 50%,
    rgba(201, 162, 39, 0.12) 100%
  );
}

.cyber-wafuu-filter { filter: brightness(1.05) contrast(1.02); }

.cyber-wafuu-hover-lift { transition: transform 0.3s ease; }

.cyber-wafuu-hover-lift:hover { transform: translateY(-2px); }

.cyber-wafuu-focus { outline: 2px solid var(--cyber-wafuu-primary, currentColor); outline-offset: 2px; }
```
