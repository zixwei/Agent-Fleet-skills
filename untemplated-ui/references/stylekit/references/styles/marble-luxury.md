<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/marble-luxury
Markdown : https://www.stylekit.top/api/styles/marble-luxury/md
Registry : https://www.stylekit.top/r/marble-luxury.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Marble Luxury (大理石奢华)

> High-end design style with marble textures and gold accents, featuring white marble-textured backgrounds, gold line separators, and black text. Ideal for luxury brands, hotels, and premium real estate.

**Slug**: `marble-luxury`
**Type**: visual
**Keywords**: marble luxury, marble texture, gold accents, luxury website design, high-end branding, elegant serif, hotel website, real estate website, premium aesthetic, marble background

---

## Design Philosophy

Marble Luxury design style originates from the material aesthetics of high-end architecture and interior design. Since ancient Rome, marble has symbolized power, wealth, and timeless beauty, with its natural gray veining against a warm white base creating a uniquely rhythmic visual pattern.

In digital design, Marble Luxury pursues "restrained luxury" -- not ostentatious gilded splendor, but conveying premium quality through refined material suggestions and perfectly placed gold accents. White marble #f8f6f3 as the background base is warmer and more textured than pure white; pure black #1a1a1a for text creates ultimate readability contrast.

Core concepts:
- Material suggestion: Subtle radial-gradient and linear-gradient overlays simulate the color variation and veining of marble texture
- Gold restraint: Antique gold #c9a96e used only for dividers, borders, and key decorations -- never in large areas
- Extreme whitespace: Generous padding and margin create breathing room; low information density but every element is meticulously placed
- Elegant typography: Thin or regular-weight serif fonts convey the composure and confidence of luxury brands

Marble Luxury style suits high-end hotel websites, luxury brand showcases, premium real estate, fine jewelry, and high-end beauty brands -- any scenario needing to convey quality and exclusivity.

Design key: Restraint is the highest expression of luxury. The less gold, the more precious it appears. The more space, the more composed it feels.

---

## Do's

