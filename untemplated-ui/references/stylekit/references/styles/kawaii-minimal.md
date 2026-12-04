<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/kawaii-minimal
Markdown : https://www.stylekit.top/api/styles/kawaii-minimal/md
Registry : https://www.stylekit.top/r/kawaii-minimal.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Kawaii Minimal (可爱极简)

> A gentle style blending Japanese kawaii culture with minimalist design. Soft pastel palettes, rounded shapes, airy whitespace, and delicate micro-interactions, ideal for lifestyle apps, children's products, and creative tools.

**Slug**: `kawaii-minimal`
**Type**: visual
**Keywords**: kawaii, cute design, pastel colors, rounded corners, soft ui, cute minimalism, children's app, lifestyle app, micro-interactions, friendly interface

---

## Design Philosophy

Kawaii Minimal blends the warmth of Japanese cute culture with the restraint of Nordic minimalism.

Core principles:
- Soft pastels: using low-saturation pink, purple, blue, and yellow tones to create a gentle atmosphere
- Rounded shapes: large border-radius, circular elements, avoiding sharp edges
- Airy whitespace: ample breathing room makes the interface feel relaxed and comfortable
- Micro-interactions: delicate bounce and wiggle animations add playfulness
- Function first: cute but not cluttered, keeping information clear

---

## Do's

