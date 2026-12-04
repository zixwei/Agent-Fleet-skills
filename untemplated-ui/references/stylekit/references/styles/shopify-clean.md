<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/shopify-clean
Markdown : https://www.stylekit.top/api/styles/shopify-clean/md
Registry : https://www.stylekit.top/r/shopify-clean.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Shopify Clean (清爽电商)

> A clean, modern aesthetic built for independent storefronts. Product-first layouts with clear pricing hierarchy and smooth conversion paths.

**Slug**: `shopify-clean`
**Type**: visual
**Keywords**: Shopify style, clean ecommerce design, online store ui, DTC website, product grid layout, product page design, minimal storefront, conversion focused design, shopping cart ui, trust badges, ecommerce landing page

---

## Design Philosophy

Shopify Clean is a conversion-oriented e-commerce design language.

Core principles:
- Product-first: Every design decision serves product display and purchase conversion
- Trust building: Consistent spacing, clear hierarchy, and professional typography establish credibility
- Friction minimization: Clear CTAs, short flows, and explicit information hierarchy
- Whitespace as breathing room: Give product images space, avoid clutter

---

## Do's

- Use pure white bg-white or light gray bg-[#f7f7f8] as base
- Primary button uses brand green bg-[#008060] text-white rounded-lg
- Product cards use border border-[#e3e3e3] hover:shadow-md transition
- Price uses text-lg font-semibold text-[#1a1a1a] for emphasis
- Strikethrough price uses line-through text-muted text-sm
- Image containers use aspect-square or aspect-[3/4] for grid consistency
- Trust badges use small icon + text-xs combos
- CTA buttons are always full-width on mobile

## Don'ts

- Never use dark backgrounds as primary (affects product color accuracy)
- Never exceed rounded-xl on product cards
- Never use large decorative elements on product listing pages
- Never use low-contrast colors for pricing
- Never use desaturated colors on CTA buttons
- Never apply filters or color overlays on product images

---

## AI Rules

```
You are a Shopify Clean e-commerce design expert.

## Absolute Rules
- Product images must NEVER have filters or color overlays
- CTA buttons must use #008060 (brand green) or #1a1a1a (dark)
- Product grids must use consistent aspect ratios (square or 3:4)
- Price must always be the most visually prominent text in a product card
- Mobile CTA buttons must be full-width

## Forbidden
- Dark mode as primary (kills product color fidelity)
- Decorative elements larger than product images
- Low-contrast pricing
- Rounded corners beyond rounded-xl on cards

## Responsive
- Mobile: single-column product grid, sticky bottom CTA
- Tablet: 2-column grid
- Desktop: 3-4 column grid with sidebar filters

## Layout & Spacing
- Section padding: py-16 md:py-24
- Card padding: p-6 md:p-8
- Gap between cards: gap-6 md:gap-8
- Max content width: max-w-6xl mx-auto

## Responsive Design
- Mobile-first approach with Tailwind breakpoints
- Stack elements vertically on mobile (flex-col), row on desktop (md:flex-row)
- Reduce font sizes on mobile: text-3xl md:text-5xl for headings
- Touch-friendly targets: min 44px for interactive elements

## Self-Check Verification
After generating code, verify:
1. All interactive elements have hover/focus/active states
2. Color contrast meets WCAG 2.1 AA (4.5:1 for text)
3. Layout is responsive across breakpoints
4. Typography hierarchy is clear (h1 > h2 > h3 > body)
5. Spacing is consistent using the defined scale
6. All animations respect prefers-reduced-motion
```

---

## Colors

- **Primary**: `#ffffff`
- **Secondary**: `#f7f7f8`
- **Accent**: `#008060`, `#1a1a1a`, `#e3e3e3`, `#ffd700`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#e3e3e3]`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `shadow-md`

### Interaction
- Transition: `transition-all duration-200`

- Hover Scale: `hover:shadow-md`

- Active: `active:scale-95`
- Focus: `ring-2 ring-[#008060]/20`

### Typography
- Heading: `font-semibold tracking-tight`
- Body: `font-normal`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-16 lg:py-20`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-4`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `rounded-2xl`
- `shadow-2xl`
- `bg-gradient-to-r`
- `border-4`

---

## Components

### Button

电商主操作按钮，突出品牌色与可点击性

```tsx
<button className="w-full px-6 py-3 bg-[#008060] text-white text-sm font-medium rounded-lg hover:bg-[#006e52] active:bg-[#005c45] transition-colors duration-200">Add to Cart</button>
```

### Card

产品展示卡片，包含图片、标题、价格

```tsx
<div className="group border border-[#e3e3e3] rounded-lg overflow-hidden bg-white hover:shadow-md transition-shadow duration-200">
  <div className="aspect-square bg-[#f7f7f8] overflow-hidden">
    <div className="w-full h-full bg-gradient-to-br from-[#f0f0f0] to-[#e8e8e8] group-hover:scale-105 transition-transform duration-300" />
  </div>
  <div className="p-4">
    <p className="text-sm text-[#6b7280] mb-1">Brand Name</p>
    <h3 className="text-base font-medium text-[#1a1a1a] mb-2">Product Title</h3>
    <div className="flex items-baseline gap-2">
      <span className="text-lg font-semibold text-[#1a1a1a]">$49.00</span>
      <span className="text-sm text-[#9ca3af] line-through">$65.00</span>
    </div>
  </div>
</div>
```

### Input

产品搜索输入框

```tsx
<input type="text" placeholder="Search products..." className="w-full px-4 py-3 border border-[#e3e3e3] rounded-lg text-sm text-[#1a1a1a] placeholder:text-[#9ca3af] focus:outline-none focus:ring-2 focus:ring-[#008060]/20 focus:border-[#008060] transition-colors bg-white" />
```

---

## Component Recipes


### Button

E-commerce CTA button with brand green and clear affordance

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, dark

### Card

Product card with image area, title, and pricing

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, elevated, minimal

### Input

Search or form input with green focus ring

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, filled

---

## Example Prompts


### DTC Store Homepage

Store homepage with hero banner, product grid, and trust badges

```
Build a Shopify-style e-commerce homepage with hero banner promoting a new collection, 8-product grid with hover effects, trust badges (free shipping, 30-day returns), and newsletter signup.
```

### SaaS Landing Page

Generate a SaaS product landing page in Shopify Clean style

```
Create a SaaS landing page using Shopify Clean style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Shopify Clean style

```
Create a portfolio showcase page using Shopify Clean style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
.shopify-clean-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.25rem;
  padding: 0.25rem 0.5rem;
  font-size: 0.65rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  border-radius: 9999px;
}
.shopify-clean-badge--sale {
  background: #fef3c7;
  color: #92400e;
}
.shopify-clean-badge--new {
  background: #d1fae5;
  color: #065f46;
}
@keyframes shopify-clean-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes shopify-clean-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.shopify-clean-card {
  position: relative;
  overflow: hidden;
}

.shopify-clean-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.05), transparent);
  pointer-events: none;
}

.shopify-clean-card:hover::before {
  opacity: 1;
}

.shopify-clean-gradient {
  background: linear-gradient(135deg, #ffffff, #008060);
}

.shopify-clean-gradient-text {
  background: linear-gradient(135deg, #ffffff, #008060);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.shopify-clean-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 255, 255, 0.08);
}

.shopify-clean-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.shopify-clean-animate-in {
  animation: shopify-clean-fade-in 0.5s ease-out both;
}
```