- Use marble white bg-[#f8f6f3] as the main background base
- Use pure black text-[#1a1a1a] as the primary text color
- Use antique gold border-[#c9a96e] for dividers and fine border decorations
- Generous whitespace: py-20 or more for section spacing, px-12 or more for container padding
- Use serif fonts font-serif and maintain thin font weights (font-normal or font-light visual feel)
- Use tracking-[0.2em] or wider letter spacing for a luxurious typographic feel
- Use 1px fine line separators: border-t border-[#c9a96e]/30 as elegant dividers
- Subtle hover transitions duration-500 or more, slow and composed

## Don'ts

- Do not use high-saturation neon or fluorescent colors
- Do not use thick borders (border-4 and above)
- Do not use hard offset shadows (shadow-[Npx_Npx_0px])
- Do not use bold aggressive typography (font-black uppercase)
- Do not use dense information layouts or small spacing
- Do not use cartoon, hand-drawn, or rough visual elements
- Do not use pure white bg-white (use the warmer #f8f6f3)

---

## AI Rules

```
You are a Marble Luxury design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- High-saturation neon or fluorescent colors
- Thick borders (border-4 and above)
- Hard offset shadows (shadow-[Npx_Npx_0px])
- Bold aggressive typography (font-black uppercase)
- Dense information layouts with small spacing
- Cartoon, hand-drawn, or rough visual elements
- Pure white bg-white (use warmer #f8f6f3)
- Playful or casual design elements

## Must Follow

- Warm marble white bg-[#f8f6f3] as primary background
- Onyx black text-[#1a1a1a] for text
- Antique gold #c9a96e only for borders, separators, and subtle accents
- Serif fonts font-serif throughout
- Wide letter spacing tracking-[0.2em] or more on labels
- Generous whitespace: py-20+ for sections, p-12 for cards
- Fine 1px borders: border border-[#c9a96e]/20
- Slow transitions: duration-500 ease-in-out
- Very subtle shadows: shadow-[0_2px_20px_rgba(0,0,0,0.04)]

## Color Palette

Primary:
- Onyx: #1a1a1a
- Marble White: #f8f6f3
- Antique Gold: #c9a96e
- Warm Taupe: #8a7968
- Light Marble: #e8e0d6

## Unique Elements (Marble Luxury-Only)

1. Marble texture: radial-gradient overlays simulating stone veining
2. Gold line separators: 1px border-t border-[#c9a96e]/20 or custom gradient lines
3. Extreme whitespace: p-12, py-20, generous margins for breathing room
4. Underline-on-hover: animated gold underlines expanding from center
5. Frame borders: fine gold border inset from page edges as decorative framing

## Animation & Interaction Rules

- Monumental Weight: Elements maintain stable positions, avoiding hover displacement and scaling. Weight is conveyed through light-shadow layer changes.
- Foil Stamping Shift: Gold/rose-gold text on hover can do slow flowing highlight shift (bg-position), simulating polished metal reflection.
- Cold & Rigid: Active state does not use elastic deformation. Use slight inset shadow to express the tactile feel of cold, hard material being pressed.
- Polish Gleam: Cards only do low-frequency, low-amplitude brightness and shadow changes (duration-700), maintaining the polished marble texture.
```

---

## Colors

- **Primary**: `#1a1a1a`
- **Secondary**: `#f8f6f3`
- **Accent**: `#c9a96e`, `#8a7968`, `#e8e0d6`, `#85bd73`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#c9a96e]/20`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[0_1px_10px_rgba(0,0,0,0.03)]`
- Medium: `shadow-[0_2px_20px_rgba(0,0,0,0.04)]`
- Large: `shadow-[0_4px_30px_rgba(0,0,0,0.06)]`
- Hover: `hover:shadow-[0_4px_30px_rgba(0,0,0,0.06)]`

### Interaction
- Transition: `transition-all duration-500 ease-in-out`


- Hover Opacity: `hover:opacity-90`
- Active: `active:opacity-80`
- Focus: `focus:shadow-none`

### Typography
- Heading: `font-serif tracking-wide`
- Body: `font-serif leading-relaxed`
- Mono: `font-serif text-xs tracking-[0.3em] uppercase`
- Hero size: `text-5xl md:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-20 md:py-32 lg:py-40`
- Container: `px-6 md:px-12 lg:px-20`
- Card: `p-10 md:p-12`
- Gap: `gap-4 md:gap-6` / `gap-6 md:gap-10` / `gap-10 md:gap-16`

### Forbidden Classes
- `bg-white`
- `border-4`
- `border-8`
- `font-black`
- `shadow-[4px_`
- `shadow-[6px_`
- `text-[#ff`
- `text-[#00ff`
- `bg-[#ff`
- `bg-[#00ff`
- `backdrop-blur`
- `rounded-full`
- `rounded-xl`
- `rounded-2xl`

---

## Components

### Button

大理石奢华按钮，细边框金色描边、衬线字体和优雅 hover 过渡

```tsx
<button
  className="
    group
    px-12 py-4
    bg-[#1a1a1a]
    text-[#f8f6f3] font-serif tracking-[0.16em]
    border border-[#c9a96e]/40
    shadow-[0_10px_28px_rgba(0,0,0,0.28)]
    hover:border-[#c9a96e]/70
    hover:shadow-[0_18px_40px_rgba(0,0,0,0.42)]
    active:shadow-[inset_0_6px_12px_rgba(0,0,0,0.55),0_10px_28px_rgba(0,0,0,0.28)]
    transition-all duration-700 ease-out
  "
>
  <span className="bg-gradient-to-r from-[#c9a96e] via-[#f1dbc1] to-[#c9a96e] bg-[length:200%_auto] bg-clip-text text-transparent transition-[background-position,color] duration-700 ease-out group-hover:bg-right">
    Exclusive
  </span>
</button>
```

### Card

大理石奢华卡片，温暖白底、金色细边框和大量内边距留白

```tsx
<div className="
  group
  relative overflow-hidden
  p-12
  bg-[#f8f6f3]
  border border-[#c9a96e]/20
  shadow-[0_10px_28px_rgba(0,0,0,0.08)]
  hover:border-[#c9a96e]/45
  hover:shadow-[0_16px_40px_rgba(0,0,0,0.14)]
  transition-all duration-700
">
  <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_at_top,rgba(201,169,110,0.08),transparent_55%)] opacity-40 transition-opacity duration-700 group-hover:opacity-60" />

  <div className="relative z-10">
  <span className="text-xs font-serif text-[#c9a96e] tracking-[0.3em] uppercase mb-6 block">
    Collection
  </span>
  <h3 className="text-2xl font-serif text-[#1a1a1a] mb-4 tracking-wide bg-gradient-to-r from-[#8a7968] via-[#c9a96e] to-[#8a7968] bg-[length:200%_auto] bg-clip-text text-transparent transition-[background-position] duration-1000 group-hover:bg-right">
    Carrara White
  </h3>
  <p className="text-[#8a7968] font-serif text-sm leading-relaxed mb-6">
    Timeless elegance carved from Italian marble, where every vein tells a story of geological artistry.
  </p>
  <div className="pt-6 border-t border-[#c9a96e]/20">
    <span className="text-xs font-serif text-[#8a7968] tracking-[0.2em] uppercase">
      View Details &rarr;
    </span>
  </div>
  </div>
</div>
```

### Input

大理石奢华输入框，细边框底线、衬线字体和金色聚焦效果

```tsx
<div>
  <label className="block text-xs font-serif text-[#c9a96e] tracking-[0.3em] uppercase mb-3">
    Full Name
  </label>
  <input
    type="text"
    placeholder="Enter your name"
    className="
      w-full px-0 py-4
      bg-transparent
      border-0 border-b border-[#1a1a1a]/20
      text-[#1a1a1a] placeholder-[#8a7968]/40
      font-serif tracking-wide
      focus:border-b-[#c9a96e]
      focus:outline-none
      transition-all duration-500
    "
  />
</div>
```

---

## Component Recipes


### Button

Elegant button with gold accents, thin borders, and premium serif typography

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, gold

### Card

Premium card with warm marble background, thin gold border, and refined spacing

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, elevated

### Input

Refined input with thin gold underline, serif font, and warm marble background

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, underline

---

## Example Prompts


### Marble Luxury Brand Showcase

High-end brand showcase with marble textures, gold accents, extreme whitespace, and elegant serif typography

```
Use Marble Luxury style to create a luxury brand showcase page:
1. Background: warm marble #f8f6f3 with subtle radial-gradient texture overlays
2. Gold frame: fine 1px gold border inset from page edges
3. Hero: elegant serif title, gold separator lines above and below subtitle
4. Cards: generous padding p-12, fine gold borders, ultra-subtle shadows
5. Buttons: black bg with gold border, hover transitions to gold bg (duration-500)
6. Inputs: underline-only style, gold focus border
7. Typography: font-serif throughout, tracking-[0.2em]+ on labels, relaxed leading
```

### SaaS Landing Page

Generate a SaaS product landing page in Marble Luxury style

```
Create a SaaS landing page using Marble Luxury style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Marble Luxury style

```
Create a portfolio showcase page using Marble Luxury style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Marble Luxury Global Styles */

:root {
  --ml-onyx: #1a1a1a;
  --ml-marble: #f8f6f3;
  --ml-gold: #c9a96e;
  --ml-taupe: #8a7968;
  --ml-light: #e8e0d6;
}

/* Marble texture background */
.ml-marble-bg {
  background-color: var(--ml-marble);
  background-image:
    radial-gradient(ellipse at 20% 50%, rgba(138, 121, 104, 0.03) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 20%, rgba(201, 169, 110, 0.02) 0%, transparent 40%),
    radial-gradient(ellipse at 50% 80%, rgba(138, 121, 104, 0.03) 0%, transparent 45%);
}

/* Gold line separator */
.ml-gold-line {
  height: 1px;
  background: linear-gradient(
    90deg,
    transparent 0%,
    var(--ml-gold) 20%,
    var(--ml-gold) 80%,
    transparent 100%
  );
  opacity: 0.3;
}

/* Luxury text spacing */
.ml-luxury-text {
  font-family: Georgia, 'Times New Roman', serif;
  letter-spacing: 0.1em;
  line-height: 1.8;
}

/* Elegant hover underline */
.ml-underline-hover {
  position: relative;
}
.ml-underline-hover::after {
  content: "";
  position: absolute;
  bottom: -2px;
  left: 50%;
  width: 0;
  height: 1px;
  background: var(--ml-gold);
  transition: all 0.5s ease-in-out;
  transform: translateX(-50%);
}
.ml-underline-hover:hover::after {
  width: 100%;
}

/* Subtle marble card shadow */
.ml-card-shadow {
  box-shadow: 0 2px 20px rgba(0, 0, 0, 0.04);
  transition: box-shadow 0.5s ease-in-out;
}
.ml-card-shadow:hover {
  box-shadow: 0 4px 30px rgba(0, 0, 0, 0.06);
}
```
