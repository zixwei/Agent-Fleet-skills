<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/risograph
Markdown : https://www.stylekit.top/api/styles/risograph/md
Registry : https://www.stylekit.top/r/risograph.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Risograph (Risograph 印刷风)

> The distinctive aesthetics of Risograph printing -- 2-3 color overprint effects, halftone dots, registration misalignment, and limited palette, presenting a unique print texture and handmade batch feel.

**Slug**: `risograph`
**Type**: visual
**Keywords**: risograph, riso print, riso aesthetic, overprint effect, halftone texture, misregistration, limited color palette, zine design, fluorescent ink, grainy texture, screen print style

---

## Design Philosophy

Risograph is a rapid printing technology originating from Japan, widely adopted by artists and designers for its distinctive visual effects.

Core principles:
- Limited colors: Typically using only 2-3 ink colors layered together
- Registration misalignment: Intentional subtle offset between color layers
- Halftone dots: Visible dot textures and grain
- Print aesthetics: Embracing the imperfections and uniqueness of printing

---

## Do's

- Limit to 2-3 primary colors
- Add overprint misregistration effects (offset shadow)
- Use bold monospace or sans-serif fonts
- Keep flat color blocks without gradients
- Add grain/dot texture feel
- Use off-white/cream paper background
- Misregistration Offset: hover must use dual-direction shadows simulating two Riso ink plates out of register: `hover:shadow-[6px_6px_0_#2563eb,-4px_-4px_0_#ff8a00]` -- one shadow goes bottom-right (blue plate), the other top-left (orange plate)
- Instant Print: all transitions use `duration-100 ease-linear` -- mechanical printing press speed, not organic motion
- Overprint Illusion: active state switches background to the secondary ink color `active:bg-[#2563eb]`, simulating two Riso ink layers fully overlapping at the press point
- Registration Shift: green corner element uses `translate-x-2 -translate-y-2` at rest and `group-hover:translate-x-0 group-hover:translate-y-0` on hover -- the registration mark locks into place as the press completes its cycle

## Don'ts

- Do not use complex gradient effects
- Do not use too many colors (maximum 3-4)
- Do not use realistic shadows or lighting effects
- Do not use smooth rounded corner design
- Do not use single-direction shadows (Riso always has two ink plates, shadows must be bidirectional)
- Do not use `ease-in-out` or `ease` (printing press is mechanical, must use `ease-linear`)
- Do not use blur in shadows (all offsets must be zero-blur hard edges)
- Do not use opacity transitions for hover color changes (must be instant printing press switching)

---

## AI Rules

