<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/impressionist-oil
Markdown : https://www.stylekit.top/api/styles/impressionist-oil/md
Registry : https://www.stylekit.top/r/impressionist-oil.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Impressionist Oil (油画印象派风)

> Inspired by Impressionist masters like Monet and Renoir, featuring bold brushstroke textures, dappled light effects, pointillist colors, and warm canvas textures for a rich, oil-painting visual experience.

**Slug**: `impressionist-oil`
**Type**: visual
**Keywords**: impressionist design, oil painting style, Monet, brushstroke texture, canvas texture, impasto, painterly ui, dappled light, pointillism, artist portfolio

---

## Design Philosophy

The Impressionist Oil style draws from the essence of 19th-century French Impressionist painting, emphasizing the interplay of light and shadow and the spontaneous expression of color.

Core principles:
- Dappled light: Multiple radial-gradient overlays simulate sunlight filtering through leaves
- Brushstroke texture: repeating-linear-gradient at varying angles creates visible brushstrokes on the canvas
- Impasto layering: Layered box-shadow (solid color base + blur shadow) simulates the thick, voluminous feel of paint
- Canvas texture: Warm cream base #f5f0e1 with feTurbulence weave filter
- Color harmony: Warm orange #e8a87c, vermillion #c0392b, deep blue #2c3e50, turquoise #1abc9c, golden light #f5d88a

---

## Do's

