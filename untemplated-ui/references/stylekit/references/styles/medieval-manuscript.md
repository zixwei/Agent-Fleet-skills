<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/medieval-manuscript
Markdown : https://www.stylekit.top/api/styles/medieval-manuscript/md
Registry : https://www.stylekit.top/r/medieval-manuscript.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Medieval Manuscript (中世纪手抄本)

> Medieval illuminated manuscript style with ornate drop-cap initials, parchment textures, gold and deep-red decorative borders. Gothic blackletter combined with illustrative elements.

**Slug**: `medieval-manuscript`
**Type**: visual
**Keywords**: medieval manuscript, illuminated manuscript, blackletter, gothic typography, drop cap, parchment texture, gold leaf, ornate borders, calligraphy, vellum, medieval web design

---

## Design Philosophy

The Medieval Illuminated Manuscript represents the pinnacle of Western book art, born in the scriptoria of monasteries. Every page is a union of faith and aesthetics -- gold-leaf decorated initials, intricate vine-scroll patterns, deep red and deep green mineral pigments, and the warm texture unique to parchment.

In digital design, the manuscript style recreates the solemnity and refinement of that era: parchment color #f0e6d0 as the base, simulating the warm tones of animal hide; deep red #8b1a1a for headings and decorations, symbolizing cinnabar among mineral pigments; gold #c9a74e for borders, dividers, and important decorations, echoing the gilding craft.

