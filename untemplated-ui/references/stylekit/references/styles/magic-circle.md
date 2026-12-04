<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/magic-circle
Markdown : https://www.stylekit.top/api/styles/magic-circle/md
Registry : https://www.stylekit.top/r/magic-circle.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Magic Circle (魔法阵风)

> A fantasy visual style featuring concentric nested ring systems, hexagram geometric cores, runic inscriptions along circular paths, Flower of Life sacred geometry, golden radiant glow, and interwoven alchemical symbols.

**Slug**: `magic-circle`
**Type**: visual
**Keywords**: magic circle, summoning circle, sacred geometry, runes, hexagram, Flower of Life, alchemy symbols, fantasy ui, arcane design, glowing rings, mystical, occult aesthetic

---

## Design Philosophy

Magic Circle draws from the arcane tradition of geometric summoning circles, weaving precision geometry with radiant light effects.

Core principles:
- Concentric ring system: Multiple nested circles of varying thickness, dash patterns, and colors
- Hexagram/pentagram central figures: Overlapping triangles as primary structural motifs
- Runic inscription borders: Text-like marks arranged along circular paths
- Sacred geometry patterns: Flower of Life, Metatron's Cube as background textures
- Rotating ring animation: Slow counter-rotating rings suggesting arcane machinery
- Golden center radiation: Warm glow emanating from the center of compositions
- Alchemical symbols: Fire, water, air, earth triangles at intersection points

---

## Do's

