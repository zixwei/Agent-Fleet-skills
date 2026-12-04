<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/cubism
Markdown : https://www.stylekit.top/api/styles/cubism/md
Registry : https://www.stylekit.top/r/cubism.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Cubism (立体主义)

> The Cubism movement of Picasso and Braque, featuring geometric fragmented compositions, multi-perspective overlays, angular shapes, and subdued earth-tone palettes.

**Slug**: `cubism`
**Type**: visual
**Keywords**: cubism, cubist design, Picasso, geometric fragments, abstract art, angular shapes, multi-perspective, avant-garde, earth tones, collage layout, art movement

---

## Design Philosophy

Cubism is one of the most revolutionary art movements of the 20th century, pioneered by Picasso and Braque around 1907. It completely broke with the single-point perspective tradition since the Renaissance, redefining visual expression through geometric fragments and multi-perspective overlays.

Core concepts:
- Geometric fragmentation: Decomposing objects into basic geometric shapes -- triangles, rectangles, irregular polygons
- Multi-perspective overlay: Presenting multiple angles of an object in the same composition, breaking the limitation of a single viewpoint
- Earth-tone palette: Subdued browns, ochres, and steel blues, originating from the restrained color use of the Analytical Cubism period
- Angular tension: Creating visual tension through sharp edges and asymmetric compositions

In digital design, Cubism style is suitable for art galleries, creative agencies, cultural events, and high-end brands. It conveys intellectualism, avant-garde thinking, and a spirit of challenging tradition.

When designing, focus on the layering and interweaving of geometric elements, suggesting depth through planes at different angles rather than using traditional perspective or shadows. Colors are restrained but compositions are bold -- this is the core paradox and charm of Cubism.

---

## Do's

- Use angular geometric shapes with skew and rotate transforms
- Use earth-tone palette #5c4033 and #e8dcc8 as primary colors
- Use thick line borders border-2 paired with dark border colors
- Use small rounded corners rounded or rounded-sm to maintain angularity
- Cards and containers use asymmetric layouts and tilted angles
- Simulate multi-perspective effects through z-index and overlapping elements
- Text uses font-bold and uppercase to emphasize geometric feel
- Use clip-path or transform to create fragmented visuals
- Keep interaction feedback crisp: hover/active primarily use 1-4px displacement and shadow offset, duration kept at 150-200ms

## Don'ts

- Do not use large rounded corners rounded-2xl, rounded-full
- Do not use soft gradients or blur effects
- Do not use neon or fluorescent colors
- Do not use symmetrical centered traditional layouts
- Do not use circular or organic curved shapes
- Do not use thin hairline borders border
- Do not use overly soft shadows
- Do not use spring bounce, floating loops, or large-scale animations (e.g., hover:scale-110)

---

## AI Rules

```
You are a Cubism design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Large rounded corners rounded-2xl, rounded-full
- Soft gradients or blur effects
- Neon or fluorescent colors
- Fully symmetrical centered traditional layouts
- Organic curves or circular shapes
- Thin hairline borders border (must be border-2 or thicker)

## Must Follow

- Earth-tone palette: #5c4033 (burnt sienna), #e8dcc8 (canvas)
- Borders use border-2 paired with rounded-sm
- Hard shadows shadow-[Npx_Npx_0px_color]
- font-bold uppercase tracking-widest to emphasize geometric feel
- Create fragmented visuals through skew, rotate, clip-path
- Overlapping elements and asymmetric layouts

## Animation & Interaction Rules

- Motion must be short and crisp: transition duration kept at 100-200ms, prefer combined transitions of transform, box-shadow, and border-color
- Hover feedback primarily uses geometric displacement: 1-2px shift + shadow offset + slight angular disturbance (1-3deg)
- Active state must have a "stamp" feel: 3-4px displacement with shadow significantly shrinking or removed
- No spring bounce, floating loops, slow fade-in/out, or large-scale animations
- One-time light-band/slice sweep effects are allowed but must not steal focus or introduce blur softening

## Color Palette

Primary:
- Sienna: #5c4033
- Canvas: #e8dcc8
- Khaki: #8b7355
- Steel blue: #3d5c6e
- Terracotta: #9b3d25

## Special Elements

- Geometric fragment decorations (clip-path, skew, rotate)
- Hard-edge shadows (no blur)
- Asymmetric compositions
- Bold uppercase letter typography
```

---

## Colors

- **Primary**: `#5c4033`
- **Secondary**: `#e8dcc8`
- **Accent**: `#8b7355`, `#3d5c6e`, `#9b3d25`, `#647f53`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#5c4033]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[3px_3px_0px_#5c4033]`
- Medium: `shadow-[6px_6px_0px_#5c4033]`
- Large: `shadow-[8px_8px_0px_#5c4033]`
- Hover: `hover:shadow-[3px_3px_0px_#8b7355]`

### Interaction
- Transition: `transition-all duration-150`

- Hover Scale: `hover:translate-x-[2px] hover:translate-y-[2px]`

- Active: `active:translate-x-[4px] active:translate-y-[4px] active:shadow-none`
- Focus: `focus:shadow-[3px_3px_0px_#9b3d25]`

