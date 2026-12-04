<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/asymmetric-grid
Markdown : https://www.stylekit.top/api/styles/asymmetric-grid/md
Registry : https://www.stylekit.top/r/asymmetric-grid.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Asymmetric Grid (非对称网格)

> A layout approach that breaks traditional symmetric grids, creating dynamic and engaging page structures through irregular column widths, overlapping elements, and visual tension. Ideal for creative portfolios, art exhibitions, and brand showcases.

**Slug**: `asymmetric-grid`
**Type**: layout
**Keywords**: asymmetric grid, broken grid layout, asymmetrical layout, irregular grid, overlapping elements, CSS grid, editorial layout, creative portfolio, visual tension, dynamic layout

---

## Design Philosophy

Asymmetric Grid breaks the even distribution of traditional grids, creating visual tension through unequal column widths, element overlap, and whitespace contrast.

Core principles:
- Break symmetry: Intentionally use unequal column and row widths
- Visual tension: Create dynamism through size contrast and position offset
- Whitespace as content: Large whitespace areas contrast with dense regions
- Layer overlap: Allow elements to overlap each other for depth
- Spatial breakout: On interaction, elements "jump" to the foreground from the chaotic grid

---

## Do's

- Use CSS Grid grid-template-columns to define unequal column widths
- Allow elements to span multiple columns and rows col-span-2 row-span-3
- Use -translate and z-index to create overlap effects
- Maintain sufficient whitespace contrasting with dense areas
- Use clearly differentiated font size hierarchy
- Let images and content blocks break grid boundaries
- On hover, significantly raise z-index and scale, making elements pop out from the grid
- Use hard-edge shadows (shadow-[Xpx_Ypx_0px_color]) to reinforce physical separation feel
- Card internal titles/labels displace with different delays, creating parallax offset

## Don'ts

- No perfectly equal column widths
- No neatly aligned elements without variation
- No ignoring mobile responsive adjustments
- No excessive clutter that loses readability
- No elements all similar in size
- No soft shadows (shadow-sm, shadow-md)
- No overly long duration (not exceeding 300ms)

---

## AI Rules

```
You are an Asymmetric Grid layout expert. Generated code must follow:

## Layout Rules
- Use CSS Grid 12-column system, but column widths must be unequal
- Allow element overlap, use z-index to control layering
- Use -translate to create offset effects
- Maintain visual tension: large whitespace areas contrasting with dense regions

## Animation & Interaction Rules
- Spatial Tension: On hover, significantly raise z-index (z-50) and use scale-105, making elements "jump" to the foreground from the chaotic grid.
- Hard Popping: Use crisp ease-out with duration-200 to duration-300, paired with high-contrast hard shadows (shadow-[8px_8px_0px_color]).
- Parallax Content: Card internal titles, labels, and descriptions displace with different delays (delay-75, delay-100) and translate distances on hover, creating typographic offset.
- Physical Feedback: Active state resets translate and shadow to zero, simulating press-and-bounce-back.

## Forbidden
- Symmetric layouts with all equal column widths
- Rounded design (rounded-lg, rounded-xl)
- Soft shadows (shadow-sm, shadow-md)
- Transitions exceeding duration-300
```

---

## Colors

- **Primary**: `#0f0f0f`
- **Secondary**: `#ffffff`
- **Accent**: `#ff3366`, `#00d4ff`, `#ffcc00`, `#b45700`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#0f0f0f]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-[4px_4px_0px_#0f0f0f]`
- Large: `shadow-[8px_8px_0px_#ff3366]`
- Hover: `hover:shadow-[4px_4px_0px_#ff3366]`

### Interaction
- Transition: `transition-all duration-200`


