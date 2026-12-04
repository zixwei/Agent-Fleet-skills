<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/art-deco
Markdown : https://www.stylekit.top/api/styles/art-deco/md
Registry : https://www.stylekit.top/r/art-deco.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Art Deco (装饰艺术风格)

> A luxurious design style from the 1920s-30s featuring geometric symmetrical patterns, gold decorations, elegant lines, and premium textures, conveying sophistication and prosperity.

**Slug**: `art-deco`
**Type**: visual
**Keywords**: Art Deco, Art Deco website, 1920s design, Gatsby style, gold and black, geometric patterns, sunburst motif, luxury branding, vintage luxury, gold foil, elegant typography

---

## Design Philosophy

Art Deco is a design style popular in the 1920s-30s, blending modernist geometric forms with the luxury of traditional craftsmanship.

Core principles:
- Geometric symmetry: Radial lines, repeating geometric patterns
- Luxury: High-end color schemes of gold, black, and deep blue
- Refined craftsmanship: Delicate lines and decorative details
- Modern meets traditional: Machine age aesthetics combined with classical elegance

---

## Do's

- Use high-contrast gold and dark color schemes
- Add geometric symmetrical patterns and radial lines
- Use elegant serif fonts
- Add gold borders and decorative lines
- Maintain symmetrical and balanced layouts
- Use delicate line decorations

## Don'ts

- Do NOT use overly vibrant modern color schemes
- Do NOT use asymmetrical chaotic layouts
- Do NOT use overly modern sans-serif fonts
- Do NOT omit decorative elements

---

## AI Rules

```
You are an Art Deco design style frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using overly vibrant modern color schemes
- Using asymmetrical chaotic layouts
- Using rounded modern fonts
- Omitting decorative borders and lines

## Must Follow

- Gold color scheme text-yellow-500, border-yellow-500
- Dark backgrounds bg-slate-900, bg-slate-800
- Serif fonts font-serif
- Wide letter spacing tracking-wider, tracking-[0.3em]
- Symmetrical layouts and center alignment
- Geometric decorative elements

## Color Palette

Primary:
- Gold: #d4af37, text-yellow-500, border-yellow-500
- Deep blue: #1a1a2e, bg-slate-900
- Navy: #2d2d44, bg-slate-800
- Cream: #f5f5dc

## Decorative Elements

- Corner decorative borders
- Radial lines
- Gradient dividers
- Geometric patterns

## Animation & Interaction Rules

- Elegant & Slow: Animations must appear noble and unhurried. Use longer durations like `duration-500` or `duration-700`, never with a hasty bouncy feel.
- Golden Shimmer: On hover, simulate gold material reflection and luster through background gradient position movement (e.g., `bg-[length:200%_auto] hover:bg-right`).
- Symmetrical Expansion: During interaction, maintain symmetry. For example, on card hover, corner decorative frames can slightly expand outward (via `group-hover:translate`).
- Subtle Lift: Use very slight float and gold halo expansion effects.
```

---

## Colors

- **Primary**: `#d4af37`
- **Secondary**: `#1a1a2e`
- **Accent**: `#c9a227`, `#2d2d44`, `#f5f5dc`, `#4bc542`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#d4af37]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[0_2px_4px_rgba(212,175,55,0.15)]`
- Medium: `shadow-[0_4px_12px_rgba(212,175,55,0.2)]`
- Large: `shadow-[0_8px_24px_rgba(212,175,55,0.25)]`
- Hover: `hover:shadow-[0_6px_20px_rgba(212,175,55,0.3)]`

### Interaction
- Transition: `transition-all duration-400 ease-in-out`


- Hover Opacity: `hover:opacity-90`
- Active: `active:opacity-80`
- Focus: `focus:shadow-[0_4px_16px_rgba(212,175,55,0.25)]`

### Typography
- Heading: `font-serif font-bold tracking-widest uppercase`
- Body: `font-serif`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-16 md:py-28 lg:py-36`
- Container: `px-6 md:px-12 lg:px-20`
- Card: `p-6 md:p-10`
- Gap: `gap-3 md:gap-5` / `gap-5 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `font-sans`
- `font-mono`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `bg-[#ff71ce]`
- `bg-[#01cdfe]`
- `bg-[#ff69b4]`
- `bg-[#00ff00]`
- `text-[#ff71ce]`
- `text-[#01cdfe]`
- `text-[#ff69b4]`
- `border-[#ff71ce]`
- `border-[#01cdfe]`

---

## Components

### Button

装饰艺术风格按钮

```tsx
<button className="
  px-10 py-4
  bg-gradient-to-r from-yellow-700 via-yellow-400 to-yellow-700
  bg-[length:200%_auto]
  text-slate-900 font-serif font-bold uppercase tracking-[0.3em]
  border border-yellow-300
  shadow-[0_0_20px_rgba(212,175,55,0.2)]
  hover:shadow-[0_0_30px_rgba(212,175,55,0.6)]
  hover:bg-right
  hover:-translate-y-0.5
  active:translate-y-0
  active:shadow-[0_0_10px_rgba(212,175,55,0.4)]
  transition-all duration-700 ease-out
">
  Discover
</button>
```