### Typography
- Heading: `font-bold uppercase tracking-widest`
- Body: `font-sans text-[#5c4033]/80`
- Mono: `font-mono text-sm`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-4xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-6 md:px-12 lg:px-16`
- Card: `p-5 md:p-6`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `rounded-xl`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `text-[#ff00ff]`
- `text-[#00ffff]`
- `blur-sm`
- `blur-md`
- `blur-lg`
- `backdrop-blur`

---

## Components

### Button

立体主义风格按钮，棱角分明的几何形状

```tsx
<button className="
  group relative px-8 py-3 overflow-hidden
  bg-[#5c4033] text-[#e8dcc8]
  border-2 border-[#8b7355]
  rounded-sm -skew-x-[3deg] font-bold uppercase tracking-widest text-sm
  shadow-[4px_4px_0px_#8b7355]
  hover:shadow-[2px_2px_0px_#3d5c6e]
  hover:translate-x-[2px] hover:translate-y-[2px] hover:-rotate-[1deg]
  active:shadow-none active:translate-x-[4px] active:translate-y-[4px] active:rotate-0
  transition-[transform,box-shadow,border-color] duration-150
">
  <span className="relative z-10">Explore</span>
  <span className="pointer-events-none absolute inset-y-0 -left-1/3 w-1/3 bg-[#9b3d25]/20 skew-x-[-18deg] transition-transform duration-150 group-hover:translate-x-[420%]" />
</button>
```

### Card

立体主义风格卡片，几何碎片化构图

```tsx
<div className="
  group relative p-6
  bg-[#e8dcc8]
  border-2 border-[#5c4033]
  rounded-sm
  shadow-[6px_6px_0px_#5c4033]
  hover:-translate-x-[2px] hover:-translate-y-[2px]
  hover:shadow-[8px_8px_0px_#3d5c6e] hover:border-[#3d5c6e]
  active:translate-x-[2px] active:translate-y-[2px] active:shadow-[4px_4px_0px_#5c4033]
  transition-[transform,box-shadow,border-color] duration-150
">
  <div className="absolute top-0 right-0 w-16 h-16 bg-[#3d5c6e]/20 -skew-x-12 transition-transform duration-150 group-hover:-translate-x-1 group-hover:translate-y-1" />
  <div className="absolute bottom-0 left-0 w-12 h-12 bg-[#9b3d25]/15 skew-y-6 transition-transform duration-150 group-hover:translate-x-1 group-hover:-translate-y-1" />
  <div className="relative z-10">
    <h3 className="text-xl font-bold text-[#5c4033] uppercase tracking-wider mb-2">
      Analytical Phase
    </h3>
    <div className="w-12 h-0.5 bg-[#9b3d25] mb-3" />
    <p className="text-[#5c4033]/70 text-sm leading-relaxed">
      Deconstructing form into geometric planes, revealing multiple perspectives simultaneously.
    </p>
  </div>
</div>
```

### Input

立体主义风格输入框

```tsx
<input
  type="text"
  placeholder="Search fragments..."
  className="
    w-full px-4 py-3
    bg-[#e8dcc8]
    border-2 border-[#5c4033]/40
    rounded-sm
    text-[#5c4033] placeholder-[#8b7355]/60
    font-bold text-sm uppercase tracking-wider
    focus:border-[#9b3d25]
    focus:shadow-[3px_3px_0px_#9b3d25]
    focus:outline-none
    transition-all duration-150
  "
/>
```

---

## Component Recipes


### Button

Fragmented angular button with muted earth tones and geometric offset shadows

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, slate

### Card

Fragmented card with angular geometry, muted earth tones, and layered offset borders

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, angular

### Input

Angular input with earth-toned borders and geometric offset focus state

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, slate

---

## Example Prompts


### Art Gallery Page

Gallery showcase in Cubism style

```
用 Cubism 风格创建一个艺术画廊页面，要求：
1. 背景：画布色，添加几何碎片装饰
2. 网格布局：不对称排列，使用 skew 和 rotate
3. 卡片：粗边框 + 硬阴影，赭石色调
4. 标题：粗体大写，紧密字间距
5. 整体传达多视角碎片化的前卫美学
```

### SaaS Landing Page

Generate a SaaS product landing page in Cubism style

```
Create a SaaS landing page using Cubism style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Cubism style

```
Create a portfolio showcase page using Cubism style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Cubism 全局样式 */

:root {
  --cb-sienna: #5c4033;
  --cb-canvas: #e8dcc8;
  --cb-khaki: #8b7355;
  --cb-steel: #3d5c6e;
  --cb-terracotta: #9b3d25;
}

/* 碎片化装饰元素 */
.cb-fragment {
  clip-path: polygon(10% 0%, 100% 0%, 90% 100%, 0% 100%);
}

.cb-fragment-alt {
  clip-path: polygon(0% 0%, 85% 5%, 100% 100%, 15% 95%);
}

/* 几何硬阴影 */
.cb-hard-shadow {
  box-shadow: 6px 6px 0px var(--cb-sienna);
}

.cb-hard-shadow-sm {
  box-shadow: 3px 3px 0px var(--cb-sienna);
}

/* 倾斜装饰线 */
.cb-skew-line {
  height: 2px;
  background: var(--cb-terracotta);
  transform: skewX(-12deg);
}

/* 多视角背景 */
.cb-multi-perspective {
  background-image:
    linear-gradient(135deg, rgba(61, 92, 110, 0.05) 25%, transparent 25%),
    linear-gradient(225deg, rgba(155, 61, 37, 0.05) 25%, transparent 25%);
}
@keyframes cubism-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes cubism-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.cubism-card {
  position: relative;
  overflow: hidden;
}

.cubism-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(92, 64, 51, 0.05), transparent);
  pointer-events: none;
}

.cubism-card:hover::before {
  opacity: 1;
}

.cubism-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(92, 64, 51, 0.08);
}

.cubism-animate-in {
  animation: cubism-fade-in 0.5s ease-out both;
}
```
