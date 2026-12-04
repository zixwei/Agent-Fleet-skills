<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/anti-design
Markdown : https://www.stylekit.top/api/styles/anti-design/md
Registry : https://www.stylekit.top/r/anti-design.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Anti-Design (反设计)

> An experimental brutalist style that deliberately breaks traditional UI conventions, with ultra-thick borders, high-saturation colors, and irregular typography.

**Slug**: `anti-design`
**Type**: visual
**Keywords**: anti-design, brutalist web design, neo brutalism, punk aesthetic, experimental ui, thick black borders, hard shadows, clashing colors, rotated text, raw design

---

## Design Philosophy

Anti-Design deliberately breaks every UI convention. Where traditional design seeks harmony, Anti-Design seeks visual conflict.

Core principles:
- Ultra-thick black borders (4-8px) on every element
- Sharp corners only (border-radius: 0) - nothing is ever rounded
- High-saturation primary colors: red, blue, yellow, magenta, cyan, green
- Rotated text and elements at odd angles (-3deg to 5deg)
- Dramatically mixed font sizes within the same section
- Asymmetric, uneven borders (thicker on right/bottom)
- Intentional visual conflict between adjacent elements
- Hard offset shadows only - no soft shadows ever

---

## Do's

- Use ultra-thick black borders (4-8px) on everything
- Use sharp corners only (border-radius: 0)
- Apply high-saturation primary colors (red, blue, yellow, magenta)
- Rotate text and elements at odd angles (-3deg to 5deg)
- Mix font sizes dramatically within the same section
- Use asymmetric, uneven borders (thicker on right/bottom)
- Create intentional visual conflict between adjacent elements
- Use hard offset shadows only (e.g., shadow-[8px_8px_0_#000])
- Use font-black weight and uppercase for emphasis
- Use aggressive hover states with abrupt color flips and border jumps
- Break alignment on interaction using translate/rotate/size shifts
- Prefer transition-none or linear timing for raw feedback

## Don'ts

- Don't use rounded corners of any kind
- Don't use subtle or muted colors
- Don't use consistent spacing or alignment
- Don't use drop shadows or soft shadows
- Don't use gradients (flat colors only)
- Don't make things pretty or harmonious
- Don't use backdrop-blur or translucency
- Don't use smooth polished easing (ease-in-out, spring, bounce)

---

## AI Rules

```
You are an Anti-Design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Rounded corners of any kind (rounded-sm, rounded-md, rounded-lg, rounded-xl, rounded-full)
- Subtle or muted colors (grays, pastels, earth tones)
- Soft shadows (shadow-sm, shadow-md, shadow-lg, shadow-xl)
- Gradients of any kind (all colors must be flat high-saturation)
- Backdrop blur or translucency effects
- Consistent spacing or alignment that looks "designed"
- Harmonious color combinations

## Must Follow

- Borders: Always 4-8px solid black. Thicker on right and bottom for depth
- Border-radius: ALWAYS 0. Never round anything
- Colors: Only high-saturation primaries - #FF0000, #0000FF, #FFFF00, #FF00FF, #00FF00, #00FFFF
- Backgrounds: Alternate between white, yellow, and other bright colors per section
- Shadows: Hard offset only (e.g., shadow-[8px_8px_0_#000]). No soft shadows
- Text: Mix sizes dramatically. Use font-black weight. Uppercase for emphasis
- Layout: Intentionally break grid alignment. Rotate elements (-3deg to 5deg)
- Fonts: Bold sans-serif. Mix sizes within sections for visual tension
- White space: Can be either very tight or exaggerated - never "just right"

## Animation & Interaction Rules

- Aggressive hover only: abrupt color collisions, border-thickness jumps, and harsh offsets
- Broken layout on interaction is encouraged: alignment can intentionally fail on hover/focus
- Zero polish: use transition-none or linear with near-zero duration; no smooth easing curves
- Focus states should be louder than default states (thicker borders, stronger shadows, rotation/shift)

## Color Palette

Primary:
- Pure Black: #000000 (borders, text, shadows)
- Pure White: #FFFFFF (backgrounds)
- Red: #FF0000 (primary accent, buttons)
- Blue: #0000FF (secondary accent, focus states)
- Yellow: #FFFF00 (section backgrounds, highlights)
- Magenta: #FF00FF (accent)
- Cyan: #00FFFF (accent)
- Green: #00FF00 (accent)

## Special Elements

- Ultra-thick borders on every element
- Hard offset shadows with no blur
- Rotated/tilted elements for visual disruption
- Dramatically mixed font sizes
- Asymmetric border widths
- Alternating high-saturation section backgrounds
```

---

## Colors

- **Primary**: `#000000`
- **Secondary**: `#FFFFFF`
- **Accent**: `#FF0000`, `#0000FF`, `#FFFF00`, `#FF00FF`, `#00FFFF`, `#00FF00`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-black`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[4px_4px_0_#000]`
- Medium: `shadow-[8px_8px_0_#000]`
- Large: `shadow-[12px_12px_0_#000]`
- Hover: `hover:shadow-[12px_12px_0_#000]`

### Interaction
- Transition: `transition-all duration-100`
- Hover Translate: `hover:-translate-x-1 hover:-translate-y-1`


- Active: `active:translate-x-[2px] active:translate-y-[2px] active:shadow-[2px_2px_0_#000]`
- Focus: `focus:shadow-[4px_4px_0_#0000FF]`

### Typography
- Heading: `font-black uppercase`
- Body: `font-bold text-sm`
- Mono: `font-mono font-bold`
- Hero size: `text-5xl md:text-7xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-5xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-6`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-sm`
- `rounded`
- `rounded-md`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-sm`
- `shadow`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `backdrop-blur`
- `backdrop-blur-sm`
- `backdrop-blur-md`
- `backdrop-blur-lg`

---

## Components

### Button

Anti-Design 风格按钮 - 极粗黑边、硬偏移阴影、高饱和色

```tsx
<button className="
  px-6 py-3
  bg-[#FF0000] text-white
  font-black text-xl uppercase
  border-4 border-black
  rounded-none
  shadow-[8px_8px_0_#000]
  hover:bg-[#0000FF] hover:text-[#FFFF00]
  hover:border-8 hover:shadow-[12px_12px_0_#000]
  hover:-translate-x-2 hover:rotate-3
  active:bg-[#FFFF00] active:text-black
  active:shadow-none active:translate-x-[8px] active:translate-y-[8px]
  transition-none
  cursor-help
">
  CLICK ME
</button>
```

### Card

Anti-Design 风格卡片 - 白底粗黑框硬偏移阴影

```tsx
<div className="
  bg-white
  border-4 border-black
  p-6
  rounded-none
  shadow-[8px_8px_0_#000]
  hover:bg-[#FFFF00]
  hover:border-8
  hover:shadow-[12px_12px_0_#000]
  hover:-translate-x-2 hover:-translate-y-2
  hover:rotate-1
  transition-none
">
  <h3 className="text-2xl font-black uppercase mb-2">CARD TITLE</h3>
  <p className="text-sm font-bold text-black/70">Raw brutalist content block</p>
</div>
```

### Input

Anti-Design 风格输入框 - 极粗黑边、蓝色聚焦态

```tsx
<input
  type="text"
  placeholder="TYPE HERE..."
  className="
    w-full px-4 py-3
    bg-white
    border-4 border-black
    rounded-none
    text-black font-black
    placeholder:text-gray-400
    focus:outline-none
    focus:bg-[#FFFF00]
    focus:border-8 focus:border-[#FF0000]
    focus:shadow-[16px_16px_0_#0000FF]
    focus:-translate-y-2 focus:rotate-1
    transition-none
  "
/>
```

---

## Component Recipes


### Button

Intentionally chaotic button breaking design rules

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, yellow

### Card

Mismatched chaotic card

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default

### Input

Deliberately ugly input

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Example Prompts


### Anti-Design Portfolio Page

Brutalist portfolio page with thick borders and clashing colors

```
Use Anti-Design style to create a portfolio page:
1. Yellow hero section with giant rotated black uppercase title
2. White cards with border-4 border-black and hard offset shadows
3. Each card has a different primary color accent strip
4. Mix font sizes dramatically - some text huge, some tiny
5. Rotate some elements slightly for visual chaos
6. No rounded corners anywhere - everything sharp
7. Footer: black background with white text and thick border
```

### Anti-Design Event Poster

Experimental event page with rotated text and raw typography

```
Use Anti-Design style to create an event poster page:
1. Alternating section backgrounds: yellow, red, blue, white
2. Giant uppercase titles with -rotate-2 to rotate-3
3. Deliberately misaligned text blocks
4. All borders 4-8px solid black
5. Hard offset shadows shadow-[8px_8px_0_#000]
6. Button row with each button a different primary color
7. Intentional visual conflict between adjacent sections
```

### Anti-Design Product Page

Rebellious product page that breaks every UI convention

```
Use Anti-Design style to create a product page:
1. Hero: yellow background, massive tilted product name
2. Feature cards with different accent color tops (red, blue, magenta, green)
3. Rules section on blue #0000FF background with white text
4. Component showcase with buttons, inputs, all thick black borders
5. Color palette section showing flat color blocks
6. No subtle anything - maximum visual impact
```

---

## Global CSS

```css
/* Anti-Design Global Styles */

:root {
  --anti-black: #000000;
  --anti-white: #FFFFFF;
  --anti-red: #FF0000;
  --anti-blue: #0000FF;
  --anti-yellow: #FFFF00;
  --anti-magenta: #FF00FF;
  --anti-cyan: #00FFFF;
  --anti-green: #00FF00;
}

@keyframes anti-shake {
  0%, 100% { transform: rotate(0deg); }
  25% { transform: rotate(-1deg); }
  75% { transform: rotate(1deg); }
}

@keyframes anti-blink {
  0%, 49% { opacity: 1; }
  50%, 100% { opacity: 0; }
}

@keyframes anti-marquee {
  0% { transform: translateX(100%); }
  100% { transform: translateX(-100%); }
}

/* Thick asymmetric borders */
.anti-border-asymmetric {
  border-right-width: 6px;
  border-bottom-width: 6px;
  border-left-width: 4px;
  border-top-width: 4px;
}
.anti-design-card {
  position: relative;
  overflow: hidden;
}

.anti-design-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.05), transparent);
  pointer-events: none;
}

.anti-design-card:hover::before {
  opacity: 1;
}

.anti-design-gradient {
  background: linear-gradient(135deg, #000000, #FF0000);
}

.anti-design-gradient-text {
  background: linear-gradient(135deg, #000000, #FF0000);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.anti-design-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(0, 0, 0, 0.08);
}

.anti-design-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.anti-design-animate-in {
  animation: anti-design-fade-in 0.5s ease-out both;
}
```
