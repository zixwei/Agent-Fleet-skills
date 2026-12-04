<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/ghibli-style
Markdown : https://www.stylekit.top/api/styles/ghibli-style/md
Registry : https://www.stylekit.top/r/ghibli-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Ghibli Style (吉卜力风格)

> A design style inspired by Studio Ghibli animations, featuring warm soft tones, hand-drawn textures, natural elements, and a dreamy atmosphere that conveys healing and poetry.

**Slug**: `ghibli-style`
**Type**: visual
**Keywords**: Ghibli style, Studio Ghibli aesthetic, Miyazaki, anime illustration, hand-drawn texture, watercolor illustration, whimsical design, storybook illustration, nature-inspired palette, cozy aesthetic, dreamy landing page

---

## Design Philosophy

Ghibli Style is influenced by Japan's Studio Ghibli animations, known for its warm, healing, and poetic visual language.

Core principles:
- Hand-drawn texture: Preserving the warmth and imperfection of hand-crafted work
- Natural themes: Clouds, forests, skies, and other natural elements
- Soft tones: Warm earth tones and sky colors
- Dreamy atmosphere: Creating serene and healing visual experiences

---

## Do's

- Use warm soft tones
- Add hand-drawn style illustrations or borders
- Incorporate natural elements (clouds, trees, flowers)
- Use rounded soft shapes
- Add subtle texture effects
- Create dreamy gradient backgrounds
- Keep interaction animations breezy (duration-500 to 700, slight floating and small-angle rotation)

## Don'ts

- Do NOT use sharp hard edges
- Do NOT use high-contrast glaring color schemes
- Do NOT use cold tech-feel elements
- Do NOT use overly complex animations
- Do NOT use fast hard cuts and abrupt high-frequency animations

---

## AI Rules

```
You are a Ghibli Style design frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using sharp straight edges
- Using high-contrast glaring color schemes
- Using cold tech-feel elements
- Overly complex animations

## Must Follow

- Soft tones from-[#7cb9a8], bg-[#f4e4bc]
- Rounded shapes rounded-full, rounded-3xl, rounded-2xl
- Gentle gradients bg-gradient-to-b, bg-gradient-to-br
- Soft shadows shadow-[0_8px_30px_rgba(0,0,0,0.08)]
- Natural element decorations

## Color Palette

Primary:
- Sage green: #7cb9a8
- Cream: #f4e4bc
- Coral orange: #e8a87c
- Sky blue: #85cdca
- Rose pink: #c38d94
- Dark brown: #5a4a3a (text)

## Decorative Elements

- Cloud shapes
- Soft circles
- Natural patterns
- Gradient backgrounds

## Animation & Interaction Rules

- Gentle Breeze: Hover animations should be gentle and restrained, using tiny floating and low-angle rotation (within about 1deg) to simulate natural wind.
- Watercolor Glow: Shadows should use soft diffusion of the element's own color (e.g., sage green series), avoiding heavy black shadows that break the watercolor texture.
- Soft Cushion: Click feedback uses gentle press (e.g., `active:scale-[0.98]`), avoiding mechanical rapid contraction.
- Magic Longing: Interaction rhythm recommends `duration-500` to `duration-700`, paired with `ease-in-out` to maintain fairy-tale composure.
```

---

## Colors

- **Primary**: `#7cb9a8`
- **Secondary**: `#f4e4bc`
- **Accent**: `#e8a87c`, `#85cdca`, `#c38d94`, `#9ec069`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#7cb9a8]/40`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-[0_2px_8px_rgba(124,185,168,0.15)]`
- Medium: `shadow-[0_4px_16px_rgba(124,185,168,0.2)]`
- Large: `shadow-[0_8px_32px_rgba(124,185,168,0.25)]`
- Hover: `hover:shadow-[0_8px_24px_rgba(124,185,168,0.3)]`

### Interaction
- Transition: `transition-all duration-300 ease-out`

- Hover Scale: `hover:scale-[1.02]`

- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_4px_16px_rgba(124,185,168,0.25)]`

### Typography
- Heading: `font-sans font-semibold tracking-normal`
- Body: `font-sans`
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
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-none`
- `border-black`
- `border-4`
- `shadow-[2px_2px_0px`
- `shadow-[4px_4px_0px`
- `shadow-[8px_8px_0px`
- `bg-[#ff006e]`
- `bg-[#ff71ce]`
- `bg-[#01cdfe]`
- `bg-[#00ff00]`
- `text-[#ff006e]`
- `text-[#ff71ce]`
- `font-black`
- `bg-black`
- `bg-[#1a1a2e]`

---

## Components

### Button

吉卜力风格按钮

