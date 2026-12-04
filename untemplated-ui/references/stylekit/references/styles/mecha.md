<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/mecha
Markdown : https://www.stylekit.top/api/styles/mecha/md
Registry : https://www.stylekit.top/r/mecha.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Mecha (机甲风)

> Design style inspired by mecha anime like Gundam/EVA -- tech panels, warning signs, mechanical textures, military green and navy blue base with warning yellow and danger red, brimming with industrial power.

**Slug**: `mecha`
**Type**: visual
**Keywords**: mecha, mecha ui, Gundam, Evangelion, sci-fi hud, cockpit interface, control panel ui, warning stripes, military industrial design, hazard yellow, anime ui

---

## Design Philosophy

Mecha is a design aesthetic originating from Japanese mecha anime (Gundam, EVA, etc.), blending military-industrial style with sci-fi panel interfaces.

Core principles:
- Armor panels: Panel design simulating mecha outer shell segments
- Warning system: Yellow warning and red danger signal system
- Military-industrial: Military green and navy blue industrial palette
- Technical annotations: Monospace font technical parameters and unit number labels

---

## Do's

- Use military green and navy blue as base colors
- Add warning yellow and danger red accent colors
- Use monospace fonts and uppercase letters
- Design sharp no-rounded-corner panel elements
- Add technical annotations and unit number decorations
- Use hard-edge shadows and border lines

## Don'ts

- Do not use soft rounded corner design
- Do not use soft pink or light tones
- Do not use flashy gradients or frosted glass effects
- Do not use handwritten or decorative script fonts

---

## AI Rules

```
You are a Mecha design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Soft rounded corners (use rounded-none)
- Pastel or soft colors
- Glassmorphism or blur effects
- Handwritten or decorative fonts

## Must Follow

- Dark base colors: navy #1a2744, military green #4a5c3a
- Warning accents: yellow #fbbf24, red #ef4444
- Monospace fonts font-mono with uppercase tracking-widest
- No border radius rounded-none
- Hard-edge shadows shadow-[4px_4px_0px_color]
- Border-2 for panel edges

## Color Palette

Primary:
- Navy: #1a2744
- Military Green: #4a5c3a
- Warning Yellow: #fbbf24
- Danger Red: #ef4444

## Special Elements

- Tech grid backgrounds
- Warning stripe patterns
- Status indicators with square dots
- Technical annotations and unit numbers
- Panel borders with offset outlines

## Animation & Interaction Rules

- Hydraulic Rigidness: Interactions should use duration-100~150 + ease-linear mechanical hard-cuts, not soft spring easing.
- Armor Shifting: Hover can use clip-path corner changes and border thickness mutations to simulate armor plate engagement sliding.
- Hazard Flashing: Key controls need warning color pulses (red/yellow) and diagonal stripe hints on hover, reinforcing industrial alertness.
- Tactical Lock-on: Active uses crisp linear displacement with shadow fallback, like the lock-on feedback after pulling a heavy trigger.
```

---

## Colors

- **Primary**: `#1a2744`
- **Secondary**: `#4a5c3a`
- **Accent**: `#fbbf24`, `#ef4444`, `#56ed40`, `#069006`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#4a5c3a]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[2px_2px_0px_rgba(251,191,36,0.3)]`
- Medium: `shadow-[4px_4px_0px_rgba(251,191,36,0.3)]`
- Large: `shadow-[6px_6px_0px_rgba(251,191,36,0.4)]`
- Hover: `hover:shadow-[6px_6px_0px_rgba(251,191,36,0.5)]`

### Interaction
- Transition: `transition-all duration-200 ease-in-out`
- Hover Translate: `hover:translate-x-[2px] hover:translate-y-[2px]`


- Active: `active:translate-x-[4px] active:translate-y-[4px] active:shadow-none`
- Focus: `focus:shadow-[0_0_8px_rgba(251,191,36,0.4)]`

### Typography
- Heading: `font-mono font-bold uppercase tracking-widest`
- Body: `font-mono`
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
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `bg-white`
- `bg-[#faf6f0]`
- `bg-[#fffbf0]`
- `font-serif`
- `text-[#ff00ff]`
- `text-[#00ffff]`
- `shadow-md`
- `shadow-lg`
- `backdrop-blur`
- `bg-pink-`
- `bg-rose-`
- `text-pink-`

---

## Components

### Button

机甲风格按钮

```tsx
<button className="
  group relative overflow-hidden px-10 py-3
  bg-[#2b2b2b] text-[#fbbf24]
  font-mono font-bold uppercase tracking-widest
  rounded-none
  border-2 border-[#fbbf24]/60
  shadow-[4px_4px_0px_#1a2744]
  hover:bg-[#fbbf24] hover:text-[#1a2744]
  hover:border-[#fbbf24]
  active:translate-y-[2px] active:shadow-[2px_2px_0px_#1a2744]
  transition-all duration-100 ease-linear
" style={{ clipPath: "polygon(14px 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%,0 14px)" }}>
  <span
    className="pointer-events-none absolute inset-0 opacity-0 transition-none group-hover:opacity-20"
    style={{
      backgroundImage:
        "repeating-linear-gradient(45deg,#000 0px,#000 6px,transparent 6px,transparent 12px)",
    }}
  />
  <span className="relative z-10">ENGAGE_SYSTEM</span>
</button>
```