Core concepts:
- Gilded decoration: Gold borders and dividers simulate the gold-leaf application effect, with key elements highlighted in gold
- Ornate drop caps: Enlarged first letters of headings (text-6xl and above), using serif fonts to simulate the Gothic blackletter effect
- Parchment texture: bg-[#f0e6d0] base color with subtle radial-gradient to simulate the color variation of parchment
- Decorative borders: Double-line borders (border-double), corner decorations, and vine-scroll pattern suggestions

Manuscript style suits historical museum websites, classical literature projects, medieval-themed game interfaces, wine and artisan brands, and other scenarios requiring a classical, solemn atmosphere.

Font choice is crucial: serif fonts (font-serif) throughout, headings in bold uppercase to simulate the visual weight of Gothic blackletter, body text in regular weight to ensure readability.

---

## Do's

- Use parchment color bg-[#f0e6d0] as the main background base
- Use gold border-[#c9a74e] and text-[#c9a74e] for decorations and highlights
- Use deep red text-[#8b1a1a] for headings and important text
- Use border-double border-4 or border-[3px] to simulate manuscript double-line borders
- Heading first letters use text-5xl or larger for drop cap effect
- Use serif fonts font-serif throughout for classical consistency
- Use dark brown #3d2b1f for body text and secondary border color
- Add corner decoration hints: pseudo-elements or small icons simulating vine-scroll patterns
- Button :active shifts to lower-right: active:translate-x-[3px] active:translate-y-[3px] active:shadow-[1px_1px_0px_#3d2b1f] (Wax Seal Impact -- wax seal press feel)
- Gold borders slowly brighten on hover: hover:border-[#dfbf66] transition-all duration-700 ease-in-out (Gold Leaf Shimmer -- candlelight reflecting on gold leaf)
- Cards use group class; corner decorations group-hover:opacity-100, drop cap group-hover:drop-shadow-[0_0_8px_rgba(201,167,78,0.6)] gold leaf emergence
- Button hover: hover:shadow-[5px_5px_0px_#3d2b1f] (shadow deepens, press preview)

## Don'ts

- Do not use sans-serif fonts font-sans as the primary font
- Do not use modern gradients (bg-gradient-to-r with modern neon/tech colors)
- Do not use neon, fluorescent, or high-saturation modern colors
- Do not use frosted glass effects (backdrop-blur)
- Do not use pure black bg-black or pure white bg-white backgrounds
- Do not use rounded corners rounded-xl or larger modern rounded corners
- Do not use tech or futuristic design elements
- Do not use hover:-translate-y-* on buttons (parchment is laid flat, no floating feel)
- Do not omit active:translate-x-[3px] active:translate-y-[3px] on buttons (Wax Seal Impact is a core interaction feature)
- Do not use animation duration < 300ms (the solemnity of manuscripts requires slow, composed transitions)

---

## AI Rules

```
You are a Medieval Manuscript design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Sans-serif fonts (font-sans) as primary font
- Modern gradients (bg-gradient-to-r with modern neon/tech colors)
- Neon, fluorescent, or high-saturation modern colors
- Backdrop blur effects (backdrop-blur)
- Pure black bg-black or pure white bg-white backgrounds
- Large rounded corners (rounded-xl, rounded-2xl, rounded-full)
- Futuristic or tech-style design elements

## Must Follow

- Parchment background bg-[#f0e6d0] as base
- Deep red #8b1a1a for headings and important text
- Gold #c9a74e for borders, decorations, and highlights
- Dark brown #3d2b1f for body text and secondary borders
- Serif fonts font-serif throughout
- Double-line borders border-double border-4 for ornate frames
- Corner decorations on cards and containers
- Drop cap effect on hero titles (first letter enlarged)

## Color Palette

Primary:
- Deep Red: #8b1a1a
- Parchment: #f0e6d0
- Gold Leaf: #c9a74e
- Monastery Green: #2d4a2d
- Dark Brown: #3d2b1f

## Unique Elements (Medieval Manuscript-Only)

1. Drop cap: first letter of headings enlarged (text-5xl+) in gold #c9a74e
2. Double-line borders: border-double border-4 border-[#c9a74e] for ornate framing
3. Corner flourishes: small border-t/l/r/b decorations at card corners
4. Parchment texture: radial-gradient overlays simulating skin variation
5. Gold dividers: border-t-2 border-[#c9a74e] horizontal separators

## Animation & Interaction Rules

- Parchment Stillness: No light floating or elastic scaling; maintain solemn stillness on the parchment plane.
- Wax Seal Impact: Active feedback uses hard shadow + lower-right displacement, simulating a wax seal press.
- Gold Leaf Shimmer: Gold borders and drop caps slowly brighten on hover, recommend duration-700 ease-in-out.
- Ink Saturation: Red-brown text and decorative lines should deepen progressively, avoiding abrupt jumps.
```

---

## Colors

- **Primary**: `#8b1a1a`
- **Secondary**: `#f0e6d0`
- **Accent**: `#c9a74e`, `#2d4a2d`, `#3d2b1f`, `#6bc15e`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-[#c9a74e]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[1px_1px_0px_#3d2b1f]`
- Medium: `shadow-[2px_2px_0px_#3d2b1f]`
- Large: `shadow-[3px_3px_0px_#3d2b1f]`
- Hover: `hover:shadow-[1px_1px_0px_#3d2b1f]`

### Interaction
- Transition: `transition-all duration-300`
- Hover Translate: `hover:translate-x-[1px] hover:translate-y-[1px]`


- Active: `active:translate-x-[2px] active:translate-y-[2px] active:shadow-none`
- Focus: `focus:shadow-[0_0_8px_rgba(201,167,78,0.2)]`

### Typography
- Heading: `font-serif font-bold uppercase tracking-wider`
- Body: `font-serif leading-relaxed`
- Mono: `font-serif text-xs italic tracking-wider`
- Hero size: `text-6xl md:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-14 md:py-24 lg:py-32`
- Container: `px-6 md:px-12 lg:px-16`
- Card: `p-6 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `font-sans`
- `bg-black`
- `bg-white`
- `backdrop-blur`
- `backdrop-blur-sm`
- `backdrop-blur-md`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `text-[#ff00ff]`
- `text-[#00ffff]`
- `bg-[#ff00ff]`
- `bg-[#00ffff]`

---

## Components

### Button

手抄本风格按钮，火漆压印式点击与金箔提亮反馈

```tsx
<button className="
  px-10 py-4
  bg-[#8b1a1a]
  text-[#f0e6d0] font-serif uppercase tracking-[0.2em] font-bold
  border-4 border-double border-[#c9a74e]
  shadow-[4px_4px_0px_#3d2b1f]
  hover:bg-[#721515]
  hover:shadow-[5px_5px_0px_#3d2b1f]
  hover:border-[#dfbf66]
  active:translate-x-[3px] active:translate-y-[3px]
  active:shadow-[1px_1px_0px_#3d2b1f]
  transition-all duration-300
">
  Proceed
</button>
```

### Card

手抄本风格卡片，强调金箔浮现与羊皮纸平面庄重感

```tsx
<div className="
  group p-10
  bg-[#f0e6d0]
  border-4 border-double border-[#3d2b1f]
  shadow-[6px_6px_0px_rgba(61,43,31,0.8)]
  hover:border-[#8b1a1a]
  transition-all duration-700 ease-in-out
  relative overflow-hidden
">
  <div className="absolute top-2 left-2 text-[#8b1a1a] opacity-60 group-hover:opacity-100 transition-opacity duration-500 font-serif">+</div>
  <div className="absolute top-2 right-2 text-[#8b1a1a] opacity-60 group-hover:opacity-100 transition-opacity duration-500 font-serif">+</div>
  <div className="absolute bottom-2 left-2 text-[#8b1a1a] opacity-60 group-hover:opacity-100 transition-opacity duration-500 font-serif">+</div>
  <div className="absolute bottom-2 right-2 text-[#8b1a1a] opacity-60 group-hover:opacity-100 transition-opacity duration-500 font-serif">+</div>

  <h3 className="text-3xl font-serif font-bold text-[#3d2b1f] mb-4 tracking-wide uppercase leading-none group-hover:text-[#8b1a1a] transition-colors duration-700">
    <span className="text-6xl text-[#c9a74e] mr-2 float-left leading-[0.8] drop-shadow-sm group-hover:drop-shadow-[0_0_8px_rgba(201,167,78,0.6)] transition-all duration-700">
      I
    </span>
    lluminated
  </h3>
  <p className="text-[#3d2b1f] font-serif text-lg leading-relaxed pt-2">
    Written by the hand of the faithful scribe, where every stroke carries weight.
  </p>
</div>
```

### Input

手抄本风格输入框，羊皮纸底色、金色聚焦边框和衬线字体占位

```tsx
<div>
  <label className="block text-sm font-serif font-bold text-[#8b1a1a] uppercase tracking-wider mb-2">
    Inscription
  </label>
  <input
    type="text"
    placeholder="Scribe thy words..."
    className="
      w-full px-6 py-4
      bg-[#f0e6d0]/80
      border-2 border-[#3d2b1f]/30
      rounded-sm
      text-[#3d2b1f] placeholder-[#3d2b1f]/30
      font-serif
      focus:border-[#c9a74e]
      focus:shadow-[0_0_8px_rgba(201,167,78,0.2)]
      focus:outline-none
      transition-all duration-300
    "
  />
</div>
```

---

## Component Recipes


### Button

Parchment-styled button with serif fonts, gold accents, and ornate border treatment

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, gold

### Card

Parchment card with gold-leafed borders and manuscript-style ornamentation

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, illuminated, crimson

### Input

Parchment-styled input with serif font, gold-accented focus, and manuscript feel

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, gilded

---

## Example Prompts


### Medieval Manuscript Reading Page

Classical reading page with illuminated drop caps, gold ornate borders, corner flourishes, and parchment texture

```
Use Medieval Manuscript style to create a reading page:
1. Background: parchment #f0e6d0 with subtle radial-gradient texture overlay
2. Gold double-line border frame around the content area
3. Hero: drop cap first letter (text-8xl gold), deep red title, italic subtitle
4. Cards: parchment bg, gold double borders, corner flourish decorations
5. Buttons: deep red bg, gold double border, serif uppercase text
6. Typography: font-serif throughout, justified text, relaxed line-height
7. Dividers: gold border-t-2 separators between sections
```

### SaaS Landing Page

Generate a SaaS product landing page in Medieval Manuscript style

```
Create a SaaS landing page using Medieval Manuscript style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Medieval Manuscript style

```
Create a portfolio showcase page using Medieval Manuscript style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Medieval Manuscript Global Styles */

:root {
  --ms-red: #8b1a1a;
  --ms-parchment: #f0e6d0;
  --ms-gold: #c9a74e;
  --ms-green: #2d4a2d;
  --ms-brown: #3d2b1f;
}

/* Drop cap - illuminated first letter */
.ms-drop-cap::first-letter {
  float: left;
  font-size: 4em;
  line-height: 0.8;
  padding-right: 8px;
  color: var(--ms-gold);
  font-weight: bold;
}

/* Gold leaf shimmer */
.ms-gold-leaf {
  color: var(--ms-gold);
  text-shadow: 1px 1px 2px rgba(201, 167, 78, 0.4);
}

/* Decorative double-line border */
.ms-ornate-border {
  border: 4px double var(--ms-gold);
  position: relative;
}
.ms-ornate-border::before {
  content: "";
  position: absolute;
  inset: 4px;
  border: 1px solid rgba(201, 167, 78, 0.3);
  pointer-events: none;
}

/* Corner flourish */
.ms-corner-flourish {
  position: relative;
}
.ms-corner-flourish::before,
.ms-corner-flourish::after {
  content: "";
  position: absolute;
  width: 16px;
  height: 16px;
  border-color: var(--ms-gold);
  opacity: 0.6;
}
.ms-corner-flourish::before {
  top: 4px;
  left: 4px;
  border-top: 2px solid;
  border-left: 2px solid;
}
.ms-corner-flourish::after {
  bottom: 4px;
  right: 4px;
  border-bottom: 2px solid;
  border-right: 2px solid;
}

/* Parchment texture */
.ms-parchment {
  background-color: var(--ms-parchment);
  background-image:
    radial-gradient(circle at 30% 40%, rgba(61, 43, 31, 0.03) 0%, transparent 50%),
    radial-gradient(circle at 70% 60%, rgba(139, 26, 26, 0.02) 0%, transparent 40%);
}

/* Manuscript column text */
.ms-column-text {
  font-family: Georgia, 'Times New Roman', serif;
  line-height: 1.8;
  text-align: justify;
  hyphens: auto;
}
```
