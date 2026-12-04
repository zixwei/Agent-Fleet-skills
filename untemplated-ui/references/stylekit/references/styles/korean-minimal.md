<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/korean-minimal
Markdown : https://www.stylekit.top/api/styles/korean-minimal/md
Registry : https://www.stylekit.top/r/korean-minimal.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Korean Minimal (韩式极简)

> Korean minimalist design aesthetic influenced by K-beauty and Korean architecture. Soft pastel tones, generous whitespace, refined rounded corners, and restrained ornamentation.

**Slug**: `korean-minimal`
**Type**: visual
**Keywords**: Korean minimalism, K-beauty, minimal web design, pastel colors, soft ui, generous whitespace, rounded corners, clean aesthetic, Korean web design, beauty brand, skincare website

---

## Design Philosophy

Korean Minimal originates from the deep pursuit of "whitespace" and "restraint" in Korean contemporary design aesthetics, blending the soft textures of K-beauty with the clean lines of modern Korean architecture.

Core concepts:
- Whitespace as beauty: Large areas of blank space are not emptiness but a sense of breathing. Korean Minimal treats whitespace as the most important design element, allowing content to emerge naturally in tranquility
- Pastel warmth: Unlike the cold gray tones of Nordic minimalism, Korean Minimal chooses pastels with a slightly warm undertone -- blush pink, sage green, sand -- giving the interface a soft yet not cold personality
- Restrained decoration: Decorative elements are compressed to the extreme -- a thin line, a subtle rounded corner, a faint shadow is all there is. One more is too much, one less is too little
- Refined touch: Influenced by K-beauty product design, every interaction pursues a silky, refined, and premium feel

Korean Minimal's influence in the global design world is growing, especially in beauty, lifestyle, and premium consumer goods. It proves that minimalism need not be cold -- it can be warm and soft while maintaining elegant restraint.

Suitable for beauty brands, lifestyle e-commerce, personal blogs, photography portfolios, and any digital product pursuing a refined and serene atmosphere.

---

## Do's

