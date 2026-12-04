<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/scandinavian
Markdown : https://www.stylekit.top/api/styles/scandinavian/md
Registry : https://www.stylekit.top/r/scandinavian.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Scandinavian Minimalism (北欧极简风)

> Warm minimalist design rooted in Scandinavian tradition, emphasizing natural materials, generous whitespace, wood tones, and Hygge living aesthetics for a serene, cozy visual experience.

**Slug**: `scandinavian`
**Type**: visual
**Keywords**: scandinavian design, nordic minimalism, hygge, scandi style, warm minimalism, natural wood tones, muted color palette, airy whitespace, danish design, cozy aesthetic, clean minimal ui

---

## Design Philosophy

Scandinavian Minimalism originates from the design traditions of Nordic countries such as Denmark, Sweden, Norway, and Finland.

Core principles:
- Less is more: every element has a reason to exist
- Connection to nature: using tones of natural materials like wood and linen
- Hygge spirit: creating a warm, comfortable, and happy atmosphere
- Beauty in function: a perfect balance of utility and aesthetics
- Worship of light: generous whitespace simulates Nordic natural light

---

## Do's

- Use warm gray-white backgrounds bg-[#f5f0eb]
- Choose natural wood tone colors text-[#a89279]
- Create breathing room with generous whitespace py-28 px-6
- Use delicate font weights font-extralight font-light
- Minimal borders and dividers border-[#d4cdc5]/40
- Smooth, slow transition animations transition-colors duration-500
- Interactions should focus on brightness and color temperature adjustments, simulating the warm touch of wool and wood
- Hover hints should use subtle border or background changes, avoiding strong shadows and obvious displacement
- Secondary text should slowly brighten on hover, enhancing typographic breathing rhythm

## Don'ts

- Do not use highly saturated vivid colors
- Do not use heavy borders and shadows
- Do not densely arrange elements -- maintain ample whitespace
- Do not use decorative fonts or oversized type
- Do not use bounce, spring, or fast scale animations
- Do not use strong press feedback (active state allows only subtle brightness changes)

---

## AI Rules

```
You are designing in Scandinavian Minimalism style.
- Use warm neutral tones: birch white #f5f0eb, charcoal #3d3d3d, wool gray #d4cdc5
- Accent with natural colors: pine green #5a7a6b, fjord blue #7ba0b8
- Font weights: extralight and light only
- Generous whitespace and breathing room
- Subtle borders and transitions
- No bright colors, no heavy shadows
- Lowercase text for a calm, approachable feel

Animation & Interaction Rules:
- Warm Texture: Animations should convey natural material touch, prioritizing brightness/color temperature adjustments over bouncing and scaling.
- Morning Fog: Transitions should use duration-700 + ease-in-out, revealing slowly like morning mist dissipating.
- Silent Elevation: Hover hints should prioritize subtle border and background changes, keeping shadows extremely light or omitted.
- No Impact: Active state should only provide slight brightness feedback, with no noticeable deformation.
```

---

## Colors

- **Primary**: `#3d3d3d`
- **Secondary**: `#f5f0eb`
- **Accent**: `#5a7a6b`, `#7ba0b8`, `#c9a88c`, `#607683`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4cdc5]/40`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-md`

### Interaction
- Transition: `transition-colors duration-500`



- Active: `active:scale-[0.98]`
- Focus: `focus:ring-2 focus:ring-[#5a7a6b]/30`

### Typography
- Heading: `font-light tracking-wide`
- Body: `font-light`
- Mono: `font-mono font-light`
- Hero size: `text-3xl md:text-5xl lg:text-7xl`
- H1: `text-2xl md:text-4xl`
- H2: `text-xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-20 md:py-28 lg:py-36`
- Container: `px-6 md:px-12 lg:px-20`
- Card: `p-6 md:p-8`
- Gap: `gap-4` / `gap-8` / `gap-12`

### Forbidden Classes
- `bg-black`
- `bg-gray-900`
- `bg-slate-900`
- `font-black`
- `font-extrabold`
- `font-bold`
- `border-4`
- `border-[3px]`
- `border-[4px]`
- `shadow-[4px_4px`
- `shadow-[8px_8px`
- `rounded-none`
- `rounded-3xl`
- `rounded-full`
- `text-5xl`
- `text-6xl`
- `text-7xl`
- `text-8xl`

---

## Components

### Button

北欧极简风按钮，含蓄优雅

```tsx
<button className="
  px-10 py-3.5
  bg-[#3d3d3d] text-[#f5f0eb]
  font-light text-sm tracking-wide
  rounded-sm
  hover:bg-[#5a7a6b]
  hover:brightness-95
  active:bg-[#4a6358]
  transition-all duration-700 ease-in-out
">
  explore
</button>
```

### Card

北欧极简风卡片，自然简约

```tsx
<div className="
  group p-10
  bg-white/60
  rounded-sm
  border border-[#d4cdc5]/30
  hover:border-[#d4cdc5]/80
  hover:bg-[#fcfaf8]
  transition-all duration-700 ease-in-out
">
  <h3 className="text-xl font-light text-[#3d3d3d] mb-4 tracking-wide group-hover:text-[#5a7a6b] transition-colors duration-700">
    Hygge Moment
  </h3>
  <p className="text-sm font-light text-[#a89279] leading-relaxed group-hover:text-[#8a7660] transition-colors duration-700">
    Embracing the quiet comfort of simple things with balanced light, texture, and breath.
  </p>
</div>
```

### Input

北欧极简风输入框，底部边框

```tsx
<input
  type="text"
  placeholder="Your name"
  className="
    w-full px-4 py-2.5
    bg-transparent
    border-b border-[#d4cdc5]
    text-[#3d3d3d]
    placeholder-[#d4cdc5]
    focus:outline-none focus:border-[#5a7a6b]
    transition-colors
  "
/>
```

---

## Component Recipes


### Button

Clean, warm button with natural tones, rounded corners and hygge comfort

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Warm beige card with soft borders, natural tones and minimalist hygge feel

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, white, sage

### Input

Clean input with warm background, soft border and natural feel

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, beige

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Scandinavian Minimalism style

```
Create a SaaS landing page using Scandinavian Minimalism style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Scandinavian Minimalism style

```
Create a portfolio showcase page using Scandinavian Minimalism style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Scandinavian Minimalism */
:root {
  --scandinavian-bg: #f5f0eb;
  --scandinavian-text: #3d3d3d;
  --scandinavian-muted: #a89279;
  --scandinavian-accent: #5a7a6b;
  --scandinavian-border: #d4cdc5;
}
@keyframes scandinavian-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes scandinavian-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.scandinavian-card {
  position: relative;
  overflow: hidden;
}

.scandinavian-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(61, 61, 61, 0.05), transparent);
  pointer-events: none;
}

.scandinavian-card:hover::before {
  opacity: 1;
}

.scandinavian-gradient {
  background: linear-gradient(135deg, #3d3d3d, #5a7a6b);
}

.scandinavian-gradient-text {
  background: linear-gradient(135deg, #3d3d3d, #5a7a6b);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.scandinavian-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(61, 61, 61, 0.08);
}

.scandinavian-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.scandinavian-animate-in {
  animation: scandinavian-fade-in 0.5s ease-out both;
}
```
