<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/cottagecore
Markdown : https://www.stylekit.top/api/styles/cottagecore/md
Registry : https://www.stylekit.top/r/cottagecore.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Cottagecore (田园核风)

> Pastoral countryside aesthetics with floral patterns, embroidery textures, mushroom elements, and cozy homey feel. Soft serif fonts, rounded corners, and warm natural colors evoke a longing for simple rural life.

**Slug**: `cottagecore`
**Type**: visual
**Keywords**: cottagecore, cottagecore aesthetic, pastoral, countryside, floral pattern, rustic, farmhouse, cozy web design, vintage botanical, embroidery texture, warm earth tones

---

## Design Philosophy

Cottagecore is a romanticized pastoral countryside living aesthetic movement, originating from late 2010s internet culture.

Core principles:
- Pastoral poetry: A romanticized imagination of simple rural life
- Handmade warmth: The handcrafted texture of embroidery, knitting, and handwritten fonts
- Nature intimacy: Natural elements like flowers, mushrooms, bees, and berries
- Domestic comfort: Warm tones and soft material textures

---

## Do's

- Use warm earth tones and floral colors
- Use rounded corners and soft shadows
- Use serif fonts to convey classical feel
- Add flower, leaf, and other natural decorative elements
- Use linen/paper texture backgrounds
- Maintain a warm and cozy overall atmosphere

## Don'ts

- Do not use cold blue-gray tones
- Do not use sharp right angles and hard borders
- Do not use neon or high-saturation fluorescent colors
- Do not use tech-feel or industrial-style elements

---

## AI Rules

```
You are a Cottagecore design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Cold blue-gray tones
- Sharp corners or hard angular borders
- Neon or high-saturation fluorescent colors
- Tech or industrial style elements

## Must Follow

- Warm earth tones: green #5a8f5a, yellow #f5d75f, brown #8b7355, pink #d4a0a0
- Cream/linen backgrounds bg-[#faf6f0]
- Serif fonts for headings font-serif
- Rounded corners rounded-full, rounded-2xl, rounded-xl
- Soft shadows shadow-md, shadow-lg

## Color Palette

Primary:
- Grass Green: #5a8f5a
- Daisy Yellow: #f5d75f
- Earth Brown: #8b7355
- Flower Pink: #d4a0a0
- Cream: #faf6f0

## Special Elements

- Floral and botanical decorations
- Linen/paper texture backgrounds
- Hand-drawn or embroidery style accents
- Mushroom and berry motifs

## Animation & Interaction Rules

- Gentle & Breezy: Animation rhythm should be soft and soothing, preferring `duration-500` to `duration-700` with `ease-in-out`.
- Handmade Imperfection: Hover may include very slight rotation (recommended no more than 1deg) and small scaling, avoiding mechanical straight up-and-down motion.
- Soft Cushion Press: Click feedback should be a gentle press, recommended `active:scale-[0.97]`; `0.95` only for large elements to avoid looking cartoonish.
- Botanical Sway: Decorative floral/leaf icons may sway slightly on hover, but amplitude must be restrained -- no obvious shaking animations.
```

---

## Colors

