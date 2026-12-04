<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/gothic
Markdown : https://www.stylekit.top/api/styles/gothic/md
Registry : https://www.stylekit.top/r/gothic.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Gothic (哥特式风)

> Medieval Gothic architectural aesthetics -- pointed arches, rose windows, manuscript decorations, and cathedral atmosphere. Deep purple and blood red palette with gold ornamental lines, filled with dark and solemn mystery.

**Slug**: `gothic`
**Type**: visual
**Keywords**: gothic design, gothic aesthetic, medieval, blackletter font, gothic architecture, illuminated manuscript, ornamental border, rose window, dark moody palette, dark romanticism

---

## Design Philosophy

Gothic design draws inspiration from late medieval cathedral architecture and manuscript illumination art, emphasizing vertical lines, pointed arch structures, and intricate decorative patterns.

Core principles:
- Cathedral aesthetics: The structural beauty of pointed arches, flying buttresses, and rose windows
- Dark solemnity: Deep tones create a mysterious and solemn atmosphere
- Gold accents: Gold ornamental lines and details highlight a sense of luxury
- Manuscript style: Elaborate decorative borders and calligraphic lettering

---

## Do's

- Use deep purple, blood red, and black as primary colors
- Add gold ornamental lines and borders
- Use serif fonts to convey classical feel
- Create a dark, mysterious atmosphere
- Use pointed arch shapes and Gothic patterns
- Add intricate decorative patterns
- Interactions focus on slow light-and-shadow enhancement, maintaining solemn gravitas

## Don'ts

- Do not use bright cheerful colors
- Do not use round cute elements
- Do not use modern sans-serif fonts for main headings
- Do not use overly minimalist design
- Do not use rapid jitter, elastic bounce, or other frivolous animations

---

## AI Rules

```
You are a Gothic design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Bright white backgrounds
- Cheerful, cute design elements
- Sans-serif fonts for main headings
- Large rounded corners

## Must Follow

- Deep purple, blood red, black palette bg-[#2d1b4e], bg-[#8b1a1a], bg-[#0a0a0a]
- Gold decorations text-[#c9a227], border-[#c9a227]
- Serif fonts font-serif
- Dark backgrounds bg-[#0a0a0a]
- Intricate border decorations

## Color Palette

Primary:
- Deep Purple: #2d1b4e
- Blood Red: #8b1a1a
- Pure Black: #0a0a0a
- Gold: #c9a227

## Special Elements

- Pointed arch shapes
- Gold ornamental lines
- Intricate borders
- Rose window patterns

## Animation & Interaction Rules

- Cathedral Weight: No frivolous bouncing or rapid displacement; interactions should focus on slow changes in light, shadow, and color gradation.
- Divine Illumination: Gold borders and text slowly intensify their glow on hover, simulating candlelight and divine halos.
- Stone Mechanism: `:active` enhances press resistance through deep inner shadows rather than conventional scale feedback.
- Eternal Slowness: Animations should use `duration-500` to `duration-700` with `ease-in-out`, maintaining solemn gravitas.
```

---

## Colors

- **Primary**: `#2d1b4e`
- **Secondary**: `#8b1a1a`
- **Accent**: `#c9a227`, `#0a0a0a`, `#4a2d6e`, `#4bc542`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#c9a227]/40`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[0_2px_8px_rgba(10,10,10,0.6)]`
- Medium: `shadow-[0_4px_16px_rgba(10,10,10,0.7)]`
- Large: `shadow-[0_8px_30px_rgba(10,10,10,0.8)]`
- Hover: `hover:shadow-[0_6px_24px_rgba(201,162,39,0.4)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-[1.02]`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_16px_rgba(201,162,39,0.3)]`

### Typography
- Heading: `font-serif tracking-wider uppercase`
- Body: `font-serif`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-full`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `text-pink-`
- `text-green-`
- `text-blue-`
- `bg-pink-`
- `bg-green-`
- `bg-blue-`
- `shadow-[0_0_`

---

## Components

### Button

哥特式风格按钮

```tsx
<button className="
  px-10 py-4
  bg-[#0a0a0a]
  border border-[#c9a227]/40
  text-[#c9a227] font-serif uppercase tracking-[0.2em]
  shadow-[0_4px_20px_rgba(10,10,10,0.9),inset_0_0_0_1px_rgba(201,162,39,0.1)]
  hover:bg-[#2d1b4e]/30
  hover:border-[#c9a227]
  hover:text-[#dfc266]
  hover:shadow-[0_0_30px_rgba(201,162,39,0.2),inset_0_0_10px_rgba(201,162,39,0.1)]
  active:bg-[#000000]
  active:shadow-[inset_0_10px_20px_rgba(0,0,0,0.9)]
  transition-all duration-700 ease-in-out
">
  Enter Sanctum
</button>
```

