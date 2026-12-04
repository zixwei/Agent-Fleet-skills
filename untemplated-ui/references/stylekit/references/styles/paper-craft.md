<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/paper-craft
Markdown : https://www.stylekit.top/api/styles/paper-craft/md
Registry : https://www.stylekit.top/r/paper-craft.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Paper Craft (纸艺手作)

> Paper craft and paper-cut style with layered paper effects, soft shadows suggesting depth, and handmade textured edges. Ideal for children's brands, educational products, and creative studios.

**Slug**: `paper-craft`
**Type**: visual
**Keywords**: paper craft, papercut design, layered paper effect, origami, handmade collage, paper texture, soft layered shadows, craft aesthetic, scrapbook style, kids website design, educational website

---

## Design Philosophy

Paper Craft draws design inspiration from paper-cutting art, origami, and handmade collage. Through layered paper effects, soft shadows, and irregular handmade edges, it creates a warm, tactile visual experience.

Core concepts:
- Paper layering: Multiple layers of shadows and subtle offsets create a realistic stacked-paper feel
- Handmade texture: Slightly irregular edges avoid an overly digital precision
- Soft colors: Warm paper-like base colors paired with bright but non-glaring colored paper pieces
- Depth suggestion: Shadow direction and intensity convey front-to-back layer relationships

This style deliberately avoids the cold, hard precision of the digital world, instead embracing the warmth of handmade craftsmanship. Every UI element should look as if it were cut, folded, and glued from colored paper -- buttons are raised paper pieces, cards are stacked paper layers, input fields are cutout grooves in paper.

Suitable for: children's education apps, handmade craft shops, kindergarten websites, creative studio portfolios, and DIY tutorial platforms.

---

## Do's

