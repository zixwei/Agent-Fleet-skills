<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/ukiyo-e-digital
Markdown : https://www.stylekit.top/api/styles/ukiyo-e-digital/md
Registry : https://www.stylekit.top/r/ukiyo-e-digital.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Ukiyo-e Digital (浮世绘数字风)

> Inspired by Japanese ukiyo-e woodblock prints, featuring indigo, vermilion, and gold leaf as primary colors, flat design, bold outlines, wave patterns, and Hokusai-style composition -- blending traditional Eastern aesthetics into modern digital interfaces.

**Slug**: `ukiyo-e-digital`
**Type**: visual
**Keywords**: ukiyo-e, Japanese woodblock print, Hokusai, great wave, ukiyo-e web design, Japanese art style, flat illustration, bold outlines, wave pattern, Edo period, indigo and vermilion

---

## Design Philosophy

Ukiyo-e Digital transforms Edo-period woodblock print art into a modern digital design language, preserving its distinctive flat perspective and color-blocking techniques.

Core principles:
- Flat perspective: Layered composition without depth
- Color blocking: Large areas of solid color fill with bold outlines
- Natural imagery: Decorative expression of waves, mountains, flowers, and birds
- Eastern charm: Aesthetic pursuit of subtlety, negative space, and artistic conception

---

## Do's

- Use indigo, vermilion, and gold leaf as primary colors
- Adopt flat design with bold outlines
- Use hard-edge shadows to simulate woodblock print texture
- Add wave and natural pattern decorations
- Rice white background for washi paper texture
- Use bold text with wide letter spacing
- Hover uses woodblock offset: hard-edge offset shadow + slight displacement, no blur
- Active simulates stamp press: cancel shadow and switch to vermilion border/text feedback
- Interaction rhythm stays short and hard-cut (duration-75~100, ease-linear)

## Don'ts

- Do not use gradient shadows or soft blur
- Do not use transparency and glass effects
- Do not use Western-style rounded corners and circular buttons
- Do not use neon or high-saturation modern colors
- Do not use spring-bounce or modern app silky-smooth animations
- Do not use soft shadows and glassmorphism that break the woodblock's crisp texture

---

## AI Rules

```
You are a Ukiyo-e Digital design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Gradient shadows or soft blur effects
- Transparency and glassmorphism
- Large rounded corners or circular buttons
- Neon or high-saturation modern colors

## Must Follow

- Indigo #1a3055 as primary, vermilion #d4553a as accent
- Rice white #f5f0e1 as background (washi paper texture)
- Use hard-edge shadows shadow-[Xpx_Ypx_0px_color]
- Use small rounded corners rounded-sm or sharp corners
- Bold borders border-2 for woodblock outline feel

## Color Palette

Primary:
- Indigo: #1a3055
- Vermilion: #d4553a
- Gold Leaf: #c9a227
- Rice White: #f5f0e1

## Special Elements

- Wave pattern SVG decorations
- Hard-edge shadows simulating woodblock print texture
- Vermilion seal/stamp effect decorations
- Large flat color blocks

## Animation & Interaction Rules

- Woodblock Offset: Hover must use hard-edge offset shadow (no blur) + slight displacement, simulating woodblock misregistration overprint.
- Stamp Press: Active instantly cancels shadow and displacement, switching to vermilion border/text feedback to represent stamp pressing.
- Zero Fluidity: Use duration-75 ease-linear or transition-none, rejecting modern silky-smooth animations.
- Motif Reveal: Traditional patterns like waves/clouds can use opacity hard-cut on hover to reinforce layout hierarchy.
```

---

## Colors

- **Primary**: `#1a3055`
- **Secondary**: `#f5f0e1`
- **Accent**: `#d4553a`, `#c9a227`, `#2a5a8c`, `#747800`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#1a3055]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[2px_2px_0px_#1a3055]`
- Medium: `shadow-[4px_4px_0px_#1a3055]`
- Large: `shadow-[6px_6px_0px_#1a3055]`
- Hover: `hover:shadow-[6px_6px_0px_#1a3055]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`
- Hover Translate: `hover:-translate-y-0.5`


- Active: `active:translate-y-0.5`
- Focus: `focus:shadow-[2px_2px_0px_#d4553a]`

### Typography
- Heading: `font-bold tracking-wider`
- Body: `font-sans`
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
- `rounded-full`
- `rounded-2xl`
- `rounded-xl`
- `rounded-lg`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `backdrop-blur`
- `backdrop-blur-sm`
- `backdrop-blur-md`
- `shadow-[0_0_16px_rgba`
- `shadow-[0_0_20px_rgba`
- `text-[#ff00ff]`
- `text-[#00ffff]`

---

## Components

### Button

浮世绘数字风按钮

```tsx
<button className="
  px-10 py-3
  bg-[#d4553a] text-[#f5f0e1]
  border-[3px] border-[#1a3055]
  rounded-none font-bold tracking-widest uppercase
  shadow-[4px_4px_0px_#1a3055]
  hover:shadow-[8px_8px_0px_#1a3055]
  hover:-translate-y-1 hover:-translate-x-1
  active:shadow-none
  active:translate-y-[4px] active:translate-x-[4px]
  active:border-[#d4553a]
  transition-all duration-75 ease-linear
">
  Enter Domain
</button>
```