### Card

哥特式风格卡片

```tsx
<div className="group relative p-10
  bg-gradient-to-b from-[#111111] to-[#0a0a0a]
  border border-[#c9a227]/20
  shadow-[0_10px_40px_rgba(0,0,0,0.9)]
  hover:border-[#c9a227]/60
  hover:shadow-[0_0_40px_rgba(45,27,78,0.6)]
  transition-all duration-700 ease-in-out
  overflow-hidden
">
  <div className="absolute top-0 left-0 w-8 h-8 border-t border-l border-[#c9a227]/10 group-hover:border-[#c9a227]/80 transition-colors duration-700" />
  <div className="absolute top-0 right-0 w-8 h-8 border-t border-r border-[#c9a227]/10 group-hover:border-[#c9a227]/80 transition-colors duration-700" />

  <h3 className="text-3xl font-serif text-[#c9a227]/80 mb-4 tracking-widest uppercase group-hover:text-[#dfc266] group-hover:drop-shadow-[0_0_8px_rgba(201,162,39,0.4)] transition-all duration-700">
    CATHEDRAL
  </h3>
  <div className="w-12 h-px bg-[#8b1a1a]/50 mb-6 group-hover:w-full group-hover:bg-[#8b1a1a] transition-all duration-1000 ease-in-out" />
  <p className="text-[#c9a227]/50 font-serif leading-relaxed group-hover:text-[#c9a227]/80 transition-colors duration-700">
    In the shadow of the spire, where crimson light bleeds through rose windows onto the cold marble floor.
  </p>
</div>
```

### Input

哥特式风格输入框

```tsx
<input
  type="text"
  placeholder="Inscribe here..."
  className="
    w-full px-6 py-4
    bg-[#0a0a0a]/80
    border-2 border-[#c9a227]/30
    text-[#c9a227] placeholder-[#c9a227]/30
    font-serif
    focus:border-[#c9a227]
    focus:shadow-[0_0_16px_rgba(201,162,39,0.3)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Gothic button with ornate borders, deep purple tones and cathedral-inspired aesthetic

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Dark gothic card with ornate borders and cathedral-window aesthetic

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, blood, gold

### Input

Gothic-styled input with ornate border and dark surface

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, blood

### Stone Panel

Medieval stone-textured panel with carved edge effect

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, dark

### Shield Badge

Heraldic shield-shaped badge for status or labels

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: purple, blood, gold

### Wax Seal

Circular wax seal decoration with embossed effect

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

### Tracery Divider

Gothic tracery-inspired decorative divider

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### Illuminated Initial

Medieval illuminated manuscript style decorative initial letter

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: gold, blood

### Parchment Card

Card styled to look like aged parchment with burnt edges

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, aged

---

## Example Prompts


### Medieval Library Page

Gothic-style library catalog

```
用 Gothic 风格创建一个中世纪图书馆页面，要求：
1. 背景：深色渐变
2. 标题：金色衬线字体
3. 卡片：深色背景配金色边框
4. 添加尖拱形装饰元素
5. 整体庄严神秘感
```

### SaaS Landing Page

Generate a SaaS product landing page in Gothic style

```
Create a SaaS landing page using Gothic style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Gothic style

```
Create a portfolio showcase page using Gothic style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Gothic 全局样式 */

:root {
  --gothic-purple: #2d1b4e;
  --gothic-blood: #8b1a1a;
  --gothic-black: #0a0a0a;
  --gothic-gold: #c9a227;
}

/* 金色发光 */
.gothic-glow {
  text-shadow:
    0 0 10px var(--gothic-gold),
    0 0 20px rgba(201, 162, 39, 0.3);
}

/* 尖拱装饰 */
.gothic-arch {
  clip-path: polygon(0 100%, 0 20%, 50% 0, 100% 20%, 100% 100%);
}

/* 装饰边框 */
.gothic-border {
  border: 2px solid rgba(201, 162, 39, 0.4);
  box-shadow: inset 0 0 20px rgba(10, 10, 10, 0.8);
}

/* 玫瑰窗装饰 */
.gothic-rose-window {
  background: radial-gradient(
    circle,
    var(--gothic-purple) 20%,
    var(--gothic-blood) 40%,
    var(--gothic-black) 60%
  );
}
@keyframes gothic-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes gothic-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.gothic-card {
  position: relative;
  overflow: hidden;
}

.gothic-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(45, 27, 78, 0.05), transparent);
  pointer-events: none;
}

.gothic-card:hover::before {
  opacity: 1;
}

.gothic-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(45, 27, 78, 0.08);
}

.gothic-animate-in {
  animation: gothic-fade-in 0.5s ease-out both;
}
```