### Card

机甲风格卡片

```tsx
<div className="
  group
  relative overflow-hidden
  p-8
  bg-[#1a2744]
  rounded-none
  border-2 border-[#4a5c3a]
  border-l-4 border-l-[#fbbf24]
  shadow-[4px_4px_0px_rgba(251,191,36,0.3)]
  hover:border-l-[10px]
  transition-all duration-150 ease-linear
" style={{ clipPath: "polygon(0 0,100% 0,100% calc(100% - 20px),calc(100% - 20px) 100%,0 100%)" }}>
  <div className="absolute top-2 right-2 h-8 w-8 border-t-2 border-r-2 border-[#fbbf24]/40 transition-all duration-150 ease-linear group-hover:translate-x-[-2px] group-hover:translate-y-[2px] group-hover:border-[#fbbf24]" />

  <div className="flex items-center gap-2 mb-3">
    <div className="w-3 h-3 bg-[#fbbf24]"></div>
    <span className="text-xs font-mono text-[#4a5c3a] uppercase tracking-widest">UNIT-01</span>
  </div>
  <h3 className="text-xl font-mono font-bold text-[#fbbf24] uppercase mb-2">
    ARMOR PANEL
  </h3>
  <p className="text-[#4a5c3a]/80 font-mono text-sm">
    Status: Operational
  </p>
  <div className="mt-5 flex items-center justify-end gap-2">
    <span className="text-[10px] font-mono uppercase tracking-widest text-[#fbbf24]">Active</span>
    <div className="h-2 w-2 bg-[#ef4444] group-hover:animate-pulse" />
  </div>
</div>
```

### Input

机甲风格输入框

```tsx
<input
  type="text"
  placeholder="ENTER COMMAND..."
  className="
    w-full px-4 py-3
    bg-[#1a2744]/80
    border-2 border-[#4a5c3a]
    rounded-none
    text-[#fbbf24] placeholder-[#4a5c3a]/60
    font-mono
    focus:border-[#fbbf24]
    focus:shadow-[0_0_8px_rgba(251,191,36,0.4)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Industrial mecha-style button with angular cuts, warning accents, and military feel

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Armored panel card with angular design, tech borders and military color scheme

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, warning, danger

### Input

Military-styled input with angular design and tech-panel aesthetics

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, alert

### Hazard Stripe

Yellow/black diagonal warning stripe decoration for panels

**Parameters**:
- `position` (select): Position [default: top]

**Variants**: default

### Military Panel

HUD-style panel with angular corners and optional hazard stripes

**Parameters**:
- `hasHazardStripe` (boolean): Hazard Stripe [default: true]

**Variants**: default, warning, danger, info

### Status Bar

HP/Shield/Energy bar with segmented design and percentage display

**Parameters**:
- `value` (select): Value [default: 75]

**Variants**: hp, shield, energy

### Toggle Switch

Chunky military-style toggle switch with power icon

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### Rank Badge

Military rank insignia badge with chevron design

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: solid, outline, glow

### Diagnostics Row

Table row with status indicator dot for system diagnostics

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: online, offline, standby

### Checkbox Array

Military style checkbox group for subsystem toggles

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

---

## Example Prompts


### Mecha Control Panel

Mecha-style control panel interface

```
Use Mecha style to create a control panel interface:
1. Background: dark navy with tech grid lines
2. Title: mono font in warning yellow
3. Cards: angular panels with green borders
4. Warning stripes and status indicators
5. Overall military-industrial mecha aesthetic
```

### SaaS Landing Page

Generate a SaaS product landing page in Mecha style

```
Create a SaaS landing page using Mecha style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Mecha style

```
Create a portfolio showcase page using Mecha style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Mecha Global Styles */

:root {
  --mecha-navy: #1a2744;
  --mecha-green: #4a5c3a;
  --mecha-yellow: #fbbf24;
  --mecha-red: #ef4444;
}

/* Tech grid background */
.mecha-grid {
  background-image:
    linear-gradient(rgba(74, 92, 58, 0.15) 1px, transparent 1px),
    linear-gradient(90deg, rgba(74, 92, 58, 0.15) 1px, transparent 1px);
  background-size: 40px 40px;
}

/* Warning stripe pattern */
.mecha-warning {
  background: repeating-linear-gradient(
    -45deg,
    var(--mecha-yellow),
    var(--mecha-yellow) 10px,
    var(--mecha-navy) 10px,
    var(--mecha-navy) 20px
  );
}

/* Panel border */
.mecha-panel {
  border: 2px solid var(--mecha-green);
  background: var(--mecha-navy);
  position: relative;
}
.mecha-panel::before {
  content: "";
  position: absolute;
  top: 4px;
  left: 4px;
  right: -4px;
  bottom: -4px;
  border: 1px solid rgba(251, 191, 36, 0.2);
  pointer-events: none;
}

/* Status indicator */
.mecha-status {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-family: monospace;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--mecha-green);
}
.mecha-status::before {
  content: "";
  width: 8px;
  height: 8px;
  background: var(--mecha-yellow);
}
@keyframes mecha-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes mecha-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.mecha-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(26, 39, 68, 0.08);
}

.mecha-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.mecha-animate-in {
  animation: mecha-fade-in 0.5s ease-out both;
}
```