### Card

浮世绘数字风卡片

```tsx
<div className="
  group p-8
  bg-[#f5f0e1]
  border-[3px] border-[#1a3055]
  rounded-none
  shadow-[6px_6px_0px_#1a3055]
  hover:shadow-[12px_12px_0px_#d4553a]
  hover:-translate-y-1.5 hover:-translate-x-1.5
  transition-all duration-100 ease-linear
  cursor-pointer
  relative overflow-hidden
">
  <div className="absolute top-4 right-4 w-8 h-8 border-[3px] border-[#d4553a] text-[#d4553a] flex items-center justify-center font-bold opacity-80 group-hover:opacity-100 group-hover:bg-[#d4553a] group-hover:text-[#f5f0e1] transition-colors duration-75">
    印
  </div>

  <h3 className="text-3xl font-black text-[#1a3055] tracking-widest mb-4 mt-2 group-hover:text-[#d4553a] transition-colors duration-75">
    GREAT WAVE
  </h3>
  <div className="w-16 h-1 bg-[#1a3055] mb-5 group-hover:bg-[#d4553a] transition-colors duration-75" />
  <p className="text-[#1a3055] font-bold leading-relaxed pr-8">
    Beneath the shadow of the mountain, the digital woodblock breathes. Hard edges, flat colors, and deliberate imperfections.
  </p>
</div>
```

### Input

浮世绘数字风输入框

```tsx
<input
  type="text"
  placeholder="Enter text..."
  className="
    w-full px-6 py-4
    bg-[#f5f0e1]
    border-2 border-[#1a3055]/60
    rounded-none
    text-[#1a3055] placeholder-[#1a3055]/40
    focus:border-[#d4553a]
    focus:shadow-[2px_2px_0px_#d4553a]
    focus:outline-none
    transition-all duration-75 ease-linear
  "
/>
```

---

## Component Recipes


### Button

Japanese woodblock print inspired button with strong outlines and flat color fills

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Woodblock print style card with strong outlines and flat color areas

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, vermilion, gold

### Input

Woodblock print inspired input with strong outlines on rice paper background

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, vermilion

### Woodblock Panel

Panel with woodblock print aesthetic and strong border outlines

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, indigo

### Hanko Seal

Traditional Japanese hanko (name seal) style badge

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

### Wave Divider

Decorative divider inspired by ukiyo-e wave patterns

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### Ink Progress

Progress bar with brush stroke ink effect

**Parameters**:
- `value` (select): Value [default: 75]

**Variants**: indigo, vermilion

### Seasonal Tab

Tab component with seasonal color themes

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: spring, summer, autumn, winter

### Brush Heading

Heading with brush stroke underline decoration

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### Layered Mountain

Decorative background element with layered mountain silhouettes

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

---

## Example Prompts


### Ukiyo-e Exhibition Page

Woodblock print style exhibition page

```
用 Ukiyo-e Digital 风格创建一个展示页面，要求：
1. 背景：米白色和纸质感
2. 标题：靛蓝粗体字，宽字距
3. 卡片：硬边阴影，强轮廓
4. 添加波浪纹和朱红装饰元素
5. 整体东方木版画美学
```

### SaaS Landing Page

Generate a SaaS product landing page in Ukiyo-e Digital style

```
Create a SaaS landing page using Ukiyo-e Digital style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Ukiyo-e Digital style

```
Create a portfolio showcase page using Ukiyo-e Digital style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Ukiyo-e Digital 全局样式 */

:root {
  --ue-indigo: #1a3055;
  --ue-vermilion: #d4553a;
  --ue-gold: #c9a227;
  --ue-rice: #f5f0e1;
}

/* 硬边阴影 */
.ue-shadow {
  box-shadow: 4px 4px 0px var(--ue-indigo);
}

/* 波浪纹装饰 */
.ue-wave-bg {
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 50' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M0,25 Q50,0 100,25 T200,25' fill='none' stroke='%231a3055' stroke-width='1' opacity='0.1'/%3E%3C/svg%3E");
  background-size: 200px 50px;
  background-repeat: repeat;
}

/* 和纸质感 */
.ue-washi {
  background-color: var(--ue-rice);
  background-image: radial-gradient(
    circle at 50% 50%,
    rgba(26, 48, 85, 0.02) 0%,
    transparent 80%
  );
}

/* 朱印效果 */
.ue-stamp {
  border: 2px solid var(--ue-vermilion);
  padding: 4px 8px;
  color: var(--ue-vermilion);
  font-weight: bold;
}
@keyframes ukiyo-e-digital-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes ukiyo-e-digital-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.ukiyo-e-digital-card {
  position: relative;
  overflow: hidden;
}

.ukiyo-e-digital-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(26, 48, 85, 0.05), transparent);
  pointer-events: none;
}

.ukiyo-e-digital-card:hover::before {
  opacity: 1;
}

.ukiyo-e-digital-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(26, 48, 85, 0.08);
}

.ukiyo-e-digital-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.ukiyo-e-digital-animate-in {
  animation: ukiyo-e-digital-fade-in 0.5s ease-out both;
}
```
