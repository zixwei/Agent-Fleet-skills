<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/cel-shading
Markdown : https://www.stylekit.top/api/styles/cel-shading/md
Registry : https://www.stylekit.top/r/cel-shading.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Cel Shading (赛璐璐动画风)

> A rendering style inspired by traditional cel animation, featuring bold black outlines, flat color fills, hard shadows without gradients, and vivid saturated colors full of cartoon and game energy.

**Slug**: `cel-shading`
**Type**: visual
**Keywords**: cel shading, toon shading, cartoon ui, bold outlines, flat shading, hard shadows, anime style, comic outline, game ui, saturated colors

---

## Design Philosophy

Cel Shading (Toon Shading) simulates the visual effect of traditional hand-drawn animation.

Core principles:
- Bold black outlines: all elements have distinct 3px black borders
- Flat color fills: using solid colors with no gradients
- Hard shadows: shadows are solid offsets, not blurred
- High saturation: vivid colors with strong contrast
- Game-like UI: buttons and cards feel lively like game menus
- Frame-skipping feel: interactions are extremely brief, simulating keyframes rather than smooth transitions

---

## Do's

- Use 3px bold black borders on all elements border-[3px] border-[#1a1a2e]
- Hard shadow effect shadow-[3px_3px_0_#1a1a2e]
- Use solid color fills, no gradients bg-[#e63946]
- Bold fonts font-black uppercase
- Click interaction: shadow shrinks + offset hover:translate-x-0.5
- High-saturation palette: red, blue, green, yellow
- Use extremely short duration-75 to simulate animation frame-skipping
- On active, apply scale-x-110 scale-y-90 for Squash & Stretch
- On hover, a white highlight diagonal stripe sweeps across the button

## Don'ts

- Do not use gradient colors (maintain flat color fills)
- Do not use blurred shadows shadow-lg
- Do not use thin borders border
- Do not use low-saturation or grayish tones
- Do not use smooth transitions above duration-300 (too soft)
- Do not use ease-in-out (cartoon physics uses linear or ease-in)

---

## AI Rules

```
You are designing in Cel Shading (Toon Shading) style.
- All elements MUST have 3px solid black borders: border-[3px] border-[#1a1a2e]
- Use hard offset shadows ONLY: shadow-[3px_3px_0_#1a1a2e] or shadow-[4px_4px_0_#1a1a2e]
- NO gradients, NO blur shadows, NO soft edges
- Flat saturated colors: #e63946, #4ea8de, #2ecc71, #f1c40f
- Text is always bold/black weight and uppercase
- Light background #fafaf5 with dark ink outlines
- Think "video game menu" or "cartoon UI"

Animation & Interaction Rules:
- Anime Physics: Use extremely short transitions (duration-75) to simulate 2D animation keyframes. Avoid silky smooth easing.
- Squash & Stretch: On :active, use cartoon physics -- active:scale-x-110 active:scale-y-90 -- combined with translate toward click direction.
- Zero-Blur Impact: On :active, hard shadow must instantly snap to zero (active:shadow-none), creating a strong physical "hit" sensation.
- Toon Highlight: On hover, a white diagonal stripe (bg-white/30 -skew-x-12) sweeps across the button via translate-x from off-screen to [200%], simulating cel shading's hard specular highlight.
- Hover Lift: Elements can hover:-translate-y-1 with expanded shadow to "charge up" before clicking.
```

---

## Colors

- **Primary**: `#1a1a2e`
- **Secondary**: `#fafaf5`
- **Accent**: `#e63946`, `#4ea8de`, `#2ecc71`, `#f1c40f`

---

## Design Tokens

### Border
- Width: `border-[3px]`
- Color: `border-[#1a1a2e]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[2px_2px_0_#1a1a2e]`
- Medium: `shadow-[3px_3px_0_#1a1a2e]`
- Large: `shadow-[4px_4px_0_#1a1a2e]`
- Hover: `hover:shadow-[1px_1px_0_#1a1a2e]`

### Interaction
- Transition: `transition-all duration-150`
- Hover Translate: `hover:translate-x-0.5 hover:translate-y-0.5`


- Active: `active:translate-x-1 active:translate-y-1 active:shadow-none`
- Focus: `focus:shadow-[3px_3px_0_#1a1a2e]`

### Typography
- Heading: `font-black uppercase tracking-tight`
- Body: `font-bold`
- Mono: `font-mono font-bold`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-20`
- Container: `px-4 md:px-8`
- Card: `p-6`
- Gap: `gap-3` / `gap-6` / `gap-8`

### Forbidden Classes
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `bg-gradient-to-br`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `border`
- `border-[1px]`
- `font-light`
- `font-extralight`
- `font-thin`
- `opacity-50`
- `opacity-30`

---

## Components

### Button

赛璐璐按钮，抽帧感 + Squash & Stretch + 高光扫过

```tsx
<button className="
  group relative px-6 py-3
  bg-[#e63946] text-white
  font-black uppercase text-sm
  border-[3px] border-[#1a1a2e]
  shadow-[4px_4px_0_#1a1a2e]
  hover:bg-[#ff4d5a]
  hover:-translate-y-1
  hover:shadow-[6px_6px_0_#1a1a2e]
  active:scale-x-110 active:scale-y-90
  active:translate-x-1 active:translate-y-2
  active:shadow-none
  transition-all duration-75
  overflow-hidden
">
  <div className="absolute inset-0 w-8 bg-white/30 -skew-x-12 -translate-x-12 group-hover:translate-x-[200%] transition-transform duration-300 ease-linear" />
  <span className="relative z-10 block group-active:translate-y-0.5 transition-transform duration-75">Attack!</span>
</button>
```

### Card

赛璐璐风卡片，悬停时阴影扩大

```tsx
<div className="
  p-6 bg-white
  border-[3px] border-[#1a1a2e]
  shadow-[4px_4px_0_#1a1a2e]
  hover:shadow-[6px_6px_0_#1a1a2e]
  hover:-translate-x-0.5 hover:-translate-y-0.5
  transition-all duration-75
">
  <h3 className="text-xl font-black text-[#1a1a2e] uppercase mb-2">Title</h3>
  <p className="font-bold text-[#1a1a2e]/60">Content</p>
</div>
```

### Input

赛璐璐风输入框，粗边框，聚焦时原色切换

```tsx
<input
  type="text"
  placeholder="Enter..."
  className="
    w-full px-4 py-2.5
    bg-[#fafaf5]
    border-[3px] border-[#1a1a2e]
    text-[#1a1a2e] font-bold
    placeholder-[#1a1a2e]/30
    focus:outline-none focus:border-[#e63946]
    focus:shadow-[3px_3px_0_#e63946]
    transition-all duration-75
  "
/>
```

---

## Component Recipes


### Button

Cartoon-style button with bold outlines, bright fills and comic book energy

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Cartoon panel card with thick outlines, flat colors and cel-shaded depth

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, red, blue

### Input

Cartoon-outlined input with bold border, bright focus and cel-shaded style

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, red

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Cel Shading style

```
Create a SaaS landing page using Cel Shading style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Cel Shading style

```
Create a portfolio showcase page using Cel Shading style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Cel Shading */
:root {
  --cel-bg: #fafaf5;
  --cel-ink: #1a1a2e;
  --cel-red: #e63946;
  --cel-blue: #4ea8de;
  --cel-green: #2ecc71;
  --cel-yellow: #f1c40f;
  --cel-purple: #9b59b6;
}

/* 高光扫过动画 */
.cel-shine {
  position: relative;
  overflow: hidden;
}

.cel-shine::after {
  content: '';
  position: absolute;
  top: 0;
  left: -2rem;
  width: 2rem;
  height: 100%;
  background: rgba(255, 255, 255, 0.3);
  transform: skewX(-12deg);
  transition: transform 0.3s linear;
}

.cel-shine:hover::after {
  transform: skewX(-12deg) translateX(400%);
}

/* 硬击动画 */
.cel-impact:active {
  transform: scaleX(1.1) scaleY(0.9) translate(2px, 4px);
  box-shadow: none !important;
  transition-duration: 75ms;
}
@keyframes cel-shading-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes cel-shading-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.cel-shading-gradient {
  background: linear-gradient(135deg, #1a1a2e, #e63946);
}

.cel-shading-gradient-text {
  background: linear-gradient(135deg, #1a1a2e, #e63946);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.cel-shading-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(26, 26, 46, 0.08);
}

.cel-shading-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.cel-shading-animate-in {
  animation: cel-shading-fade-in 0.5s ease-out both;
}
```