```tsx
<button className="
  px-8 py-4
  bg-gradient-to-b from-[#85cdca] to-[#7cb9a8]
  text-white font-medium
  rounded-full
  border-2 border-[#5a9a8a]/25
  shadow-[0_8px_20px_rgba(124,185,168,0.3)]
  hover:shadow-[0_12px_30px_rgba(124,185,168,0.45)]
  hover:-translate-y-1 hover:scale-[1.01] hover:rotate-[0.8deg]
  active:scale-[0.98] active:rotate-0 active:translate-y-0
  transition-all duration-500 ease-in-out
">
  Begin Journey
</button>
```

### Card

吉卜力风格卡片

```tsx
<div className="group p-8
  bg-gradient-to-br from-[#f4e4bc]/90 to-[#e8d5a3]/90
  rounded-3xl
  border border-[#d4c49a]/45
  shadow-[0_8px_30px_rgba(90,74,58,0.06)]
  hover:shadow-[0_16px_40px_rgba(124,185,168,0.18)]
  hover:-translate-y-1.5 hover:-rotate-[0.8deg] hover:scale-[1.01]
  transition-all duration-700 ease-in-out
  backdrop-blur-sm
">
  <div className="w-16 h-16 bg-gradient-to-br from-[#85cdca] to-[#7cb9a8] rounded-full flex items-center justify-center mb-6 shadow-inner group-hover:scale-105 group-hover:rotate-6 transition-all duration-500 ease-in-out">
    {/* Cloud icon */}
    <svg className="w-8 h-8 text-white" viewBox="0 0 24 24" fill="currentColor">
      <path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96z"/>
    </svg>
  </div>
  <h3 className="text-2xl font-semibold text-[#5a4a3a] mb-2 group-hover:text-[#7cb9a8] transition-colors duration-500">
    Sky Garden
  </h3>
  <p className="text-[#7a6a5a] leading-relaxed group-hover:text-[#5a4a3a] transition-colors duration-500">
    Where dreams float among the clouds, carried by the gentle wind of summer.
  </p>
</div>
```

### Input

吉卜力风格输入框

```tsx
<input
  type="text"
  placeholder="Write your story..."
  className="
    w-full px-5 py-4
    bg-[#f4e4bc]/60
    border-2 border-[#d4c49a]/40
    rounded-2xl
    text-[#5a4a3a] placeholder-[#a89a7a]
    focus:outline-none focus:border-[#7cb9a8]
    focus:bg-[#f4e4bc]/80
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Soft rounded button with warm tones and gentle shadow inspired by Studio Ghibli

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Hand-drawn feel card with extra-rounded corners, soft shadow and warm background

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, accent, bordered

### Input

Rounded input with natural warm colors and soft focus glow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, filled

### Forest Panel

Panel with Ghibli forest/nature aesthetic and warm earthy tones

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, enchanted, autumn

### Soot Sprite Badge

Cute round badge inspired by Ghibli soot sprites

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: dark, dusty, sparkle

### Wind Alert

Alert with gentle wind/breeze aesthetic inspired by Ghibli

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: info, gentle, storm

---

## Example Prompts


### Healing Personal Blog

Warm and healing personal blog

```
用 Ghibli Style 创建一个治愈系个人博客，要求：
1. 背景：天空到大地的柔和渐变
2. 装饰：云朵、自然元素
3. 配色：鼠尾草绿、奶油色、天空蓝
4. 圆润的卡片和按钮
5. 整体传递温暖治愈的感觉
```

### SaaS Landing Page

Generate a SaaS product landing page in Ghibli Style style

```
Create a SaaS landing page using Ghibli Style style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Ghibli Style style

```
Create a portfolio showcase page using Ghibli Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Ghibli Style 全局样式 */

:root {
  --ghibli-sage: #7cb9a8;
  --ghibli-cream: #f4e4bc;
  --ghibli-coral: #e8a87c;
  --ghibli-sky: #85cdca;
  --ghibli-rose: #c38d94;
  --ghibli-brown: #5a4a3a;
}

/* 柔和渐变背景 */
.ghibli-sky-gradient {
  background: linear-gradient(180deg, #87ceeb 0%, #b4e4f5 50%, #f4e4bc 100%);
}

/* 手绘风格边框 */
.ghibli-border {
  border: 2px solid rgba(212, 196, 154, 0.5);
  border-radius: 1.5rem;
}

/* 云朵样式 */
.ghibli-cloud {
  background: rgba(255, 255, 255, 0.5);
  border-radius: 9999px;
  filter: blur(4px);
}

/* 柔和阴影 */
.ghibli-shadow {
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
}
@keyframes ghibli-style-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes ghibli-style-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.ghibli-style-card {
  position: relative;
  overflow: hidden;
}

.ghibli-style-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(124, 185, 168, 0.05), transparent);
  pointer-events: none;
}

.ghibli-style-card:hover::before {
  opacity: 1;
}

.ghibli-style-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(124, 185, 168, 0.08);
}

.ghibli-style-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.ghibli-style-animate-in {
  animation: ghibli-style-fade-in 0.5s ease-out both;
}
```
