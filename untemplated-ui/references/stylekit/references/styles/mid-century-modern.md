<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/mid-century-modern
Markdown : https://www.stylekit.top/api/styles/mid-century-modern/md
Registry : https://www.stylekit.top/r/mid-century-modern.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Mid-Century Modern (中世纪现代)

> 1950s Atomic Age design aesthetics with geometric patterns, organic curves, and saturated colors. Inspired by Eames chairs, atomic clocks, and starburst motifs.

**Slug**: `mid-century-modern`
**Type**: visual
**Keywords**: mid-century modern, atomic age design, 1950s retro, starburst pattern, organic curves, Eames, Googie, space age design, boomerang shapes, vintage modernism, retro branding

---

## Design Philosophy

Mid-Century Modern is a design movement that flourished from the 1940s to 1960s, born at the intersection of post-war optimism and the Space Age. It pursues the perfect unity of form and function, believing that good design should serve everyday life.

Its core aesthetic derives from "organic modernism": the fusion of geometric forms with natural curves. Ovals, kidney shapes, starbursts, and atomic models appear repeatedly, reflecting that era's dual faith in scientific progress and natural harmony.

The color palette favors saturated yet non-glaring warm tones -- burnt orange, mustard yellow, olive green, peacock blue -- paired with cream white and deep charcoal neutral bases. These colors, drawn from nature and modern materials, are both warm and restrained.

Typography emphasizes clarity and readability, favoring sans-serif fonts with moderate weight and generous spacing. Headings often use uppercase with wide letter-spacing, while body text maintains comfortable line height.

In interface design, Mid-Century Modern emphasizes whitespace, grid alignment, and visual hierarchy. Cards and containers use subtle rounded corners (not sharp right angles), shadows are soft and restrained, conveying an elegance that is both retro and timeless.

---

## Do's

