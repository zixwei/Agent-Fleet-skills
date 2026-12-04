<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/watercolor-style
Markdown : https://www.stylekit.top/api/styles/watercolor-style/md
Registry : https://www.stylekit.top/r/watercolor-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Watercolor Style (水彩画风)

> A design style inspired by watercolor painting, featuring soft color gradients, blurred edge effects, paper texture backgrounds, and flowing color diffusion, conveying artistry and poetry.

**Slug**: `watercolor-style`
**Type**: visual
**Keywords**: watercolor, soft gradients, blurred edges, watercolor background, pastel wash, flowing colors, paper texture, artistic UI, poetic design, watercolor website

---

## Design Philosophy

Watercolor Style is a design style simulating watercolor painting effects, injecting artistic atmosphere and poetic feeling into interfaces through soft color gradients, blurred edges, and flowing color diffusion.

Core principles:
- Fluidity: Colors naturally permeate and diffuse like watercolors
- Soft edges: No hard boundary lines, everything transitions softly
- Paper texture: Underlying warm watercolor paper texture preserved
- Transparent layering: Watercolor's semi-transparent nature, colors layered upon each other

---

## Do's

- Use soft gradients bg-gradient-to-* to simulate watercolor permeation
- Use semi-transparent colors opacity or rgba to simulate watercolor transparency
- Use large border radii rounded-3xl or rounded-full to soften edges
- Use warm paper-colored background bg-[#faf8f5]
- Use soft shadows shadow-lg with low opacity
- Use serif fonts to add artistic feel

## Don'ts

- Do NOT use hard borders border-4 border-black
- Do NOT use hard-edge shadows shadow-[px_px_0_color]
- Do NOT use pure black backgrounds
- Do NOT use sharp corners rounded-none
- Do NOT use overly saturated or glaring colors

---

## AI Rules

```
You are a Watercolor Style design frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using hard borders border-4 border-black
- Using hard-edge shadows shadow-[px_px_0_color]
- Using pure black backgrounds bg-black
- Using sharp corners rounded-none
- Using overly saturated colors
- Using bold sans-serif uppercase text

## Must Follow

- Paper-colored background bg-[#faf8f5]
- Soft gradients bg-gradient-to-br using semi-transparent colors
- Large border radii rounded-3xl or rounded-full
- Soft shadows shadow-lg with low-opacity color
- Serif italic fonts font-serif italic
- Semi-transparent color overlay effects

## Color Palette

Primary:
- Blue-gray: #4a6fa5 (text and main elements)
- Paper: #faf8f5 (background)

Watercolor colors (used semi-transparently):
- Peach: #e8a87c
- Teal: #85cdca
- Rose: #c38d94
- Sand: #d4a373

## Special Effects

Watercolor wash: Using multiple radial-gradient overlays
Color diffusion: Using blur-3xl large color blocks
Soft edges: rounded-3xl + low-opacity borders
Paper texture: Warm-toned background + subtle texture

## Self-Check

After generating code, verify:
1. No hard borders or sharp corners
2. Using soft gradients and semi-transparent colors
3. Background is warm paper color
4. Text uses serif italic
5. Overall feel is like a watercolor painting

## Animation & Interaction Rules

- Pigment Bloom: On hover, instead of rigid float (translate-y), let same-hue colored shadow spread outward significantly (e.g., `hover:shadow-[0_10px_40px_rgba(74,111,165,0.35)]`), simulating watercolor pigment blooming on wet paper.
- Damp Paper: On card hover, background slightly brightens or deepens (e.g., from-[#e8a87c]/20 deepens to /30), simulating paper texture change after absorbing water.
- Liquid Slowness: Watercolor flow is slow, mandatory `duration-500` with `ease-in-out`, prohibit `duration-150` or `ease-linear` fast easing.
- Soft Press: On click `active:scale-[0.98]` with deepened inner shadow, simulating gentle press on damp paper surface, avoiding violent spring bounce-back.
```

---

## Colors

- **Primary**: `#4a6fa5`
- **Secondary**: `#faf8f5`
- **Accent**: `#e8a87c`, `#85cdca`, `#c38d94`, `#d4a373`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#4a6fa5]/20`
- Radius: `rounded-2xl md:rounded-3xl`

### Shadow
- Small: `shadow-[0_2px_10px_rgba(74,111,165,0.1)]`
- Medium: `shadow-[0_4px_20px_rgba(74,111,165,0.12)]`
- Large: `shadow-[0_8px_30px_rgba(74,111,165,0.15)]`
- Hover: `hover:shadow-[0_8px_30px_rgba(74,111,165,0.2)]`

### Interaction
- Transition: `transition-all duration-400 ease-out`

- Hover Scale: `hover:scale-[1.02]`

- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_4px_20px_rgba(74,111,165,0.15)]`

### Typography
- Heading: `font-serif font-light tracking-wide`
- Body: `font-sans font-light`
- Mono: `font-mono`
- Hero size: `text-3xl md:text-5xl lg:text-6xl`
- H1: `text-2xl md:text-4xl`
- H2: `text-xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-none`
- `border-black`
- `border-2`
- `border-4`
- `shadow-[2px_2px_0px`
- `shadow-[4px_4px_0px`
- `shadow-[8px_8px_0px`
- `font-black`
- `font-bold`
- `bg-black`
- `bg-[#1a1a1a]`
- `text-black`

---

## Components

### Button

水彩风格按钮，柔和渐变和模糊边缘

```tsx
<button className="px-8 py-4 bg-gradient-to-r from-[#4a6fa5]/80 to-[#85cdca]/80 rounded-full text-white font-serif shadow-lg shadow-[#4a6fa5]/20 hover:shadow-[0_10px_40px_rgba(74,111,165,0.35)] hover:from-[#4a6fa5]/90 hover:to-[#85cdca]/90 active:scale-[0.98] active:shadow-[0_2px_10px_rgba(74,111,165,0.2)] transition-all duration-500 ease-in-out">
  Explore
</button>
```

### Card

水彩画风格卡片

```tsx
<div className="group p-8 bg-gradient-to-br from-[#e8a87c]/20 via-white to-[#85cdca]/20 rounded-3xl shadow-lg shadow-[#4a6fa5]/10 border border-[#4a6fa5]/10 backdrop-blur-sm hover:from-[#e8a87c]/30 hover:to-[#85cdca]/30 hover:shadow-[0_12px_40px_rgba(74,111,165,0.18)] transition-all duration-500 ease-in-out relative overflow-hidden">
  <div className="absolute -top-8 -right-8 w-24 h-24 bg-[#85cdca]/30 rounded-full blur-2xl group-hover:scale-150 group-hover:bg-[#85cdca]/40 transition-all duration-700 ease-in-out" />
  <h3 className="relative z-10 text-xl font-serif text-[#4a6fa5] mb-3 group-hover:text-[#3a5f95] transition-colors duration-500">
    Watercolor Card
  </h3>
  <p className="relative z-10 text-[#6b7280] leading-relaxed">
    Colors flowing like water on paper
  </p>
</div>
```

### Input

水彩风格输入框

```tsx
<input
  type="text"
  placeholder="Write here..."
  className="
    w-full px-5 py-4
    bg-white/60
    border border-[#4a6fa5]/20
    rounded-2xl
    text-[#4a6fa5] placeholder-[#4a6fa5]/40
    font-serif
    focus:outline-none focus:border-[#4a6fa5]/40 focus:bg-white/80
    focus:shadow-lg focus:shadow-[#4a6fa5]/10
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Soft pastel button with gentle shadows, rounded edges and organic feel

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Soft watercolor card with pastel tones, gentle borders and diffused shadows

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, rose, sage

### Input

Delicate watercolor input with soft borders and translucent background

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, tinted

---

## Example Prompts


### Watercolor Gallery

Watercolor-style art gallery page

```
用 Watercolor Style 风格创建一个艺术画廊页面，要求：
1. 温暖的纸张色背景 #faf8f5
2. 柔和的水彩渐变色块作为装饰
3. 作品卡片使用半透明渐变背景
4. 衬线斜体字体标题
5. 大圆角和柔和阴影
6. 背景使用 blur 模糊色块模拟水彩晕染
```

### Watercolor Portfolio

Watercolor-style personal page

```
用 Watercolor Style 风格设计一个个人介绍页，要求：
1. 全屏背景使用多个水彩晕染色块
2. 文字浮在水彩色块之上
3. 导航使用柔和的半透明效果
4. 联系方式卡片使用水彩渐变背景
5. 整体色调温暖柔和，像一幅水彩画
```

### Portfolio Showcase

Generate a portfolio showcase in Watercolor Style style

```
Create a portfolio showcase page using Watercolor Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Watercolor Style 全局样式 */

:root {
  --wc-blue: #4a6fa5;
  --wc-paper: #faf8f5;
  --wc-peach: #e8a87c;
  --wc-teal: #85cdca;
  --wc-rose: #c38d94;
  --wc-sand: #d4a373;
}

/* 水彩纸张背景 */
.wc-paper {
  background-color: var(--wc-paper);
}

/* 水彩晕染效果 */
.wc-wash {
  background: radial-gradient(ellipse at 30% 50%, rgba(232, 168, 124, 0.15) 0%, transparent 60%),
              radial-gradient(ellipse at 70% 30%, rgba(133, 205, 202, 0.15) 0%, transparent 60%),
              radial-gradient(ellipse at 50% 80%, rgba(195, 141, 148, 0.1) 0%, transparent 60%);
}

/* 水彩边缘模糊 */
.wc-soft-edge {
  border-radius: 24px;
  box-shadow: 0 8px 30px rgba(74, 111, 165, 0.1);
}

/* 水彩文字 */
.wc-text {
  font-family: 'Georgia', 'Playfair Display', serif;
  font-style: italic;
  color: var(--wc-blue);
}

/* 水彩色块 */
.wc-swatch {
  border-radius: 50%;
  filter: blur(1px);
  opacity: 0.7;
}

/* 水彩卡片 */
.wc-card {
  background: linear-gradient(135deg, rgba(232, 168, 124, 0.15), white, rgba(133, 205, 202, 0.15));
  border-radius: 24px;
  border: 1px solid rgba(74, 111, 165, 0.1);
  box-shadow: 0 8px 30px rgba(74, 111, 165, 0.1);
}

/* 水彩分割线 */
.wc-divider {
  height: 2px;
  background: linear-gradient(to right, transparent, var(--wc-blue), transparent);
  opacity: 0.2;
}
@keyframes watercolor-style-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes watercolor-style-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.watercolor-style-card {
  position: relative;
  overflow: hidden;
}

.watercolor-style-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(74, 111, 165, 0.05), transparent);
  pointer-events: none;
}

.watercolor-style-card:hover::before {
  opacity: 1;
}

.watercolor-style-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(74, 111, 165, 0.08);
}

.watercolor-style-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.watercolor-style-animate-in {
  animation: watercolor-style-fade-in 0.5s ease-out both;
}
```
