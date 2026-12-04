<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/maximalism
Markdown : https://www.stylekit.top/api/styles/maximalism/md
Registry : https://www.stylekit.top/r/maximalism.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Maximalism (极繁主义)

> Maximalist design -- more is more. Layered patterns, mixed fonts, saturated colors, and decorative borders. A stark contrast to minimalism, embracing richness, opulence, and visual impact.

**Slug**: `maximalism`
**Type**: visual
**Keywords**: maximalism, maximalist design, more is more, layered patterns, clashing colors, mixed typography, decorative borders, eclectic, visual overload, bold web design, ornate

---

## Design Philosophy

Maximalism is a direct rebellion against minimalism. It believes "more is more," rejecting the restraint of whitespace and embracing layering, decoration, and visual richness. From Baroque palaces to Bohemian interior design, maximalism has always been a natural product of human expressive desire.

In digital design, maximalism manifests as bold clashing color combinations, mixed use of multiple fonts, layered decorative borders, and patterned backgrounds. Every inch of screen space is given visual meaning, every element competes for attention, yet achieves a kind of chaotic harmony in the overall composition.

Core concepts:
- Layered richness: Multiple visual element layers stacked together -- background patterns, decorative borders, shadows, and gradients used in combination
- Saturated color clashing: Hot pink, bright yellow, electric blue, vivid purple, and emerald green in bold combinations, rejecting grayscale neutrals
- Mixed typography: Mixing serif, sans-serif, and handwritten fonts on the same page, with each area having its own typographic personality
- Decoration above all: Borders using double lines, dashed lines, wavy lines, and other varied styles; buttons and cards with additional decorative layers

Maximalism suits fashion brands, art exhibitions, music festival websites, and creative portfolios -- any scenario requiring strong visual expression. It is not suited for efficiency-focused tool products.

The key to designing maximalist work: although everything is "full," it is not without logic. Colors need contrast relationships, fonts need hierarchical relationships, and decorative elements need rhythmic patterns. Maximal, but not chaotic.

---

## Do's

