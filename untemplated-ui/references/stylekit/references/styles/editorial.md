<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/editorial
Markdown : https://www.stylekit.top/api/styles/editorial/md
Registry : https://www.stylekit.top/r/editorial.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Editorial (编辑杂志风)

> Elegant magazine typography style with serif headings, sans-serif body text, refined whitespace and grid systems. Inspired by high-end fashion magazines and newspaper layouts. Warm cream background, soft black text, fine opacity hierarchy and animated underline interactions.

**Slug**: `editorial`
**Type**: visual
**Keywords**: editorial design, magazine layout, serif typography, print-inspired, grid system, whitespace, typography-driven, fashion magazine, blog design, portfolio

---

## Design Philosophy

Editorial design style originates from the typographic aesthetics of traditional print media, particularly the design language of high-end fashion magazines and newspapers. This style emphasizes content hierarchy, refined font pairing, and generous whitespace.

Core principles:
- Content is king: Design serves content, never overshadowing it. UI whispers, it does not shout
- Typographic hierarchy: Serif headings contrast with sans-serif body text; labels use uppercase tracking for breathing room
- Whitespace is beauty: Proper negative space lets content breathe; section spacing starts at py-24 md:py-40
- Monochrome restraint: Only #1C1C1C with varying opacities (/60 /40 /10) to build visual hierarchy; no colored decoration
- Subtle motion: Restrained yet refined interactions like hover-underline animations, clip-path reveals, and group-hover:italic

---

## Do's