```
You are a Risograph design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Complex gradients or realistic shadows
- More than 3-4 colors in total
- Rounded corners (use rounded-sm only)
- Realistic lighting or 3D effects

## Must Follow

- Limited palette: pink #ff6b9d, blue #2563eb, orange #ff8a00, green #22c55e
- Paper-white background bg-[#fffbf0]
- Monospace fonts font-mono
- Offset shadows shadow-[3px_3px_0px_color]
- Bold borders border-2 border-[#1a1a1a]
- Flat colors only, no gradients

## Color Palette

Primary:
- Fluorescent Pink: #ff6b9d
- Blue: #2563eb
- Fluorescent Orange: #ff8a00
- Green: #22c55e
- Paper: #fffbf0

## Special Elements

- Overprint offset effects
- Grain/noise texture overlays
- Halftone dot patterns
- Registration marks as decoration

## Animation & Interaction Rules

- Misregistration Offset: Hover must use dual-direction shadows simulating two ink plates out of register: `hover:shadow-[6px_6px_0_#2563eb,-4px_-4px_0_#ff8a00]`. One shadow goes bottom-right (blue plate), the other goes top-left (orange plate). Single-direction shadows break the print illusion.
- Instant Print: All transitions `duration-100 ease-linear` -- mechanical printing press speed. Never use `ease-in-out` or organic curves.
- Overprint Illusion: Active state switches background to the secondary ink color `active:bg-[#2563eb]`, simulating the moment two Riso ink layers fully overlap at the point of contact.
- Registration Shift: Green corner element uses `translate-x-2 -translate-y-2` at rest and `group-hover:translate-x-0 group-hover:translate-y-0 transition-transform duration-100 ease-linear` on hover -- the registration mark locks into place as the press completes its cycle.
```

---

## Colors

- **Primary**: `#ff6b9d`
- **Secondary**: `#2563eb`
- **Accent**: `#ff8a00`, `#22c55e`, `#48c200`, `#a38bff`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#1a1a1a]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[2px_2px_0px_#ff6b9d]`
- Medium: `shadow-[3px_3px_0px_#ff6b9d]`
- Large: `shadow-[4px_4px_0px_#ff6b9d]`
- Hover: `hover:shadow-[6px_6px_0px_#ff6b9d]`

### Interaction
- Transition: `transition-all duration-200 ease-in-out`
- Hover Translate: `hover:translate-x-[2px] hover:translate-y-[2px]`


- Active: `active:translate-x-[3px] active:translate-y-[3px] active:shadow-none`
- Focus: `focus:shadow-[2px_2px_0px_#ff6b9d]`

### Typography
- Heading: `font-mono font-bold uppercase tracking-wider`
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
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `bg-gradient-to-br`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `backdrop-blur`
- `bg-[#0a0a1a]`
- `bg-black`

---

## Components

### Button

Risograph 风格按钮，Misregistration Offset 双向错位阴影 + Instant Print 机械速度 + Overprint Illusion active 颜色

```tsx
<button className="
  px-8 py-3
  bg-[#ff6b9d] text-white
  font-mono font-bold uppercase tracking-widest
  rounded-sm
  border-2 border-[#1a1a1a]
  shadow-[4px_4px_0_#2563eb]
  hover:shadow-[6px_6px_0_#2563eb,-4px_-4px_0_#ff8a00]
  hover:-translate-x-[2px] hover:translate-y-[2px]
  active:translate-x-[4px] active:translate-y-[4px]
  active:shadow-none
  active:bg-[#2563eb]
  transition-all duration-100 ease-linear
">
  Overprint
</button>
```

### Card

Risograph 风格卡片，Registration Shift 绿色角落定位 + Misregistration 双向阴影 + 标题 Overprint 色变

```tsx
<div className="group p-8 bg-[#fffbf0] border-[3px] border-[#1a1a1a] rounded-sm shadow-[6px_6px_0_#ff6b9d] hover:shadow-[8px_8px_0_#2563eb,-6px_-6px_0_#ff6b9d] transition-all duration-100 ease-linear cursor-pointer relative overflow-hidden">
  {/* Registration mark — shifts into position on hover (Registration Shift) */}
  <div className="absolute top-0 right-0 w-16 h-16 bg-[#22c55e] border-b-[3px] border-l-[3px] border-[#1a1a1a] transform translate-x-2 -translate-y-2 group-hover:translate-x-0 group-hover:translate-y-0 transition-transform duration-100 ease-linear" />
  <h3 className="text-3xl font-mono font-black text-[#2563eb] uppercase mb-4 tracking-tighter group-hover:text-[#ff8a00] transition-colors duration-100 ease-linear" style={{ textShadow: '2px 2px 0 #1a1a1a' }}>
    RISO_PRINT
  </h3>
  <p className="text-[#1a1a1a] font-mono font-bold leading-relaxed border-t-[3px] border-[#1a1a1a] pt-4">
    Embrace the beauty of mechanical imperfection and limited palette expression.
  </p>
</div>
```

### Input

Risograph 风格输入框

```tsx
<input
  type="text"
  placeholder="Type here..."
  className="
    w-full px-4 py-3
    bg-[#fffbf0]
    border-2 border-[#1a1a1a]
    rounded-sm
    text-[#1a1a1a] placeholder-[#1a1a1a]/40
    font-mono
    focus:border-[#2563eb]
    focus:shadow-[2px_2px_0px_#ff6b9d]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Print-inspired button with bold flat colors and slight texture feel

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Print-aesthetic card with overprint offset shadow and grain texture feel

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, blue, green

### Input

Print-style input with bold borders and monospace typography

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, pink

### Overprint Badge

Badge with overprint/misregistration effect and riso color palette

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: pink, blue, orange

### Misprint Card

Card with slight misprint offset aesthetic and riso texture

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, heavy, subtle

### Noise Overlay

Container with riso noise/grain texture overlay

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, dense, sparse

---

## Example Prompts


### Risograph Poster Page

Print-aesthetic promotional page

```
Use Risograph style to create a poster-like landing page:
1. Background: paper-white with grain texture
2. Title: bold mono font with overprint offset
3. Cards: bold borders with color offset shadows
4. Only use 2-3 colors maximum
5. Overall hand-printed, limited palette aesthetic
```

### SaaS Landing Page

Generate a SaaS product landing page in Risograph style

```
Create a SaaS landing page using Risograph style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Risograph style

```
Create a portfolio showcase page using Risograph style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Risograph Global Styles */

:root {
  --riso-pink: #ff6b9d;
  --riso-blue: #2563eb;
  --riso-orange: #ff8a00;
  --riso-green: #22c55e;
  --riso-paper: #fffbf0;
}

/* Grain texture overlay */
.riso-grain::after {
  content: "";
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.08'/%3E%3C/svg%3E");
  pointer-events: none;
  mix-blend-mode: multiply;
}

/* Overprint offset */
.riso-offset {
  position: relative;
}
.riso-offset::after {
  content: attr(data-text);
  position: absolute;
  top: 2px;
  left: 3px;
  color: var(--riso-blue);
  opacity: 0.6;
  mix-blend-mode: multiply;
}

/* Halftone pattern */
.riso-halftone {
  background-image: radial-gradient(circle, currentColor 1px, transparent 1px);
  background-size: 4px 4px;
}
@keyframes risograph-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes risograph-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.risograph-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 107, 157, 0.08);
}

.risograph-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.risograph-animate-in {
  animation: risograph-fade-in 0.5s ease-out both;
}
```