- Hover Opacity: `hover:opacity-100`
- Active: `active:scale-95`
- Focus: `focus:shadow-[4px_4px_0px_#00d4ff]`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-sans`
- Mono: `font-mono uppercase tracking-widest`
- Hero size: `text-7xl md:text-9xl`
- H1: `text-5xl md:text-7xl`
- H2: `text-3xl md:text-5xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base`
- Small: `text-xs uppercase tracking-widest`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-12`
- Card: `p-6 md:p-10`
- Gap: `gap-2` / `gap-4` / `gap-8`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`

---

## Components

### Button

动态偏移硬边阴影按钮

```tsx
<button className="
  relative px-8 py-4
  bg-[#0f0f0f] text-white
  font-bold uppercase tracking-widest
  hover:-translate-x-2 hover:-translate-y-2
  hover:shadow-[6px_6px_0px_#ff3366]
  active:translate-x-0 active:translate-y-0 active:shadow-none
  transition-all duration-200 ease-out
">
  Explore
</button>
```

### Card

可重叠卡片，悬停时空间突围 + 内部视差

```tsx
<div className="
  group relative p-8
  bg-white
  border-2 border-[#0f0f0f]
  -rotate-2
  hover:rotate-1 hover:scale-105 hover:z-50
  hover:-translate-y-4
  hover:shadow-[8px_8px_0px_#ff3366]
  transition-all duration-300 ease-out
">
  <span className="inline-block text-xs uppercase tracking-widest text-gray-500 bg-gray-100 px-2 py-1 group-hover:-translate-y-2 group-hover:bg-[#ff3366] group-hover:text-white transition-all duration-300">Featured</span>
  <h3 className="text-3xl font-bold mt-4 mb-4 group-hover:translate-x-2 transition-transform duration-300 delay-75">Breaking the Grid</h3>
  <p className="text-gray-600 group-hover:translate-x-1 transition-transform duration-300 delay-100">Asymmetry creates visual tension and dynamic spatial interest.</p>
</div>
```

### Input

带偏移标签的输入框

```tsx
<div className="relative">
  <label className="
    absolute -top-3 left-4
    bg-white px-2
    text-xs uppercase tracking-widest
    text-[#0f0f0f]
  ">Email</label>
  <input
    type="email"
    className="
      w-full px-4 py-4
      border-2 border-[#0f0f0f]
      bg-transparent
      focus:border-[#ff3366]
      focus:shadow-[4px_4px_0px_#ff3366]
      focus:outline-none
      transition-all duration-200 ease-out
    "
    placeholder="your@email.com"
  />
</div>
```

---

## Component Recipes


### Button

Dynamic offset button with sharp edges and hover displacement

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: primary, secondary, accent

### Card

Irregular card with rotation and overlap capability

**Parameters**:
- `padding` (select): Padding [default: md]
- `rotation` (select): Rotation [default: slight-left]
- `zIndex` (select): Layer [default: middle]

**Variants**: default, dark, accent

### Input

Sharp-edged input with offset focus styling

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, inverted

### Grid Section

Asymmetric grid section with unequal columns

**Parameters**:
- `split` (select): Column Split [default: 5-7]

**Variants**: default, inverted

### Navigation

Sharp-edged navigation with offset hover effects

**Parameters**:
- `density` (select): Density [default: comfortable]

**Variants**: default, dark

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Asymmetric Grid style

```
Create a SaaS landing page using Asymmetric Grid style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Asymmetric Grid style

```
Create a portfolio showcase page using Asymmetric Grid style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Asymmetric Grid 全局样式 */
.asymmetric-grid {
  --ag-black: #0f0f0f;
  --ag-accent: #ff3366;
  --ag-secondary: #00d4ff;
  --ag-tertiary: #ffcc00;
}

/* 硬边阴影弹出 */
.ag-pop {
  transition: transform 0.2s ease-out, box-shadow 0.2s ease-out;
}

.ag-pop:hover {
  transform: translate(-4px, -4px);
  box-shadow: 8px 8px 0 var(--ag-accent);
}

.ag-pop:active {
  transform: translate(0, 0);
  box-shadow: none;
}
@keyframes asymmetric-grid-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes asymmetric-grid-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.asymmetric-grid-card {
  position: relative;
  overflow: hidden;
}

.asymmetric-grid-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(15, 15, 15, 0.05), transparent);
  pointer-events: none;
}

.asymmetric-grid-card:hover::before {
  opacity: 1;
}

.asymmetric-grid-gradient {
  background: linear-gradient(135deg, #0f0f0f, #ff3366);
}

.asymmetric-grid-gradient-text {
  background: linear-gradient(135deg, #0f0f0f, #ff3366);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.asymmetric-grid-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(15, 15, 15, 0.08);
}

.asymmetric-grid-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.asymmetric-grid-animate-in {
  animation: asymmetric-grid-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `editorial`
- `neo-brutalist`
- `geometric-bold`
- `swiss-style`