- Use warm canvas color bg-[#f5f0e1] as background
- Use linear-gradient on buttons to simulate paint tube squeeze texture
- Use layered box-shadow (solid base + blur spread) to simulate impasto shadows
- Use repeating-linear-gradient as card background texture to simulate brushstroke direction
- Add radial-gradient light spot overlays to simulate dappled light
- Use bold serif font font-serif font-bold to convey artistic feel
- Use rounded-lg corners to maintain soft canvas edges
- Button hover:brightness-110 hover:contrast-125 (paint gleaming in sunlight)
- Button active:translate-y-[3px] (pairs with 4px solid shadow for press-in feel)
- Cards use group class, brushstroke underline expands from w-16 to group-hover:w-24 (duration-500)
- focus:ring-2 focus:ring-[#e8a87c] focus:ring-offset-2 focus:ring-offset-[#f5f0e1]

## Don'ts

- No flat solid color fills (must have texture and gradients)
- No sharp geometric corners (rounded-none/rounded-sm)
- No neon or fluorescent colors
- No monospace fonts (font-mono)
- No uppercase text (uppercase)
- No pixel-precise offset shadows (shadow-[Npx_Npx_0px])
- Buttons must not lack active:translate-y-[3px] (solid shadow without press-in feel = inauthentic button)
- focus:ring must not lack focus:ring-offset-[#f5f0e1] (focus ring needs offset separation on canvas background)
- Animation duration must not be below 300ms (Impressionist rhythm is slow and flowing)

---

## AI Rules

```
You are an Impressionist Oil design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Flat solid fills without texture or gradient
- Sharp geometric edges (rounded-none, rounded-sm)
- Pixel-perfect offset shadows (shadow-[Npx_Npx_0px])
- Neon or fluorescent colors
- Monospace fonts (font-mono)
- Uppercase text (uppercase)
- Pure black backgrounds (bg-black)

## Must Follow

- Canvas cream background bg-[#f5f0e1]
- Warm orange #e8a87c as primary, use linear-gradient fills on buttons
- Serif fonts font-serif font-bold for all text
- Rounded corners rounded-lg
- Layered box-shadows: solid color base + blur shadow (e.g. 0 4px 0 #c0392b, 0 6px 16px rgba())
- Brushstroke texture via repeating-linear-gradient at angled degrees
- Dappled light via multiple radial-gradient overlays

## Color Palette

Primary:
- Warm Orange: #e8a87c
- Canvas Cream: #f5f0e1
- Vermillion Red: #c0392b
- Deep Blue: #2c3e50
- Turquoise Green: #1abc9c
- Golden Light: #f5d88a

## Unique Elements (Impressionist-Only)

1. Brushstroke texture: repeating-linear-gradient at 25-40deg angles with 0.02 opacity color stops
2. Dappled light: multiple radial-gradient(circle Npx at X% Y%, rgba(...,0.05-0.08)) scattered across surfaces
3. Impasto shadows: layered box-shadow with solid color base layer + blurred spread layer

## Animation & Interaction Rules

### Dancing Light (Button Hover)
- hover:brightness-110 hover:contrast-125 -- simulates sunlight illuminating pigment
- Combined with hover:-translate-y-0.5 for subtle lift
- NEVER use flat color hover (defeats the impressionist light-play concept)

### Impasto Depression (Active Press)
- active:translate-y-[3px] -- button sinks into the 4px solid vermillion shadow layer
- NEVER use active:scale-* alone (scaling doesn't simulate physical impasto depth)
- The translate must match or nearly match the solid shadow offset (currently 4px)

### Brushstroke Reveal (Card Underline)
- Card heading underline: w-16 h-[3px] bg-[#e8a87c] rounded-full
- On group-hover: group-hover:w-24 -- brushstroke extends like paint spreading
- Transition: duration-500 ease-out (slow, painterly rhythm)
- Always use group class on card container

### Slow Easing Standard
- Minimum duration: 300ms (impressionist rhythm is slow and flowing)
- Button transitions: duration-300 ease-out
- Underline reveals: duration-500 ease-out
- NEVER use duration < 300ms

### Focus Ring
- focus:ring-2 focus:ring-[#e8a87c] focus:ring-offset-2 focus:ring-offset-[#f5f0e1]
- ring-offset-[#f5f0e1] mandatory -- canvas cream background needs matching offset
```

---

## Colors

- **Primary**: `#e8a87c`
- **Secondary**: `#f5f0e1`
- **Accent**: `#c0392b`, `#2c3e50`, `#1abc9c`, `#f5d88a`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#e8a87c]/25`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[0_2px_0_rgba(192,57,43,0.10),0_3px_8px_rgba(232,168,124,0.15)]`
- Medium: `shadow-[0_3px_0_rgba(192,57,43,0.12),0_5px_16px_rgba(232,168,124,0.20)]`
- Large: `shadow-[0_4px_0_rgba(192,57,43,0.15),0_8px_24px_rgba(44,62,80,0.12)]`
- Hover: `hover:shadow-[0_4px_0_rgba(192,57,43,0.15),0_10px_28px_rgba(44,62,80,0.12)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:brightness-110`

- Active: `active:translate-y-[2px]`
- Focus: `focus:shadow-[0_0_0_3px_rgba(232,168,124,0.12)]`

### Typography
- Heading: `font-serif font-bold tracking-wide`
- Body: `font-serif`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-14 md:py-20 lg:py-28`
- Container: `px-6 md:px-10 lg:px-14`
- Card: `p-6 md:p-8`
- Gap: `gap-4 md:gap-5` / `gap-5 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-none`
- `rounded-sm`
- `shadow-[2px_2px_0px`
- `shadow-[3px_3px_0px`
- `shadow-[4px_4px_0px`
- `font-mono`
- `bg-black`
- `bg-[#0a0a1a]`
- `uppercase`
- `rounded-full`

---

## Components

### Button

油画印象派颜料管按钮：hover:brightness-110 hover:contrast-125 模拟颜料在阳光下闪耀，active:translate-y-[3px] 与 4px 实色阴影配合产生陷入感，focus:ring-offset-[#f5f0e1] 画布色底

```tsx
<button className="
  px-8 py-3.5
  text-[#2c3e50]
  font-serif font-bold tracking-wide
  rounded-lg
  hover:brightness-110 hover:contrast-125 hover:-translate-y-0.5
  focus:outline-none focus:ring-2 focus:ring-[#e8a87c] focus:ring-offset-2 focus:ring-offset-[#f5f0e1]
  active:translate-y-[3px]
  transition-all duration-300 ease-out
"
  style={{
    background: "linear-gradient(135deg, #e8a87c 0%, #daa070 100%)",
    boxShadow: "0 4px 0 #c0392b, 0 6px 16px rgba(232,168,124,0.30)"
  }}
>
  Paint
</button>
```

### Card

画布质感卡片：group 类触发笔触底划线从 w-16 扩展至 group-hover:w-24（duration-500，Brushstroke Reveal），hover:-translate-y-0.5 + impasto 阴影加深

```tsx
<div className="
  group
  relative p-8
  bg-[#f5f0e1]
  border border-[#e8a87c]/25
  rounded-lg
  hover:-translate-y-0.5
  transition-all duration-300
"
  style={{
    boxShadow: "0 3px 0 rgba(192,57,43,0.12), 0 8px 24px rgba(44,62,80,0.08)",
    backgroundImage: "repeating-linear-gradient(25deg, transparent, transparent 15px, rgba(232,168,124,0.02) 15px, transparent 16px)"
  }}
>
  <h3 className="text-2xl font-serif font-bold text-[#2c3e50] mb-3">
    Impression
  </h3>
  {/* Brushstroke Reveal underline */}
  <div className="w-16 h-[3px] bg-[#e8a87c] rounded-full mb-3 group-hover:w-24 transition-all duration-500 ease-out" />
  <p className="text-[#2c3e50]/50 font-serif leading-relaxed">
    Light dances across the canvas at golden hour
  </p>
</div>
```

### Input

画布表面输入框，温暖的内阴影和衬线字体

```tsx
<input
  type="text"
  placeholder="Your brushstroke..."
  className="
    w-full px-5 py-3.5
    bg-[#f5f0e1]
    border-2 border-[#e8a87c]/25
    rounded-lg
    text-[#2c3e50] placeholder-[#2c3e50]/30
    font-serif
    focus:border-[#e8a87c]
    focus:outline-none
    transition-all duration-300
  "
  style={{ boxShadow: "inset 0 2px 4px rgba(44,62,80,0.04)" }}
/>
```

---

## Component Recipes


### Button

Impasto paint-tube button with linear-gradient fill simulating thick paint, layered bottom shadow for dimensional depth, and brushstroke texture background

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, vermillion, outline

### Card

Canvas-textured card with repeating-linear-gradient brushstroke overlay, dappled light radial-gradient spot, and layered impasto box-shadow depth

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, warm, cool

### Input

Canvas-surface input with warm inset shadow simulating paint indentation, serif typography, and impasto focus glow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, warm, turquoise

### Canvas Panel

Panel with canvas/linen texture background

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, warm, cool

### Brushstroke Badge

Badge with brushstroke-shaped background

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: warm, cool, earth

### Palette Nav

Navigation styled like a painter's palette

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, warm, cool

### Gallery Frame

Ornate gallery-style frame for content

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: gold, dark, minimal

### Impasto Alert

Alert with thick impasto texture border

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: info, warning, success

---

## Example Prompts


### Impressionist Gallery Page

Art gallery with dappled light overlays, brushstroke textures, and impasto shadows

```
Use Impressionist Oil style to create a gallery page:
1. Background: canvas cream #f5f0e1 with repeating-linear-gradient crosshatch texture overlay
2. Hero: painting frame border with inset box-shadow, multiple radial-gradient dappled light spots
3. Cards: repeating-linear-gradient brushstroke texture at varied angles, layered box-shadows
4. Buttons: linear-gradient fills with 0 4px 0 solid + blur shadow
5. Warm palette: #e8a87c, #c0392b, #2c3e50, #1abc9c, #f5d88a
6. Font: serif bold throughout
```

### SaaS Landing Page

Generate a SaaS product landing page in Impressionist Oil style

```
Create a SaaS landing page using Impressionist Oil style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Impressionist Oil style

```
Create a portfolio showcase page using Impressionist Oil style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Impressionist Oil Global Styles */

:root {
  --imp-orange: #e8a87c;
  --imp-canvas: #f5f0e1;
  --imp-vermillion: #c0392b;
  --imp-blue: #2c3e50;
  --imp-turquoise: #1abc9c;
  --imp-gold: #f5d88a;
}

/* Canvas weave texture overlay */
.imp-canvas::after {
  content: "";
  position: absolute;
  inset: 0;
  background-image:
    repeating-linear-gradient(0deg, transparent, transparent 3px, rgba(44,62,80,0.03) 3px, transparent 4px),
    repeating-linear-gradient(90deg, transparent, transparent 3px, rgba(44,62,80,0.02) 3px, transparent 4px);
  opacity: 0.04;
  pointer-events: none;
}

/* Dappled light overlay - scattered radial gradient spots */
.imp-dapple::before {
  content: "";
  position: absolute;
  inset: 0;
  background:
    radial-gradient(circle 80px at 20% 15%, rgba(245,216,138,0.08) 0%, transparent 100%),
    radial-gradient(circle 100px at 45% 10%, rgba(232,168,124,0.06) 0%, transparent 100%),
    radial-gradient(circle 70px at 75% 20%, rgba(245,216,138,0.07) 0%, transparent 100%),
    radial-gradient(circle 90px at 90% 60%, rgba(232,168,124,0.05) 0%, transparent 100%);
  pointer-events: none;
}

/* Brushstroke texture as repeating-linear-gradient */
.imp-brushstroke {
  background-image: repeating-linear-gradient(
    25deg,
    transparent,
    transparent 15px,
    rgba(232,168,124,0.02) 15px,
    transparent 16px
  );
}

/* Brushstroke underline decoration */
.imp-stroke {
  position: relative;
  display: inline-block;
}
.imp-stroke::after {
  content: "";
  position: absolute;
  bottom: -4px;
  left: -5%;
  width: 110%;
  height: 6px;
  background: var(--imp-orange);
  opacity: 0.5;
  border-radius: 50%;
  transform: rotate(-1deg);
}

/* Pointillism dot background */
.imp-dots {
  background-image:
    radial-gradient(circle, var(--imp-orange) 0.8px, transparent 0.8px),
    radial-gradient(circle, var(--imp-vermillion) 0.6px, transparent 0.6px);
  background-size: 12px 12px, 8px 8px;
  background-position: 0 0, 4px 4px;
  opacity: 0.06;
}
```
