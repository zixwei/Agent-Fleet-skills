<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/art-nouveau
Markdown : https://www.stylekit.top/api/styles/art-nouveau/md
Registry : https://www.stylekit.top/r/art-nouveau.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Art Nouveau (新艺术运动风)

> Organic curve aesthetics from the late 19th century, characterized by flowing vine patterns, natural floral elements, Mucha-style poster decorations, and elegant serif typography -- conveying the harmony of nature and art.

**Slug**: `art-nouveau`
**Type**: visual
**Keywords**: Art Nouveau, Art Nouveau website, Mucha style, organic curves, floral ornament, vine patterns, whiplash line, vintage poster, decorative border, botanical illustration, ornamental design

---

## Design Philosophy

Art Nouveau is an international art movement from the late 19th to early 20th century, drawing inspiration from organic forms in nature and pushing decorative art to its zenith.

Core principles:
- Organic curves: Flowing lines inspired by plants and flowers
- Unity with nature: Harmonious fusion of art and nature
- Holistic design: A unified aesthetic from architecture to furniture to posters
- Beauty of ornamentation: Exquisite decorative patterns endow functional objects with artistic value
- Growth rhythm: Interactions should be slow, soft, and organic like plant growth

---

## Do's

- Use organic curves and flowing lines
- Use deep green, gold, and ivory white as primary colors
- Add vine, floral, and other natural decorative elements
- Use serif or decorative fonts
- Maintain an elegant and refined overall quality
- Rounded corners and soft transitions
- Use duration-500 or duration-700 with ease-in-out for natural rhythm
- Soft glow expansion on hover (shadow grows larger and softer)
- Decorative elements slightly scale up or rotate on hover, like flowers blooming

## Don'ts

- Do not use rigid right angles and geometric shapes
- Do not use neon or high-saturation modern colors
- Do not use rough undecorated design
- Do not use modern sans-serif fonts for headings
- Do not use short abrupt duration-150 or duration-200
- Do not use hard-edge shadows (shadow-[Xpx_Ypx_0])

---

## AI Rules

```
You are an Art Nouveau design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Rigid right angles and sharp geometric shapes
- Neon or high-saturation modern colors
- Sans-serif fonts for headings
- Dark/black backgrounds
- Short duration-150 or duration-200
- Hard-edge shadows (shadow-[Xpx_Ypx_0px_color])

## Must Follow

- Use organic curves and rounded corners rounded-full, rounded-3xl
- Deep green #2d5016 as primary, gold #c9a227 as accent
- Ivory white #f5f0e1 as background
- Use font-serif serif fonts
- Add soft shadows and glow effects

## Animation & Interaction Rules

- Organic Flow: Animations must flow naturally like plant growth. Use duration-500 or duration-700 with smooth ease-in-out.
- Soft Glow: Hover glow should expand softly outward (shadow grows from small to large, shallow to deep), avoiding rigid displacement.
- Decorative Flourishes: Decorative elements produce slight scaling or rotation on hover (scale(1.1) rotate(5deg)), like flowers blooming.
- Radial Highlight: Cards produce corner glow via radial-gradient pseudo-element on hover (opacity 0 -> 100).
- Gentle Float: Cards float slightly upward on hover -translate-y-1, paired with shadow expansion.

## Color Palette

Primary:
- Deep Green: #2d5016
- Gold: #c9a227
- Ivory White: #f5f0e1
- Wisteria: #8b6db5

## Special Elements

- Organic curve SVG decorations
- Vine and floral patterns
- Gold borders and glow
- Elegant gradient transitions
```

---

## Colors

