<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/geometric-bold
Markdown : https://www.stylekit.top/api/styles/geometric-bold/md
Registry : https://www.stylekit.top/r/geometric-bold.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Geometric Bold (几何大胆风)

> Bold geometric design with strong shape contrasts, vivid color blocks, and dynamic compositions. Ideal for art exhibitions, design agencies, and creative brands.

**Slug**: `geometric-bold`
**Type**: visual
**Keywords**: geometric bold, geometric design, bold shapes, Bauhaus, Constructivism, color blocks, abstract geometry, hard edges, avant-garde, design agency, poster design

---

## Design Philosophy

Geometric Bold style is influenced by Bauhaus and Constructivist art, creating visual impact through simple yet powerful geometric shapes.

Core principles:
- Shape first: Geometric shapes are the core design language
- Bold contrast: Strong color and shape contrasts
- Dynamic balance: Create visual tension through asymmetry
- Artistic expression: Every page is a work of art

---

## Do's

- Use solid color blocks bg-black, bg-white, bg-red-500, bg-blue-600
- Use regular geometric shapes circle, square, triangle
- Boldly use oversized typography text-6xl, text-8xl, text-[10rem]
- Use absolute positioning to create overlapping effects
- Corners use rounded-none or rounded-full
- Use rotate-* to rotate elements for dynamic feel
- Black and white primary, one to two accent colors

## Don'ts

- Do not use gradient colors
- Do not use soft/low-contrast colors
- Do not use medium border-radius values like rounded-lg
- Do not use shadow effects
- Do not use too many colors (max 3-4)
- Do not use symmetrical/conventional layouts

---

## AI Rules

```
STYLE: Geometric Bold
TYPE: Bold artistic design with strong shapes

MUST USE:
- Solid color blocks: bg-black, bg-white, bg-red-500, bg-blue-600
- Regular geometric shapes: circles, squares, triangles
- Large typography: text-6xl, text-8xl, text-[10rem]
- Absolute positioning for overlapping elements
- Corners: rounded-none OR rounded-full only
- Rotation for dynamics: rotate-12, rotate-45
- Limited palette: black, white + 1-2 accent colors

MUST AVOID:
- Gradients
- Soft/low contrast colors
- Medium border-radius (rounded-lg)
- Shadows
- Too many colors (max 3-4)
- Symmetrical/conventional layouts

COLOR RULES:
- Base: Black and White
- Accents: Primary colors (red, blue, yellow)
- Maximum 3-4 colors per design

TYPOGRAPHY:
- Headings: font-black uppercase
- Labels: text-xs tracking-[0.3em]
- Numbers: Often used as design elements

## Animation & Interaction Rules

- Blocky Impact: Interactions use solid color hard-cuts and short displacement feedback, avoiding soft opacity transitions.
- Shape Snapping: Geometric decorations can instantly rotate/scale on hover, creating a structural mutation feel.
- Heavy Press: Active state prefers displacement and layer rebound to express pressing, not relying on soft scaling.
- Linear & Fast: Uniformly use duration-100 + ease-linear, rejecting spring feel and slow trailing.
```

---

## Colors

- **Primary**: `#000000`
- **Secondary**: `#ffffff`
- **Accent**: `#ff0000`, `#0000ff`, `#ffff00`, `#6c3b00`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-black`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-colors duration-200`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `shadow-none`

### Typography
- Heading: `font-black uppercase tracking-tight`
- Body: `font-sans font-medium`
- Mono: `font-mono`
- Hero size: `text-6xl md:text-8xl lg:text-[10rem]`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-24 lg:py-32`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-6 md:p-8`
- Gap: `gap-2 md:gap-4` / `gap-4 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `shadow-sm`
- `shadow`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `bg-gradient-to-l`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `text-gray-300`
- `text-gray-400`
- `bg-gray-100`
- `bg-gray-200`
- `opacity-50`
- `opacity-60`
- `opacity-70`
- `font-light`
- `font-normal`
- `font-thin`

---

## Components

### Button

Geometric Bold 风格按钮，强调硬切换色块与几何碰撞反馈

```tsx
// Primary Button - Square
<button className="group relative px-8 py-4 bg-black text-white border-4 border-black font-bold uppercase tracking-widest transition-transform duration-100 ease-linear hover:bg-red-500 hover:-translate-x-1 hover:-translate-y-1 active:translate-x-1 active:translate-y-1">
  <span className="absolute inset-0 -z-10 translate-x-2 translate-y-2 bg-blue-600 transition-transform duration-100 ease-linear group-hover:translate-x-3 group-hover:translate-y-3 group-active:translate-x-1 group-active:translate-y-1" />
  <span className="relative">Explore</span>
