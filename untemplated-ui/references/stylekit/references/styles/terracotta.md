<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/terracotta
Markdown : https://www.stylekit.top/api/styles/terracotta/md
Registry : https://www.stylekit.top/r/terracotta.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Terracotta (赤陶暖调)

> A Mediterranean terracotta and warm earth design style with warm clay tones, rough handcrafted textures, and natural patterns. Ideal for lifestyle brands, dining, travel, and artisan product showcases.

**Slug**: `terracotta`
**Type**: visual
**Keywords**: terracotta, terracotta color palette, earth tones, warm color palette, Mediterranean design, clay tones, handcrafted texture, artisan, rustic web design, lifestyle brand

---

## Design Philosophy

Terracotta originates from the millennia-old pottery traditions of the Mediterranean coast, infusing the warm hues of fired earth into digital design.

Core principles:
- Warmth of earth: terracotta (#b5654a) as the primary color, conveying the warmth of clay tempered by flame
- Handcrafted texture: rounded corners and soft shadows simulate the tactile feel of handmade goods
- Natural harmony: cream white base with earth-tone accents, like sunlight falling on pottery
- Breath of life: olive green (#8b9d77) as a botanical accent, giving the design vitality
- Beauty of simplicity: rejecting over-decoration, letting materials and colors speak for themselves

---

## Do's

- Use warm cream backgrounds bg-[#faf5ef]
- Use terracotta as the primary accent color text-[#b5654a]
- Rounded corners for handcrafted texture rounded-lg rounded-xl
- Warm soft shadows shadow-md shadow-[#b5654a]/10
- Natural comfortable spacing py-20 px-6
- Use earth-tone gradient layers #d4a373 #7a6350
- Add warm glow and steady transitions on interaction, simulating sun-baked clay warmth
- Click feedback uses press-down displacement (active:translate-y) rather than elastic scaling
- Form focus borders use terracotta or olive green, avoiding cold-color highlight rings

## Don'ts

- Do not use cool tones like blue or purple bg-blue-* bg-purple-*
- Do not use sharp right angles rounded-none rounded-sm
- Do not use neon or high-saturation fluorescent colors
- Do not use heavy pure black text-black bg-black
- Do not use bounce/spring elastic animations
- Do not use harsh cold-color focus rings

---

## AI Rules

```
You are designing in Terracotta style inspired by Mediterranean clay craftsmanship.
- Use warm earth tones: cream #faf5ef, terracotta #b5654a, sand #d4a373, earth #7a6350
- Accent with olive green #8b9d77 for natural vitality
- Rounded corners (rounded-lg, rounded-xl) to evoke handcrafted ceramics
- Warm, soft shadows using terracotta-tinted shadow colors
- Generous spacing for a relaxed, inviting feel
- No cool blues, purples, or neon colors
- No sharp corners or heavy black elements

Animation & Interaction Rules:
- Sun-Baked Glow: On hover, use warm glow and background deepening to simulate the warm radiance of sun-heated clay.
- Clay Press: Active state forbids elastic scaling; use translate-y with inset shadow to convey hard material press-down resistance.
- Handcrafted Slowness: Interactions use duration-300 ease-out, avoiding overly modern bouncy feedback.
- Earthy Focus: Form focus uses terracotta or olive green borders to reinforce state, avoiding harsh blue rings.
```

---

## Colors

- **Primary**: `#b5654a`
- **Secondary**: `#faf5ef`
- **Accent**: `#d4a373`, `#7a6350`, `#8b9d77`, `#8fb86a`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4a373]/30`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-sm shadow-[#b5654a]/5`
- Medium: `shadow-md shadow-[#b5654a]/10`
- Large: `shadow-lg shadow-[#b5654a]/12`
- Hover: `hover:shadow-lg hover:shadow-[#b5654a]/15`

### Interaction
- Transition: `transition-all duration-300`


- Hover Opacity: `hover:bg-[#d4a373]/10`
- Active: `active:scale-95`
- Focus: `ring-2 ring-[#b5654a]/20`

### Typography
- Heading: `font-semibold`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-12`
- Card: `p-6 md:p-8`
- Gap: `gap-4` / `gap-6 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `bg-blue-500`
- `bg-purple-500`
- `bg-cyan-500`
- `bg-indigo-500`
- `text-black`
- `bg-black`
- `rounded-none`
- `rounded-sm`
- `shadow-2xl`
- `bg-gradient-to-r`
- `border-black`
- `bg-neon-green`

---

## Components

### Button

赤陶暖调按钮，温暖圆润

```tsx
<button className="
  px-8 py-3.5
  bg-[#b5654a] text-[#faf5ef]
  text-sm font-medium tracking-wide
  rounded-lg
  shadow-[0_4px_12px_rgba(181,101,74,0.2)]
  hover:bg-[#a05a42]
  hover:shadow-[0_8px_20px_rgba(181,101,74,0.3)]
  hover:-translate-y-0.5
  active:translate-y-[2px]
  active:shadow-[0_0_0_rgba(181,101,74,0.2),inset_0_2px_4px_rgba(0,0,0,0.1)]
  transition-all duration-300 ease-out
">
  Explore
</button>
```

### Card

赤陶暖调卡片，奶油底色配温暖阴影

```tsx
<div className="
  group p-8
  bg-[#faf5ef]
  rounded-xl
  border border-[#d4a373]/30
  shadow-[0_6px_16px_rgba(122,99,80,0.06)]
  hover:shadow-[0_12px_30px_rgba(181,101,74,0.12)]
  hover:border-[#b5654a]/40
  hover:-translate-y-1
  transition-all duration-300 ease-out
  cursor-pointer
">
  <div className="w-12 h-1 bg-[#8b9d77] mb-5 group-hover:w-16 transition-all duration-300 ease-out" />
  <h3 className="text-xl font-semibold text-[#7a6350] mb-3 group-hover:text-[#b5654a] transition-colors duration-300">
    Earthen Craft
  </h3>
  <p className="text-sm text-[#7a6350]/80 leading-relaxed font-medium">
    Molded by hand, baked by the sun. Interactions feel grounded, warm, and distinctly human.
  </p>
</div>
```

### Input

赤陶暖调输入框，温暖边框与圆角

```tsx
<input
  type="text"
  placeholder="Your name"
  className="
    w-full px-4 py-3
    bg-white
    border border-[#d4a373]/40
    rounded-lg
    text-[#7a6350]
    placeholder-[#d4a373]/50
    focus:outline-none
    focus:border-[#8b9d77]
    focus:shadow-[0_0_0_2px_rgba(139,157,119,0.2)]
    transition-all duration-300 ease-out
  "
/>
```

---

## Component Recipes


### Button

Warm earthy button with rounded corners and soft shadows

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, accent

### Card

Warm card with rounded corners and soft earthy shadow

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, bordered

### Input

Warm earthy input with rounded corners and subtle border

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Terracotta style

```
Create a SaaS landing page using Terracotta style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Terracotta style

```
Create a portfolio showcase page using Terracotta style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Terracotta Warmth */
:root {
  --terracotta-bg: #faf5ef;
  --terracotta-primary: #b5654a;
  --terracotta-sand: #d4a373;
  --terracotta-earth: #7a6350;
  --terracotta-olive: #8b9d77;
  --terracotta-border: #d4a373;
}
@keyframes terracotta-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes terracotta-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.terracotta-card {
  position: relative;
  overflow: hidden;
}

.terracotta-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(181, 101, 74, 0.05), transparent);
  pointer-events: none;
}

.terracotta-card:hover::before {
  opacity: 1;
}

.terracotta-gradient {
  background: linear-gradient(135deg, #b5654a, #d4a373);
}

.terracotta-gradient-text {
  background: linear-gradient(135deg, #b5654a, #d4a373);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.terracotta-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(181, 101, 74, 0.08);
}

.terracotta-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.terracotta-animate-in {
  animation: terracotta-fade-in 0.5s ease-out both;
}
```
