<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/watercolor-art
Markdown : https://www.stylekit.top/api/styles/watercolor-art/md
Registry : https://www.stylekit.top/r/watercolor-art.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Watercolor Art (水彩艺术风)

> Authentic watercolor aesthetics with organic bleeding edges, pigment pooling effects, paper texture overlays, and botanical watercolor accents, creating a natural and organic visual experience reminiscent of hand-painted watercolors.

**Slug**: `watercolor-art`
**Type**: visual
**Keywords**: watercolor art, watercolor painting, paint bleed, pigment pooling, botanical watercolor, wet on wet, hand painted, organic edges, paper texture, watercolor illustration, artistic web design

---

## Design Philosophy

Watercolor Art style pursues the natural, organic aesthetics of real watercolor painting, emphasizing the flow, seepage, and pooling of pigment on wet paper.

Core principles:
- Organic edges: SVG feTurbulence + feDisplacementMap simulate authentic watercolor bleeding edges
- Pigment pooling: Colors concentrate and deepen at edges while center areas remain transparent and layered
- Paper texture: Warm handmade paper base with subtle fiber texture
- Botanical accents: Leaf and flower-shaped watercolor touches add a natural atmosphere
- Wet-on-wet technique: Colors naturally spread, merge, and create unexpected beauty on wet surfaces

---

## Do's

- Use ultra-soft shadows and extremely low opacity (0.08-0.18) borders
- Use paper texture overlay on backgrounds (feTurbulence grain overlay)
- Use radial-gradient on buttons to simulate pigment pooling from center to edges
- Use organic corners rounded-3xl and very faint borders on cards
- Use serif font (font-serif) with generous letter spacing
- Generous whitespace to let watercolor elements breathe
- Colors must always maintain transparency, avoid solid fills

## Don'ts

- No sharp corners (rounded-none/rounded-sm)
- No hard offset shadows (shadow-[Npx_Npx_0px])
- No thick borders (border-2 or above)
- No pure black backgrounds or highly saturated neon colors
- No monospace fonts (font-mono)
- No uppercase text (uppercase)

---

## AI Rules

```
You are a Watercolor Art design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Sharp edges (rounded-none, rounded-sm)
- Hard offset shadows (shadow-[Npx_Npx_0px])
- Thick borders (border-2 or higher)
- Neon or highly saturated colors
- Monospace fonts (font-mono)
- Uppercase text (uppercase)
- Pure black backgrounds (bg-black)

## Must Follow

- Warm paper background bg-[#faf6f0]
- Rose pink as primary color #d4a0a0
- Serif fonts font-serif with generous tracking
- Soft organic corners rounded-2xl (buttons) / rounded-3xl (cards)
- Ultra-soft shadows using rgba with low opacity (0.08-0.18)
- Delicate borders with 15-25% opacity
- Radial gradient backgrounds for watercolor wash effects
- Generous whitespace throughout

## Color Palette

Primary:
- Rose Wash: #d4a0a0
- Warm Paper: #faf6f0
- Cerulean: #7bb8d4
- Sage Green: #8cc5a8
- Lavender Bloom: #c3a0d4
- Ochre Gold: #e8c87a
- Text: #5a3e3e

## Unique Elements

- Paper grain texture overlay (feTurbulence SVG filter)
- Radial gradient buttons simulating pigment pooling
- Watercolor wash section backgrounds (multiple radial-gradients)
- Botanical watercolor accent decorations (leaf/flower shapes)
- Organic blob-like border-radius values

## Animation & Interaction Rules

- Pigment Bloom: Abandon hard 3D translate on hover. The core interaction simulates "watercolor bleeding." Use a large, soft, same-palette colored shadow that spreads outward on hover (e.g., `hover:shadow-[0_10px_40px_rgba(212,160,160,0.5)]`), like pigment dissolving on wet paper. Never use `hover:scale` or `hover:-translate-y`.
- Damp Paper Effect: On card hover, shift background opacity or tint slightly (e.g., `bg-[#faf6f0]/80` → `bg-[#faf6f0]/95`), simulating paper absorbing moisture.
- Liquid Slowness: Watercolor flows slowly. Enforce long transitions: `duration-500` or `duration-700` with `ease-in-out`.
- Soft Press: On `:active`, do not use aggressive scale-down. Add a subtle inset shadow (`active:shadow-[inset_0_2px_4px_rgba(90,62,62,0.1)]`) to simulate a brush pressing gently on damp paper surface.
```

---

## Colors

- **Primary**: `#d4a0a0`
- **Secondary**: `#faf6f0`
- **Accent**: `#7bb8d4`, `#8cc5a8`, `#c3a0d4`, `#e8c87a`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4a0a0]/15`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-[0_2px_12px_rgba(212,160,160,0.08)]`
- Medium: `shadow-[0_4px_20px_rgba(212,160,160,0.12)]`
- Large: `shadow-[0_8px_32px_rgba(212,160,160,0.18)]`
- Hover: `hover:shadow-[0_8px_32px_rgba(212,160,160,0.18)]`

