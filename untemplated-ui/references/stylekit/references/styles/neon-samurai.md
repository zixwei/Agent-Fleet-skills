<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/neon-samurai
Markdown : https://www.stylekit.top/api/styles/neon-samurai/md
Registry : https://www.stylekit.top/r/neon-samurai.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Neon Samurai (霓虹武士风)

> A collision of traditional Japanese samurai aesthetics with neon cyberpunk, weaving katana slash lines, vermillion torii gate frames, calligraphy brushstrokes, and dual-color neon glow effects -- ukiyo-e meets neon lights in a futuristic urban bushido.

**Slug**: `neon-samurai`
**Type**: visual
**Keywords**: neon samurai, japanese cyberpunk, katana slash, torii gate, bushido, neon glow, ukiyo-e, brush strokes, diagonal accents, dark theme, gaming ui

---

## Design Philosophy

Neon Samurai fuses Japanese bushido aesthetics with cyberpunk neon luminance, forging a style of relentless tension and kinetic energy.

Core principles:
- Katana slash geometry: Diagonal tapered strokes cut across layouts as decorative dividers
- Torii gate framing: Section containers shaped like sacred gate structures
- Dual-color glow: Stroke color differs from its glow halo (purple stroke, blue glow)
- Armor-plate panels: Angular card shapes inspired by samurai yoroi plate segments
- Ink splatter accents: Burst particles on hover and interaction states
- Calligraphy brush strokes: Neon-lit brush-stroke underlines and dividers
- Smoke/mist overlays: Atmospheric depth through translucent background wisps

---

## Do's

