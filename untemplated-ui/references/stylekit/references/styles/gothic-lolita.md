<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/gothic-lolita
Markdown : https://www.stylekit.top/api/styles/gothic-lolita/md
Registry : https://www.stylekit.top/r/gothic-lolita.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Gothic Lolita (哥特萝莉风)

> Victorian lace, black ribbons, crosses and roses in dark elegance -- a dark romantic aesthetic blending Gothic architectural ornamentation with Lolita's exquisite details.

**Slug**: `gothic-lolita`
**Type**: visual
**Keywords**: gothic lolita, lolita fashion, Victorian lace, Harajuku fashion, dark elegance, ornate frame, rose motif, vintage doll aesthetic, dark feminine design, gothic romance

---

## Design Philosophy

Gothic Lolita is a visual style blending Victorian-era and Gothic aesthetics, originating from Japanese street fashion.

Core principles:
- Dark elegance: Black as the main tone, accented with deep purple and blood red
- Exquisite details: Lace trim, ribbon bows, cross decorations
- Victorian charm: Elaborate serif fonts, symmetrical decorative patterns
- Romantic darkness: Roses, candelabras, Gothic arches, and other elements

---

## Do's

- Use black and dark colors as main background
- Accent with deep purple #4a1a4a and blood red #8b1a2a
- Use decorative serif fonts
- Add lace trim, ribbon, and other decorative elements
- Use Gothic symmetrical patterns or cross motifs
- Maintain an exquisite and elegant overall atmosphere

## Don'ts

- Do not use bright vivid colors
- Do not use cute cartoon-style elements
- Do not use modern minimalist design
- Do not use overly rounded shapes

---

## AI Rules

```
You are a Gothic Lolita design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Bright vivid colors
- Cute cartoon style
- Modern minimalist design
- Overly large rounded shapes
- Emoji

## Must Follow

- Black dark backgrounds bg-[#0a0a0a], bg-[#1a0a1a]
- Deep purple accents border-[#4a1a4a], text-[#4a1a4a]
- Blood red emphasis border-[#8b1a2a], text-[#8b1a2a]
- Silver white text text-[#e5e5e5]
- Serif fonts font-serif
- Intricate border decorations

## Color Palette

Primary:
- Black: #0a0a0a
- Deep Purple: #4a1a4a
- Blood Red: #8b1a2a
- Silver White: #e5e5e5

## Special Elements

- Lace trim patterns
- Cross decorations
- Rose patterns
- Symmetrical decorative motifs
- Gothic arches

## Animation & Interaction Rules

- Velvet Depth: Hover focuses on slow expansion of deep purple/blood red shadows, conveying velvet texture -- avoid frivolous bouncing.
- Lace Elegance: Interaction duration should be duration-500 to 700, using ease-in-out to maintain refinement and restraint.
- Corset Press: Active uses slight constriction (scale-[0.98]) with enhanced inner shadow, simulating corset-like damped feedback.
- Silver Whisper: Borders and text may slowly reveal silver-white shimmer on hover, enhancing dark luxurious layering.
```

---

## Colors