- Use saturated warm tones bg-[#e8572a] text-[#2a6e5e] paired with cream base bg-[#f5f0e1]
- Use medium rounded corners rounded-lg rounded-xl to simulate organic curves
- Use wide letter-spacing tracking-wide tracking-wider for retro typography feel
- Add subtle soft shadows shadow-md shadow-lg for depth
- Use sans-serif fonts font-sans for modern clarity
- Maintain ample whitespace p-8 p-12 gap-8 to let the design breathe
- Use border-2 with style colors border-[#e8572a] to emphasize geometric structure
- Leverage grid and flexbox for symmetrical balanced layouts

## Don'ts

- Do not use fluorescent or neon colors bg-pink-500 text-cyan-400
- Do not use sharp right angles rounded-none or extreme rounded-full
- Do not use heavy shadows shadow-2xl or glow effects
- Do not use serif fonts font-serif or handwritten fonts
- Do not use gradient backgrounds bg-gradient-to-r that break the flat color block feel
- Do not densely arrange content without whitespace
- Do not use pure black backgrounds bg-black

---

## AI Rules

```
You are a Mid-Century Modern design style frontend development expert. All generated code must strictly follow these constraints:

Absolutely Forbidden:
- Fluorescent or neon colors (pink-500, cyan-400, lime-400)
- Sharp right angles rounded-none
- Pure black backgrounds bg-black
- Gradients bg-gradient-to-*
- Serif fonts font-serif
- Heavy shadows or glow effects

Must Follow:
- Cream base bg-[#f5f0e1]
- Burnt orange primary text-[#e8572a] bg-[#e8572a]
- Teal accent text-[#2a6e5e] bg-[#2a6e5e]
- Gold decoration text-[#c4a35a]
- Charcoal text text-[#3d3d3d]
- Medium rounded corners rounded-lg rounded-xl
- Sans-serif fonts font-sans
- Wide letter-spacing tracking-wide tracking-wider
- Ample whitespace p-8 gap-8

Animation & Interaction Rules:
- Analog Switch: Interactions should simulate retro mechanical button presses; active uses hard displacement + shadow disappearance for damped feedback.
- Brass Shimmer: Brass decorations (like starbursts) slightly rotate and deepen in color on hover, creating metallic reflection.
- Retro Elevation: Card hover enhances hard-edge shadow extension with slight reverse displacement for printmaking-style layering.
- Warm Dimming: Cream base only slightly darkens on interaction, avoiding high-contrast flashing or modern neon feel.
```

---

## Colors

- **Primary**: `#e8572a`
- **Secondary**: `#f5f0e1`
- **Accent**: `#2a6e5e`, `#c4a35a`, `#3d3d3d`, `#44628c`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#3d3d3d]`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[2px_2px_0_#3d3d3d]`
- Medium: `shadow-[4px_4px_0_#3d3d3d]`
- Large: `shadow-[6px_6px_0_#3d3d3d]`
- Hover: `hover:shadow-[6px_6px_0_#3d3d3d]`

### Interaction
- Transition: `transition-all duration-200 ease-in-out`


- Hover Opacity: `hover:opacity-90`
- Active: `active:translate-y-[2px]`
- Focus: `focus:shadow-[0_0_0_3px_rgba(232,87,42,0.15)]`

### Typography
- Heading: `font-sans font-bold tracking-wide uppercase`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-16 md:py-24 lg:py-32`
- Container: `px-6 md:px-12 lg:px-20`
- Card: `p-6 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-5 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `font-serif`
- `rounded-none`
- `rounded-full`
- `shadow-2xl`
- `bg-gradient-to-r`
- `bg-gradient-to-l`
- `bg-gradient-to-b`
- `bg-gradient-to-t`
- `bg-black`
- `bg-[#ff71ce]`
- `bg-[#01cdfe]`
- `bg-[#00ff00]`
- `text-[#ff71ce]`
- `text-[#01cdfe]`

---

## Components

### Button

中世纪现代风格按钮

```tsx
<button className="
  px-8 py-3
  bg-[#e8572a] text-[#f5f0e1]
  font-sans font-semibold uppercase tracking-wider text-sm
  rounded-lg
  border-2 border-[#3d3d3d]
  shadow-[4px_4px_0_#3d3d3d]
  hover:shadow-[6px_6px_0_#3d3d3d]
  hover:-translate-y-[2px] hover:-translate-x-[2px]
  active:shadow-none active:translate-y-[4px] active:translate-x-[4px]
  transition-all duration-150 ease-out
">
  Explore
</button>
```

### Card

中世纪现代风格卡片

```tsx
<div className="
  group relative p-8
  bg-[#f5f0e1]
  border-2 border-[#3d3d3d]
  rounded-xl
  shadow-[4px_4px_0_#3d3d3d]
  hover:bg-[#efe9d3]
  hover:shadow-[8px_8px_0_#3d3d3d]
  hover:-translate-y-1 hover:-translate-x-1
  transition-all duration-200 ease-out
">
  {/* Starburst decoration */}
  <div className="absolute top-4 right-4 w-8 h-8">
    <div className="w-full h-full text-[#c4a35a] group-hover:rotate-45 group-hover:text-[#a88945] transition-all duration-500 ease-in-out">
      <svg viewBox="0 0 24 24" fill="currentColor">
        <polygon points="12,0 14,9 24,9 16,14 18,24 12,18 6,24 8,14 0,9 10,9" />
      </svg>
    </div>
  </div>

  <div className="w-12 h-1 bg-[#e8572a] rounded-full mb-4 group-hover:w-20 transition-all duration-300 ease-out" />
  <h3 className="text-xl font-sans font-bold text-[#3d3d3d] tracking-wide mb-3 group-hover:text-[#e8572a] transition-colors duration-200">
    Atomic Living
  </h3>
  <p className="text-[#3d3d3d]/75 font-sans leading-relaxed">
    Timeless design for the modern home. Where form meets function in perfect, analog harmony.
  </p>
</div>
```

### Input

中世纪现代风格输入框

```tsx
<input
  type="text"
  placeholder="Your name..."
  className="
    w-full px-5 py-3
    bg-white
    border-2 border-[#3d3d3d]/30
    rounded-lg
    text-[#3d3d3d] placeholder-[#3d3d3d]/40
    font-sans tracking-wide
    focus:border-[#e8572a]
    focus:shadow-[0_0_0_3px_rgba(232,87,42,0.15)]
    focus:outline-none
    transition-all duration-200
  "
/>
```

---

## Component Recipes


### Button

Clean geometric button with retro mid-century feel and subtle shadow

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, teal

### Card

Clean card with geometric accent and retro cream background

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, tealAccent

### Input

Clean geometric input with retro mid-century styling

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default

---

## Example Prompts


### Retro Home Brand Website

Atomic age style home brand showcase

```
用 Mid-Century Modern 风格创建一个家居品牌官网，要求：
1. 背景：奶油白 #f5f0e1
2. 标题：炭灰无衬线字体 + 宽字距
3. 装饰：星芒图案 + 有机曲线形状
4. 按钮：焦橙色 + 中等圆角
5. 整体温暖、均衡、留白充足
```

### SaaS Landing Page

Generate a SaaS product landing page in Mid-Century Modern style

```
Create a SaaS landing page using Mid-Century Modern style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Mid-Century Modern style

```
Create a portfolio showcase page using Mid-Century Modern style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Mid-Century Modern 全局样式 */

:root {
  --mcm-orange: #e8572a;
  --mcm-cream: #f5f0e1;
  --mcm-teal: #2a6e5e;
  --mcm-gold: #c4a35a;
  --mcm-charcoal: #3d3d3d;
}

/* 有机形状 */
.mcm-organic {
  border-radius: 40% 60% 60% 40% / 60% 40% 60% 40%;
}

/* 星芒装饰 */
.mcm-starburst {
  background-image: conic-gradient(
    from 0deg,
    transparent 0deg 30deg,
    rgba(196, 163, 90, 0.08) 30deg 33deg,
    transparent 33deg 60deg
  );
}

/* 复古分隔线 */
.mcm-divider {
  height: 3px;
  background: var(--mcm-orange);
  border-radius: 999px;
  max-width: 80px;
}

/* 卡片悬浮效果 */
.mcm-card-hover {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.mcm-card-hover:hover {
  transform: translateY(-4px);
  box-shadow: 6px 6px 0 var(--mcm-charcoal);
}

/* 肾形容器 */
.mcm-kidney {
  border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%;
}
@keyframes mid-century-modern-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes mid-century-modern-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.mid-century-modern-card {
  position: relative;
  overflow: hidden;
}

.mid-century-modern-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(232, 87, 42, 0.05), transparent);
  pointer-events: none;
}

.mid-century-modern-card:hover::before {
  opacity: 1;
}

.mid-century-modern-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(232, 87, 42, 0.08);
}

.mid-century-modern-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.mid-century-modern-animate-in {
  animation: mid-century-modern-fade-in 0.5s ease-out both;
}
```