### Interaction
- Transition: `transition-all duration-500 ease-in-out`

- Hover Scale: `hover:scale-[1.02]`
- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_0_3px_rgba(212,160,160,0.10)]`

### Typography
- Heading: `font-serif font-semibold tracking-wide`
- Body: `font-serif`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-16 md:py-24 lg:py-32`
- Container: `px-6 md:px-12 lg:px-16`
- Card: `p-6 md:p-8 lg:p-10`
- Gap: `gap-4 md:gap-5` / `gap-6 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `rounded-none`
- `rounded-sm`
- `shadow-[2px_2px_0px`
- `shadow-[3px_3px_0px`
- `shadow-[4px_4px_0px`
- `font-mono`
- `bg-black`
- `bg-[#0a0a1a]`
- `border-2`
- `border-4`
- `uppercase`

---

## Components

### Button

水彩颜料池化按钮，使用径向渐变模拟颜料从中心扩散的效果

```tsx
<button className="px-10 py-4 bg-[#d4a0a0] text-[#5a3e3e] font-serif font-medium tracking-widest rounded-3xl shadow-[0_4px_20px_rgba(212,160,160,0.3),inset_0_1px_0_rgba(255,255,255,0.2)] hover:bg-[#c99595] hover:shadow-[0_10px_40px_rgba(212,160,160,0.5),inset_0_1px_0_rgba(255,255,255,0.2)] active:scale-[0.98] active:shadow-[0_2px_10px_rgba(212,160,160,0.3),inset_0_2px_4px_rgba(90,62,62,0.1)] transition-all duration-500 ease-in-out">
  Wet-on-Wet
</button>
```

### Card

纸张质感卡片，有机圆角和水彩渗透边缘阴影

```tsx
<div className="group p-10 bg-[#faf6f0]/80 backdrop-blur-sm border border-[#d4a0a0]/20 rounded-[2rem] shadow-[0_4px_24px_rgba(212,160,160,0.15)] hover:bg-[#faf6f0]/95 hover:shadow-[0_15px_50px_rgba(212,160,160,0.25)] transition-all duration-700 ease-in-out cursor-default relative overflow-hidden">
  <div className="absolute -top-10 -right-10 w-32 h-32 bg-[#d4a0a0]/20 rounded-full blur-3xl group-hover:scale-150 group-hover:bg-[#d4a0a0]/30 transition-all duration-700 ease-in-out" />
  <h3 className="relative z-10 text-2xl font-serif font-semibold text-[#5a3e3e] mb-4 group-hover:text-[#8a5e5e] transition-colors duration-500">
    Color Bleed
  </h3>
  <p className="relative z-10 text-[#5a3e3e]/60 font-serif leading-relaxed text-lg">
    Pigments flow and merge on damp paper, avoiding sharp boundaries.
  </p>
</div>
```

### Input

水彩风格输入框，纸张纹理背景和柔和的渗透聚焦效果

```tsx
<input
  type="text"
  placeholder="Type softly..."
  className="
    w-full px-5 py-3.5
    bg-[#faf6f0]
    border border-[#d4a0a0]/20
    rounded-2xl
    text-[#5a3e3e] placeholder-[#d4a0a0]/35
    font-serif
    focus:border-[#d4a0a0]/35
    focus:shadow-[0_0_0_3px_rgba(212,160,160,0.10)]
    focus:outline-none
    transition-all duration-500
  "
/>
```

---

## Component Recipes


### Button

Pigment-fill button with radial gradient simulating watercolor pooling, soft blur shadows, and organic rounded corners

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline, sage

### Card

Paper-textured card with organic rounded corners, watercolor wash hover effect, and bleeding-edge shadows

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, rose, cerulean, sage

### Input

Delicate watercolor-style input with paper texture, organic corners, and soft watercolor wash focus state

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, cerulean, sage

### Wet Wash Panel

Panel with wet watercolor wash background and organic edges

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, warm, cool

### Splatter Badge

Badge with paint splatter shape and watercolor coloring

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: rose, sky, sage

### Bleed Divider

Divider with watercolor bleed/spread effect

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, warm, cool

---

## Example Prompts


### Watercolor Art Portfolio

Art portfolio with watercolor washes, botanical accents, and paper grain texture

```
Use Watercolor Art style to create a portfolio page:
1. Background: warm paper #faf6f0 with grain texture overlay
2. Title: elegant serif font with rose pink tones
3. Cards: organic rounded-3xl corners with ultra-soft shadows
4. Use radial-gradient washes as section backgrounds
5. Add botanical leaf/flower decorations at organic positions
6. Maintain generous whitespace and breathing room
7. Buttons use radial-gradient for pigment pooling effect
```

### SaaS Landing Page

Generate a SaaS product landing page in Watercolor Art style

```
Create a SaaS landing page using Watercolor Art style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Watercolor Art style

```
Create a portfolio showcase page using Watercolor Art style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Watercolor Art Global Styles */

:root {
  --wc-rose: #d4a0a0;
  --wc-paper: #faf6f0;
  --wc-cerulean: #7bb8d4;
  --wc-sage: #8cc5a8;
  --wc-lavender: #c3a0d4;
  --wc-ochre: #e8c87a;
  --wc-text: #5a3e3e;
}

/* Paper grain texture overlay */
.wc-paper::after {
  content: "";
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='paper'%3E%3CfeTurbulence baseFrequency='0.5' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23paper)' opacity='0.03'/%3E%3C/svg%3E");
  pointer-events: none;
}

/* Watercolor wash section background */
.wc-wash {
  position: relative;
  overflow: hidden;
}
.wc-wash::before {
  content: "";
  position: absolute;
  inset: -20%;
  background: radial-gradient(ellipse at 30% 50%, var(--wc-rose) 0%, transparent 60%),
              radial-gradient(ellipse at 70% 30%, var(--wc-cerulean) 0%, transparent 50%);
  opacity: 0.06;
  pointer-events: none;
}

/* Organic bleeding edge border radius */
.wc-bleed {
  border-radius: 40% 60% 50% 50% / 50% 40% 60% 50%;
}

/* Botanical accent decoration */
.wc-botanical::before {
  content: "";
  position: absolute;
  width: 40px;
  height: 40px;
  background: var(--wc-sage);
  opacity: 0.12;
  border-radius: 0 100% 0 100%;
  filter: blur(4px);
}
@keyframes watercolor-art-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes watercolor-art-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.watercolor-art-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(212, 160, 160, 0.08);
}

.watercolor-art-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.watercolor-art-animate-in {
  animation: watercolor-art-fade-in 0.5s ease-out both;
}
```
