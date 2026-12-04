<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/retro-vintage
Markdown : https://www.stylekit.top/api/styles/retro-vintage/md
Registry : https://www.stylekit.top/r/retro-vintage.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Retro Vintage (复古怀旧风)

> Nostalgic retro design style with vintage typography, retro color tones, and handcrafted texture elements. Ideal for cafes, vintage brands, indie magazines, and music labels.

**Slug**: `retro-vintage`
**Type**: visual
**Keywords**: retro vintage, vintage web design, retro design, nostalgic aesthetic, vintage typography, aged paper texture, mid-century design, cafe website design, old-school branding, indie magazine

---

## Design Philosophy

Retro Vintage style draws inspiration from mid-20th century design aesthetics, creating a warm sense of time through vintage typography, aged textures, and nostalgic color tones.

Core principles:
- Time-worn patina: Design carries the warmth and stories of passing years
- Handcrafted warmth: Avoid overly digital coldness
- Timeless classics: Use design elements proven by time
- Cultural depth: Convey a sense of history and cultural identity

---

## Do's

- Use vintage color tones sepia, amber, brown series
- Add paper texture or aged effects to backgrounds
- Use serif fonts or vintage sans-serif fonts
- Borders use border-2 or border-4 thick borders
- Add decorative border elements (corner ornaments, dividers)
- Use old-style typography (uppercase titles, letter spacing)
- Images add aged filters sepia brightness-90
- Antique Stillness: zero scale or translate-y — old paper lies flat, it does not float or bounce
- Ink & Oxidation: hover slightly darkens background (hover:bg-[#eedbc2]) and deepens text (group-hover:text-[#5c2e0a]) — simulating paper yellowing and ink settling over decades
- Slow Passage of Time: all transitions use duration-700 ease-in-out — historical materials change slowly, never use duration-150 or faster
- Corner Reveal: decorative corner ornaments use opacity-30 group-hover:opacity-100 transition-opacity duration-700 — historical details emerge slowly as readers lean in

## Don'ts

- Do not use modern gradient effects
- Do not use neon/high-saturation colors
- Do not use minimalist/flat modern design language
- Do not use overly rounded corners
- Do not use glassmorphism effects
- Do not use excessive animation interactions
- Do not use any scale or translate-y animations (Antique Stillness -- old paper does not float or bounce)
- Do not use duration-150 or faster transitions (Slow Passage -- oxidation is a geological process, not a click event)
- Do not introduce new saturated colors on hover (only deepen existing vintage tones, never replace with modern colors)

---

## AI Rules

```
STYLE: Retro Vintage
TYPE: Nostalgic, classic design aesthetic

MUST USE:
- Vintage color palette: sepia, amber, brown tones
- Paper texture or aged effects on backgrounds
- Serif fonts or vintage sans-serif
- Thick borders: border-2 or border-4
- Decorative elements (corner ornaments, dividers)
- Old-style typography: uppercase, tracking-widest
- Image filters: sepia, brightness-90

MUST AVOID:
- Modern gradients
- Neon/high saturation colors
- Minimalist/flat modern design
- Very rounded corners
- Glass morphism effects
- Heavy animations

COLOR PALETTE:
- Primary: Saddle brown (#8b4513)
- Background: Cream/Parchment (#f5e6d3)
- Accent: Rust red (#c94c4c), Forest green (#2e4a3f)

TYPOGRAPHY:
- Headings: font-serif, uppercase option
- Labels: text-xs uppercase tracking-[0.2em]
- Body: font-serif, relaxed leading

## Animation & Interaction Rules

- Antique Stillness: Absolutely zero `scale` or `translate-y` motion. Old parchment lies flat on the table -- it does not float, lift, or bounce. Forbidden: `hover:-translate-y-*`, `hover:scale-*`.
- Ink & Oxidation: Hover subtly darkens the background (`hover:bg-[#eedbc2]`) and deepens text color (`group-hover:text-[#5c2e0a]`). This simulates paper yellowing and ink darkening over time -- not a modern color swap.
- Slow Passage of Time: All transitions must use `duration-700 ease-in-out` or longer. Historical materials change slowly. Never use `duration-150` or faster.
- Corner Reveal: Decorative corner ornaments use `opacity-30 group-hover:opacity-100 transition-opacity duration-700` -- as if readers discover hidden details by leaning in closely.
```

---

## Colors

- **Primary**: `#8b4513`
- **Secondary**: `#f5e6d3`
- **Accent**: `#c94c4c`, `#2e4a3f`, `#d4a373`, `#816904`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#8b4513]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[0_2px_4px_rgba(139,69,19,0.1)]`
- Medium: `shadow-[0_4px_8px_rgba(139,69,19,0.15)]`
- Large: `shadow-[0_8px_16px_rgba(139,69,19,0.2)]`
- Hover: `hover:shadow-[0_4px_12px_rgba(139,69,19,0.2)]`

### Interaction
- Transition: `transition-colors duration-200`


- Hover Opacity: `hover:opacity-85`
- Active: `active:opacity-75`
- Focus: `focus:shadow-[0_2px_8px_rgba(139,69,19,0.15)]`

### Typography
- Heading: `font-serif uppercase tracking-widest`
- Body: `font-serif`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-14 md:py-24 lg:py-32`
- Container: `px-6 md:px-10 lg:px-16`
- Card: `p-6 md:p-8`
- Gap: `gap-3 md:gap-5` / `gap-5 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `bg-gradient-to-l`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `bg-[#ff00ff]`
- `bg-[#00ffff]`
- `bg-[#ff71ce]`
- `text-[#ff00ff]`
- `text-[#00ffff]`
- `shadow-[0_0_`
- `backdrop-blur`
- `font-sans`
- `bg-white`

---

## Components

### Button

Retro Vintage 风格按钮，Antique Stillness 零位移 + Slow Passage `duration-700` + Ink & Oxidation 颜色加深

```tsx
<button className="
  px-10 py-4
  bg-[#f5e6d3] text-[#8b4513]
  border-4 border-double border-[#8b4513]
  font-serif uppercase tracking-[0.2em] text-sm
  hover:bg-[#8b4513] hover:text-[#f5e6d3]
  hover:tracking-[0.25em]
  active:bg-[#5c2e0a] active:border-[#5c2e0a]
  transition-all duration-700 ease-in-out
">
  Discover History
</button>
```

### Card

Retro Vintage 风格卡片，Corner Reveal 角落装饰缓慢显现 + Ink & Oxidation 背景氧化加深

```tsx
<div className="group bg-[#f5e6d3] border-2 border-[#8b4513]/40 p-10 relative hover:bg-[#eedbc2] hover:border-[#8b4513] transition-colors duration-700 ease-in-out cursor-default">
  {/* Corner decorations — emerge slowly on hover (Corner Reveal) */}
  <div className="absolute top-2 left-2 w-6 h-6 border-t-2 border-l-2 border-[#8b4513] opacity-30 group-hover:opacity-100 transition-opacity duration-700" />
  <div className="absolute top-2 right-2 w-6 h-6 border-t-2 border-r-2 border-[#8b4513] opacity-30 group-hover:opacity-100 transition-opacity duration-700" />
  <div className="absolute bottom-2 left-2 w-6 h-6 border-b-2 border-l-2 border-[#8b4513] opacity-30 group-hover:opacity-100 transition-opacity duration-700" />
  <div className="absolute bottom-2 right-2 w-6 h-6 border-b-2 border-r-2 border-[#8b4513] opacity-30 group-hover:opacity-100 transition-opacity duration-700" />
  <span className="text-xs font-serif uppercase tracking-[0.3em] text-[#8b4513]/60">Chapter One</span>
  <h3 className="text-3xl font-serif text-[#8b4513] mt-4 mb-6">The Grand Archives</h3>
  <p className="text-[#8b4513]/80 leading-loose font-serif group-hover:text-[#5c2e0a] transition-colors duration-700">
    A story that spans generations, told through craftsmanship and the slow passage of time.
  </p>
</div>
```

### Input

Retro Vintage 风格的输入框

```tsx
<div className="space-y-2">
  <label className="block text-xs font-serif uppercase tracking-[0.2em] text-[#8b4513]">Your Name</label>
  <input
    type="text"
    className="w-full px-4 py-3 bg-transparent border-2 border-[#8b4513] text-[#8b4513] font-serif placeholder:text-[#8b4513]/40 focus:outline-none focus:bg-[#8b4513]/5 transition-colors duration-200"
    placeholder="Enter your name..."
  />
</div>
```

---

## Component Recipes


### Button

Vintage button with serif font, warm tones, and wide letter-spacing

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Vintage card with parchment background and decorative borders

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, ornate, dark

### Input

Vintage input with serif font and warm border colors

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, filled

---

## Example Prompts


### Coffee Shop Website

Generate vintage coffee shop website

```
Create a coffee shop website using Retro Vintage style:
- Hero with sepia-toned coffee imagery
- Menu section with decorative borders
- About us with vintage typography
- Contact with old-style form styling
- Paper texture backgrounds
- Ornamental corner decorations
- Serif fonts throughout
```

### SaaS Landing Page

Generate a SaaS product landing page in Retro Vintage style

```
Create a SaaS landing page using Retro Vintage style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Retro Vintage style

```
Create a portfolio showcase page using Retro Vintage style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Retro Vintage Global Styles */
@layer base {
  body {
    @apply bg-[#f5e6d3] text-[#8b4513] antialiased;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 400 400' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)' opacity='0.08'/%3E%3C/svg%3E");
  }

  h1, h2, h3, h4 {
    @apply font-serif;
  }
}

/* Decorative divider */
.retro-divider {
  @apply flex items-center gap-4;
}
.retro-divider::before,
.retro-divider::after {
  content: '';
  @apply flex-1 h-px bg-[#8b4513]/30;
}
/* Retro Vintage Design Tokens */
:root {
  --retro-vintage-primary: #8b4513;
  --retro-vintage-secondary: #f5e6d3;
  --retro-vintage-accent: #c94c4c;
  --retro-vintage-glow: rgba(139, 69, 19, 0.3);
}

@keyframes retro-vintage-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes retro-vintage-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.retro-vintage-gradient {
  background: linear-gradient(135deg, #8b4513, #c94c4c);
}

.retro-vintage-gradient-text {
  background: linear-gradient(135deg, #8b4513, #c94c4c);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.retro-vintage-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(139, 69, 19, 0.08);
}

.retro-vintage-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.retro-vintage-animate-in {
  animation: retro-vintage-fade-in 0.5s ease-out both;
}

.retro-vintage-focus { outline: 2px solid var(--retro-vintage-primary, currentColor); outline-offset: 2px; }

/* Responsive utilities */
@media (prefers-reduced-motion: reduce) {
  .retro-vintage-animate-in {
    animation: none;
  }
}

@media (min-width: 768px) {
  .retro-vintage-card {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }
}

/* Print styles */
@media print {
  .retro-vintage-gradient,
  .retro-vintage-frosted {
    background: none;
    backdrop-filter: none;
  }
}
```
