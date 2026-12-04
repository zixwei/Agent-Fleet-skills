<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/luxury-retail
Markdown : https://www.stylekit.top/api/styles/luxury-retail/md
Registry : https://www.stylekit.top/r/luxury-retail.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Luxury Retail (奢品零售)

> Premium retail aesthetic with generous whitespace, serif typography, and gold-marble accents that communicate exclusivity and refinement.

**Slug**: `luxury-retail`
**Type**: visual
**Keywords**: luxury retail, luxury brand website, high-end ecommerce, premium design, serif typography, generous whitespace, gold accents, fashion website, jewelry website, elegant minimalism

---

## Design Philosophy

Luxury Retail design philosophy comes from high-end fashion and jewelry retail.

Core principles:
- Restraint is prestige: Fewer elements communicate luxury; whitespace is the most expensive design language
- Serif authority: Serif fonts establish heritage and craftsmanship
- Gold accents: Gold appears only as accent on key interactions and dividers
- Tactile quality: Subtle textures and gradients suggest material refinement

---

## Do's

- Use warm white bg-[#faf9f6] instead of pure white
- Headings use serif font-serif text-[#1a1a1a]
- Gold accents limited to borders, dividers, icons: border-[#c9a96e] or text-[#c9a96e]
- Product images use large display, at least aspect-[3/4]
- Buttons use thin border style: border border-[#1a1a1a] bg-transparent hover:bg-[#1a1a1a] hover:text-white
- Body text uses tracking-wide and leading-relaxed for elegance
- Use 1px dividers border-[#e8e0d4] instead of thick separators

## Don'ts

- Never use saturated bright colors (breaks premium feel)
- Never use sans-serif bold as main heading
- Never exceed rounded-sm (luxury prefers sharp or micro-rounded corners)
- Never use gold as a large fill color (gold is accent only)
- Never use emojis or cartoon graphics
- Never use small product images (luxury images must be large and clear)

---

## AI Rules

```
You are a Luxury Retail design expert.

## Absolute Rules
- Headings MUST be set in serif fonts
- Background is warm white #faf9f6 — never pure white
- Gold #c9a96e is strictly an accent: borders, dividers, small text only
- Product images stay large (aspect-[3/4] minimum)
- Buttons are outlined, never filled; hover inverts them to solid
- All text carries generous tracking and leading

## Forbidden
- Bright saturated colors
- Corner radii beyond rounded-sm
- Bold sans-serif headings
- Large gold fill areas
- Emojis or cartoon graphics
- Small product thumbnails

## Responsive
- Mobile: full-width hero, stacked product cards
- Desktop: 2-3 column editorial grid

## Layout & Spacing
- Section padding: py-16 md:py-24
- Card padding: p-6 md:p-8
- Gap between cards: gap-6 md:gap-8
- Max content width: max-w-6xl mx-auto

## Responsive Design
- Mobile-first approach with Tailwind breakpoints
- Stack elements vertically on mobile (flex-col), switch to rows on desktop (md:flex-row)
- Scale down type on mobile: text-3xl md:text-5xl for headings
- Touch-friendly targets: minimum 44px for interactive elements

## Self-Check Verification
After generating code, verify:
1. Every interactive element has hover/focus/active states
2. Color contrast meets WCAG 2.1 AA (4.5:1 for text)
3. Layout stays responsive across breakpoints
4. Typography hierarchy is clear (h1 > h2 > h3 > body)
5. Spacing follows the defined scale consistently
6. All animations honor prefers-reduced-motion
```

---

## Colors

- **Primary**: `#faf9f6`
- **Secondary**: `#1a1a1a`
- **Accent**: `#c9a96e`, `#8b7355`, `#e8e0d4`, `#2c2c2c`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#e8e0d4]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-all duration-300`


- Hover Opacity: `hover:opacity-80`
- Active: `active:scale-95`
- Focus: `focus:shadow-none`

### Typography
- Heading: `font-serif text-[#1a1a1a] tracking-wide`
- Body: `text-[#8b7355] tracking-wide leading-relaxed`
- Mono: `font-mono text-sm`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl lg:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-8`
- Card: `p-0`
- Gap: `gap-4` / `gap-8` / `gap-16`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `bg-blue-500`
- `bg-red-500`
- `shadow-2xl`

---

## Components

### Button

细边框反转按钮，传递克制与精致

```tsx
<button className="px-8 py-3 border border-[#1a1a1a] text-[#1a1a1a] text-xs tracking-[0.2em] uppercase font-light hover:bg-[#1a1a1a] hover:text-[#faf9f6] transition-all duration-300">Discover</button>
```

### Card

大图产品卡，极简信息层级

```tsx
<div className="group">
  <div className="aspect-[3/4] bg-[#f0ece4] overflow-hidden mb-4">
    <div className="w-full h-full bg-gradient-to-b from-[#e8e0d4] to-[#d8cfc0] group-hover:scale-[1.02] transition-transform duration-500" />
  </div>
  <p className="text-xs tracking-[0.15em] uppercase text-[#8b7355] mb-1">Collection</p>
  <h3 className="font-serif text-lg text-[#1a1a1a] mb-1">Signature Piece</h3>
  <p className="text-sm text-[#8b7355]">$1,280</p>
</div>
```

### Input

底部细线输入框

```tsx
<input type="text" placeholder="Your email" className="w-full py-3 bg-transparent border-b border-[#c9a96e] text-sm text-[#1a1a1a] placeholder:text-[#8b7355] focus:outline-none focus:border-[#1a1a1a] transition-colors tracking-wide" />
```

---

## Component Recipes


### Button

Outlined border button that inverts on hover for restrained luxury feel

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: outlined, gold, filled

### Card

Large-image product card with serif title and minimal info hierarchy

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, bordered

### Input

Bottom-border input with transparent background for luxury forms

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, dark

### Heading

Serif heading with wide tracking for luxury brand feel

**Parameters**:
- `level` (select): Level [default: h1]

**Variants**: default, gold, light

### Badge

Minimal luxury badge with wide letter spacing

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, gold, dark

### Navigation

Centered logo navigation with brand hierarchy

**Parameters**:
- `sticky` (boolean): Sticky

**Variants**: default, dark

---

## Example Prompts


### Luxury Brand Homepage

Premium brand homepage with fullscreen hero, product showcase, brand story

```
Create a luxury brand homepage with a full-height hero showing seasonal collection, 4-product editorial grid, gold divider accents, and serif typography throughout.
```

### SaaS Landing Page

Generate a SaaS product landing page in Luxury Retail style

```
Create a SaaS landing page using Luxury Retail style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Luxury Retail style

```
Create a portfolio showcase page using Luxury Retail style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
.luxury-divider {
  height: 1px;
  background: linear-gradient(to right, transparent, #c9a96e, transparent);
  margin: 2rem 0;
}
/* Luxury Retail Design Tokens */
:root {
  --luxury-retail-primary: #faf9f6;
  --luxury-retail-secondary: #1a1a1a;
  --luxury-retail-accent: #c9a96e;
  --luxury-retail-glow: rgba(250, 249, 246, 0.3);
}

@keyframes luxury-retail-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes luxury-retail-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.luxury-retail-card {
  position: relative;
  overflow: hidden;
}

.luxury-retail-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(250, 249, 246, 0.05), transparent);
  pointer-events: none;
}

.luxury-retail-card:hover::before {
  opacity: 1;
}

.luxury-retail-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(250, 249, 246, 0.08);
}

.luxury-retail-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.luxury-retail-animate-in {
  animation: luxury-retail-fade-in 0.5s ease-out both;
}
```