- Use saturated clash color combinations: bg-[#d4145a], bg-[#ffbe0b], bg-[#3a86ff], bg-[#8338ec], bg-[#06d6a0]
- Mix fonts: headings font-serif font-black, body font-sans, labels font-mono
- Use double borders or decorative borders: border-4 border-double, border-[3px] border-dashed
- Add multi-layer shadows: shadow-[4px_4px_0px_#ffbe0b,8px_8px_0px_#3a86ff]
- Use gradient background overlays: bg-gradient-to-br from-[#d4145a] via-[#8338ec] to-[#3a86ff]
- Boldly use uppercase tracking-widest and extra-large font sizes text-6xl and above
- Add decorative pseudo-elements and pattern backgrounds to cards and containers
- Use rotate and skew transforms to add dynamic feel

## Don'ts

- Do not use grayscale neutral colors (gray-300, gray-400, gray-500) as primary colors
- Do not use excessive whitespace (gap-16 or larger spacing)
- Do not use a single font throughout the entire page
- Do not use 1px thin borders (border or border-[1px])
- Do not use low-saturation color palettes (opacity-30 or lower on primary colors)
- Do not use minimal undecorated designs
- Do not use pure white bg-white as large-area backgrounds

---

## AI Rules

```
You are a Maximalism design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Grayscale neutral backgrounds (gray-100 through gray-500)
- Single font family throughout (must mix at least 2)
- Thin 1px borders (border or border-[1px])
- Excessive whitespace and minimal layouts
- Low-saturation or muted color palettes
- Pure white bg-white as primary background
- Subtle, understated design choices

## Must Follow

- Deep navy background bg-[#1a0a2e] as base
- Saturated accent colors: #d4145a, #ffbe0b, #3a86ff, #8338ec, #06d6a0
- Thick borders border-4 with bold accent colors
- Multi-layer offset shadows shadow-[4px_4px_0px_color,8px_8px_0px_color]
- Mixed fonts: font-serif for headings, font-sans for body, font-mono for labels
- Gradient backgrounds bg-gradient-to-br/to-r with multiple accent stops
- uppercase tracking-widest on buttons and labels
- Decorative elements: dashed borders, color badges, pattern backgrounds

## Color Palette

Primary:
- Hot Pink: #d4145a
- Deep Navy: #1a0a2e
- Vivid Yellow: #ffbe0b
- Electric Blue: #3a86ff
- Vivid Purple: #8338ec
- Emerald: #06d6a0

## Unique Elements (Maximalism-Only)

1. Multi-layer shadows: shadow-[4px_4px_0px_#ffbe0b,8px_8px_0px_#3a86ff] for stacked depth
2. Gradient borders & backgrounds: from-[#d4145a] via-[#8338ec] to-[#3a86ff]
3. Mixed typography: font-serif headings, font-sans body, font-mono labels on same page
4. Decorative badges: colored tag spans with font-mono uppercase tracking
5. Double/dashed border accents: border-dashed border-[#8338ec]/50 as section dividers

## Animation & Interaction Rules

- Z-Index Popping: Hovered elements must quickly come to front (hover:z-50) and scale up with rotation, actively “squeezing out” from the crowded layout.
- Sensory Overload: Hover can simultaneously trigger color inversion, shadow explosion, and angle change, maintaining high-pressure visual stimulation.
- Snappy & Aggressive: Use short durations (duration-100~200) for fast switching, avoiding soft elegant easing.
- Active Chaos: Active allows strong compression and angle shifts, creating out-of-control but readable “burst feedback.”
```

---

## Colors

- **Primary**: `#d4145a`
- **Secondary**: `#1a0a2e`
- **Accent**: `#ffbe0b`, `#3a86ff`, `#8338ec`, `#06d6a0`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-[#d4145a]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[3px_3px_0px_#ffbe0b]`
- Medium: `shadow-[4px_4px_0px_#ffbe0b,8px_8px_0px_#3a86ff]`
- Large: `shadow-[6px_6px_0px_#ffbe0b,12px_12px_0px_#3a86ff]`
- Hover: `hover:shadow-[2px_2px_0px_#ffbe0b,4px_4px_0px_#3a86ff]`

### Interaction
- Transition: `transition-all duration-200`
- Hover Translate: `hover:translate-x-[2px] hover:translate-y-[2px]`


- Active: `active:translate-x-[4px] active:translate-y-[4px] active:shadow-none`
- Focus: `focus:shadow-[0_0_0_4px_rgba(212,20,90,0.3)]`

### Typography
- Heading: `font-serif font-black uppercase tracking-widest`
- Body: `font-sans`
- Mono: `font-mono text-xs uppercase tracking-[0.3em]`
- Hero size: `text-6xl md:text-8xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-14 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-6 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `text-gray-300`
- `text-gray-400`
- `text-gray-500`
- `border`
- `border-[1px]`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`

---

## Components

### Button

极繁主义按钮，多层阴影、渐变背景、粗边框和装饰性 hover 效果

```tsx
<button
  className="
    relative z-10 px-8 py-4
    bg-[#ff00ff]
    text-[#ffff00] font-black uppercase tracking-widest text-2xl
    border-4 border-[#ffbe0b]
    shadow-[8px_8px_0px_#00ffff]
    hover:z-50 hover:scale-110 hover:-rotate-3
    hover:bg-[#00ffff] hover:text-[#ff00ff] hover:border-[#ffff00]
    hover:shadow-[16px_16px_0px_#000]
    active:scale-90 active:rotate-6 active:shadow-none
    transition-all duration-150
  "
>
  OVERLOAD
</button>
```

### Card

极繁主义卡片，渐变边框、多层装饰阴影和混搭字体排版

```tsx
<div className="group relative z-10 transition-all duration-200 hover:z-50 hover:scale-105 hover:rotate-2">
  {/* Decorative background layer */}
  <div className="absolute -top-2 -left-2 w-full h-full bg-[#ffbe0b] rounded-sm" />
  <div className="absolute -top-1 -left-1 w-full h-full bg-[#3a86ff] rounded-sm group-hover:bg-[#00ffff]" />
  <div
    className="
      relative
      p-8
      bg-[#ffff00]
      border-4 border-[#d4145a]
      rounded-sm
      shadow-[12px_12px_0px_#ff00ff]
      group-hover:bg-[#ff00ff] group-hover:shadow-[24px_24px_0px_#00ffff]
      transition-all duration-200
    "
  >
    <div className="absolute -top-8 -right-8 flex h-24 w-24 rotate-12 items-center justify-center rounded-full border-4 border-black bg-[#00ffff] text-3xl font-black text-black transition-all duration-200 group-hover:-rotate-45 group-hover:scale-150 group-hover:bg-[#ffff00]">
      !!!
    </div>

    <div className="flex items-center gap-3 mb-4">
      <span className="px-3 py-1 bg-[#ffbe0b] text-[#1a0a2e] text-xs font-mono font-bold uppercase tracking-wider">
        Featured
      </span>
      <span className="px-3 py-1 bg-[#06d6a0] text-[#1a0a2e] text-xs font-mono font-bold uppercase tracking-wider">
        New
      </span>
    </div>
    <h3 className="text-5xl font-serif font-black text-black mb-3 uppercase leading-none group-hover:text-[#ffff00] transition-colors">
      More is More
    </h3>
    <p className="text-xl font-bold text-black border-l-8 border-[#00ffff] pl-4 group-hover:text-white group-hover:border-[#ffff00] transition-colors">
      Why whisper when you can scream? Overlap, clash, and dominate the viewport.
    </p>
  </div>
</div>
```

### Input

极繁主义输入框，渐变聚焦边框、粗装饰线和混搭标签字体

```tsx
<div>
  <label className="block text-sm font-serif font-bold text-[#ffbe0b] uppercase tracking-widest mb-2">
    Your Name
  </label>
  <input
    type="text"
    placeholder="Type something bold..."
    className="
      w-full px-6 py-4
      bg-[#1a0a2e]
      border-4 border-[#8338ec]
      rounded-sm
      text-white placeholder-[#8338ec]/40
      font-sans text-lg
      focus:border-[#d4145a]
      focus:shadow-[0_0_0_4px_rgba(212,20,90,0.3)]
      focus:outline-none
      transition-all duration-200
    "
  />
  <p className="mt-2 text-xs font-mono text-[#06d6a0] tracking-wider">
    Express yourself freely
  </p>
</div>
```

---

## Component Recipes


### Button

Over-the-top bold button with gradients, big shadows, and explosive color combinations

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, neon

### Card

Maximalist card with bold gradients, heavy borders, and dramatic shadow effects

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, gradient, gold

### Input

Bold maximalist input with thick borders, neon focus glow, and dramatic styling

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, neon

---

## Example Prompts


### Maximalist Creative Portfolio

Creative portfolio with layered decorations, gradient backgrounds, multi-layer shadows, and mixed typography

```
Use Maximalism style to create a creative portfolio page:
1. Background: deep navy #1a0a2e with diagonal stripe pattern overlay
2. Hero: massive serif title with gradient text, multi-layer offset shadows
3. Cards: stacked colored background layers, thick pink borders, yellow and blue shadows
4. Navigation: gradient badges with mono uppercase labels
5. Buttons: gradient bg, thick yellow border, double-layer shadows
6. Typography: mix serif (headings), sans (body), mono (labels)
7. Color palette: hot pink, vivid yellow, electric blue, vivid purple, emerald
```

### SaaS Landing Page

Generate a SaaS product landing page in Maximalism style

```
Create a SaaS landing page using Maximalism style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Maximalism style

```
Create a portfolio showcase page using Maximalism style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Maximalism Global Styles */

:root {
  --max-pink: #d4145a;
  --max-navy: #1a0a2e;
  --max-yellow: #ffbe0b;
  --max-blue: #3a86ff;
  --max-purple: #8338ec;
  --max-emerald: #06d6a0;
}

/* Multi-layer decorative border */
.max-border-layered {
  border: 4px solid var(--max-pink);
  box-shadow:
    4px 4px 0px var(--max-yellow),
    8px 8px 0px var(--max-blue);
}

/* Gradient text effect */
.max-gradient-text {
  background: linear-gradient(135deg, var(--max-pink), var(--max-purple), var(--max-blue));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

/* Pattern background - diagonal stripes */
.max-pattern-stripes {
  background-image: repeating-linear-gradient(
    45deg,
    transparent,
    transparent 10px,
    rgba(255, 190, 11, 0.05) 10px,
    rgba(255, 190, 11, 0.05) 20px
  );
}

/* Decorative dotted background */
.max-pattern-dots {
  background-image: radial-gradient(
    circle,
    var(--max-purple) 1px,
    transparent 1px
  );
  background-size: 20px 20px;
}

/* Excessive glow effect */
.max-glow {
  text-shadow:
    0 0 10px var(--max-pink),
    0 0 30px rgba(212, 20, 90, 0.3),
    0 0 60px rgba(131, 56, 236, 0.2);
}
@keyframes maximalism-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes maximalism-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.maximalism-card {
  position: relative;
  overflow: hidden;
}

.maximalism-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(212, 20, 90, 0.05), transparent);
  pointer-events: none;
}

.maximalism-card:hover::before {
  opacity: 1;
}

.maximalism-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(212, 20, 90, 0.08);
}

.maximalism-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.maximalism-animate-in {
  animation: maximalism-fade-in 0.5s ease-out both;
}
```