- **Primary**: `#4a1a4a`
- **Secondary**: `#8b1a2a`
- **Accent**: `#e5e5e5`, `#1a1a1a`, `#6b2d5b`, `#e5e5e5`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#4a1a4a]/50`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[0_2px_6px_rgba(74,26,74,0.3)] md:shadow-[0_2px_8px_rgba(74,26,74,0.3)]`
- Medium: `shadow-[0_4px_12px_rgba(74,26,74,0.4)] md:shadow-[0_4px_16px_rgba(74,26,74,0.4)]`
- Large: `shadow-[0_8px_20px_rgba(139,26,42,0.4)] md:shadow-[0_8px_28px_rgba(139,26,42,0.4)]`
- Hover: `hover:shadow-[0_8px_24px_rgba(139,26,42,0.5)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-[1.02]`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_12px_rgba(139,26,42,0.4)]`

### Typography
- Heading: `font-serif tracking-wide`
- Body: `font-serif`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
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
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `text-black`
- `bg-pink-`
- `bg-yellow-`
- `bg-green-`
- `bg-blue-`
- `text-pink-`
- `text-yellow-`
- `text-green-`
- `shadow-[0_0_`
- `neon`

---

## Components

### Button

哥特萝莉风格按钮

```tsx
<button className="
  px-8 py-4
  bg-[#0a0a0a]
  border border-[#4a1a4a]
  text-[#e5e5e5] font-serif tracking-[0.2em]
  shadow-[inset_0_0_10px_rgba(74,26,74,0.3)]
  hover:bg-[#1a0a1a]
  hover:border-[#8b1a2a]
  hover:text-white
  hover:shadow-[0_8px_24px_rgba(139,26,42,0.35),inset_0_0_12px_rgba(139,26,42,0.2)]
  active:scale-[0.98]
  active:shadow-[inset_0_0_24px_rgba(0,0,0,0.8)]
  transition-all duration-500 ease-in-out
">
  Unlock Secret
</button>
```

### Card

哥特萝莉风格卡片

```tsx
<div className="
  group
  p-8
  bg-gradient-to-b from-[#1a0a1a] to-[#0a0a0a]
  border border-[#4a1a4a]/50
  shadow-[0_4px_16px_rgba(74,26,74,0.35)]
  hover:border-[#8b1a2a]/70
  hover:shadow-[0_10px_30px_rgba(139,26,42,0.25)]
  transition-all duration-700 ease-in-out
  relative overflow-hidden
">
  <div className="absolute top-4 left-4 w-6 h-6 border-l border-t border-[#e5e5e5]/20 transition-colors duration-500 group-hover:border-[#e5e5e5]/60" />
  <div className="absolute top-4 right-4 w-6 h-6 border-r border-t border-[#e5e5e5]/20 transition-colors duration-500 group-hover:border-[#e5e5e5]/60" />

  <div className="mb-6 flex justify-center opacity-40 group-hover:opacity-100 transition-opacity duration-500">
    <div className="h-6 w-px bg-[#e5e5e5]/70 relative">
      <div className="absolute left-[-8px] top-1/2 h-px w-4 -translate-y-1/2 bg-[#e5e5e5]/70" />
    </div>
  </div>

  <h3 className="text-2xl font-serif text-[#e5e5e5] mb-3 tracking-widest text-center group-hover:drop-shadow-[0_0_8px_rgba(229,229,229,0.25)] transition-all duration-500">
    Dark Elegance
  </h3>
  <p className="text-[#e5e5e5]/60 font-serif text-center group-hover:text-[#e5e5e5]/85 transition-colors duration-500">
    A whisper of lace and shadow, wrapped in velvet moonlight.
  </p>
</div>
```

### Input

哥特萝莉风格输入框

```tsx
<input
  type="text"
  placeholder="Enter text..."
  className="
    w-full px-6 py-4
    bg-[#0a0a0a]/80
    border border-[#4a1a4a]/50
    text-[#e5e5e5] placeholder-[#4a1a4a]/60
    font-serif
    focus:border-[#8b1a2a]
    focus:shadow-[0_0_12px_rgba(139,26,42,0.4)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Dark Victorian button with lace-inspired borders, ornate serif text and elegant hover effects

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Dark Victorian card with ornate lace-like borders and deep purple accents

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, rose, silver

### Input

Dark elegant input with ornate border styling and Victorian aesthetic

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, rose

### Lace Panel

Decorative panel with lace-like border pattern and corner rose ornaments

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, rose

### Ribbon Badge

Elegant ribbon-shaped badge with Victorian styling

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, rose, silver

### Rosette Badge

Circular rosette badge with scalloped edges

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

### Rosary Progress

Progress indicator styled as a string of rosary beads

**Parameters**:
- `steps` (select): Steps [default: 5]

**Variants**: default

### Lace Divider

Decorative horizontal divider with lace pattern

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, rose

### Ornate Dropdown

Victorian-styled dropdown menu with decorative borders

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

---

## Example Prompts


### Dark Elegant Landing Page

Victorian gothic style brand landing page

```
用 Gothic Lolita 风格创建一个暗色优雅的落地页，要求：
1. 背景：黑色深色渐变
2. 标题：装饰性衬线字体，银白色
3. 装饰：蕾丝花边边框和十字架图案
4. 按钮：深紫配血红边框
5. 整体暗色浪漫氛围
```

### SaaS Landing Page

Generate a SaaS product landing page in Gothic Lolita style

```
Create a SaaS landing page using Gothic Lolita style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Gothic Lolita style

```
Create a portfolio showcase page using Gothic Lolita style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Gothic Lolita 全局样式 */

:root {
  --gl-black: #0a0a0a;
  --gl-purple: #4a1a4a;
  --gl-red: #8b1a2a;
  --gl-silver: #e5e5e5;
}

/* 蕾丝花边装饰 */
.gl-lace-border {
  border-image: repeating-linear-gradient(
    90deg,
    var(--gl-purple) 0px,
    var(--gl-purple) 4px,
    transparent 4px,
    transparent 8px
  ) 1;
}

/* 哥特十字架装饰 */
.gl-cross::before {
  content: "+";
  font-size: 1.2em;
  color: var(--gl-red);
  margin-right: 0.5em;
}

/* 玫瑰阴影 */
.gl-rose-shadow {
  box-shadow:
    0 4px 16px rgba(139, 26, 42, 0.3),
    inset 0 1px 0 rgba(229, 229, 229, 0.1);
}

/* 暗色渐变 */
.gl-dark-gradient {
  background: linear-gradient(
    to bottom,
    #0a0a0a 0%,
    #1a0a1a 50%,
    #0a0a0a 100%
  );
}
@keyframes gothic-lolita-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes gothic-lolita-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.gothic-lolita-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(74, 26, 74, 0.08);
}

.gothic-lolita-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.gothic-lolita-animate-in {
  animation: gothic-lolita-fade-in 0.5s ease-out both;
}

.gothic-lolita-focus { outline: 2px solid var(--gothic-lolita-primary, currentColor); outline-offset: 2px; }

/* Responsive utilities */
@media (prefers-reduced-motion: reduce) {
  .gothic-lolita-animate-in {
    animation: none;
  }
}

@media (min-width: 768px) {
  .gothic-lolita-card {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }
}

/* Print styles */
@media print {
  .gothic-lolita-gradient,
  .gothic-lolita-frosted {
    background: none;
    backdrop-filter: none;
  }
}
```
