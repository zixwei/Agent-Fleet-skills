<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/wabi-sabi
Markdown : https://www.stylekit.top/api/styles/wabi-sabi/md
Registry : https://www.stylekit.top/r/wabi-sabi.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Wabi-Sabi (侘寂风)

> A digital expression of Japanese Wabi-Sabi aesthetics, celebrating the beauty of imperfection, the elegance of natural aging, and the zen of extreme whitespace, conveyed through ink tones, tea hues, and paper textures.

**Slug**: `wabi-sabi`
**Type**: visual
**Keywords**: wabi-sabi, wabi sabi design, Japanese minimalism, zen aesthetic, imperfect beauty, negative space, paper texture, ink wash, earth tones, Japanese web design, organic imperfection

---

## Design Philosophy

Wabi-Sabi is the deepest philosophical concept in Japanese traditional aesthetics.

Core principles:
- Beauty of imperfection: cracks, wear, and irregularity are gifts bestowed by time
- Ma (space): whitespace is not emptiness, but meaningful space
- Natural decay: the process of growth, aging, and fading is itself beautiful
- Depth in simplicity: discovering profundity in ultimate simplicity
- Ichigo ichie: this moment is the only one, never to be repeated

---

## Do's

- Use warm paper-toned backgrounds bg-[#f7f3ec] bg-[#f2ede4]
- Ink color as primary text color text-[#3a3a3a]
- Extreme whitespace and spacing py-32 px-8
- Use serif fonts font-serif
- Ultra-thin divider lines border-[#d4cdc5]/30
- Slow fade-in animations transition-opacity duration-1000

## Don'ts

- Do not use vivid colors or high saturation
- Do not use heavy shadows or thick borders
- Do not densely arrange elements
- Do not use decorative animations or bounce effects

---

## AI Rules

```
You are designing in Wabi-Sabi style.
- Warm paper-toned backgrounds: #f7f3ec, #f2ede4
- Ink-like text color: #3a3a3a
- Muted natural accents: moss green #8a9a7b, tea brown #b5a78c
- Always use serif fonts (font-serif)
- Extreme whitespace: py-32, large gaps between sections
- Ultra-thin borders: border-[#d4cdc5]/30
- Slow transitions: duration-500 or longer
- No bold colors, no heavy shadows, no decorative elements
- Embrace asymmetry and imperfection
- Think "zen garden" and "ceramic pottery"

Animation & Interaction Rules:
- Absolute Stillness: The core of Wabi-Sabi is tranquility. Absolutely no translate (displacement), scale (scaling), or spring animations. Elements must remain still like stones.
- Shadowless Void: Abandon all box-shadow for modern depth. Layer hierarchy is expressed only through generous whitespace and very faint border lines.
- Dust Breathing: All interactions must be extremely slow. Use duration-1000 or longer transitions (e.g., duration-[1500ms]) with ease-in-out. Let background color deepening look like natural light slowly dimming.
- Ink Fading: On hover, text color should not change abruptly but transition through opacity changes (e.g., from opacity-60 slowly to opacity-100), simulating ink appearing through time.
```

---

## Colors

- **Primary**: `#3a3a3a`
- **Secondary**: `#f2ede4`
- **Accent**: `#8a9a7b`, `#b5a78c`, `#8b6f4e`, `#799d91`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4cdc5]/30`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-sm`
- Large: `shadow-md`
- Hover: `hover:shadow-sm`

### Interaction
- Transition: `transition-opacity duration-1000`



- Active: `active:opacity-80`
- Focus: `focus:ring-1 focus:ring-[#8a9a7b]/20`

### Typography
- Heading: `font-serif font-light tracking-wide`
- Body: `font-serif font-light`
- Mono: `font-mono font-light`
- Hero size: `text-3xl md:text-5xl lg:text-6xl`
- H1: `text-2xl md:text-4xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-24 md:py-32 lg:py-40`
- Container: `px-8 md:px-16 lg:px-24`
- Card: `p-8 md:p-10`
- Gap: `gap-6` / `gap-10` / `gap-16`

### Forbidden Classes
- `bg-black`
- `bg-gray-900`
- `bg-slate-900`
- `font-black`
- `font-extrabold`
- `font-bold`
- `border-4`
- `border-[3px]`
- `border-[4px]`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `text-6xl`
- `text-7xl`
- `text-8xl`
- `animate-bounce`
- `animate-spin`
- `animate-pulse`

---

## Components

### Button

侘寂风按钮，极简素雅

```tsx
<button className="px-8 py-3 bg-transparent text-[#3a3a3a] font-serif text-sm tracking-[0.2em] border-b border-[#d4cdc5]/50 hover:border-[#3a3a3a] hover:bg-[#3a3a3a]/5 active:bg-[#3a3a3a]/10 transition-all duration-1000 ease-in-out">
  Enter Silence
</button>
```

### Card

侘寂风卡片，纸张质感

```tsx
<div className="group p-12 bg-[#f2ede4] border-l border-[#d4cdc5]/30 hover:border-[#8a9a7b]/40 hover:bg-[#efebe1] transition-all duration-[1500ms] ease-in-out cursor-default">
  <h3 className="text-xl font-serif font-light text-[#3a3a3a]/70 mb-6 tracking-widest group-hover:text-[#3a3a3a] transition-colors duration-1000">
    Imperfect Beauty
  </h3>
  <p className="text-sm text-[#8a8278] font-serif leading-loose group-hover:text-[#5c564f] transition-colors duration-1000">
    Nothing lasts, nothing is finished, and nothing is perfect. The aesthetic of the unfinished leaves space for the mind to wander.
  </p>
</div>
```

### Input

侘寂风输入框，底线

```tsx
<div className="w-full max-w-sm">
  <input type="text" placeholder="..." className="w-full px-0 py-3 bg-transparent border-0 border-b border-[#d4cdc5]/60 text-[#3a3a3a] font-serif placeholder-[#d4cdc5] focus:outline-none focus:border-[#8a9a7b]/60 transition-colors duration-1000 ease-in-out" />
</div>
```

---

## Component Recipes


### Button

Imperfect, organic button with muted earth tones and subtle asymmetry

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, earth

### Card

Organic card with imperfect edges, warm parchment tone and handmade feel

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, aged, moss

### Input

Subtle input with organic feel, muted tones and imperfect warmth

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, earth

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Wabi-Sabi style

```
Create a SaaS landing page using Wabi-Sabi style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Wabi-Sabi style

```
Create a portfolio showcase page using Wabi-Sabi style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Wabi-Sabi */
:root {
  --wabi-bg: #f7f3ec;
  --wabi-surface: #f2ede4;
  --wabi-text: #3a3a3a;
  --wabi-muted: #8a8278;
  --wabi-moss: #8a9a7b;
  --wabi-tea: #b5a78c;
  --wabi-clay: #8b6f4e;
  --wabi-border: #d4cdc5;
}
@keyframes wabi-sabi-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes wabi-sabi-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.wabi-sabi-card {
  position: relative;
  overflow: hidden;
}

.wabi-sabi-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(58, 58, 58, 0.05), transparent);
  pointer-events: none;
}

.wabi-sabi-card:hover::before {
  opacity: 1;
}

.wabi-sabi-gradient {
  background: linear-gradient(135deg, #3a3a3a, #8a9a7b);
}

.wabi-sabi-gradient-text {
  background: linear-gradient(135deg, #3a3a3a, #8a9a7b);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.wabi-sabi-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(58, 58, 58, 0.08);
}

.wabi-sabi-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.wabi-sabi-animate-in {
  animation: wabi-sabi-fade-in 0.5s ease-out both;
}

.wabi-sabi-focus { outline: 2px solid var(--wabi-sabi-primary, currentColor); outline-offset: 2px; }

/* Responsive utilities */
@media (prefers-reduced-motion: reduce) {
  .wabi-sabi-animate-in {
    animation: none;
  }
}

@media (min-width: 768px) {
  .wabi-sabi-card {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }
}

/* Print styles */
@media print {
  .wabi-sabi-gradient,
  .wabi-sabi-frosted {
    background: none;
    backdrop-filter: none;
  }
}
```