- **Primary**: `#5a8f5a`
- **Secondary**: `#faf6f0`
- **Accent**: `#f5d75f`, `#8b7355`, `#d4a0a0`, `#7ff77e`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4a0a0]/40`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-lg`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_12px_rgba(90,143,90,0.2)]`

### Typography
- Heading: `font-serif text-[#8b7355]`
- Body: `font-serif`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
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
- `bg-[#0a0a1a]`
- `bg-[#0a0a0f]`
- `bg-black`
- `text-[#00ffff]`
- `text-[#ff00ff]`
- `border-[#ff00ff]`
- `border-[#00ffff]`
- `shadow-[0_0_16px_rgba(255,0,255`
- `shadow-[0_0_20px_rgba(0,255,255`
- `font-mono`
- `tracking-widest`
- `uppercase`

---

## Components

### Button

田园核风格按钮

```tsx
<button className="
  px-8 py-3
  bg-[#5a8f5a] text-[#faf6f0]
  font-serif rounded-full
  shadow-[0_4px_10px_rgba(90,143,90,0.2)]
  hover:shadow-[0_8px_20px_rgba(90,143,90,0.3)]
  hover:-translate-y-0.5 hover:rotate-[0.8deg]
  active:rotate-0 active:scale-[0.97]
  active:shadow-[0_2px_6px_rgba(90,143,90,0.2)]
  transition-all duration-500 ease-in-out
  motion-reduce:transform-none
">
  Gather
</button>
```

### Card

田园核风格卡片

```tsx
<div className="
  group p-8
  bg-[#faf6f0]
  rounded-3xl
  border border-[#d4a0a0]/40
  shadow-[0_4px_20px_rgba(139,115,85,0.05)]
  hover:shadow-[0_12px_30px_rgba(139,115,85,0.1)]
  hover:-translate-y-1 hover:-rotate-[0.8deg]
  transition-all duration-700 ease-in-out
">
  <div className="w-12 h-12 mb-4 text-[#d4a0a0] group-hover:scale-105 group-hover:rotate-6 transition-all duration-500 ease-in-out">
    <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C8 2 4 5 4 9c0 4.4 7 11.3 7.6 11.9.2.2.6.2.8 0C13 20.3 20 13.4 20 9c0-4-4-7-8-7z"/></svg>
  </div>
  <h3 className="text-2xl font-serif text-[#8b7355] mb-3 group-hover:text-[#5a8f5a] transition-colors duration-500">
    Wildflower Meadow
  </h3>
  <p className="text-[#8b7355]/70 font-serif leading-relaxed">
    Where every stitch tells a story of spring.
  </p>
</div>
```

### Input

田园核风格输入框

```tsx
<input
  type="text"
  placeholder="Write your thoughts..."
  className="
    w-full px-4 py-3
    bg-[#faf6f0]
    border border-[#8b7355]/30
    rounded-xl
    text-[#8b7355] placeholder-[#8b7355]/40
    font-serif
    focus:border-[#5a8f5a]/60
    focus:shadow-[0_0_12px_rgba(90,143,90,0.2)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Warm countryside button with soft serif text, rounded edges, and earthy tones

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Warm cottagecore card with linen-like background and floral border accents

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, floral, earthy

### Input

Warm cottagecore input with soft borders and earthy placeholder tones

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, floral

### Garden Panel

Linen-textured panel with vine border decoration for garden content

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, floral, honey

### Botanical Badge

Circular badge with pressed flower aesthetic for labels and tags

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: leaf, flower, berry

### Seed Packet Tag

Rectangular tag styled like vintage seed packet labels

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, rose, herb

### Mason Jar Progress

Progress bar styled like a mason jar filling up with preserves

**Parameters**:
- `value` (select): Value [default: 75]

**Variants**: honey, jam, herb

### Cross Stitch Divider

Decorative divider with cross-stitch embroidery pattern

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### Leaf Card

Card with botanical leaf corner decorations

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, autumn

### Journal Ornament

Decorative ornament for journal entries with botanical flourishes

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### Garden Tab

Tab component with botanical illustration styling

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: garden, kitchen, craft

### Wildflower Alert

Alert boxes with wildflower-themed decorations

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: info, warning, error, success

### Harvest Table

Table styled like a seed catalog or planting schedule

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

---

## Example Prompts


### Cottage Home Page

Warm countryside cottage-style homepage

```
Use Cottagecore style to create a cozy homepage:
1. Background: cream linen texture
2. Title: serif font in earth brown
3. Cards: rounded with floral borders
4. Buttons: green rounded-full with soft shadows
5. Overall warm, homey countryside feel
```

### SaaS Landing Page

Generate a SaaS product landing page in Cottagecore style

```
Create a SaaS landing page using Cottagecore style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Cottagecore style

```
Create a portfolio showcase page using Cottagecore style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Cottagecore Global Styles */

:root {
  --cottage-green: #5a8f5a;
  --cottage-yellow: #f5d75f;
  --cottage-brown: #8b7355;
  --cottage-pink: #d4a0a0;
  --cottage-cream: #faf6f0;
}

/* Linen texture background */
.cottage-linen {
  background-color: var(--cottage-cream);
  background-image: url("data:image/svg+xml,%3Csvg width='40' height='40' viewBox='0 0 40 40' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%238b7355' fill-opacity='0.03'%3E%3Cpath d='M0 0h20v20H0zM20 20h20v20H20z'/%3E%3C/g%3E%3C/svg%3E");
}

/* Floral border accent */
.cottage-border {
  border: 1px solid rgba(212, 160, 160, 0.4);
  border-radius: 1rem;
}

/* Warm serif heading */
.cottage-heading {
  font-family: Georgia, 'Times New Roman', serif;
  color: var(--cottage-brown);
}
@keyframes cottagecore-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes cottagecore-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.cottagecore-card {
  position: relative;
  overflow: hidden;
}

.cottagecore-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(90, 143, 90, 0.05), transparent);
  pointer-events: none;
}

.cottagecore-card:hover::before {
  opacity: 1;
}

.cottagecore-gradient {
  background: linear-gradient(135deg, #5a8f5a, #f5d75f);
}

.cottagecore-gradient-text {
  background: linear-gradient(135deg, #5a8f5a, #f5d75f);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.cottagecore-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(90, 143, 90, 0.08);
}

.cottagecore-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.cottagecore-animate-in {
  animation: cottagecore-fade-in 0.5s ease-out both;
}
```