- Use dark navy backgrounds (bg-[#080818])
- Add katana diagonal slash-stroke decorations
- Use torii gate shapes as section frames
- Apply dual-color glow (stroke != glow color)
- Use armor-plate angular card shapes
- Add ink splatter burst accents on hover
- Use calligraphy brush-stroke dividers with neon glow

## Don'ts

- No soft pastel colors or light backgrounds
- No rounded-full or large border radius
- No organic/irregular rounded shapes
- No serif fonts
- No standard drop shadows (use neon glow only)

---

## AI Rules

```
You are a Neon Samurai design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Soft pastel colors or light backgrounds
- rounded-full or large border radius
- Organic/irregular shapes
- Serif fonts
- Light mode backgrounds (bg-white, bg-gray-50, etc.)
- Standard drop shadows (shadow-md, shadow-lg)

## Must Follow

- Dark navy backgrounds: bg-[#080818] or similar near-black
- Neon red primary: #dc2626 with glow effects
- Dual-color glow: stroke color differs from glow (e.g., purple text with blue glow halo)
- Katana slash diagonal lines as decorative elements
- Torii gate shapes for section framing
- Armor-plate angular clip-paths on cards
- Brush-stroke style underlines (not solid box borders for inputs)
- Ink splatter burst accents on hover

## Color Palette

Primary:
- Neon Red: #dc2626
- Dark Navy: #080818
- Electric Purple: #a020f0
- Neon Blue: #38bdf8
- Gold: #fbbf24

## Unique Elements

- Katana diagonal slash stroke decorations (tapered SVG paths)
- Torii gate shaped frames (double-beam top border)
- Dual-color glow effect (stroke color != glow color)
- Armor-plate angular card clip-paths
- Calligraphy brush-stroke neon dividers

## Animation & Interaction Rules

- Katana Slash: Interactions must resolve in 75ms to 100ms, with slash-line sweeps that feel like a single blade pass.
- Target Lock: Corner markers should brighten and contract on hover to simulate lock-on feedback.
- Lethal Glow: Glow stays concentrated and high-saturation (red/purple), avoiding broad soft haze.
- Instant Parry: Active state should snap with slight X-axis jolt or immediate color inversion, never soft scaling.
```

---

## Colors

- **Primary**: `#dc2626`
- **Secondary**: `#080818`
- **Accent**: `#a020f0`, `#38bdf8`, `#fbbf24`, `#ff1253`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#dc2626]/30`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[0_0_8px_rgba(220,38,38,0.3)]`
- Medium: `shadow-[0_0_15px_rgba(220,38,38,0.4)]`
- Large: `shadow-[0_0_25px_rgba(220,38,38,0.5)]`
- Hover: `hover:shadow-[0_0_25px_rgba(220,38,38,0.7)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`
- Hover Translate: `hover:-translate-y-1`


- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_15px_rgba(220,38,38,0.4)]`

### Typography
- Heading: `font-sans font-bold uppercase tracking-widest`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-full`
- `rounded-2xl`
- `rounded-xl`
- `rounded-lg`
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `text-gray-900`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `font-serif`
- `bg-pink-100`
- `bg-pink-50`
- `bg-rose-50`

---

## Components

### Button

Sharp-edged button with slash-mark corner cuts and dual-color neon glow

```tsx
<button className="
  group relative overflow-hidden
  px-6 py-3
  bg-[#080818] text-[#dc2626]
  font-sans font-bold uppercase tracking-widest
  border border-[#dc2626]/60
  shadow-[0_0_12px_rgba(220,38,38,0.35)]
  hover:bg-[#dc2626] hover:text-white
  hover:shadow-[0_0_18px_rgba(220,38,38,0.75)]
  active:translate-x-[3px]
  transition-all duration-100 ease-linear
">
  <span className="absolute top-0 right-0 h-3 w-3 border-t border-r border-[#a020f0] transition-all duration-100 ease-linear group-hover:h-2 group-hover:w-2 group-hover:border-white" />
  <span className="absolute bottom-0 left-0 h-3 w-3 border-b border-l border-[#a020f0] transition-all duration-100 ease-linear group-hover:h-2 group-hover:w-2 group-hover:border-white" />
  <span className="absolute left-[-35%] top-1/2 h-[1px] w-[30%] -translate-y-1/2 rotate-[-20deg] bg-white opacity-0 group-hover:opacity-100 group-hover:left-[110%] transition-all duration-100 ease-linear" />
  <span className="relative z-10">Strike</span>
</button>
```

### Card

Armor-plate styled card with angular borders and neon edge glow

```tsx
<div className="
  group relative p-8
  bg-[#080818]
  border border-[#dc2626]/35
  shadow-[0_0_12px_rgba(220,38,38,0.2)]
  hover:shadow-[0_0_20px_rgba(220,38,38,0.55)]
  hover:border-[#dc2626]
  transition-all duration-100 ease-linear
  [clip-path:polygon(0_0,calc(100%-16px)_0,100%_16px,100%_100%,16px_100%,0_calc(100%-16px))]
">
  <span className="absolute top-3 right-3 h-4 w-4 border-t border-r border-[#a020f0] transition-all duration-100 ease-linear group-hover:h-3 group-hover:w-3 group-hover:border-white" />
  <span className="absolute bottom-3 left-3 h-4 w-4 border-b border-l border-[#a020f0] transition-all duration-100 ease-linear group-hover:h-3 group-hover:w-3 group-hover:border-white" />
  <span className="absolute left-[-25%] top-1/2 h-[1px] w-[22%] -translate-y-1/2 bg-gradient-to-r from-transparent via-white to-transparent opacity-0 group-hover:opacity-100 group-hover:left-[105%] transition-all duration-100 ease-linear" />
  <h3 className="text-2xl font-sans font-bold text-[#dc2626] uppercase tracking-wider mb-3 transition-colors duration-75 group-hover:text-white">
    BUSHIDO
  </h3>
  <div className="h-[2px] w-12 bg-[#a020f0] mb-4 transition-all duration-100 ease-linear group-hover:w-24 group-hover:bg-white" />
  <p className="text-white/55 font-sans">
    The way of the warrior, illuminated by precise neon steel.
  </p>
</div>
```

### Input

Brush-stroke underline input with neon glow focus

```tsx
<input
  type="text"
  placeholder="Enter command..."
  className="
    w-full px-4 py-3
    bg-transparent
    border-b-2 border-[#dc2626]/30
    text-white placeholder-white/25
    font-sans
    focus:border-[#dc2626]
    focus:shadow-[0_2px_15px_rgba(220,38,38,0.4)]
    focus:outline-none
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Sharp-edged button with katana slash corner marks and dual-color neon glow

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width
- `slashCorners` (boolean): Slash Corner Marks [default: true]

**Variants**: primary, secondary, accent, dualGlow

### Card

Armor-plate styled card with angular clip-path and neon edge glow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]
- `armorClip` (boolean): Armor Plate Clip

**Variants**: default, neonRed, neonPurple, dualGlow

### Input

Brush-stroke underline input with dual-color neon glow focus

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, neon, purple

### Katana Slash

Decorative divider with diagonal slash line and neon glow, evoking a katana cut

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: red, purple, blue

### Kamon Badge

Circular badge styled like a Japanese family crest with neon outline

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: fire, water, wind

### Dojo Panel

Panel with traditional dojo aesthetic and neon accents

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, combat, meditation

### Bushido Alert

Alert box with samurai honor code aesthetic and neon accents

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: honor, warning, defeat

### Blade Progress

Progress bar styled like a katana blade being drawn from its sheath

**Parameters**:
- `value` (select): Value [default: 50]

**Variants**: steel, flame, lightning

---

## Example Prompts


### Neon Samurai Landing Page

Katana-slash and dual-glow neon bushido page

```
Use Neon Samurai style to create a dark, high-contrast landing page:
1. Background: dark navy with smoke wisps and scan line overlay
2. Hero: torii gate frame with dual-color neon title glow
3. Diagonal katana slash decorations between sections
4. Cards: armor-plate angular clip-path with neon edge glow
5. Inputs: brush-stroke underline style with glow focus
6. Purple stroke with blue glow halo (dual-color effect)
```

### SaaS Landing Page

Generate a SaaS product landing page in Neon Samurai style

```
Create a SaaS landing page using Neon Samurai style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Neon Samurai style

```
Create a portfolio showcase page using Neon Samurai style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Neon Samurai Global Styles */

:root {
  --ns-red: #dc2626;
  --ns-dark: #080818;
  --ns-purple: #a020f0;
  --ns-blue: #38bdf8;
  --ns-gold: #fbbf24;
}

/* Dual-color neon text glow (red text, blue glow) */
.ns-dual-glow {
  text-shadow: 0 0 20px var(--ns-blue), 0 0 40px rgba(56, 189, 248, 0.3);
  color: var(--ns-red);
}

/* Katana slash diagonal line */
.ns-slash-line {
  position: relative;
}
.ns-slash-line::after {
  content: "";
  position: absolute;
  top: 50%;
  left: -10%;
  right: -10%;
  height: 2px;
  background: linear-gradient(135deg, transparent 10%, var(--ns-red) 30%, var(--ns-red) 70%, transparent 90%);
  box-shadow: 0 0 12px var(--ns-blue);
  transform: rotate(-15deg);
  pointer-events: none;
}

/* Torii gate frame */
.ns-torii-frame {
  border-top: 3px solid var(--ns-red);
  border-left: 2px solid var(--ns-red);
  border-right: 2px solid var(--ns-red);
  box-shadow: 0 -4px 15px rgba(220, 38, 38, 0.3);
  position: relative;
}
.ns-torii-frame::before {
  content: "";
  position: absolute;
  top: 8px;
  left: 0;
  right: 0;
  height: 2px;
  background: var(--ns-red);
  opacity: 0.5;
}

/* Armor-plate clip path */
.ns-armor-clip {
  clip-path: polygon(0 0, calc(100% - 16px) 0, 100% 16px, 100% 100%, 16px 100%, 0 calc(100% - 16px));
}

/* Smoke overlay */
.ns-smoke::before {
  content: "";
  position: absolute;
  inset: 0;
  background: radial-gradient(ellipse at 50% 80%, rgba(220, 38, 38, 0.04) 0%, transparent 70%);
  pointer-events: none;
}

/* Scan line overlay */
.ns-scanlines::before {
  content: "";
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0, 0, 0, 0.08) 2px,
    rgba(0, 0, 0, 0.08) 4px
  );
  pointer-events: none;
}

.neon-samurai-filter { filter: brightness(1.05) contrast(1.02); }

.neon-samurai-focus { outline: 2px solid var(--neon-samurai-primary, currentColor); outline-offset: 2px; }

/* Additional techniques */
@keyframes neon-samurai-shimmer { from { background-position: -200% 0; } to { background-position: 200% 0; } }

.neon-samurai-glass { backdrop-filter: blur(8px) saturate(150%); -webkit-backdrop-filter: blur(8px) saturate(150%); }
```
