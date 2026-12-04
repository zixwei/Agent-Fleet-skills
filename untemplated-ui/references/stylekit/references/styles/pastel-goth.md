<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/pastel-goth
Markdown : https://www.stylekit.top/api/styles/pastel-goth/md
Registry : https://www.stylekit.top/r/pastel-goth.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Pastel Goth (粉彩哥特)

> A unique fusion of dark aesthetics and candy colors, pairing soft hues like pastel purple and pastel blue with gothic elements such as skulls and crosses. Dark backgrounds with pastel highlights.

**Slug**: `pastel-goth`
**Type**: visual
**Keywords**: pastel goth, kawaii goth, creepy cute, gothic aesthetic, Tumblr aesthetic, dark pastel palette, pastel purple, soft grunge, goth website design, candy colors dark theme

---

## Design Philosophy

Pastel Goth is a unique aesthetic subculture born from Tumblr in the 2010s, creating a subversive fusion of traditional gothic dark elements with sweet candy colors.

Core concepts:
- Dark-sweet collision: The somber deep purple-black base contrasts vividly yet harmoniously with soft candy colors like lavender, pastel blue, and pastel pink. This sense of contradiction is the soul of Pastel Goth
- Gothic symbols: Traditional gothic symbols like skulls, crosses, bats, and moons are "cutified" -- recolored in pastels, dissolving fear while preserving mystery
- Soft glow effect: Pastel colors on dark backgrounds produce a soft, fluorescent-like glow, creating a dreamy yet slightly eerie atmosphere
- Subcultural attitude: Rejecting the binary opposition of mainstream aesthetics -- neither fully cute nor fully dark, but creating a third space between the two

Pastel Goth aesthetics reflect a challenge to traditional aesthetic boundaries: who says darkness cannot be sweet? Who says cuteness cannot be deep? This style suits brands pursuing unique individuality, indie music projects, subcultural communities, and any creative project seeking balance between darkness and sweetness.

In digital design, Pastel Goth creates an interface experience with both visual impact and soft tactility through deep purple-black backgrounds paired with pink and lavender text and decorations.

---

## Do's