</button>

// Circle Button
<button className="w-24 h-24 bg-blue-600 text-white rounded-full border-4 border-black font-bold uppercase text-xs tracking-widest transition-all duration-100 ease-linear hover:bg-black hover:text-white hover:scale-[1.08] active:scale-95">
  Click
</button>

// Outlined Button
<button className="px-8 py-4 bg-white text-black border-4 border-black font-bold uppercase tracking-widest transition-all duration-100 ease-linear hover:bg-black hover:text-white hover:translate-x-1 hover:-translate-y-1 active:translate-y-1 active:translate-x-1">
  View Work
</button>
```

### Card

Geometric Bold 风格卡片，强调形状突变与结构位移

```tsx
<div className="group relative bg-white border-4 border-black p-8 transition-all duration-100 ease-linear hover:bg-yellow-300 hover:-translate-x-2 hover:-translate-y-2">
  {/* Decorative shape */}
  <div className="absolute -top-6 -right-6 w-12 h-12 bg-red-500 rotate-45 border-4 border-black transition-all duration-100 ease-linear group-hover:scale-150 group-hover:rotate-90 group-hover:bg-blue-600" />

  <span className="inline-block text-xs font-bold uppercase tracking-[0.3em] bg-black text-white px-2 py-1 transition-colors duration-100 ease-linear group-hover:bg-red-500">01</span>
  <h3 className="text-4xl font-black uppercase mt-3 mb-4 leading-none">Project Name</h3>
  <p className="text-black/70 leading-relaxed">
    Bold geometric design with hard color cuts and shape-driven motion.
  </p>

  {/* Bottom accent bar */}
  <div className="absolute bottom-0 left-0 h-2 w-1/4 bg-black transition-all duration-100 ease-linear group-hover:w-full group-hover:bg-blue-600" />
</div>
```

### Input

Geometric Bold 风格的输入框

```tsx
<div className="space-y-2">
  <label className="block text-xs font-bold uppercase tracking-[0.3em]">Email</label>
  <input
    type="email"
    className="w-full px-4 py-4 bg-white border-4 border-black text-black font-medium placeholder:text-gray-400 focus:outline-none focus:bg-yellow-300 transition-colors duration-200"
    placeholder="YOUR@EMAIL.COM"
  />
</div>
```

---

## Component Recipes


### Button

Bold button with thick borders, sharp corners, and high contrast

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Bold card with thick border, sharp corners, and offset shadow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, accent, inverted

### Input

Bold input with thick border, sharp corners, and color focus

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, offset

---

## Example Prompts


### Design Agency Portfolio

Generate geometric design agency portfolio

```
Create a design agency portfolio using Geometric Bold style:
- Full-bleed hero with oversized typography
- Project grid with overlapping shapes
- About section with bold number accents
- Contact with geometric form fields
- Black/white base with red/blue accents
- Rotating/offset decorative shapes
- No shadows, no gradients
```

### SaaS Landing Page

Generate a SaaS product landing page in Geometric Bold style

```
Create a SaaS landing page using Geometric Bold style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Geometric Bold style

```
Create a portfolio showcase page using Geometric Bold style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Geometric Bold Global Styles */
@layer base {
  body {
    @apply bg-white text-black antialiased;
  }

  h1, h2, h3 {
    @apply font-black uppercase tracking-tight;
  }

  ::selection {
    @apply bg-black text-white;
  }
}

/* Geometric shape utilities */
.shape-circle {
  @apply rounded-full;
}

.shape-square {
  @apply rounded-none aspect-square;
}
/* Geometric Bold Design Tokens */
:root {
  --geometric-bold-primary: #000000;
  --geometric-bold-secondary: #ffffff;
  --geometric-bold-accent: #ff0000;
  --geometric-bold-glow: rgba(0, 0, 0, 0.3);
}

@keyframes geometric-bold-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes geometric-bold-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.geometric-bold-card {
  position: relative;
  overflow: hidden;
}

.geometric-bold-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.05), transparent);
  pointer-events: none;
}

.geometric-bold-card:hover::before {
  opacity: 1;
}

.geometric-bold-gradient {
  background: linear-gradient(135deg, #000000, #ff0000);
}

.geometric-bold-gradient-text {
  background: linear-gradient(135deg, #000000, #ff0000);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.geometric-bold-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(0, 0, 0, 0.08);
}

.geometric-bold-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.geometric-bold-animate-in {
  animation: geometric-bold-fade-in 0.5s ease-out both;
}
```
