<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/acid-graphics
Markdown : https://www.stylekit.top/api/styles/acid-graphics/md
Registry : https://www.stylekit.top/r/acid-graphics.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Acid Graphics (酸性平面设计)

> High-saturation fluorescent colors, distorted typography, liquid flowing forms, and psychedelic visuals. Rooted in rave culture and underground club aesthetics, presenting rebellion and experimentation through intense visual impact.

**Slug**: `acid-graphics`
**Type**: visual
**Keywords**: acid graphics, acid design, psychedelic design, rave aesthetic, rave poster, y2k aesthetic, fluorescent colors, acid green, distorted typography, experimental typography, chrome text, op art

---

## Design Philosophy

Acid Graphics originates from 90s rave culture and underground club scenes, blending cyberpunk, psychedelic art, and experimental typography.

Core principles:
- Fluorescent colors: High-saturation fluorescent green, acid yellow, electric purple, and cyber pink
- Dark base: Deep black backgrounds make fluorescent colors more glaring and prominent
- Distorted morphing: Liquid distortion feel in typography and forms, tilted cards and elements
- Visual noise: Scanline overlays, Op-Art checkerboards, 3D wireframe grids
- Multi-layer stacking: Multi-layer offset stacking of text and color, creating visual interference

---

## Do's

- Use pure black #0a0a0a as main background
- Use fluorescent color system (green #39ff14, yellow #e6ff00, purple #a020f0, pink #ff6ec7)
- Use monospace fonts font-mono
- Keep sharp edges (rounded-none)
- Use hard-edge offset shadows (shadow-[Npx_Npx_0px_color])
- All text uppercase tracking-widest
- Add scanline overlay effects
- Use skew/rotate to create distortion feel
- Use ultra-short or no-transition harsh animations (duration-75 or duration-0)
- Add glitch-feel feedback on hover (e.g., hover:-skew-x-6, instant contrast changes)

## Don'ts

- Do not use soft pastel or low-saturation colors
- Do not use rounded corners (rounded-md and above)
- Do not use serif fonts
- Do not use soft shadows (shadow-md, shadow-lg, etc.)
- Do not use white or light backgrounds
- Do not use gradients (all colors must be flat fluorescent)
- Do not use polished smooth animations (ease-in-out, slow micro-interactions)

---

## AI Rules

```
You are an Acid Graphics design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Soft pastel colors, muted tones, or low-saturation colors
- Rounded corners of any kind (rounded-md, rounded-lg, rounded-xl, rounded-full)
- Serif fonts
- Subtle or soft shadows (shadow-sm, shadow-md, shadow-lg)
- Gradients of any kind (all colors must be flat fluorescent)
- White or light backgrounds
- Backdrop blur or frosted glass effects

## Must Follow

- Dark background: bg-[#0a0a0a] always
- Fluorescent colors only: green #39ff14, yellow #e6ff00, purple #a020f0, pink #ff6ec7
- Monospace fonts: font-mono for all text
- All uppercase: uppercase tracking-widest
- Sharp edges: rounded-none everywhere
- Hard offset shadows: shadow-[Npx_Npx_0px_color] with fluorescent colors
- Bold borders: border-2 with fluorescent colors
- Skewed/rotated elements for distortion feel
- Scanline/noise overlays for visual interference

## Animation & Interaction Rules

- Hard & glitchy only: use duration-75 or duration-0 for interaction transitions
- Hover must feel unstable: skew, abrupt offset changes, or harsh color flips
- Active state must be brutal: collapse shadow instantly and increase press translation
- Avoid polished micro-interactions; interactions should feel raw and disruptive

## Color Palette

Primary:
- Fluorescent Green: #39ff14 (main accent)
- Black: #0a0a0a (backgrounds)
- Acid Yellow: #e6ff00 (highlights)
- Electric Purple: #a020f0 (shadows, secondary)
- Cyber Pink: #ff6ec7 (accents)

## Special Elements

- Scanline overlay effects (repeating-linear-gradient)
- Op-Art checkerboard patterns
- Chrome text layering (multiple offset text copies)
- 3D wireframe grid backgrounds
- Skewed card layouts and tilted elements
- Terminal-style form inputs with fluorescent cursors
```

---

## Colors

- **Primary**: `#39ff14`
- **Secondary**: `#0a0a0a`
- **Accent**: `#e6ff00`, `#a020f0`, `#ff6ec7`, `#00ffff`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#39ff14]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[2px_2px_0px_#a020f0]`
- Medium: `shadow-[4px_4px_0px_#a020f0]`
- Large: `shadow-[6px_6px_0px_#a020f0]`
- Hover: `hover:shadow-[8px_8px_0px_#a020f0]`

### Interaction
- Transition: `transition-all duration-150 ease-out`
- Hover Translate: `hover:translate-x-[2px] hover:translate-y-[2px]`


- Active: `active:translate-x-[4px] active:translate-y-[4px] active:shadow-none`
- Focus: `focus:shadow-[3px_3px_0px_#ff6ec7]`

### Typography
- Heading: `font-mono font-black uppercase tracking-widest`
- Body: `font-mono`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-5xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-md`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `bg-gradient-to-br`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `backdrop-blur`
- `backdrop-blur-sm`
- `backdrop-blur-md`
- `font-serif`
- `bg-white`
- `bg-[#ffffff]`
- `text-gray-500`
- `text-slate-500`

---

## Components

### Button

Acid Graphics 风格按钮 - 荧光色硬边偏移阴影

```tsx
<button className="
  px-6 py-3
  bg-[#39ff14] text-[#0a0a0a]
  font-mono font-bold uppercase tracking-widest
  rounded-none
  border-2 border-[#39ff14]
  shadow-[4px_4px_0px_#a020f0]
  hover:translate-x-[2px] hover:translate-y-[2px]
  hover:shadow-[2px_2px_0px_#a020f0]
  hover:-skew-x-6
  active:translate-x-[6px] active:translate-y-[6px]
  active:shadow-none active:bg-[#ff6ec7] active:border-[#ff6ec7] active:text-white
  transition-all duration-75
">
  ACTIVATE
</button>
```

### Card

Acid Graphics 风格卡片 - 暗底荧光边框硬阴影

```tsx
<div className="
  group p-8
  bg-[#0a0a0a]
  border-2 border-[#39ff14]
  rounded-none
  shadow-[5px_5px_0px_#a020f0]
  hover:shadow-[8px_8px_0px_#e6ff00]
  hover:border-[#e6ff00]
  hover:-translate-y-1
  transition-all duration-75
  cursor-crosshair
">
  <h3 className="text-2xl font-mono font-bold text-[#39ff14] uppercase tracking-widest mb-3 group-hover:text-[#e6ff00]">
    ACID_ZONE
  </h3>
  <p className="text-[#39ff14]/50 font-mono text-sm group-hover:text-[#e6ff00]/70">
    Distorted reality interface module
  </p>
</div>
```

### Input

Acid Graphics 风格输入框 - 终端风暗底荧光文字

```tsx
<input
  type="text"
  placeholder="ENTER_DATA>_"
  className="
    w-full px-4 py-3
    bg-[#0a0a0a]
    border-2 border-[#39ff14]/60
    rounded-none
    text-[#39ff14] placeholder-[#39ff14]/25
    font-mono
    focus:border-[#39ff14]
    focus:shadow-[3px_3px_0px_#a020f0]
    focus:outline-none
    transition-all duration-150
  "
/>
```

---

## Component Recipes


### Button

Fluorescent button with hard offset shadow and terminal-style mono type

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, pink, outline

### Card

Dark card with fluorescent border, hard offset shadow, and scanline-ready surface

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]
- `skewed` (boolean): Skewed

**Variants**: default, purple, pink, yellow

### Input

Terminal-style input with fluorescent text cursor and dark field

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, purple, pink

### Warped Banner

Full-width banner with skewed transform and fluorescent gradient background

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, purple, pink

### Scanline Overlay

Decorative overlay panel with CSS scanline effect for retro CRT feel

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, dense, subtle

### Glitch Badge

Small inline badge with offset shadow and monospace text

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: green, purple, pink, yellow

### Acid Progress

Progress bar with fluorescent fill and hard edges

**Parameters**:
- `value` (select): Value [default: 75]

**Variants**: green, purple, pink

### Distortion Divider

Horizontal divider with zigzag distortion pattern

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, thick, dotted

---

## Example Prompts


### Acid Graphics Landing Page

Fluorescent psychedelic landing page with scanlines and Op-Art elements

```
Use Acid Graphics style to create a landing page:
1. Background: pure black #0a0a0a with scanline overlay
2. Title: huge fluorescent green mono font, chrome-layered with purple offset
3. Cards: dark with fluorescent borders, hard offset shadows, slight skew
4. Only fluorescent colors on black - no white, no pastels
5. Terminal-style form inputs
6. Op-Art checkerboard pattern sections
7. Overall psychedelic, distorted, digital brutalism aesthetic
```

### SaaS Landing Page

Generate a SaaS product landing page in Acid Graphics style

```
Create a SaaS landing page using Acid Graphics style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Acid Graphics style

```
Create a portfolio showcase page using Acid Graphics style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Acid Graphics Global Styles */

:root {
  --acid-green: #39ff14;
  --acid-black: #0a0a0a;
  --acid-yellow: #e6ff00;
  --acid-purple: #a020f0;
  --acid-pink: #ff6ec7;
  --acid-cyan: #00ffff;
}

/* Scanline overlay */
.acid-scanlines::after {
  content: "";
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(57, 255, 20, 0.03) 2px,
    rgba(57, 255, 20, 0.03) 4px
  );
  pointer-events: none;
}