- Use warm white backgrounds bg-[#FFF7ED] or bg-orange-50
- Use large rounded corners rounded-2xl rounded-3xl rounded-full
- Use soft shadows shadow-sm shadow-md (avoid dark strong shadows)
- Text uses rounded sans-serif fonts font-sans font-medium
- Buttons use pastel gradients or soft solid colors
- Cards use light borders border-pink-200 or no borders
- Interactions use bounce scaling hover:scale-105 active:scale-95
- Generous spacing p-6 p-8 gap-6 gap-8
- Add jelly-like squash and stretch to interactions for a soft, squishy feel

## Don'ts

- Do not use dark/black backgrounds
- Do not use sharp corners rounded-none rounded-sm
- Do not use glow/neon effects
- Do not use high-saturation fluorescent colors
- Do not use bold black borders
- Do not overcrowd information -- maintain whitespace
- Do not use stiff linear transitions -- prefer easing curves with bounce feel

---

## AI Rules

```
STYLE: Kawaii Minimal
TYPE: Cute minimalist pastel interface

MUST USE:
- Warm light background: bg-[#FFF7ED] or bg-orange-50
- Large rounded corners: rounded-2xl, rounded-3xl, rounded-full
- Soft shadows: shadow-sm, shadow-md (not dark/strong)
- Pastel colors: pink-300, purple-300, cyan-200, yellow-200
- Bounce interactions: hover:scale-105 active:scale-95
- Generous spacing: p-6, p-8, gap-6
- font-sans font-medium for text
- White cards with light borders

MUST AVOID:
- Dark/black backgrounds
- Sharp corners (rounded-none, rounded-sm)
- Glow/neon effects
- High saturation neon colors
- Bold black borders
- Dense information layout

Animation & Interaction Rules:
- Jelly Bounce: Hover uses squash-and-stretch (non-uniform scale-x and scale-y changes) for gummy elasticity.
- Cloud Lift: Cards can gently float upward with enhanced pastel shadows, maintaining a light, joyful floating feel.
- Squishy Press: Active uses more pronounced compression (0.90-0.95) with tightened shadows, simulating a soft squishy touch.
- Spring Easing: Prefer cubic-bezier(0.34,1.56,0.64,1) bounce rhythm, avoiding stiff linear transitions.
```

---

## Colors

- **Primary**: `#F9A8D4`
- **Secondary**: `#FFF7ED`
- **Accent**: `#A78BFA`, `#67E8F9`, `#FDE68A`, `#f47abd`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-pink-200`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `shadow-lg`

### Interaction
- Transition: `transition-all duration-200`

- Hover Scale: `hover:scale-105 hover:shadow-lg`

- Active: `active:scale-95`
- Focus: `ring-4 ring-pink-100`

### Typography
- Heading: `font-semibold`
- Body: `font-medium`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-8`
- Card: `p-6`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `bg-gray-900`
- `bg-gray-950`
- `bg-black`
- `bg-slate-900`
- `rounded-none`
- `rounded-sm`
- `shadow-[0_0_`
- `text-shadow`
- `border-black`
- `border-gray-900`
- `font-mono`

---

## Components

### Button

圆润柔和的粉彩按钮，带弹跳交互

```tsx
// Primary Kawaii
<button className="px-8 py-4 bg-pink-300 text-white rounded-full shadow-[0_8px_0_#f472b6,0_15px_20px_rgba(244,114,182,0.35)] hover:bg-pink-400 hover:shadow-[0_6px_0_#f472b6,0_10px_15px_rgba(244,114,182,0.35)] hover:translate-y-[2px] hover:scale-x-[1.05] hover:scale-y-[0.97] active:translate-y-[8px] active:shadow-[0_0_0_#f472b6,0_0_0_rgba(244,114,182,0)] active:scale-[0.95] transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)] font-medium">
  Click Me
</button>

// Pastel Outline
<button className="px-6 py-3 bg-white border-2 border-pink-200 text-pink-400 rounded-full hover:bg-pink-50 hover:border-pink-300 hover:scale-x-[1.04] hover:scale-y-[0.98] active:scale-[0.94] transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)] font-medium">
  Explore
</button>

// Gradient Kawaii
<button className="px-6 py-3 bg-gradient-to-r from-pink-300 to-purple-300 text-white rounded-full shadow-md hover:shadow-[0_12px_24px_rgba(244,114,182,0.28)] hover:-translate-y-1 hover:rotate-[1deg] active:scale-[0.93] transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)] font-medium">
  Let's Go
</button>
```

### Card

圆润柔和的卡片，轻盈阴影和粉彩装饰

```tsx
<div className="group bg-white rounded-3xl p-8 shadow-[0_10px_30px_rgba(251,207,232,0.4)] border-2 border-pink-100 hover:shadow-[0_20px_40px_rgba(244,114,182,0.3)] hover:-translate-y-3 hover:rotate-[1deg] transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)] cursor-pointer">
  <div className="w-16 h-16 rounded-2xl bg-gradient-to-br from-pink-200 to-purple-200 flex items-center justify-center mb-6 shadow-inner group-hover:scale-110 group-hover:-rotate-[12deg] transition-transform duration-300 ease-out">
    <span className="text-white text-lg">*</span>
  </div>
  <h3 className="text-gray-800 text-xl font-bold mb-3 group-hover:text-pink-400 transition-colors duration-300">
    Sweet Feature
  </h3>
  <p className="text-gray-500 text-sm leading-relaxed font-medium">
    A delightful, marshmallow-soft experience designed with care and gentle playful energy.
  </p>
</div>
```

### Input

圆润边框输入框，柔和聚焦效果

```tsx
<div className="space-y-2">
  <label className="block text-gray-600 text-sm font-medium">Your Name</label>
  <input
    type="text"
    className="w-full px-4 py-3 bg-white border-2 border-pink-200 rounded-2xl text-gray-700 placeholder:text-pink-300 focus:outline-none focus:border-pink-400 focus:ring-4 focus:ring-pink-100 transition-all duration-200"
    placeholder="Type here..."
  />
</div>
```

---

## Component Recipes


### Button

Cute rounded button with soft pink accents

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary

### Card

Soft warm card with gentle rounded corners

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default

### Input

Soft rounded input with pink focus ring

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Example Prompts


### Lifestyle App

Pastel-themed diary or habit tracker app

```
Create a lifestyle app interface using Kawaii Minimal style:
- Warm white background with pastel accents
- Rounded cards with soft shadows
- Pink/purple gradient buttons
- Bouncy hover interactions
- Clean typography with generous spacing
- Decorative rounded icons
- Habit tracker with pastel progress indicators
```

### SaaS Landing Page

Generate a SaaS product landing page in Kawaii Minimal style

```
Create a SaaS landing page using Kawaii Minimal style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Kawaii Minimal style

```
Create a portfolio showcase page using Kawaii Minimal style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Kawaii Minimal Global Styles */
@layer base {
  body {
    @apply bg-[#FFF7ED] text-gray-700 antialiased;
  }

  ::selection {
    @apply bg-pink-200 text-pink-800;
  }
}

@keyframes kawaii-bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-4px); }
}

@keyframes kawaii-wiggle {
  0%, 100% { transform: rotate(0deg); }
  25% { transform: rotate(-3deg); }
  75% { transform: rotate(3deg); }
}

@keyframes kawaii-float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-8px); }
}
/* Kawaii Minimal Design Tokens */
:root {
  --kawaii-minimal-primary: #F9A8D4;
  --kawaii-minimal-secondary: #FFF7ED;
  --kawaii-minimal-accent: #A78BFA;
  --kawaii-minimal-glow: rgba(249, 168, 212, 0.3);
}

.kawaii-minimal-card {
  position: relative;
  overflow: hidden;
}

.kawaii-minimal-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(249, 168, 212, 0.05), transparent);
  pointer-events: none;
}

.kawaii-minimal-card:hover::before {
  opacity: 1;
}

.kawaii-minimal-gradient {
  background: linear-gradient(135deg, #F9A8D4, #A78BFA);
}

.kawaii-minimal-gradient-text {
  background: linear-gradient(135deg, #F9A8D4, #A78BFA);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.kawaii-minimal-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(249, 168, 212, 0.08);
}

.kawaii-minimal-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.kawaii-minimal-animate-in {
  animation: kawaii-minimal-fade-in 0.5s ease-out both;
}
```