- **Primary**: `#2d5016`
- **Secondary**: `#f5f0e1`
- **Accent**: `#c9a227`, `#8b6db5`, `#4a7c3f`, `#4bc542`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#c9a227]/60`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-lg`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`
- Hover Translate: `hover:-translate-y-1`
- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_12px_rgba(201,162,39,0.3)]`

### Typography
- Heading: `font-serif tracking-wide`
- Body: `font-serif`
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
- `rounded-none`
- `bg-black`
- `bg-gray-900`
- `bg-[#0a0a1a]`
- `text-[#ff00ff]`
- `text-[#00ffff]`
- `shadow-[0_0_16px_rgba(255,0,255`
- `border-[#ff00ff]`
- `border-[#00ffff]`
- `uppercase`
- `font-bold tracking-widest`

---

## Components

### Button

新艺术风格按钮，悬停时有光晕膨胀和色彩切换

```tsx
<button className="
  group px-8 py-4
  bg-[#2d5016] text-[#f5f0e1]
  border border-[#c9a227]
  rounded-full font-serif tracking-wide
  shadow-[0_4px_15px_rgba(45,80,22,0.2)]
  hover:bg-[#c9a227] hover:text-[#2d5016]
  hover:shadow-[0_8px_25px_rgba(201,162,39,0.4)]
  active:scale-[0.98]
  transition-all duration-500 ease-in-out
">
  <span className="flex items-center gap-2">
    Explore <span className="inline-block group-hover:translate-x-1 transition-transform duration-500">&rarr;</span>
  </span>
</button>
```

### Card

新艺术风格卡片，悬停时有光晕扩散和微浮动

```tsx
<div className="
  group p-8
  bg-[#f5f0e1]
  border border-[#c9a227]/40
  rounded-3xl
  shadow-[0_4px_20px_rgba(139,109,181,0.05)]
  hover:border-[#c9a227]
  hover:shadow-[0_12px_30px_rgba(139,109,181,0.15)]
  hover:-translate-y-1
  transition-all duration-700 ease-in-out
  relative overflow-hidden
">
  <div className="absolute top-0 right-0 w-32 h-32 bg-[radial-gradient(circle_at_top_right,rgba(201,162,39,0.15),transparent)] opacity-0 group-hover:opacity-100 transition-opacity duration-700" />
  <h3 className="text-2xl font-serif text-[#2d5016] mb-3 group-hover:text-[#c9a227] transition-colors duration-500">
    Nature's Beauty
  </h3>
  <p className="text-[#2d5016]/70 font-serif group-hover:text-[#2d5016]/90 transition-colors duration-500">
    Where art meets organic form in elegant harmony.
  </p>
</div>
```

### Input

新艺术风格输入框，聚焦时金色光晕

```tsx
<input
  type="text"
  placeholder="Enter text..."
  className="
    w-full px-6 py-4
    bg-[#f5f0e1]
    border border-[#c9a227]/40
    rounded-full
    text-[#2d5016] placeholder-[#8b6db5]/50
    focus:border-[#c9a227]
    focus:shadow-[0_0_20px_rgba(201,162,39,0.25)]
    focus:outline-none
    transition-all duration-500 ease-in-out
    font-serif
  "
/>
```

---

## Component Recipes


### Button

Organic curved button with flowing vine-like borders and Art Nouveau poster aesthetic

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Elegant card with organic vine borders and Mucha-inspired decorative elements

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, gold, vine

### Input

Elegant input with organic Art Nouveau styling and golden accents

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, wisteria

---

## Example Prompts


### Floral Exhibition Page

Floral exhibition showcase in Art Nouveau style

```
用 Art Nouveau 风格创建一个花卉展览页面，要求：
1. 背景：象牙白渐变 + 有机曲线装饰
2. 标题：衬线字体，深绿色
3. 卡片：金色边框，圆润边角，hover 时光晕扩散 + 微浮动
4. 添加藤蔓和花卉 SVG 装饰元素
5. 所有交互 duration-500 以上，ease-in-out
6. 整体优雅精致的自然美学
```

### SaaS Landing Page

Generate a SaaS product landing page in Art Nouveau style

```
Create a SaaS landing page using Art Nouveau style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Art Nouveau style

```
Create a portfolio showcase page using Art Nouveau style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Art Nouveau 全局样式 */

:root {
  --an-green: #2d5016;
  --an-gold: #c9a227;
  --an-ivory: #f5f0e1;
  --an-wisteria: #8b6db5;
}

/* 有机曲线装饰 */
.an-vine-border {
  border-image: linear-gradient(
    135deg,
    var(--an-gold) 0%,
    var(--an-green) 50%,
    var(--an-gold) 100%
  ) 1;
}

/* 金色发光效果 */
.an-gold-glow {
  box-shadow: 0 0 20px rgba(201, 162, 39, 0.3);
  transition: box-shadow 0.7s ease-in-out;
}

.an-gold-glow:hover {
  box-shadow: 0 0 35px rgba(201, 162, 39, 0.5);
}

/* 花卉背景纹理 */
.an-floral-bg {
  background-image: radial-gradient(
    circle at 20% 80%,
    rgba(139, 109, 181, 0.1) 0%,
    transparent 50%
  ),
  radial-gradient(
    circle at 80% 20%,
    rgba(201, 162, 39, 0.1) 0%,
    transparent 50%
  );
}

/* 装饰元素绽放动画 */
.an-bloom {
  transition: transform 0.7s ease-in-out, opacity 0.7s ease-in-out;
}

.an-bloom:hover {
  transform: scale(1.1) rotate(5deg);
}

/* 衬线标题 */
.an-heading {
  font-family: Georgia, "Times New Roman", serif;
  letter-spacing: 0.05em;
}
@keyframes art-nouveau-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes art-nouveau-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.art-nouveau-card {
  position: relative;
  overflow: hidden;
}

.art-nouveau-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(45, 80, 22, 0.05), transparent);
  pointer-events: none;
}

.art-nouveau-card:hover::before {
  opacity: 1;
}

.art-nouveau-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(45, 80, 22, 0.08);
}

.art-nouveau-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.art-nouveau-animate-in {
  animation: art-nouveau-fade-in 0.5s ease-out both;
}
```