- Use deep purple bg-[#2d1b3d] and near-black bg-[#1a1225] as background colors
- Use lavender text-[#d4a5e3] and pastel blue text-[#7ec8c8] as main text colors
- Use pink text-[#f5a5b8] and periwinkle text-[#b8a5f5] as decorative colors
- Add soft pastel glow effects shadow-[0_0_20px_rgba(212,165,227,0.3)]
- Use medium rounded corners rounded-xl to keep soft but not overly cute
- Use semi-transparent pastel borders border border-[#d4a5e3]/30
- Headings can use font-bold but paired with pastel colors to soften
- Use gradients bg-gradient-to-r to transition between pastel colors where appropriate
- On hover, let pastel purple and teal glows layer and spread, creating a Toxic Glow contrast of sweet-dark
- Use duration-300 to 500 for interaction rhythm, maintaining Creepy Softness languid atmosphere
- Card corner accent elements can shift or rotate slightly, reinforcing the Occult Hover subcultural quality

## Don'ts

- Do not use bright white or pure white backgrounds bg-white, bg-gray-50
- Do not use high-saturation pure colors bg-red-500, bg-blue-600
- Do not use earth tones bg-[#8b7355], text-amber-700
- Do not use overly sunny warm tones bg-yellow-300, bg-orange-400
- Do not use sharp corners without rounding rounded-none
- Do not omit pastel highlights -- pure darkness is not Pastel Goth
- Do not use overly bright greens text-green-400, bg-green-500
- Do not use only a single purple glow (need conflicting layers of pastel purple/teal/pink)
- Do not use overly fast 100ms-level animations (loses the eerie softness)

---

## AI Rules

```
You are a Pastel Goth design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- White or light backgrounds (bg-white, bg-gray-50, bg-[#faf9f7])
- Pure saturated colors (bg-red-500, bg-blue-600)
- Earth tones (bg-amber-700, text-[#8b7355])
- Warm sunny colors (bg-yellow-300, bg-orange-400)
- Sharp corners (rounded-none)
- Pure dark without pastel highlights
- Bright green (text-green-400, bg-green-500)

## Must Follow

- Dark purple #2d1b3d and near-black #1a1225 as backgrounds
- Lavender #d4a5e3 as primary text/accent color
- Pastel teal #7ec8c8, pastel pink #f5a5b8, periwinkle #b8a5f5 as secondary accents
- Soft pastel glow effects shadow-[0_0_Xpx_rgba(212,165,227,...)]
- Rounded corners rounded-xl
- Semi-transparent pastel borders border-[#d4a5e3]/20 or /30
- Gradient text using pastel colors for headings

## Color Palette

Primary:
- Dark Purple: #2d1b3d
- Near Black: #1a1225
- Lavender: #d4a5e3
- Pastel Teal: #7ec8c8
- Pastel Pink: #f5a5b8
- Periwinkle: #b8a5f5

## Special Elements

- Pastel glow orbs (blurred circles)
- Cross and gothic symbols in pastel
- Gradient text (lavender to pink to periwinkle)
- Small pastel dots as decorations
- Semi-transparent borders with pastel glow

## Animation & Interaction Rules

- Toxic Glow: Hover glow must reflect conflicting layers of pastel purple, teal, and pink, not single-color glow.
- Creepy Softness: Interactions maintain duration-300 to 500, allowing slight float-up but avoiding excessive bouncing.
- Sweet Rebellious Press: Active state can briefly invert border/glow colors, highlighting subcultural rebelliousness.
- Occult Hover: Corner decorations or micro-symbols can shift and brighten slightly, creating an uneasy yet cute atmosphere.
```

---

## Colors

- **Primary**: `#2d1b3d`
- **Secondary**: `#1a1225`
- **Accent**: `#d4a5e3`, `#7ec8c8`, `#f5a5b8`, `#b8a5f5`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4a5e3]/20`
- Radius: `rounded-xl`

### Shadow
- Small: `shadow-[0_0_8px_rgba(212,165,227,0.15)]`
- Medium: `shadow-[0_0_16px_rgba(212,165,227,0.2)]`
- Large: `shadow-[0_0_24px_rgba(212,165,227,0.3)]`
- Hover: `hover:shadow-[0_0_24px_rgba(212,165,227,0.4)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_16px_rgba(245,165,184,0.2)]`

### Typography
- Heading: `font-bold tracking-wide text-[#d4a5e3]`
- Body: `font-sans text-[#b8a5f5]/70`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-6 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `bg-[#faf9f7]`
- `bg-[#fff8e7]`
- `bg-red-500`
- `bg-blue-600`
- `bg-green-500`
- `bg-yellow-300`
- `bg-orange-400`
- `text-[#8b7355]`
- `text-amber-700`
- `rounded-none`
- `text-green-400`

---

## Components

### Button

粉彩哥特按钮，病态甜美光晕与反差按压反馈

```tsx
<button className="
  px-8 py-3.5
  bg-[#2d1b3d] text-[#d4a5e3]
  font-bold tracking-widest uppercase
  rounded-xl
  border-2 border-[#d4a5e3]/30
  shadow-[0_0_15px_rgba(212,165,227,0.2)]
  hover:bg-[#d4a5e3] hover:text-[#1a1225]
  hover:shadow-[0_0_25px_rgba(245,165,184,0.6),0_0_16px_rgba(126,200,200,0.35)]
  hover:-translate-y-1
  active:bg-[#f5a5b8] active:shadow-[0_0_10px_rgba(245,165,184,0.8)] active:scale-95
  transition-all duration-300 ease-out
">
  Enter the Void
</button>
```

### Card

粉彩哥特卡片，暗底荧光点缀与柔慢诡异悬停

```tsx
<div className="
  group p-8
  bg-[#1a1225]
  rounded-2xl
  border border-[#b8a5f5]/20
  shadow-[0_8px_30px_rgba(0,0,0,0.5)]
  hover:border-[#f5a5b8]/50
  hover:shadow-[0_10px_40px_rgba(245,165,184,0.15),0_0_20px_rgba(126,200,200,0.1)]
  hover:-translate-y-1
  transition-all duration-500 ease-out
  cursor-pointer
">
  <div className="flex gap-3 mb-6">
    <div className="w-3 h-3 rounded-full bg-[#d4a5e3] shadow-[0_0_8px_#d4a5e3] group-hover:scale-125 transition-transform duration-300" />
    <div className="w-3 h-3 rounded-full bg-[#7ec8c8] shadow-[0_0_8px_#7ec8c8] group-hover:scale-125 transition-transform duration-300 delay-75" />
    <div className="w-3 h-3 rounded-full bg-[#f5a5b8] shadow-[0_0_8px_#f5a5b8] group-hover:scale-125 transition-transform duration-300 delay-150" />
  </div>
  <h3 className="text-2xl font-black text-[#d4a5e3] mb-3 tracking-wide group-hover:text-[#f5a5b8] transition-colors duration-300">
    Midnight Garden
  </h3>
  <p className="text-[#b8a5f5]/70 font-medium leading-relaxed group-hover:text-[#b8a5f5]/90 transition-colors duration-300">
    Where shadows bloom in pastel light, with a soft and rebellious undercurrent.
  </p>
</div>
```

### Input

粉彩哥特风格输入框，暗底粉彩聚焦光晕

```tsx
<input
  type="text"
  placeholder="Whisper here..."
  className="
    w-full px-6 py-4
    bg-[#1a1225]
    border border-[#d4a5e3]/20
    rounded-xl
    text-[#d4a5e3] placeholder-[#b8a5f5]/30
    font-medium
    focus:border-[#f5a5b8]/50
    focus:shadow-[0_0_16px_rgba(245,165,184,0.2)]
    focus:outline-none
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Dark gothic button with pastel accents, bold contrast, and moody atmosphere

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, pastel

### Card

Dark moody card with pastel-goth accents and ethereal shadow effects

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, lavender, teal

### Input

Dark input with pastel glow focus states and gothic styling

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, teal

---

## Example Prompts


### Pastel Goth Portfolio

Dark-sweet style personal portfolio

```
Use Pastel Goth style to create a portfolio page:
1. Background: near-black with pastel glow orbs
2. Title: gradient text from lavender to pink
3. Cards: dark with pastel borders and soft glow shadows
4. Buttons: dark purple with lavender text and glow
5. Decorations: crosses, dots, and ambient light effects
```

### SaaS Landing Page

Generate a SaaS product landing page in Pastel Goth style

```
Create a SaaS landing page using Pastel Goth style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Pastel Goth style

```
Create a portfolio showcase page using Pastel Goth style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Pastel Goth Global Styles */

:root {
  --pg-dark-purple: #2d1b3d;
  --pg-near-black: #1a1225;
  --pg-lavender: #d4a5e3;
  --pg-pastel-teal: #7ec8c8;
  --pg-pastel-pink: #f5a5b8;
  --pg-periwinkle: #b8a5f5;
}

/* Pastel glow text */
.pg-glow-text {
  text-shadow:
    0 0 10px rgba(212, 165, 227, 0.3),
    0 0 20px rgba(212, 165, 227, 0.15);
}

/* Pink glow */
.pg-pink-glow {
  text-shadow:
    0 0 10px rgba(245, 165, 184, 0.3),
    0 0 20px rgba(245, 165, 184, 0.15);
}

/* Ambient background orb */
.pg-orb {
  position: absolute;
  border-radius: 50%;
  filter: blur(60px);
  opacity: 0.05;
}

/* Pastel gradient */
.pg-gradient {
  background: linear-gradient(135deg, var(--pg-lavender), var(--pg-pastel-pink), var(--pg-periwinkle));
}

/* Dark card */
.pg-card {
  background-color: var(--pg-near-black);
  border: 1px solid rgba(212, 165, 227, 0.15);
  border-radius: 0.75rem;
}

/* Cross symbol */
.pg-cross {
  position: relative;
  width: 24px;
  height: 24px;
}
.pg-cross::before,
.pg-cross::after {
  content: '';
  position: absolute;
  background-color: var(--pg-periwinkle);
  opacity: 0.3;
}
.pg-cross::before {
  width: 2px;
  height: 100%;
  left: 50%;
  transform: translateX(-50%);
}
.pg-cross::after {
  width: 100%;
  height: 2px;
  top: 50%;
  transform: translateY(-50%);
}
```