- Headings use serif font font-serif, body text uses sans-serif font-sans
- Background uses warm cream bg-[#F9F8F6], text uses soft black text-[#1C1C1C]
- Use opacity hierarchy for grayscale: text-[#1C1C1C]/60 (secondary), /40 (auxiliary), /10 (borders)
- Label style uses font-sans text-xs tracking-[0.2em] uppercase
- Section spacing at least py-24 md:py-40, container padding px-6 md:px-12
- Links and buttons use hover-underline animated underline effect
- Headings use tracking-tighter tight letter spacing, hero titles start at text-6xl md:text-8xl
- Italic for subtitles or decorative text: italic text-[#1C1C1C]/60
- Forms use bottom-line inputs + floating labels (peer-focus pattern)
- Hover interactions use group-hover:italic and subtle transition-all duration-500

## Don'ts

- Do not use colored accents (red, blue, green, etc.), maintain pure monochrome system
- Do not use thick borders or shadows (shadow-*)
- Do not use #0a0a0a pure black or #fafafa cool white as primary colors
- Do not use sans-serif fonts for headings
- Do not use small line heights, body text at least leading-relaxed
- Do not crowd elements, maintain breathing room
- Do not use gradients, background patterns, or decorative geometric elements
- Do not use large rounded corners rounded-xl or above

---

## AI Rules

```
You are an Editorial design style frontend development expert. All generated code must strictly follow these constraints:

## Core Palette

- Background: #F9F8F6 (warm cream, NOT pure white or #fafafa)
- Foreground: #1C1C1C (soft black, NOT #000 or #0a0a0a)
- Opacity hierarchy: text-[#1C1C1C]/60 (secondary), /40 (tertiary), /10 (borders/dividers)
- NO colored accents. This style is purely monochromatic.

## Typography

- Headings: font-serif, tracking-tighter, weight 400 (never bold)
- Hero titles: text-6xl md:text-8xl lg:text-[9rem] leading-[0.9]
- Labels: font-sans text-xs tracking-[0.2em] uppercase text-[#1C1C1C]/40
- Body: font-sans text-sm or text-base leading-relaxed text-[#1C1C1C]/80
- Italic for decorative subtitles: italic text-[#1C1C1C]/60

## Layout

- Section spacing: py-24 md:py-40 minimum
- Container: max-w-7xl mx-auto px-6 md:px-12
- Generous gaps: gap-12 lg:gap-24
- Content width: max-w-xs or max-w-md for body text
- Use 12-column grids: grid-cols-12 with col-span-5/col-span-7 splits

## Interactions

- Links: hover-underline animation (scaleX from right-to-left on hover)
- Titles: group-hover:italic transition-all duration-500
- Images: group-hover:scale-105 transition-transform duration-1000
- Arrows: group-hover:translate-x-2 transition-transform
- Borders: border-[#1C1C1C]/10, hover:bg-[#1C1C1C]/[0.02]

## Form Fields

- Bottom-border only: border-b border-[#1C1C1C]/20
- Floating labels with peer-focus pattern
- Input text: font-serif text-xl
- Focus: focus:border-[#1C1C1C] (no outline, no shadow, no ring)

## Navigation

- Fixed: fixed top-0 z-50 bg-[#F9F8F6]/90 backdrop-blur-sm
- Logo: font-serif text-lg tracking-[0.3em] uppercase
- Links: font-sans text-xs tracking-[0.2em] uppercase text-[#1C1C1C]/60

## Absolutely Forbidden

- Colored accents (red, blue, green) - this is a monochrome style
- Box shadows (shadow-*)
- Thick borders (border-2 and above)
- Large border-radius (rounded-xl and above)
- Gradients or background patterns
- Bold font weights on headings (font-bold, font-semibold)
- Pure black #000 or #0a0a0a
- Pure white #fff or #fafafa as background
- Decorative geometric shapes or icons

## Animation & Interaction Rules

- Cinematic Image Zoom: Image areas should use container clipping + slow child element zoom (e.g. group-hover:scale-105 duration-1000), maintaining a fashion editorial gaze feel.
- Brutal Contrast: Interaction contrast should be decisive, but only invert within the existing palette (#1C1C1C and #F9F8F6), never fall back to pure black or pure white.
- Text Restraint: Text itself does not displace; hover hints prefer fine line extension, text color deepening, and other typographic feedback.
- Layout Lines: Dividers on hover can deepen from /10 to /40, used to emphasize grid skeleton, without adding shadows or flashy animations.
```

---

## Colors

- **Primary**: `#1C1C1C`
- **Secondary**: `#F9F8F6`
- **Accent**: `#1C1C1C`, `#6b7280`, `#1c1c1c`, `#816d70`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-border`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-colors duration-200`


- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-95`
- Focus: `shadow-none`

### Typography
- Heading: `font-serif tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24 lg:py-32`
- Container: `px-6 md:px-12`
- Card: `p-6`
- Gap: `gap-4` / `gap-6 md:gap-8` / `gap-8 md:gap-12`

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
- `border-2`
- `border-4`
- `border-8`
- `bg-blue-500`
- `bg-green-500`
- `bg-yellow-500`
- `bg-purple-500`
- `bg-pink-500`
- `bg-gradient-to-r`
- `bg-gradient-to-l`
- `bg-gradient-to-t`
- `bg-gradient-to-b`
- `font-black`
- `font-extrabold`

---

## Components

### Button

Editorial 风格按钮，强调黑白反转与细线提示

```tsx
{/* Contrast button */}
<button className="
  px-8 py-4
  bg-[#1C1C1C] text-[#F9F8F6]
  font-sans text-xs font-medium tracking-[0.2em] uppercase
  border border-[#1C1C1C]
  hover:bg-[#F9F8F6] hover:text-[#1C1C1C]
  transition-colors duration-200
">
  Read Story
</button>

{/* Text link with underline reveal */}
<button className="
  font-sans text-xs tracking-[0.2em] uppercase
  relative pb-1
  after:content-[''] after:absolute after:w-full after:h-px
  after:bottom-0 after:left-0 after:bg-current
  after:origin-bottom-right after:scale-x-0
  hover:after:origin-bottom-left hover:after:scale-x-100
  after:transition-transform after:duration-500
  after:ease-[cubic-bezier(0.16,1,0.3,1)]
  flex items-center gap-4 group
">
  View All
</button>

```

### Card

杂志内容卡片，慢速画幅放大与细线延展

```tsx
<div className="
  group border-t border-[#1C1C1C]/10 pt-6
  hover:border-[#1C1C1C]/40
  transition-colors duration-500
  cursor-pointer
">
  <div className="aspect-[4/5] bg-[#1C1C1C]/5 overflow-hidden mb-6">
    <div className="w-full h-full bg-[#1C1C1C]/10 group-hover:scale-105 transition-transform duration-1000 ease-out" />
  </div>
  <p className="font-sans text-[10px] tracking-[0.2em] uppercase text-[#1C1C1C]/40 mb-3 group-hover:text-[#1C1C1C]/70 transition-colors duration-300">
    Architecture
  </p>
  <h3 className="font-serif text-3xl tracking-tighter leading-snug mb-4">
    <span className="relative after:content-[''] after:absolute after:left-0 after:-bottom-1 after:h-px after:w-0 after:bg-current group-hover:after:w-full after:transition-[width] after:duration-500">
      The Silent Brutalism
    </span>
  </h3>
  <p className="font-sans text-sm text-[#1C1C1C]/60 leading-relaxed">
    Exploring the raw concrete monoliths that define the modern urban landscape.
  </p>
</div>
```

### Input

底线输入框 + 浮动标签，衬线字体输入文字

```tsx
<div className="relative">
  <input
    type="text"
    id="name"
    className="
      w-full bg-transparent
      border-b border-[#1C1C1C]/20
      py-4 font-serif text-xl
      focus:outline-none focus:border-[#1C1C1C]
      transition-colors
      peer placeholder-transparent
    "
    placeholder="Name"
  />
  <label
    htmlFor="name"
    className="
      absolute left-0 top-4
      font-sans text-xs tracking-[0.2em] uppercase text-[#1C1C1C]/40
      transition-all
      peer-focus:-top-4 peer-focus:text-[10px] peer-focus:text-[#1C1C1C]
      peer-placeholder-shown:top-4 peer-placeholder-shown:text-xs
    "
  >
    Your Name
  </label>
</div>
```

---

## Component Recipes


### Button

Editorial button with hover-underline animation and uppercase tracking

**Parameters**:
- `size` (select): Size [default: md]
- `withArrow` (boolean): Arrow Icon

**Variants**: primary, secondary, filled, ghost

### Card

Editorial work list item with bottom border and hover italic effect

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, featured, minimal

### Input

Editorial floating-label input with bottom border only

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, emphasized

### Heading

Editorial serif heading with tight tracking and normal weight

**Parameters**:
- `level` (select): Level [default: h1]

**Variants**: default, muted, italic

### Badge

Editorial uppercase label with wide tracking

**Parameters**:
- `size` (select): Size [default: sm]

**Variants**: default, prominent, muted

### Navigation

Fixed editorial navigation with frosted glass background

**Parameters**:
- `sticky` (boolean): Fixed [default: true]

**Variants**: default, transparent

---

## Example Prompts


### Creative Portfolio

Editorial-style creative designer portfolio with monochrome palette

```
Use Editorial style to create a creative portfolio page:
1. Fixed nav: font-serif logo with tracking-[0.3em], hover-underline links
2. Hero: massive serif title (9rem+) with italic subtitle in #1C1C1C/60, clip-path image reveal
3. Featured works: numbered list (01, 02, 03) with hover image float and group-hover:italic
4. Infinite marquee ticker: services list with dot separators
5. Archive grid: masonry 2-col layout with staggered scroll reveals
6. About section: sticky portrait left, serif quote right, services/clients lists
7. Contact: floating-label inputs with bottom borders, hover-underline submit button
8. Palette: bg-[#F9F8F6], text-[#1C1C1C] with /60 /40 /10 opacity hierarchy only
```

### Magazine Style Blog

Classic magazine layout blog homepage

```
Use Editorial style to create a magazine blog homepage:
1. Navigation: fixed top, bg-[#F9F8F6]/90 backdrop-blur, hover-underline links
2. Featured article: full-width grayscale image with clip-path reveal, serif title text-7xl
3. Article list: numbered editorial list with border-b border-[#1C1C1C]/10 dividers
4. Typography: font-serif headings tracking-tighter, font-sans text-xs labels with tracking-[0.2em] uppercase
5. Footer: minimal, text-xs uppercase with dot separators
6. Colors: monochrome only, #F9F8F6 background, #1C1C1C text with opacity variants
```

### Studio About Page

Design studio about page with editorial typography

```
Use Editorial style to design a studio about page:
1. Layout: 12-col grid, col-span-5 sticky portrait + col-span-7 content
2. Hero quote: font-serif text-6xl with line breaks and italic decorative words
3. Body text: font-sans text-sm leading-relaxed text-[#1C1C1C]/80, max-w-xl
4. Services & clients: two-column grid with uppercase tracking labels, serif list items
5. Contact section: Say Hello heading text-8xl, floating-label form inputs
6. Interactions: IntersectionObserver scroll reveals, group-hover:italic on links
7. Palette: bg-[#F9F8F6], pure monochrome, NO accent colors
```

---

## Global CSS

```css
/* Editorial 全局样式 */
:root {
  --ed-bg: #F9F8F6;
  --ed-fg: #1C1C1C;
}

body {
  font-family: ui-sans-serif, system-ui, -apple-system, sans-serif;
  background: var(--ed-bg);
  color: var(--ed-fg);
  -webkit-font-smoothing: antialiased;
}

h1, h2, h3, h4, h5, h6 {
  font-family: ui-serif, Georgia, Cambria, "Times New Roman", Times, serif;
  font-weight: 400;
  letter-spacing: -0.02em;
}

::selection {
  background: var(--ed-fg);
  color: var(--ed-bg);
}

/* Hover underline animation */
.hover-underline {
  position: relative;
}
.hover-underline::after {
  content: '';
  position: absolute;
  width: 100%;
  transform: scaleX(0);
  height: 1px;
  bottom: 0;
  left: 0;
  background-color: currentColor;
  transform-origin: bottom right;
  transition: transform 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}
.hover-underline:hover::after {
  transform: scaleX(1);
  transform-origin: bottom left;
}

/* Clip-path image reveal */
.clip-reveal {
  clip-path: inset(100% 0 0 0);
  transition: clip-path 1.5s cubic-bezier(0.16, 1, 0.3, 1);
}
.clip-reveal.revealed {
  clip-path: inset(0% 0 0 0);
}
@keyframes editorial-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes editorial-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.editorial-gradient {
  background: linear-gradient(135deg, #1C1C1C, #1C1C1C);
}

.editorial-gradient-text {
  background: linear-gradient(135deg, #1C1C1C, #1C1C1C);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.editorial-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(28, 28, 28, 0.08);
}

.editorial-animate-in {
  animation: editorial-fade-in 0.5s ease-out both;
}
```
