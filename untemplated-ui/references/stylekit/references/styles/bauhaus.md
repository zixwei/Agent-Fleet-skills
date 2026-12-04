<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/bauhaus
Markdown : https://www.stylekit.top/api/styles/bauhaus/md
Registry : https://www.stylekit.top/r/bauhaus.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Bauhaus (包豪斯风格)

> The design philosophy of the German Bauhaus school, emphasizing functionalism, geometric forms, and primary color usage -- a modernist classic where form follows function.

**Slug**: `bauhaus`
**Type**: visual
**Keywords**: Bauhaus, Bauhaus design, geometric shapes, primary colors, functionalism, form follows function, modernist design, red yellow blue, geometric poster, minimal geometric, German design

---

## Design Philosophy

Bauhaus is a design school founded in Germany in 1919, whose core principle "form follows function" profoundly influenced modern design.

Core principles:
- Functionalism: Design serves function, removing excess decoration
- Geometric forms: Pure use of circles, squares, and triangles
- Primary colors: Red, yellow, blue primaries + black and white
- Unity: The combination of art and craft
- Mechanical precision: Interactions operate like precision instruments, short and powerful

---

## Do's

- Use primary colors (red, yellow, blue) + black and white
- Apply basic geometric shapes (circle, square, triangle)
- Maintain clean functional design
- Use sans-serif fonts
- Emphasize grid and alignment
- Remove unnecessary decoration
- Use very short duration-150 or duration-200
- Color interactions are hard switches between primaries, no opacity gradients
- Use pseudo-elements for geometric color block slide-in/overlay animations
- Geometric decorative elements scale or rotate on hover

## Don'ts

- Do NOT use complex gradients
- Do NOT use decorative elements
- Do NOT use serif fonts
- Do NOT use complex non-primary color schemes
- Do NOT use soft slow duration-500+ transitions
- Do NOT use ease-in-out (use ease-out)
- Do NOT use border radii (rounded-lg etc.), only rounded-full for circles

---

## AI Rules

```
You are a Bauhaus design style frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using complex gradient effects
- Using decorative elements
- Using serif fonts
- Using complex non-primary color schemes
- Using soft slow ease-in-out or duration-500+
- Using border radii (rounded-lg, rounded-xl), only rounded-full for pure circles

## Must Follow

- Primary color scheme bg-red-600, bg-yellow-400, bg-blue-600
- Black and white base bg-black, bg-white, text-black
- Thick borders border-4 border-black
- Sans-serif fonts font-bold, font-black
- Uppercase letters uppercase
- Geometric shape decorations

## Animation & Interaction Rules

- Structural Shifts: Animations reveal "structure", using sharp displacement or large solid color overlays.
- Mechanical Precision: Transition times are short and powerful duration-150 or duration-200, using ease-out.
- Primary Color Swaps: Interactions flip between red(#ff0000), yellow(#ffcc00), blue(#0000ff), black, and white in high-contrast color inversions.
- Geometric Reveals: Use pseudo-elements (e.g., absolute inset-0 bg-yellow-400) that slide in like a rail from -translate-x-full to translate-x-0 on hover, covering the original color block.
- Geometric Animation: Geometric decorative elements scale-125 or rotate-45 on hover, expressing mechanical operation feel.

## Color Palette

Only use:
- Red: #ff0000, bg-red-600
- Yellow: #ffcc00, bg-yellow-400
- Blue: #0000ff, bg-blue-600
- Black: #000000, bg-black
- White: #ffffff, bg-white

## Geometric Elements

- Circle rounded-full
- Square (no border radii)
- Triangle (using border)
```

---

## Colors

- **Primary**: `#000000`
- **Secondary**: `#ffffff`
- **Accent**: `#ff0000`, `#ffcc00`, `#0000ff`, `#6c3b00`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-black`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-opacity duration-200`


- Hover Opacity: `hover:opacity-80`
- Active: `active:opacity-70`
- Focus: `focus:shadow-none`

### Typography
- Heading: `font-sans font-bold uppercase tracking-widest`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-24 lg:py-32`
- Container: `px-4 md:px-8 lg:px-16`
- Card: `p-6 md:p-8`
- Gap: `gap-2 md:gap-4` / `gap-4 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `font-serif`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-sm`
- `shadow`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-gradient-to-r`
- `bg-gradient-to-l`
- `bg-gradient-to-b`
- `bg-gradient-to-t`
- `border-dashed`
- `border-dotted`
- `italic`

---

## Components

### Button

包豪斯按钮，色块滑轨机制覆盖

