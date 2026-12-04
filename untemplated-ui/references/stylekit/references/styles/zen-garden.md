<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/zen-garden
Markdown : https://www.stylekit.top/api/styles/zen-garden/md
Registry : https://www.stylekit.top/r/zen-garden.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Zen Garden (枯山水)

> A digital interpretation of Japanese Karesansui dry landscape gardens, inspired by raked sand patterns, stone arrangements, and moss, pursuing ultimate tranquility and meditative calm. The pairing of sand white and moss green conveys the serene power of nature.

**Slug**: `zen-garden`
**Type**: visual
**Keywords**: zen garden, karesansui, Japanese zen design, dry landscape garden, raked sand pattern, Japanese minimalism, wabi-sabi, meditation app design, tranquil ui, moss green palette, zen aesthetic

---

## Design Philosophy

Karesansui (Zen Garden) is the highest expression of Japanese Zen Buddhist garden art.

Core principles:
- Sand as water: patterns raked in white sand symbolize ripples and waves on water -- waterless yet water is seen
- Beauty of stone arrangements: carefully placed stone groups represent mountains and islands, achieving more with less
- Life of moss: moss green is the trace of time's passage, a vitality of stillness in motion
- Realm of meditation: the entire garden is a space for quiet contemplation and introspection
- Borrowed scenery and whitespace: incorporating surrounding nature into the composition, where space itself is expression

---

## Do's

- Use sand-white backgrounds bg-[#f5f3ee]
- Moss green as accent color text-[#8a9a7b]
- Extreme whitespace with generous vertical spacing py-32
- Delicate natural borders border-[#c4bba8]/30
- Serif fonts with light weight font-serif font-light
- Very slow transition animations transition duration-700

## Don'ts

- Do not use bright vivid colors
- Do not use heavy borders or thick lines
- Do not use fast animations or bounce effects
- Do not densely arrange elements -- whitespace is the core

---

## AI Rules

```
You are designing in Zen Garden (Karesansui) style.
- Sand-white backgrounds: #f5f3ee, #ede9e1
- Moss-green primary text: #4a5548
- Muted natural accents: moss #8a9a7b, sand #c4bba8, stone #7a7062
- Always use serif fonts with light weight (font-serif font-light)
- Extreme whitespace: py-32, generous gaps between all sections
- Ultra-thin borders: border-[#c4bba8]/30
- Very slow transitions: duration-700 or longer
- No bright colors, no heavy borders, no fast animations
- Think raked sand patterns, carefully placed stones, quiet moss
- Every element should feel like it was placed with meditative intention

Animation & Interaction Rules:
- Meditative Slowness: Interactions must be slow and restrained, using duration-700 to duration-1000 with ease-in-out.
- Zero Displacement: No translate or rotate allowed; avoid any physical displacement animations. Focus should be expressed through show/hide and tonal changes.
- Ephemeral Fades: Use only low-contrast color deepening, opacity emergence, or very faint shadow fade-ins. No bouncing or high-contrast flashing.
- Quiet Focus: Text can default to semi-transparent (e.g., text-[#4a5548]/70), slowly becoming clear on hover/focus, maintaining a meditative rhythm.
```

---

## Colors

- **Primary**: `#4a5548`
- **Secondary**: `#f5f3ee`
- **Accent**: `#8a9a7b`, `#c4bba8`, `#7a7062`, `#799d91`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#c4bba8]/30`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-sm`
- Large: `shadow-sm`
- Hover: `hover:shadow-sm`

### Interaction
- Transition: `transition-colors duration-700`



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
- `border-2`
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
- `bg-red-500`
- `bg-blue-500`
- `bg-yellow-500`
- `bg-pink-500`

---

## Components

### Button

枯山水按钮，透明底色搭配细底线

```tsx
<button className="
  px-8 py-3
  bg-transparent
  text-[#4a5548]/70 font-serif text-sm tracking-widest
  border border-transparent
  hover:border-[#8a9a7b]/30
  hover:text-[#4a5548]
  hover:bg-[#8a9a7b]/5
  hover:shadow-[0_0_20px_rgba(138,154,123,0.05)]
  focus-visible:outline-none focus-visible:border-[#8a9a7b]/40
  transition-all duration-1000 ease-in-out
">
  Enter Quietude
</button>
```

### Card

枯山水卡片，沙白背景搭配苔绿左边框

```tsx
<div className="
  group p-12
  bg-[#f5f3ee]
  border-l border-[#8a9a7b]/30
  hover:border-[#8a9a7b]/50
  transition-colors duration-1000 ease-in-out
">
  <h3 className="text-xl font-serif font-light text-[#4a5548]/60 group-hover:text-[#4a5548] tracking-widest mb-6 transition-colors duration-1000 ease-in-out">
    静 寂
  </h3>
  <p className="text-[#4a5548]/50 font-serif font-light leading-loose group-hover:text-[#4a5548]/80 transition-colors duration-1000 ease-in-out delay-100">
    Listen to the sound of snow falling on moss. The mind becomes clear when the water is still.
  </p>
</div>
```

### Input

枯山水输入框，极简底线风格

```tsx
<input
  type="text"
  placeholder="..."
  className="
    w-full px-0 py-2
    bg-transparent
    border-b border-[#c4bba8]/40
    text-[#4a5548] font-serif
    placeholder-[#c4bba8]
    focus:outline-none focus:border-[#8a9a7b]
    transition-colors duration-700
  "
/>
```

---

## Component Recipes


### Button

Peaceful button with muted green tones and subtle borders

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, ghost

### Card

Calm card with warm stone-like borders

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default

### Input

Minimalist input with bottom border and natural tones

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Zen Garden style

```
Create a SaaS landing page using Zen Garden style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Zen Garden style

```
Create a portfolio showcase page using Zen Garden style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Zen Garden (Karesansui) */
:root {
  --zen-bg: #f5f3ee;
  --zen-surface: #ede9e1;
  --zen-text: #4a5548;
  --zen-muted: #7a7062;
  --zen-moss: #8a9a7b;
  --zen-sand: #c4bba8;
  --zen-stone: #7a7062;
  --zen-border: #c4bba8;
}
@keyframes zen-garden-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes zen-garden-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.zen-garden-card {
  position: relative;
  overflow: hidden;
}

.zen-garden-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(74, 85, 72, 0.05), transparent);
  pointer-events: none;
}

.zen-garden-card:hover::before {
  opacity: 1;
}

.zen-garden-gradient {
  background: linear-gradient(135deg, #4a5548, #8a9a7b);
}

.zen-garden-gradient-text {
  background: linear-gradient(135deg, #4a5548, #8a9a7b);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.zen-garden-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(74, 85, 72, 0.08);
}

.zen-garden-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.zen-garden-animate-in {
  animation: zen-garden-fade-in 0.5s ease-out both;
}

.zen-garden-focus { outline: 2px solid var(--zen-garden-primary, currentColor); outline-offset: 2px; }

/* Responsive utilities */
@media (prefers-reduced-motion: reduce) {
  .zen-garden-animate-in {
    animation: none;
  }
}

@media (min-width: 768px) {
  .zen-garden-card {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }
}

/* Print styles */
@media print {
  .zen-garden-gradient,
  .zen-garden-frosted {
    background: none;
    backdrop-filter: none;
  }
}
```
