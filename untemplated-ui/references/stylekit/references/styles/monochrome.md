<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/monochrome
Markdown : https://www.stylekit.top/api/styles/monochrome/md
Registry : https://www.stylekit.top/r/monochrome.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Monochrome (单色极简)

> An ultimate monochrome design in pure black, white, and gray, building visual hierarchy through precise grayscale levels, font-weight contrast, and negative space without relying on any color. Ideal for photography, architecture, and premium brands.

**Slug**: `monochrome`
**Type**: visual
**Keywords**: monochrome, black and white design, grayscale, monochromatic ui, high contrast, negative space, typography driven design, achromatic design, photography portfolio, architecture website, premium branding

---

## Design Philosophy

Monochrome is the complete abandonment of color, building a full visual hierarchy solely through the precise orchestration of black, white, and gray.

Core principles:
- Zero hue dependency: no colors with any hue are used; all visual information is conveyed through grayscale
- Grayscale hierarchy: precise gray gradients from #111111 to #fafafa establish information priority
- Font-weight contrast: differences between font-light and font-bold replace color differentiation
- Negative space composition: generous whitespace is not empty -- it is part of the design
- Grid order: strict grid systems ensure every element has a precise position

---

## Do's

- Use pure grayscale backgrounds bg-[#fafafa] or bg-white
- Primary text uses dark gray text-[#111111], secondary text text-[#666666]
- Build hierarchy through font-light and font-bold weight contrast
- Generous negative space whitespace py-24 px-8
- Ultra-thin border dividers border-[#e5e5e5]
- Grid-based layout alignment

## Don'ts

- Do not use any color with hue (no blue/red/green/pink, etc.)
- Do not use rounded-full circular corners
- Do not use heavy shadows shadow-lg shadow-xl shadow-2xl
- Do not use gradients bg-gradient-to-*

---

## AI Rules

```
You are designing in Monochrome style.
- Use ONLY grayscale colors: #111111, #333333, #666666, #999999, #cccccc, #e5e5e5, #f5f5f5, #fafafa, #ffffff
- NEVER use any color with hue (no blue, red, green, pink, orange, etc.)
- Build hierarchy with font-weight contrast: font-light for body, font-bold for headings
- Use generous negative space (py-24, px-8) for breathing room
- Borders must be subtle: grayscale borders in the #e5e5e5 to #cccccc range
- No rounded-full, no heavy shadows, no gradients
- Keep corners sharp: rounded-sm or rounded-none
- Uppercase tracking-wider for labels and small text
- Grid-based alignment for all layouts

Animation & Interaction Rules:
- Deliberate Slowness: Interactions should use duration-500 to 700 slow rhythm, avoiding fast jumps.
- Grayscale Breathing: Only allow adjacent grayscale transitions (e.g., #111111 to #2a2a2a), maintaining restraint.
- Line Growth: Prefer thin line extension as interaction hints, reducing large-area contrast switching.
- Static Elevation: Avoid translate and heavy shadows, maintaining a quiet two-dimensional plane feel.
```

---

## Colors

- **Primary**: `#111111`
- **Secondary**: `#fafafa`
- **Accent**: `#666666`, `#999999`, `#cccccc`, `#666666`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#e5e5e5]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-sm`
- Large: `shadow-md`
- Hover: `shadow-sm`

### Interaction
- Transition: `transition-colors duration-200`


- Hover Opacity: `hover:opacity-80`
- Active: `active:opacity-70`
- Focus: `ring-1 ring-[#cccccc]`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-light`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-8`
- Card: `p-6`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `bg-blue-500`
- `bg-red-500`
- `bg-green-500`
- `bg-pink-500`
- `bg-purple-500`
- `bg-yellow-500`
- `bg-orange-500`
- `bg-cyan-500`
- `bg-indigo-500`
- `bg-teal-500`
- `bg-emerald-500`
- `bg-rose-500`
- `text-blue-500`
- `text-red-500`
- `text-green-500`
- `text-pink-500`
- `rounded-full`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-gradient-to-r`
- `bg-gradient-to-l`
- `bg-gradient-to-t`
- `bg-gradient-to-b`

---

## Components

### Button

单色极简按钮，黑底白字，无圆角装饰

```tsx
<button className="
  px-8 py-4
  bg-[#111111] text-[#fafafa]
  text-xs font-medium tracking-[0.2em] uppercase
  rounded-sm
  hover:bg-[#2a2a2a]
  transition-colors duration-700 ease-in-out
">
  Discover
</button>
```

### Card

单色极简卡片，细边框，灰色背景

```tsx
<div className="
  group p-10
  bg-[#f5f5f5]
  rounded-sm
  border border-[#e5e5e5]
  hover:bg-[#ebebeb]
  hover:border-[#cccccc]
  transition-colors duration-700 ease-in-out
">
  <h3 className="text-2xl font-light text-[#111111] mb-6 tracking-wide">The Silent Void</h3>
  <p className="text-sm font-light text-[#666666] leading-relaxed group-hover:text-[#444444] transition-colors duration-700">
    In the absence of color, form and space reveal their true essence.
  </p>
  <div className="mt-8 flex items-center">
    <span className="text-xs uppercase tracking-widest text-[#111111]">Read More</span>
    <div className="ml-4 h-px w-0 bg-[#111111] transition-all duration-700 ease-in-out group-hover:w-12" />
  </div>
</div>
```

### Input

单色极简输入框，仅底部边框

```tsx
<input
  type="text"
  placeholder="Your name"
  className="
    w-full px-4 py-2.5
    bg-transparent
    border-b border-[#cccccc]
    text-[#111111]
    placeholder-[#cccccc]
    focus:outline-none focus:border-[#111111]
    transition-colors duration-200
  "
/>
```

---

## Component Recipes


### Button

Pure black-and-white button with sharp edges

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, outline

### Card

Minimal card with clean borders and no rounded corners

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default

### Input

Sharp-edged input with clean border

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Monochrome style

```
Create a SaaS landing page using Monochrome style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Monochrome style

```
Create a portfolio showcase page using Monochrome style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Monochrome */
:root {
  --monochrome-bg: #fafafa;
  --monochrome-text: #111111;
  --monochrome-muted: #666666;
  --monochrome-subtle: #999999;
  --monochrome-border: #e5e5e5;
  --monochrome-surface: #f5f5f5;
}
@keyframes monochrome-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes monochrome-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.monochrome-card {
  position: relative;
  overflow: hidden;
}

.monochrome-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(17, 17, 17, 0.05), transparent);
  pointer-events: none;
}

.monochrome-card:hover::before {
  opacity: 1;
}

.monochrome-gradient {
  background: linear-gradient(135deg, #111111, #666666);
}

.monochrome-gradient-text {
  background: linear-gradient(135deg, #111111, #666666);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.monochrome-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(17, 17, 17, 0.08);
}

.monochrome-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.monochrome-animate-in {
  animation: monochrome-fade-in 0.5s ease-out both;
}
```