- Use generous whitespace p-8 md:p-12 lg:p-16 to create a breathing feel
- Use warm white bg-[#faf9f7] as the main background color
- Use slate blue text-[#3d4a5c] as the primary text color
- Use pastel colors for subtle accents text-[#d4a5a5], bg-[#a8c5b8]/10
- Use refined large rounded corners rounded-2xl or rounded-3xl
- Use ultra-thin borders border border-[#3d4a5c]/10
- Use soft shadows shadow-sm or custom light shadows
- Fonts should be light and clean font-light or font-normal, tracking-wide

## Don'ts

- Do not use high-saturation pure colors bg-red-500, bg-blue-600
- Do not use thick borders border-2, border-4
- Do not use strong shadows shadow-xl, shadow-2xl
- Do not use uppercase and tracking-widest (too aggressive)
- Do not use dark/black backgrounds bg-black, bg-[#0a0a0a]
- Do not over-decorate or stack elements excessively
- Do not use neon or fluorescent colors

---

## AI Rules

```
You are a Korean Minimal design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- High saturation pure colors (bg-red-500, bg-blue-600, bg-green-500)
- Thick borders (border-2, border-4)
- Heavy shadows (shadow-xl, shadow-2xl)
- Uppercase text and ultra-wide tracking (uppercase tracking-widest)
- Dark/black backgrounds (bg-black, bg-[#0a0a0a])
- Neon or fluorescent colors
- Excessive decorations or visual clutter

## Must Follow

- Warm white background bg-[#faf9f7]
- Slate blue text text-[#3d4a5c]
- Generous whitespace and padding (p-8, p-10, p-12)
- Delicate rounded corners rounded-2xl
- Ultra-thin borders border border-[#3d4a5c]/8 or /10
- Soft subtle shadows shadow-sm
- Light font weights font-light or font-normal
- Wide but gentle tracking tracking-wide

## Color Palette

Primary:
- Slate Blue: #3d4a5c
- Warm White: #faf9f7
- Blush Pink: #d4a5a5
- Sage Green: #a8c5b8
- Sand: #e8d4b8

## Design Principles

- Whitespace is the primary design element
- Less is always more
- Subtle is always better than obvious
- Every element must have room to breathe
- Decorations should be minimal (thin lines, small dots)

## Animation & Interaction Rules

- Lazy Breathing: Transitions should use duration-700 or above with ease-in-out, maintaining a languid, steady pace without short, snappy feedback.
- Micro Lift: Hover displacement stays at the -translate-y-0.5 level, expressing layers through ultra-shallow warm-toned shadow spread.
- Muted Whisper: Text and borders only do same-hue micro-difference transitions, avoiding high-contrast color jumps that break the quiet atmosphere.
- Soft Press: Active feedback primarily uses slight background darkening, not relying on obvious scaling or bouncing.
```

---

## Colors

- **Primary**: `#3d4a5c`
- **Secondary**: `#faf9f7`
- **Accent**: `#d4a5a5`, `#a8c5b8`, `#e8d4b8`, `#b9b08a`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#3d4a5c]/8`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-[0_4px_12px_rgba(61,74,92,0.06)]`
- Large: `shadow-[0_8px_24px_rgba(61,74,92,0.08)]`
- Hover: `hover:shadow-[0_4px_12px_rgba(61,74,92,0.06)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:translate-y-[-1px]`

- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_0_0_3px_rgba(212,165,165,0.1)]`

### Typography
- Heading: `font-light tracking-wide text-[#3d4a5c]`
- Body: `font-sans font-light`
- Mono: `font-mono`
- Hero size: `text-3xl md:text-5xl lg:text-6xl`
- H1: `text-2xl md:text-4xl`
- H2: `text-xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-16 md:py-24 lg:py-32`
- Container: `px-6 md:px-10 lg:px-16`
- Card: `p-8 md:p-10`
- Gap: `gap-4 md:gap-6` / `gap-6 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `border-2`
- `border-4`
- `shadow-xl`
- `shadow-2xl`
- `bg-black`
- `bg-[#0a0a0a]`
- `bg-red-500`
- `bg-blue-600`
- `bg-green-500`
- `uppercase`
- `tracking-widest`
- `font-black`
- `font-extrabold`
- `text-[#00ffff]`
- `text-[#ff00ff]`
- `rounded-none`

---

## Components

### Button

韩式极简风格按钮，强调慢节奏呼吸感与低对比反馈

```tsx
<button className="
  px-10 py-3.5
  bg-[#faf9f7] text-[#3d4a5c]
  font-light tracking-wide
  rounded-2xl
  border border-[#3d4a5c]/10
  shadow-[0_4px_15px_rgba(232,212,184,0.18)]
  hover:-translate-y-0.5
  hover:text-[#2f3946]
  hover:shadow-[0_16px_36px_rgba(168,197,184,0.18)]
  active:bg-[#f3f0ea]
  transition-all duration-700 ease-in-out
">
  Discover
</button>
```

### Card

韩式极简风格卡片，微距上浮与奶油化暖阴影过渡

```tsx
<div className="
  group
  p-10
  bg-[#faf9f7]
  rounded-2xl
  border border-[#3d4a5c]/10
  shadow-[0_8px_24px_rgba(232,212,184,0.14)]
  hover:-translate-y-0.5
  hover:shadow-[0_24px_50px_rgba(212,165,165,0.16)]
  transition-all duration-1000 ease-in-out
">
  <div className="w-8 h-px bg-[#d4a5a5]/80 mb-6" />
  <h3 className="text-xl font-light text-[#3d4a5c] mb-4 tracking-wide group-hover:text-[#2f3946] transition-colors duration-700">
    Gentle Touch
  </h3>
  <p className="text-sm text-[#3d4a5c]/55 leading-relaxed group-hover:text-[#3d4a5c]/70 transition-colors duration-700">
    A slow and delicate interface rhythm, where warmth appears in quiet gradients.
  </p>
</div>
```

### Input

韩式极简风格输入框，极细边框与柔和聚焦

```tsx
<input
  type="text"
  placeholder="Type here..."
  className="
    w-full px-6 py-3.5
    bg-[#faf9f7]
    border border-[#3d4a5c]/10
    rounded-2xl
    text-[#3d4a5c] placeholder-[#3d4a5c]/25
    font-light tracking-wide
    focus:border-[#d4a5a5]/50
    focus:shadow-[0_0_0_3px_rgba(212,165,165,0.1)]
    focus:outline-none
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Clean minimal button with soft tones, subtle borders, and generous spacing

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, soft

### Card

Clean minimal card with generous whitespace, soft background, and light borders

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, blush

### Input

Subtle minimal input with thin borders and soft placeholder text

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, blush

---

## Example Prompts


### Korean Minimal Brand Page

K-beauty inspired brand showcase page

```
Use Korean Minimal style to create a beauty brand page:
1. Background: warm white with generous whitespace
2. Title: light weight font in slate blue
3. Cards: thin borders, large padding, subtle shadows
4. Buttons: rounded-2xl with soft hover effects
5. Decorations: thin lines and tiny pastel dots only
```

### SaaS Landing Page

Generate a SaaS product landing page in Korean Minimal style

```
Create a SaaS landing page using Korean Minimal style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Korean Minimal style

```
Create a portfolio showcase page using Korean Minimal style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Korean Minimal Global Styles */

:root {
  --km-slate-blue: #3d4a5c;
  --km-warm-white: #faf9f7;
  --km-blush: #d4a5a5;
  --km-sage: #a8c5b8;
  --km-sand: #e8d4b8;
}

/* Subtle card hover */
.km-card-hover {
  transition: all 0.3s ease;
}
.km-card-hover:hover {
  box-shadow: 0 4px 12px rgba(61, 74, 92, 0.06);
  transform: translateY(-1px);
}

/* Thin divider */
.km-divider {
  height: 1px;
  background-color: rgba(61, 74, 92, 0.1);
}

/* Blush accent */
.km-blush-accent {
  color: var(--km-blush);
}

/* Breathing spacing */
.km-breathe {
  padding: 3rem 2rem;
}

@media (min-width: 768px) {
  .km-breathe {
    padding: 5rem 3rem;
  }
}

/* Gentle focus ring */
.km-focus {
  outline: none;
  box-shadow: 0 0 0 3px rgba(212, 165, 165, 0.15);
}
@keyframes korean-minimal-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes korean-minimal-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.korean-minimal-card {
  position: relative;
  overflow: hidden;
}

.korean-minimal-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(61, 74, 92, 0.05), transparent);
  pointer-events: none;
}

.korean-minimal-card:hover::before {
  opacity: 1;
}

.korean-minimal-gradient {
  background: linear-gradient(135deg, #3d4a5c, #d4a5a5);
}

.korean-minimal-gradient-text {
  background: linear-gradient(135deg, #3d4a5c, #d4a5a5);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.korean-minimal-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(61, 74, 92, 0.08);
}

.korean-minimal-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.korean-minimal-animate-in {
  animation: korean-minimal-fade-in 0.5s ease-out both;
}
```