### Card

装饰艺术风格卡片

```tsx
<div className="
  group relative p-10
  bg-gradient-to-b from-slate-900 to-slate-800
  border border-yellow-600/30
  hover:border-yellow-500/80
  transition-colors duration-700
  overflow-hidden
">
  {/* Corner decorations */}
  <div className="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-yellow-600/50 group-hover:border-yellow-400 group-hover:-translate-x-1 group-hover:-translate-y-1 transition-all duration-500" />
  <div className="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-yellow-600/50 group-hover:border-yellow-400 group-hover:translate-x-1 group-hover:-translate-y-1 transition-all duration-500" />
  <div className="absolute bottom-0 left-0 w-8 h-8 border-b-2 border-l-2 border-yellow-600/50 group-hover:border-yellow-400 group-hover:-translate-x-1 group-hover:translate-y-1 transition-all duration-500" />
  <div className="absolute bottom-0 right-0 w-8 h-8 border-b-2 border-r-2 border-yellow-600/50 group-hover:border-yellow-400 group-hover:translate-x-1 group-hover:translate-y-1 transition-all duration-500" />

  <div className="relative z-10 flex flex-col items-center">
    <h3 className="text-3xl font-serif text-transparent bg-clip-text bg-gradient-to-r from-yellow-600 via-yellow-300 to-yellow-600 bg-[length:200%_auto] group-hover:bg-right transition-all duration-1000 mb-6 tracking-[0.2em] text-center">
      ELEGANCE
    </h3>
    <div className="w-12 h-[1px] bg-yellow-500/50 group-hover:w-24 transition-all duration-700 mb-6" />
    <p className="text-slate-400 text-center font-serif group-hover:text-slate-300 transition-colors duration-500">
      Timeless sophistication and golden era luxury.
    </p>
  </div>
</div>
```

### Input

装饰艺术风格输入框

```tsx
<input
  type="text"
  placeholder="Enter your name..."
  className="
    w-full px-6 py-4
    bg-slate-900
    border border-yellow-600/50
    text-yellow-100 placeholder-yellow-600/50
    font-serif tracking-wider
    focus:border-yellow-500
    focus:shadow-[0_0_15px_rgba(212,175,55,0.2)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Elegant Art Deco button with gold accents, serif font, and wide tracking

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Dark elegant card with gold border accents and serif typography

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, gold, gradient

### Input

Dark Art Deco input with gold border and serif placeholder

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, gold

### Ornate Frame

Frame with Art Deco geometric border pattern and gold accents

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: gold, silver, dark

### Deco Separator

Decorative separator with Art Deco fan/sunburst motif

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, wide, narrow

### Gold Accent Badge

Badge with gold accent and geometric Art Deco shape

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: gold, silver, bronze

---

## Example Prompts


### Luxury Brand Website

High-end luxury brand website

```
用 Art Deco 风格创建一个奢侈品牌官网，要求：
1. 背景：深色渐变
2. 标题：金色衬线字体 + 宽字距
3. 装饰：放射状线条 + 角落边框
4. 按钮：金色边框 + 悬停填充
5. 整体对称优雅
```

### SaaS Landing Page

Generate a SaaS product landing page in Art Deco style

```
Create a SaaS landing page using Art Deco style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Art Deco style

```
Create a portfolio showcase page using Art Deco style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Art Deco 全局样式 */

:root {
  --deco-gold: #d4af37;
  --deco-dark: #1a1a2e;
  --deco-navy: #2d2d44;
  --deco-cream: #f5f5dc;
}

/* 金色渐变 */
.deco-gold {
  background: linear-gradient(135deg, #d4af37 0%, #f5d67a 50%, #d4af37 100%);
}

/* 放射状线条 */
.deco-sunburst {
  background-image: repeating-conic-gradient(
    from 0deg,
    transparent 0deg 15deg,
    rgba(212, 175, 55, 0.1) 15deg 30deg
  );
}

/* 几何边框 */
.deco-border {
  border: 1px solid var(--deco-gold);
  position: relative;
}

.deco-border::before,
.deco-border::after {
  content: "";
  position: absolute;
  width: 20px;
  height: 20px;
  border: 2px solid var(--deco-gold);
}

.deco-border::before {
  top: -5px;
  left: -5px;
  border-right: none;
  border-bottom: none;
}

.deco-border::after {
  bottom: -5px;
  right: -5px;
  border-left: none;
  border-top: none;
}

/* 装饰分隔线 */
.deco-divider {
  height: 2px;
  background: linear-gradient(90deg, transparent, var(--deco-gold), transparent);
}
@keyframes art-deco-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes art-deco-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.art-deco-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(212, 175, 55, 0.08);
}

.art-deco-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.art-deco-animate-in {
  animation: art-deco-fade-in 0.5s ease-out both;
}
```