- Use paper white bg-[#fdf6ee] or soft warm white for backgrounds
- Cards use paper shadows shadow-[4px_4px_0px_rgba(0,0,0,0.08)] to simulate raised effects
- Buttons use offset shadows shadow-[3px_3px_0px_rgba(0,0,0,0.1)] to simulate paper piece elevation
- Use rounded but imperfect corners rounded-xl paired with slight rotation rotate-[1deg]
- Color blocks use bright craft colors bg-[#e85d75], bg-[#5cb8a5], bg-[#f5c040]
- Text uses dark color text-[#2d2d2d] paired with handwritten-feel or rounded sans-serif fonts
- Layering effects use multiple divs with absolute positioning and different shadow depths
- On hover, slightly lift hover:-translate-y-1 hover:shadow-[5px_5px_0px_rgba(0,0,0,0.12)]
- Multi-layer cards on hover let bottom paper layers fan out in different directions (Layer Separation)
- When buttons and cards shift, shadow offset distance increases in sync, emphasizing paper lifting off the surface
- Input focus uses deeper inset shadow to simulate cardboard cutout (Cutout Depth)

## Don'ts

- Do not use dark/black backgrounds
- Do not use glow effects or neon shadows
- Do not use metallic textures or glassmorphism
- Do not use overly precise right-angle edges (looks too digital)
- Do not use high-saturation fluorescent colors
- Do not use gradient glow effects
- Do not use drop-shadow filters (use box-shadow to simulate paper shadows)
- Do not use spring bounce curves (paper is light but not rubbery)
- Do not let layered paper pieces all move in the same direction on hover (loses the handmade peeling feel)

---

## AI Rules

```
STYLE: Paper Craft
TYPE: Handmade paper art interface

MUST USE:
- Warm paper background: bg-[#fdf6ee]
- Paper offset shadows: shadow-[4px_4px_0px_rgba(0,0,0,0.08)]
- Bright craft colors: #e85d75, #5cb8a5, #f5c040, #6b7fb5
- Rounded corners: rounded-xl or rounded-2xl
- Slight rotations: rotate-[1deg] for playful paper feel
- Layered paper effect: multiple stacked divs with rotation
- Dark text on light: text-[#2d2d2d]
- Lift on hover: hover:-translate-y-1

MUST AVOID:
- Dark/black backgrounds
- Neon or glow effects
- Metallic or glass effects
- Sharp precise corners
- Fluorescent colors
- Drop-shadow filters (use box-shadow)
- Gradient glows

COLOR RULES:
- Craft Red: #e85d75 (primary)
- Paper White: #fdf6ee (background)
- Paper Teal: #5cb8a5
- Paper Yellow: #f5c040
- Paper Blue: #6b7fb5
- Text: #2d2d2d

SPECIAL EFFECTS:
- Multi-layer paper stacking with rotation offsets
- Inset shadows for cut-out/embossed feel
- Active press-down: active:translate-y-0.5
- Paper texture overlay for authenticity

## Animation & Interaction Rules

- Layer Separation: Multi-layer paper pieces on hover should fan out slightly in different directions, with increased inter-layer shadow offset.
- Crisp Cutouts: Input focus or active feedback can deepen inset shadows, simulating cardboard cutout depth.
- Stiff Paper Feel: Interactions use duration-200/300 + ease-out, avoiding spring elasticity.
- Offset Lift: When elements shift, shadow offset should increase in sync, maintaining physical consistency of paper lifting off the surface.
```

---

## Colors

- **Primary**: `#e85d75`
- **Secondary**: `#fdf6ee`
- **Accent**: `#5cb8a5`, `#f5c040`, `#6b7fb5`, `#81a7e2`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#e0d8cc]`
- Radius: `rounded-xl`

### Shadow
- Small: `shadow-[2px_2px_0px_rgba(0,0,0,0.06)]`
- Medium: `shadow-[4px_4px_0px_rgba(0,0,0,0.08)]`
- Large: `shadow-[6px_6px_0px_rgba(0,0,0,0.1)]`
- Hover: `hover:shadow-[5px_5px_0px_rgba(0,0,0,0.12)]`

### Interaction
- Transition: `transition-all duration-200`

- Hover Scale: `hover:-translate-y-0.5`

- Active: `active:translate-y-0.5 active:shadow-[1px_1px_0px_rgba(0,0,0,0.06)]`
- Focus: `focus:shadow-[0_0_0_3px_rgba(232,93,117,0.15)]`

### Typography
- Heading: `font-bold`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-20`
- Container: `px-4 md:px-8`
- Card: `p-6`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `bg-black`
- `bg-gray-900`
- `bg-gray-950`
- `shadow-[0_0_`
- `text-cyan-`
- `text-fuchsia-`
- `bg-cyan-`
- `bg-fuchsia-`

---

## Components

### Button

纸艺风格纸片按钮，强调硬挺纸板位移和阴影联动

```tsx
// Paper Primary
<button className="px-8 py-3 bg-[#e85d75] text-white font-bold rounded-xl shadow-[4px_4px_0px_rgba(45,45,45,0.15)] hover:-translate-y-1 hover:-translate-x-1 hover:shadow-[6px_6px_0px_rgba(45,45,45,0.15)] active:translate-y-1 active:translate-x-1 active:shadow-[1px_1px_0px_rgba(45,45,45,0.2)] transition-all duration-200 ease-out -rotate-1 hover:rotate-0">
  Create
</button>

// Paper Teal
<button className="px-8 py-3 bg-[#5cb8a5] text-white font-bold rounded-xl shadow-[4px_4px_0px_rgba(45,45,45,0.15)] hover:-translate-y-1 hover:translate-x-0.5 hover:shadow-[6px_6px_0px_rgba(45,45,45,0.14)] active:translate-y-1 active:shadow-[1px_1px_0px_rgba(45,45,45,0.2)] transition-all duration-200 ease-out rotate-[0.5deg] hover:rotate-0">
  Explore
</button>

// Paper Outline
<button className="px-8 py-3 bg-white border-2 border-[#2d2d2d] text-[#2d2d2d] font-bold rounded-xl shadow-[3px_3px_0px_rgba(0,0,0,0.08)] hover:-translate-y-0.5 hover:shadow-[5px_5px_0px_rgba(0,0,0,0.12)] active:translate-y-0.5 active:shadow-[1px_1px_0px_rgba(0,0,0,0.1)] transition-all duration-200 ease-out">
  Learn More
</button>
```

### Card

纸艺风格层叠卡片，hover 时纸层分离散开

```tsx
<div className="group relative w-full max-w-sm">
  {/* Back paper layer */}
  <div className="absolute inset-0 bg-[#f5c040] rounded-2xl rotate-[2deg] shadow-[3px_3px_0px_rgba(0,0,0,0.08)] group-hover:rotate-[6deg] group-hover:translate-x-2 group-hover:translate-y-1 transition-all duration-300 ease-out" />
  {/* Middle paper layer */}
  <div className="absolute inset-0 bg-[#5cb8a5] rounded-2xl -rotate-[1deg] shadow-[3px_3px_0px_rgba(0,0,0,0.08)] group-hover:-rotate-[4deg] group-hover:-translate-x-2 group-hover:translate-y-2 transition-all duration-300 ease-out delay-75" />
  {/* Front card */}
  <div className="relative bg-white rounded-2xl p-6 shadow-[4px_4px_0px_rgba(0,0,0,0.08)] group-hover:-translate-y-2 group-hover:shadow-[8px_8px_0px_rgba(0,0,0,0.12)] transition-all duration-300 ease-out">
    <div className="inline-block px-3 py-1 bg-[#e85d75] text-white text-xs font-bold rounded-lg mb-3 -rotate-1 group-hover:rotate-0 transition-transform duration-200">
      Craft
    </div>
    <h3 className="text-[#2d2d2d] text-xl font-bold mb-2">
      Paper Origami
    </h3>
    <p className="text-[#666666] leading-relaxed text-sm">
      Fold, cut, and create layered paper sculptures with tactile handmade depth.
    </p>
  </div>
</div>
```

### Input

纸艺风格的裁切输入框

```tsx
<div className="space-y-2">
  <label className="block text-[#2d2d2d] text-sm font-bold">Your Name</label>
  <div className="relative">
    <input
      type="text"
      className="w-full px-4 py-3 bg-white border-2 border-[#e0d8cc] rounded-xl text-[#2d2d2d] placeholder-[#b0a898] shadow-[inset_2px_2px_4px_rgba(0,0,0,0.04)] focus:outline-none focus:border-[#e85d75] focus:shadow-[inset_4px_4px_8px_rgba(0,0,0,0.08),0_0_0_3px_rgba(232,93,117,0.15)] transition-all duration-200 ease-out"
      placeholder="Write here..."
    />
  </div>
</div>
```

---

## Component Recipes


### Button

Warm paper-textured button with soft shadows and rounded corners

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, teal

### Card

Paper-like card with warm background, dashed border, and soft shadow

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, yellow

### Input

Paper-textured input with warm tones and dashed border

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default

---

## Example Prompts


### Kids Education Platform

Paper craft style kids learning interface

```
Create a kids education landing page using Paper Craft style:
- Warm paper-white background
- Colorful paper-layered cards for subjects
- Playful buttons with paper-shadow and slight rotation
- Badge/label elements as paper cutouts
- Layered paper decorative borders
- Bright but soft craft colors
```

### SaaS Landing Page

Generate a SaaS product landing page in Paper Craft style

```
Create a SaaS landing page using Paper Craft style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Paper Craft style

```
Create a portfolio showcase page using Paper Craft style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Paper Craft Global Styles */
@layer base {
  body {
    @apply bg-[#fdf6ee] text-[#2d2d2d] antialiased;
  }

  ::selection {
    @apply bg-[#f5c040] text-[#2d2d2d];
  }
}

/* Paper texture overlay */
.paper-texture {
  background-image: url("data:image/svg+xml,%3Csvg width='100' height='100' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100' height='100' filter='url(%23noise)' opacity='0.02'/%3E%3C/svg%3E");
}

/* Paper fold line */
.paper-fold {
  background-image: linear-gradient(
    to right,
    transparent 49.5%,
    rgba(0, 0, 0, 0.05) 49.5%,
    rgba(0, 0, 0, 0.05) 50.5%,
    transparent 50.5%
  );
}
/* Paper Craft Design Tokens */
:root {
  --paper-craft-primary: #e85d75;
  --paper-craft-secondary: #fdf6ee;
  --paper-craft-accent: #5cb8a5;
  --paper-craft-glow: rgba(232, 93, 117, 0.3);
}

@keyframes paper-craft-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes paper-craft-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.paper-craft-card {
  position: relative;
  overflow: hidden;
}

.paper-craft-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(232, 93, 117, 0.05), transparent);
  pointer-events: none;
}

.paper-craft-card:hover::before {
  opacity: 1;
}

.paper-craft-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(232, 93, 117, 0.08);
}

.paper-craft-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.paper-craft-animate-in {
  animation: paper-craft-fade-in 0.5s ease-out both;
}
```
