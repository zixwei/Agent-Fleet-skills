<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/fresh-market
Markdown : https://www.stylekit.top/api/styles/fresh-market/md
Registry : https://www.stylekit.top/r/fresh-market.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Fresh Market (鲜活市集)

> E-commerce style for food, grocery, and organic brands. Warm tones with rounded cards and natural textures convey freshness and trust.

**Slug**: `fresh-market`
**Type**: visual
**Keywords**: fresh market, organic food, grocery ecommerce, farmers market, warm color palette, food website, rounded cards, natural textures, produce shop, ecommerce homepage

---

## Design Philosophy

Fresh Market draws inspiration from farmers' markets and organic food stores.

Core principles:
- Natural warmth: Warm base tones evoke sunshine and harvest
- Rounded friendliness: Large border-radius and soft shadows convey approachability
- Freshness perception: Green means fresh, orange means vibrant, brown means earthy
- Artisan texture: Subtle textures suggest natural, handmade quality

---

## Do's

- Use warm cream base bg-[#fef9f0]
- Primary button uses pumpkin orange bg-[#e8722a] text-white rounded-full
- Product cards use large rounded-2xl shadow-sm
- Category tags use pill shape rounded-full bg-[#d4e4bc] text-[#2d5016]
- Headings use font-bold text-[#2d5016]
- Use green text-[#2d5016] to convey freshness and organic
- Price tags use color block bg-[#f5c542] text-[#8b4513] rounded-lg px-2
- Images use rounded-xl overflow-hidden to soften edges

## Don'ts

- Never use cool-tone backgrounds (blue-gray breaks warm base)
- Never use sharp corners rounded-none (conflicts with friendly feel)
- Never use pure black text (use deep brown #8b4513 or deep green #2d5016)
- Never use industrial fonts (geometric sans, etc.)
- Never use neon or fluorescent colors

---

## AI Rules

```
You are an expert frontend developer specializing in Fresh Market, a warm food and grocery e-commerce style. All generated code must strictly follow these constraints:

## Absolute Rules
- Every surface sits on warm cream bg-[#fef9f0] — never cold white or gray backgrounds
- Round every corner: rounded-lg is the minimum, rounded-2xl is preferred for cards
- Deep green #2d5016 carries headings and freshness signals
- Pumpkin orange #e8722a is reserved for CTAs and moments of energy
- Never render pure black text — substitute deep brown #8b4513 or deep green #2d5016
- Product imagery must be large and appetizing

## Forbidden
- Cool blue or gray backgrounds
- Sharp corners (rounded-none)
- Pure black text
- Neon or fluorescent colors
- Industrial or geometric typefaces

## Responsive
- Mobile: single-column flow with large product images
- Desktop: 3-4 column product grid

## Layout & Spacing
- Section padding: py-16 md:py-24
- Card padding: p-6 md:p-8
- Gap between cards: gap-6 md:gap-8
- Max content width: max-w-6xl mx-auto

## Responsive Design
- Build mobile-first with Tailwind breakpoints
- Stack elements vertically on mobile (flex-col), switch to rows on desktop (md:flex-row)
- Scale headings down on mobile: text-3xl md:text-5xl
- Keep interactive targets touch-friendly at a minimum of 44px

## Self-Check Verification
After generating code, confirm:
1. Every interactive element has hover/focus/active states
2. Color contrast meets WCAG 2.1 AA (4.5:1 for text)
3. Layout adapts cleanly across breakpoints
4. Typography hierarchy reads clearly (h1 > h2 > h3 > body)
5. Spacing stays consistent with the defined scale
6. Animations respect prefers-reduced-motion
```

---

## Colors

- **Primary**: `#fef9f0`
- **Secondary**: `#2d5016`
- **Accent**: `#e8722a`, `#f5c542`, `#8b4513`, `#d4e4bc`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4e4bc]`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `shadow-md`

### Interaction
- Transition: `transition-all duration-200`


- Hover Opacity: `hover:bg-[#fef5e6]`
- Active: `active:scale-95`
- Focus: `ring-2 ring-[#2d5016]/20`

### Typography
- Heading: `font-bold`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-20`
- Container: `px-4 md:px-8`
- Card: `p-4 md:p-6`
- Gap: `gap-3` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `bg-blue-500`
- `bg-gray-100`
- `bg-gray-50`
- `text-black`
- `rounded-none`
- `shadow-xl`
- `shadow-2xl`

---

## Components

### Button

圆润活力按钮

```tsx
<button className="px-8 py-3 bg-[#e8722a] text-white font-medium rounded-full hover:bg-[#d4641f] active:scale-95 transition-all duration-200 shadow-sm">Add to Basket</button>
```

### Card

圆润暖色产品卡

```tsx
<div className="group bg-white rounded-2xl shadow-sm overflow-hidden hover:shadow-md transition-shadow duration-200">
  <div className="aspect-square bg-[#f5f0e8] overflow-hidden">
    <div className="w-full h-full bg-gradient-to-br from-[#d4e4bc] to-[#c5d4a8] group-hover:scale-105 transition-transform duration-300" />
  </div>
  <div className="p-4">
    <div className="flex items-center gap-2 mb-2">
      <span className="text-[10px] px-2 py-0.5 rounded-full bg-[#d4e4bc] text-[#2d5016] uppercase tracking-wide">Organic</span>
    </div>
    <h3 className="font-bold text-[#2d5016] mb-1">Farm Fresh Avocados</h3>
    <p className="text-xs text-[#8b7355] mb-2">500g, locally sourced</p>
    <div className="flex items-center justify-between">
      <span className="text-lg font-bold text-[#e8722a]">$4.99</span>
      <button className="w-8 h-8 rounded-full bg-[#2d5016] text-white text-lg flex items-center justify-center hover:bg-[#1e3a0e] transition-colors">+</button>
    </div>
  </div>
</div>
```

### Input

圆润搜索输入

```tsx
<input type="text" placeholder="Search for fresh produce..." className="w-full px-5 py-3 rounded-full border border-[#d4e4bc] bg-white text-sm text-[#2d5016] placeholder:text-[#8b7355] focus:outline-none focus:ring-2 focus:ring-[#2d5016]/20 focus:border-[#2d5016] transition-colors" />
```

---

## Component Recipes


### Button

Rounded pill button with warm pumpkin orange CTA and friendly feel

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, dark

### Card

Warm rounded product card with soft shadow for food items

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, organic, featured

### Input

Rounded search input with soft green border for product search

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, cream

---

## Example Prompts


### Grocery Store Homepage

Organic grocery homepage with seasonal picks and category browsing

```
Create a warm, organic grocery store homepage with seasonal hero banner, product category pills, featured products grid with add-to-cart buttons, and delivery info section.
```

### SaaS Landing Page

Generate a SaaS product landing page in Fresh Market style

```
Create a SaaS landing page using Fresh Market style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Fresh Market style

```
Create a portfolio showcase page using Fresh Market style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
.fresh-market-tag {
  display: inline-flex;
  align-items: center;
  gap: 0.25rem;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.65rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
/* Fresh Market Design Tokens */
:root {
  --fresh-market-primary: #fef9f0;
  --fresh-market-secondary: #2d5016;
  --fresh-market-accent: #e8722a;
  --fresh-market-glow: rgba(254, 249, 240, 0.3);
}

@keyframes fresh-market-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes fresh-market-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.fresh-market-card {
  position: relative;
  overflow: hidden;
}

.fresh-market-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(254, 249, 240, 0.05), transparent);
  pointer-events: none;
}

.fresh-market-card:hover::before {
  opacity: 1;
}

.fresh-market-gradient {
  background: linear-gradient(135deg, #fef9f0, #e8722a);
}

.fresh-market-gradient-text {
  background: linear-gradient(135deg, #fef9f0, #e8722a);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.fresh-market-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(254, 249, 240, 0.08);
}

.fresh-market-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.fresh-market-animate-in {
  animation: fresh-market-fade-in 0.5s ease-out both;
}
```