- Use deep dark navy backgrounds (bg-[#0a0920])
- Add concentric ring decorations around focal elements
- Use hexagonal or circular card layouts
- Apply runic inscription marks along borders
- Add golden glow radiation from center of elements
- Use sacred geometry patterns as subtle backgrounds
- Place alchemical symbols at geometric intersection points
- Cards use group class, hover triggers dashed concentric ring rotation: group-hover:rotate-180 transition-all duration-[3000ms] ease-linear (Arcane Rotation, circle activation)
- Button active:scale-95 active:shadow-[inset_0_0_30px_rgba(251,191,36,0.6)] (Energy Convergence, energy implosion focus)
- focus:ring-2 focus:ring-[#fbbf24]/50 focus:ring-offset-2 focus:ring-offset-[#0a0920]

## Don'ts

- No bright neon colors (use warm gold and cool indigo only)
- No brutalist style elements
- No pixel art aesthetics
- No heavy/thick borders
- No informal/handwritten fonts
- Buttons must not lack active:scale-95 (magic casting must have energy convergence feel)
- Ring decorations must not remain static on group-hover (core visual language of circle activation)
- focus:ring must not lack focus:ring-offset-[#0a0920] (focus ring needs offset separation on dark backgrounds)

---

## AI Rules

```
You are a Magic Circle design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Bright neon colors (use warm gold and cool indigo only)
- Brutalist style elements
- Pixel art aesthetics
- Heavy/thick borders
- Informal/handwritten fonts
- Light backgrounds

## Must Follow

- Deep dark backgrounds: bg-[#0a0920] or bg-[#1e1b4b]
- Concentric ring decorations (nested circles with varying styles)
- Gold accent glow: #fbbf24 with radiant shadow effects
- Hexagram/sacred geometry structural motifs
- Runic inscription marks along borders
- Elegant serif fonts for headings (font-serif)
- Thin elegant borders with low opacity
- Golden center radiation glow effects

## Color Palette

Primary:
- Deep Navy: #1e1b4b
- Dark Background: #0a0920
- Gold Glow: #fbbf24
- Silver White: #e2e8f0
- Mystic Indigo: #818cf8

## Unique Elements

- Concentric circle/ring decorative system (multiple nested rings)
- Runic inscription borders (dot-dash marks along edges)
- Hexagram/sacred geometry card layout
- Alchemical symbols at geometric intersection points
- Rotating ring animation suggesting arcane machinery

## Animation & Interaction Rules

- Arcane Rotation: On hover, ring decorations use group-hover:rotate-90 / rotate-180 or long linear rotation, creating circle activation effect.
- Rune Pulsing: Gold titles and rune strokes can add animate-pulse or glow enhancement on interaction, expressing magical energy flow.
- Energy Focus: Active state prioritizes inner glow or active:scale-95, simulating energy converging toward center.
- Ethereal Delay: Key transitions use duration-700 to 1000, rotation layers can use 2000ms+ linear rhythm.
```

---

## Colors

- **Primary**: `#1e1b4b`
- **Secondary**: `#0a0920`
- **Accent**: `#fbbf24`, `#e2e8f0`, `#818cf8`, `#56ed40`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#fbbf24]/15`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[0_0_10px_rgba(251,191,36,0.1)]`
- Medium: `shadow-[0_0_20px_rgba(251,191,36,0.2)]`
- Large: `shadow-[0_0_30px_rgba(251,191,36,0.3)]`
- Hover: `hover:shadow-[0_0_30px_rgba(251,191,36,0.4)]`

### Interaction
- Transition: `transition-all duration-500 ease-in-out`
- Hover Translate: `hover:-translate-y-1`


- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_15px_rgba(251,191,36,0.2)]`

### Typography
- Heading: `font-serif font-bold tracking-wide`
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
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-2xl`
- `rounded-xl`
- `rounded-lg`
- `bg-white`
- `bg-gray-50`
- `border-4`
- `border-8`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `bg-[#00ff00]`
- `bg-[#ff00ff]`

---

## Components

### Button

Hexagon-bordered button with pulsing rune glow and Energy Convergence active state

```tsx
<button className="
  group relative px-10 py-3
  bg-[#0a0920] text-[#fbbf24]
  font-serif font-bold tracking-widest uppercase
  border border-[#fbbf24]/40
  rounded-sm
  shadow-[0_0_15px_rgba(251,191,36,0.15)]
  hover:border-[#fbbf24]
  hover:shadow-[0_0_30px_rgba(251,191,36,0.4),inset_0_0_15px_rgba(251,191,36,0.1)]
  focus:outline-none focus:ring-2 focus:ring-[#fbbf24]/50 focus:ring-offset-2 focus:ring-offset-[#0a0920]
  active:scale-95 active:shadow-[inset_0_0_30px_rgba(251,191,36,0.6)]
  transition-all duration-500
  overflow-hidden
">
  <div className="absolute inset-0 opacity-0 group-hover:opacity-100 group-hover:animate-pulse transition-opacity duration-700 bg-[radial-gradient(circle_at_center,rgba(251,191,36,0.1),transparent_70%)]" />
  <span className="relative z-10 drop-shadow-[0_0_8px_rgba(251,191,36,0.5)]">Invoke</span>
</button>
```

### Card

Card with rotating concentric rings, sacred seal geometry, and runic glow text

```tsx
<div className="
  group relative p-10
  bg-[#0a0920]
  border border-[#1e1b4b]
  rounded-full aspect-square
  flex flex-col items-center justify-center
  shadow-[0_0_30px_rgba(30,27,75,0.8)]
  hover:border-[#fbbf24]/50
  hover:shadow-[0_0_50px_rgba(251,191,36,0.2)]
  transition-all duration-1000 ease-in-out
  cursor-crosshair overflow-hidden
">
  <div className="absolute inset-2 border border-dashed border-[#fbbf24]/20 rounded-full group-hover:rotate-180 group-hover:border-[#fbbf24]/60 transition-all duration-[3000ms] ease-linear" />
  <div className="absolute inset-6 border border-[#e2e8f0]/10 rounded-full group-hover:-rotate-90 group-hover:border-[#e2e8f0]/30 transition-all duration-[2000ms] ease-linear" style={{ borderStyle: "dotted" }} />
  <div className="relative z-10 text-center">
    <h3 className="text-3xl font-serif font-bold text-[#fbbf24] mb-2 tracking-[0.2em] group-hover:drop-shadow-[0_0_10px_rgba(251,191,36,0.8)] transition-all duration-500">
      ARCANUM
    </h3>
    <p className="text-[#e2e8f0]/40 font-mono text-xs tracking-widest uppercase group-hover:text-[#e2e8f0]/80 transition-colors duration-500">
      Seal of the Ancients
    </p>
  </div>
</div>
```

### Input

Input with geometric frame and golden glow focus

```tsx
<input
  type="text"
  placeholder="Enter rune..."
  className="
    w-full px-4 py-3
    bg-[#0a0920]
    border border-[#fbbf24]/15
    rounded-sm
    text-[#e2e8f0] placeholder-[#e2e8f0]/25
    font-sans
    focus:border-[#fbbf24]/50
    focus:shadow-[0_0_20px_rgba(251,191,36,0.25)]
    focus:outline-none
    transition-all duration-500
  "
/>
```

---

## Component Recipes


### Button

Hexagon-bordered button with golden glow radiation hover effect

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, gold, runic

### Card

Arcane card with concentric ring border decorations and runic edge marks

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]
- `centerGlow` (boolean): Center Glow

**Variants**: default, gold, indigo, sacred

### Input

Geometric frame input with golden glow focus and runic aesthetics

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, gold, indigo

### Rune Glyph

Circular glyph badge with golden border and mystical feel

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: gold, silver, indigo

### Summoning Panel

Panel with concentric circle border decoration

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, golden, ethereal

### Spellbook Tab

Tab button with arcane styling

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: active, inactive, locked

### Mana Bar

Magical energy bar with gradient fill and glow

**Parameters**:
- `value` (select): Value [default: 75]

**Variants**: mana, health, stamina

### Enchantment Alert

Alert box with mystical border and glow effects

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: blessing, curse, neutral

---

## Example Prompts


### Magic Circle Theme Page

Concentric rings, hexagram and golden glow mystical page

```
Use Magic Circle style to create a mystical dark-themed page:
1. Background: deep navy with sacred geometry shimmer pattern
2. Hero: concentric rotating rings around golden-glow title
3. Cards: arranged in hexagonal grid with runic inscription borders
4. Buttons: hexagon-bordered with golden glow hover radiation
5. Alchemical symbols at geometric intersection points
6. Slow-rotating ring animation suggesting ancient mechanisms
```

### SaaS Landing Page

Generate a SaaS product landing page in Magic Circle style

```
Create a SaaS landing page using Magic Circle style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Magic Circle style

```
Create a portfolio showcase page using Magic Circle style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Magic Circle Global Styles */

:root {
  --mc-navy: #1e1b4b;
  --mc-dark: #0a0920;
  --mc-gold: #fbbf24;
  --mc-silver: #e2e8f0;
  --mc-indigo: #818cf8;
}

/* Golden glow text */
.mc-gold-glow {
  text-shadow: 0 0 25px var(--mc-gold), 0 0 50px rgba(251, 191, 36, 0.2);
}

/* Concentric ring decoration */
.mc-rings {
  position: relative;
}
.mc-rings::before {
  content: "";
  position: absolute;
  inset: -20px;
  border: 1px solid rgba(251, 191, 36, 0.08);
  border-radius: 50%;
  animation: mc-rotate 30s linear infinite;
}
.mc-rings::after {
  content: "";
  position: absolute;
  inset: -40px;
  border: 1px dashed rgba(129, 140, 248, 0.06);
  border-radius: 50%;
  animation: mc-rotate 45s linear infinite reverse;
}

@keyframes mc-rotate {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* Runic inscription border */
.mc-rune-border {
  position: relative;
}
.mc-rune-border::after {
  content: "--- ... --- . -- --- ...";
  position: absolute;
  bottom: -1px;
  left: 0;
  right: 0;
  text-align: center;
  font-size: 8px;
  letter-spacing: 4px;
  color: rgba(251, 191, 36, 0.15);
  pointer-events: none;
}

/* Sacred geometry shimmer */
.mc-sacred-bg {
  background-image:
    radial-gradient(circle at 50% 50%, rgba(251, 191, 36, 0.03) 0%, transparent 50%),
    radial-gradient(circle at 25% 25%, rgba(129, 140, 248, 0.02) 0%, transparent 40%),
    radial-gradient(circle at 75% 75%, rgba(129, 140, 248, 0.02) 0%, transparent 40%);
}

/* Center glow radiation */
.mc-center-glow {
  background: radial-gradient(
    circle at 50% 50%,
    rgba(251, 191, 36, 0.08) 0%,
    rgba(251, 191, 36, 0.02) 40%,
    transparent 70%
  );
}
```