/* Op-Art checkerboard */
.acid-checkerboard {
  background-image:
    linear-gradient(45deg, rgba(57, 255, 20, 0.04) 25%, transparent 25%),
    linear-gradient(-45deg, rgba(57, 255, 20, 0.04) 25%, transparent 25%),
    linear-gradient(45deg, transparent 75%, rgba(57, 255, 20, 0.04) 75%),
    linear-gradient(-45deg, transparent 75%, rgba(57, 255, 20, 0.04) 75%);
  background-size: 20px 20px;
  background-position: 0 0, 0 10px, 10px -10px, -10px 0;
}

/* Chrome text layering - use with data-text attribute */
.acid-chrome {
  position: relative;
}
.acid-chrome::before {
  content: attr(data-text);
  position: absolute;
  top: 2px;
  left: 3px;
  color: var(--acid-purple);
  opacity: 0.6;
}
.acid-chrome::after {
  content: attr(data-text);
  position: absolute;
  top: -2px;
  left: -2px;
  color: var(--acid-pink);
  opacity: 0.5;
}

/* Fluorescent glow */
.acid-glow {
  text-shadow: 0 0 10px var(--acid-green), 0 0 20px var(--acid-green), 0 0 40px var(--acid-green);
}

/* 3D wireframe grid */
.acid-wireframe-grid {
  background-image:
    linear-gradient(rgba(57, 255, 20, 0.08) 1px, transparent 1px),
    linear-gradient(90deg, rgba(57, 255, 20, 0.08) 1px, transparent 1px);
  background-size: 40px 40px;
}

.acid-graphics-filter { filter: brightness(1.05) contrast(1.02); }

.acid-graphics-hover-lift { transition: transform 0.3s ease; }

.acid-graphics-hover-lift:hover { transform: translateY(-2px); }
```