```tsx
<button className="
  group relative px-8 py-4
  bg-red-600 text-white
  font-bold uppercase tracking-wider
  border-4 border-black
  overflow-hidden
  hover:text-black
  active:translate-y-1
  transition-all duration-150
">
  <span className="relative z-10">Action</span>
  <div className="absolute inset-0 bg-yellow-400 -translate-x-full group-hover:translate-x-0 transition-transform duration-200 ease-out" />
</button>
```

### Card

包豪斯卡片，几何装饰元素可动

```tsx
<div className="
  group relative p-8
  bg-white
  border-4 border-black
  hover:-translate-y-2
  hover:shadow-[8px_8px_0px_rgba(0,0,255,1)]
  transition-all duration-200 ease-out
">
  <div className="absolute -top-6 -left-6 w-12 h-12 bg-yellow-400 rounded-full border-4 border-black group-hover:scale-125 transition-transform duration-200" />
  <div className="absolute -bottom-4 -right-4 w-8 h-8 bg-blue-600 border-4 border-black group-hover:rotate-45 transition-transform duration-200" />
  <h3 className="text-2xl font-black text-black uppercase tracking-wider mb-4 group-hover:text-red-600 transition-colors duration-150">
    Form
  </h3>
  <p className="text-black font-bold">
    Follows function
  </p>
</div>
```

### Input

包豪斯风格输入框，聚焦时原色切换

```tsx
<input
  type="text"
  placeholder="Type here"
  className="
    w-full px-6 py-4
    bg-white
    border-4 border-black
    text-black font-medium placeholder-gray-400
    focus:border-red-600
    focus:outline-none
    transition-colors duration-150
  "
/>
```

---

## Component Recipes


### Button

Geometric button with primary colors, sharp edges and sans-serif typography

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Geometric card with strict primary color accents and no shadows

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, red, blue

### Input

Geometric input with sharp edges and functional Bauhaus aesthetics

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, filled

### Geometric Decorator

Decorative element with primary color geometric shapes following Bauhaus principles

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: circle, triangle, square

### Grid Module

Grid-based content module following Bauhaus grid principles

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, compact, wide

### Function Badge

Minimal badge following Bauhaus 'form follows function' principle

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: red, blue, yellow, black

---

## Example Prompts


### Design School Website

Modernist design school website

```
用 Bauhaus 风格创建一个设计学院官网，要求：
1. 配色：仅使用红黄蓝 + 黑白
2. 几何装饰：圆形、方形、三角形，悬停时 scale/rotate
3. 按钮使用色块滑轨覆盖机制（伪元素 translate 动画）
4. 字体：粗体无衬线 + 大写
5. 布局：网格对齐
6. 所有交互 duration-150 到 200，ease-out
7. 去除所有装饰性元素
```

### SaaS Landing Page

Generate a SaaS product landing page in Bauhaus style

```
Create a SaaS landing page using Bauhaus style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Bauhaus style

```
Create a portfolio showcase page using Bauhaus style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Bauhaus 全局样式 */

:root {
  --bauhaus-red: #ff0000;
  --bauhaus-yellow: #ffcc00;
  --bauhaus-blue: #0000ff;
  --bauhaus-black: #000000;
  --bauhaus-white: #ffffff;
}

/* 原色类 */
.bauhaus-red { background-color: var(--bauhaus-red); }
.bauhaus-yellow { background-color: var(--bauhaus-yellow); }
.bauhaus-blue { background-color: var(--bauhaus-blue); }

/* 几何形状 */
.bauhaus-circle {
  border-radius: 50%;
}

.bauhaus-triangle {
  width: 0;
  height: 0;
  border-left: 50px solid transparent;
  border-right: 50px solid transparent;
  border-bottom: 86px solid var(--bauhaus-red);
}

/* 色块滑轨覆盖 */
.bauhaus-slide-reveal {
  position: relative;
  overflow: hidden;
}

.bauhaus-slide-reveal::after {
  content: "";
  position: absolute;
  inset: 0;
  background: var(--bauhaus-yellow);
  transform: translateX(-100%);
  transition: transform 0.2s ease-out;
}

.bauhaus-slide-reveal:hover::after {
  transform: translateX(0);
}

/* 网格系统 */
.bauhaus-grid {
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  gap: 24px;
}
@keyframes bauhaus-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes bauhaus-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.bauhaus-gradient {
  background: linear-gradient(135deg, #000000, #ff0000);
}

.bauhaus-gradient-text {
  background: linear-gradient(135deg, #000000, #ff0000);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.bauhaus-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(0, 0, 0, 0.08);
}

.bauhaus-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.bauhaus-animate-in {
  animation: bauhaus-fade-in 0.5s ease-out both;
}
```
