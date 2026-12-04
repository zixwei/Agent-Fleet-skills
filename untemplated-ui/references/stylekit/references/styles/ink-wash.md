<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/ink-wash
Markdown : https://www.stylekit.top/api/styles/ink-wash/md
Registry : https://www.stylekit.top/r/ink-wash.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Ink Wash (水墨画风)

> A design style rooted in traditional Chinese ink wash painting, creating ethereal moods through variations in ink density and moisture, with generous whitespace expressing 'vivid spirit resonance'. Ideal for cultural brands, tea ceremony, calligraphy, and Eastern aesthetics projects.

**Slug**: `ink-wash`
**Type**: visual
**Keywords**: ink wash painting, Chinese ink painting, sumi-e, calligraphy, brush strokes, negative space, zen design, East Asian aesthetics, monochrome, tea ceremony website

---

## Design Philosophy

Ink Wash originates from the millennia-old aesthetic system of traditional Chinese painting, interpreting all things through "ink divided into five tones."

Core principles:
- Vivid spirit resonance: the foremost of Xie He's Six Principles, pursuing the vitality and spiritual quality of the composition
- Five tones of ink: scorched, dense, heavy, light, and clear -- expressing rich layers through ink density alone
- Counting white as black: whitespace is not absence, but an extension of mood and space for imagination
- Capturing spirit through form: not seeking likeness of form, but pursuing spiritual essence, transcending appearance to touch the core
- Continuous qi flow: where the brush breaks, the intent continues; form scatters but spirit gathers, the overall qi flows as one

---

## Do's

- Use xuan-paper warm backgrounds bg-[#f8f5f0]
- Ink color as primary text color text-[#2c2c2c]
- Generous whitespace to create mood py-32 px-8
- Use serif fonts for calligraphic texture font-serif
- Ink-wash thin border dividers border-[#2c2c2c]/20
- Slow transition animations mimicking ink diffusion transition-all duration-700
- Interaction feedback focuses on ink color deepening and border bleeding, avoiding obvious displacement animations

## Don'ts

- Do not use vivid saturated colors -- ink wash is primarily gray-toned
- Do not use heavy shadows -- they break the ethereal mood
- Do not use thick borders -- ink wash lines should be as delicate as brush strokes
- Do not use decorative animations or bounce effects -- maintain tranquility
- Do not use spring or bounce interaction curves -- avoid mechanical elasticity

---

## AI Rules

```
You are designing in Ink Wash (Chinese ink painting) style.
- Warm xuan-paper backgrounds: #f8f5f0, #f3efe8
- Ink-black text color: #2c2c2c
- Muted natural accents: moss green #6b7b6e, tea brown #a89279, sand #c4b9a8
- Always use serif fonts (font-serif) for calligraphic feel
- Extreme whitespace: py-32, large gaps between sections for "qi" flow
- Ultra-thin ink borders: border-[#2c2c2c]/20
- Slow transitions: duration-700 to mimic ink diffusion
- No bright saturated colors, no heavy shadows, no decorative elements
- Embrace generous emptiness -- whitespace IS the design
- Think "ink on xuan paper" and "mountain mist landscape"

Animation & Interaction Rules:
- Ink Bleed: On hover, use color deepening and faint diffusion shadows to simulate ink bleeding, without obvious displacement.
- Calligraphic Press: Active state prioritizes dark inner shadows, simulating brush pressing on paper, without mechanical scaling.
- Flow of Qi: Interaction rhythm uses duration-700 to 1000 with ease-in-out, maintaining ethereal breathing feel.
- Whispering Text: Text can slowly transition from low contrast to clear ink color, avoiding abrupt intensification.
```

---

## Colors

- **Primary**: `#2c2c2c`
- **Secondary**: `#f8f5f0`
- **Accent**: `#6b7b6e`, `#a89279`, `#c4b9a8`, `#697a7c`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#2c2c2c]/20`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-sm`
- Large: `shadow-md`
- Hover: `hover:shadow-sm`

### Interaction
- Transition: `transition-all duration-700`



- Active: `active:opacity-80`
- Focus: `focus:ring-1 focus:ring-[#6b7b6e]/20`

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
- `bg-red-500`
- `bg-blue-500`
- `bg-green-500`
- `bg-yellow-500`

---

## Components

### Button

水墨画风按钮，透明底色配以底部墨线

```tsx
<button className="
  px-10 py-3
  bg-transparent
  text-[#2c2c2c] font-serif text-sm tracking-[0.2em]
  border-b border-[#2c2c2c]/30
  hover:border-[#2c2c2c]
  hover:bg-[#2c2c2c]/5
  hover:shadow-[0_4px_20px_rgba(44,44,44,0.05)]
  active:bg-[#2c2c2c]/10
  active:shadow-[inset_0_2px_4px_rgba(44,44,44,0.1)]
  transition-all duration-1000 ease-in-out
">
  Continue
</button>
```

### Card

水墨画风卡片，左侧墨色竖线

```tsx
<div className="
  group p-10
  bg-[#f8f5f0]
  border-l border-[#2c2c2c]/10
  hover:border-[#2c2c2c]/60
  hover:bg-[#f3efe8]
  transition-all duration-1000 ease-in-out
">
  <h3 className="text-xl font-serif font-light text-[#2c2c2c]/80 mb-6 tracking-widest group-hover:text-[#2c2c2c] transition-colors duration-700">
    山水之间
  </h3>
  <p className="text-sm text-[#a89279] font-serif leading-loose group-hover:text-[#6b7b6e] transition-colors duration-1000 ease-in-out">
    Ink flows where the mind wanders. In the vast white space, the invisible landscape emerges.
  </p>
</div>
```

### Input

水墨画风输入框，底部笔触墨线

```tsx
<input
  type="text"
  placeholder="..."
  className="
    w-full px-0 py-2
    bg-transparent
    border-b border-[#c4b9a8]/50
    text-[#2c2c2c] font-serif
    placeholder-[#c4b9a8]
    focus:outline-none focus:border-[#6b7b6e]
    transition-colors duration-700
  "
/>
```

---

## Component Recipes


### Button

Calligraphic button with ink-black tones and wide tracking

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, ghost

### Card

Parchment card with ink wash border accents

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default

### Input

Understated input with bottom ink-stroke border

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Ink Wash style

```
Create a SaaS landing page using Ink Wash style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Ink Wash style

```
Create a portfolio showcase page using Ink Wash style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Ink Wash */
:root {
  --ink-bg: #f8f5f0;
  --ink-surface: #f3efe8;
  --ink-text: #2c2c2c;
  --ink-muted: #a89279;
  --ink-moss: #6b7b6e;
  --ink-sand: #c4b9a8;
  --ink-border: #2c2c2c;
}
@keyframes ink-wash-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes ink-wash-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.ink-wash-card {
  position: relative;
  overflow: hidden;
}

.ink-wash-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(44, 44, 44, 0.05), transparent);
  pointer-events: none;
}

.ink-wash-card:hover::before {
  opacity: 1;
}

.ink-wash-gradient {
  background: linear-gradient(135deg, #2c2c2c, #6b7b6e);
}

.ink-wash-gradient-text {
  background: linear-gradient(135deg, #2c2c2c, #6b7b6e);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.ink-wash-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(44, 44, 44, 0.08);
}

.ink-wash-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.ink-wash-animate-in {
  animation: ink-wash-fade-in 0.5s ease-out both;
}
```
