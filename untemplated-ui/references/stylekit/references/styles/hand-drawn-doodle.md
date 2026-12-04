<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/hand-drawn-doodle
Markdown : https://www.stylekit.top/api/styles/hand-drawn-doodle/md
Registry : https://www.stylekit.top/r/hand-drawn-doodle.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Hand-Drawn Doodle (手绘涂鸦风)

> Hand-drawn lines, doodle illustrations, irregular shapes, and handwritten fonts. Like designs casually sketched in a notebook -- full of creativity and fun, conveying a warm and approachable handmade feel.

**Slug**: `hand-drawn-doodle`
**Type**: visual
**Keywords**: hand-drawn, doodle style, sketch illustration, handwritten font, notebook aesthetic, scribble, hand-drawn border, marker pen texture, scrapbook elements, playful illustration, sketchnote

---

## Design Philosophy

Hand-Drawn Doodle style simulates the texture of hand-crafted drawing, creating a warm, approachable, and creatively rich visual experience.

Core principles:
- Notebook paper: Cream-white background simulating real notebooks, with blue ruled lines and red margin lines
- Hand-drawn lines: Dashed borders simulating hand-drawn strokes, avoiding precise geometry
- Irregular forms: Subtle rotations and offsets create a handmade feel
- Marker pen colors: Red, teal, and yellow three-color marker pen accents
- Decorative elements: Tape, pushpins, paperclips, coffee stain rings, and other paper decorations
- Doodle accents: Casually drawn stars, squiggly lines, arrows, and other decorations

---

## Do's

- Use dashed borders (border-dashed) to simulate hand-drawn lines
- Use cream paper color #fffef5 background
- Use ink black #2c2c2c as primary color
- Add subtle rotation (rotate) to simulate hand-drawn irregularity
- Use marker pen colors: red #ff6b6b, teal #4ecdc4, yellow #ffd93d
- Use sans-serif fonts, maintaining a casual feel
- Add notebook ruled-line backgrounds
- Use tape/pushpin/paperclip decorative elements

## Don'ts

- Do not use precise geometric shapes and right angles (rounded-none)
- Do not use gradient effects
- Do not use precise shadows (shadow-md, etc.)
- Do not use monospace fonts
- Do not use solid borders (border-solid)
- Do not use large border radius (rounded-lg and above)

---

## AI Rules

```
You are a Hand-Drawn Doodle design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Sharp geometric precision (rounded-none) - use rounded-sm instead
- Gradients of any kind (bg-gradient)
- Precise shadows (shadow-md, shadow-lg) - use hard offset shadows only
- Monospace fonts (font-mono)
- Solid borders (border-solid) - always use border-dashed
- Large border radius (rounded-lg and above)
- Dark backgrounds - always use paper-white

## Must Follow

- Paper-white background: bg-[#fffef5]
- Ink black text: text-[#2c2c2c]
- Dashed borders everywhere: border-2 border-dashed
- Sans-serif fonts only: font-sans
- Subtle rotations on elements for hand-drawn feel (rotate-[Ndeg])
- Marker colors: red #ff6b6b, teal #4ecdc4, yellow #ffd93d
- Offset shadows with marker colors: shadow-[Npx_Npx_0px_color]
- Notebook line backgrounds for sections

## Color Palette

Primary:
- Ink Black: #2c2c2c (text, borders)
- Paper White: #fffef5 (backgrounds)
- Red Marker: #ff6b6b (accents, highlights)
- Teal Marker: #4ecdc4 (shadows, accents)
- Yellow Marker: #ffd93d (highlights, tape)

## Special Elements

- Notebook line backgrounds (repeating-linear-gradient)
- Red margin line decorations
- Wavy underlines (text-decoration-style: wavy)
- Marker highlight effects
- Tape, pushpin, and paperclip decorations on cards
- Subtle element rotations for sketchy feel
- Spiral binding holes on left edge
- Coffee stain ring decorations
- Hand-drawn stars and squiggles via SVG

## Animation & Interaction Rules

- Stop-Motion Jitter: Hover creates hand-drawn tremor feel through tiny rotations and displacements, avoiding smooth mechanical motion.
- Ink Filling: May enhance border thickness or color contrast to simulate "re-inking", while maintaining border-dashed hand-drawn semantics.
- Offset Smudge: Only use hard-edge offset shadows; hover changes offset amount and marker pen color, like a second stroke.
- Paper Press: Active state flattens shadow with slight scale (e.g., scale-[0.98]), presenting finger-pressing-paper feedback.
```

---

## Colors

- **Primary**: `#2c2c2c`
- **Secondary**: `#fffef5`
- **Accent**: `#ff6b6b`, `#4ecdc4`, `#ffd93d`, `#a98d16`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#2c2c2c]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[2px_2px_0px_#4ecdc4]`
- Medium: `shadow-[3px_3px_0px_#4ecdc4]`
- Large: `shadow-[4px_4px_0px_#4ecdc4]`
- Hover: `hover:shadow-[6px_6px_0px_#4ecdc4]`

### Interaction
- Transition: `transition-all duration-200 ease-in-out`
- Hover Translate: `hover:translate-x-[1px] hover:translate-y-[1px]`


- Active: `active:translate-x-[2px] active:translate-y-[2px] active:shadow-none`
- Focus: `focus:shadow-[2px_2px_0px_#ffd93d]`

### Typography
- Heading: `font-sans font-bold`
- Body: `font-sans`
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
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `bg-gradient-to-br`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `font-mono`
- `backdrop-blur`
- `backdrop-blur-sm`
- `rounded-none`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `border-solid`

---

## Components

### Button

Hand-Drawn Doodle 风格按钮 - 虚线边框标记笔阴影

```tsx
<button className="
  px-6 py-3
  bg-[#fffef5] text-[#2c2c2c]
  font-sans font-bold tracking-widest uppercase
  rounded-sm
  border-2 border-dashed border-[#2c2c2c]
  shadow-[4px_4px_0px_#ff6b6b]
  hover:bg-[#2c2c2c] hover:text-[#fffef5]
  hover:-translate-y-1 hover:translate-x-[1px]
  hover:rotate-[1deg]
  hover:shadow-[6px_6px_0px_#4ecdc4]
  active:translate-x-[3px] active:translate-y-[3px]
  active:shadow-none active:scale-[0.98] active:rotate-0
  transition-all duration-150 ease-linear
">
  Doodle!
</button>
```

### Card

Hand-Drawn Doodle 风格卡片 - 笔记本纸张虚线边框

```tsx
<div className="
  group
  p-8
  bg-[#fffef5]
  border-[3px] border-dashed border-[#2c2c2c]
  rounded-sm
  shadow-[5px_5px_0px_#ffd93d]
  hover:-translate-y-1 hover:rotate-[-1deg]
  hover:shadow-[8px_8px_0px_#ff6b6b]
  transition-all duration-150 ease-linear
">
  <h3 className="text-3xl font-sans font-black text-[#2c2c2c] mb-3 transform -skew-x-3 group-hover:skew-x-0 transition-transform duration-150">
    Sketch Note
  </h3>
  <p className="text-[#2c2c2c]/70 font-sans font-semibold leading-relaxed group-hover:text-[#2c2c2c] transition-colors duration-150">
    Scribbled with love, coffee, and a perfectly imperfect process.
  </p>
  <div className="mt-4 h-1 w-1/2 bg-[#4ecdc4] transform -rotate-1 transition-all duration-200 group-hover:w-full group-hover:bg-[#ff6b6b]" />
</div>
```

### Input

Hand-Drawn Doodle 风格输入框 - 虚线边框纸张背景

```tsx
<input
  type="text"
  placeholder="Scribble here..."
  className="
    w-full px-4 py-3
    bg-[#fffef5]
    border-2 border-dashed border-[#2c2c2c]
    rounded-sm
    text-[#2c2c2c] placeholder-[#2c2c2c]/30
    font-sans
    focus:border-[#ff6b6b]
    focus:shadow-[2px_2px_0px_#ffd93d]
    focus:outline-none
    transition-all duration-200
  "
/>
```

---

## Component Recipes


### Button

Hand-drawn button with dashed border, marker-color shadow, and slight tilt on hover

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, teal, outline

### Card

Notebook-paper card with dashed border, marker shadow, and pushpin/tape decorations

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]
- `tilted` (boolean): Tilted

**Variants**: default, red, yellow, teal

### Input

Notebook-style input with dashed border on paper background

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, teal, red

### Sticky Note

Sticky note card with slight rotation and shadow

**Parameters**:
- `rotation` (select): Rotation [default: slight]

**Variants**: yellow, pink, blue, green

### Doodle Border

Container with hand-drawn wavy border effect

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, thick, dotted

### Pencil Divider

Horizontal divider with pencil-drawn line aesthetic

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, wavy, dashed

### Sketch Badge

Badge with hand-drawn circle border

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: red, blue, green, orange

### Notebook List

List container styled like notebook paper with lines

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, grid, dotted

---

## Example Prompts


### Hand-Drawn Doodle Landing Page

Notebook-style creative landing page with doodle decorations

```
Use Hand-Drawn Doodle style to create a landing page:
1. Background: paper-white with notebook lines and red margin
2. Title: bold sans-serif with subtle rotation like handwriting
3. Cards: dashed borders with marker-color shadows, tape/pin decorations
4. Use only marker colors (red, teal, yellow) for accents
5. Add notebook elements: spiral holes, coffee stains, tape strips
6. Overall hand-crafted, sketchy, creative notebook feel
```

### SaaS Landing Page

Generate a SaaS product landing page in Hand-Drawn Doodle style

```
Create a SaaS landing page using Hand-Drawn Doodle style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Hand-Drawn Doodle style

```
Create a portfolio showcase page using Hand-Drawn Doodle style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Hand-Drawn Doodle Global Styles */

:root {
  --doodle-ink: #2c2c2c;
  --doodle-paper: #fffef5;
  --doodle-red: #ff6b6b;
  --doodle-teal: #4ecdc4;
  --doodle-yellow: #ffd93d;
}

/* Notebook lines background */
.doodle-lines {
  background-image: repeating-linear-gradient(
    transparent,
    transparent 31px,
    rgba(168, 200, 232, 0.35) 31px,
    rgba(168, 200, 232, 0.35) 32px
  );
}

/* Red margin line */
.doodle-margin::before {
  content: "";
  position: absolute;
  left: 120px;
  top: 0;
  bottom: 0;
  width: 1px;
  background-color: rgba(255, 107, 107, 0.2);
}

/* Squiggly underline */
.doodle-underline {
  text-decoration: underline;
  text-decoration-style: wavy;
  text-decoration-color: var(--doodle-red);
  text-underline-offset: 4px;
}

/* Marker highlight */
.doodle-highlight {
  background: linear-gradient(
    104deg,
    transparent 0.9%,
    rgba(255, 217, 61, 0.3) 2.4%,
    rgba(255, 217, 61, 0.2) 97.1%,
    transparent 98.2%
  );
  padding: 0 4px;
}

/* Tape decoration */
.doodle-tape {
  position: relative;
}
.doodle-tape::before {
  content: "";
  position: absolute;
  top: -8px;
  left: 50%;
  transform: translateX(-50%) rotate(-3deg);
  width: 60px;
  height: 20px;
  background-color: rgba(255, 217, 61, 0.4);
  border-radius: 1px;
}

/* Sketchy rotation */
.doodle-tilt-left { transform: rotate(-1.5deg); }
.doodle-tilt-right { transform: rotate(1.5deg); }

/* Spiral binding holes */
.doodle-binding-holes::before {
  content: "";
  position: absolute;
  left: 50px;
  top: 0;
  bottom: 0;
  width: 16px;
  background-image: radial-gradient(circle, transparent 5px, transparent 5px),
    repeating-linear-gradient(
      transparent,
      transparent 60px,
      rgba(44, 44, 44, 0.08) 60px,
      rgba(44, 44, 44, 0.08) 76px,
      transparent 76px
    );
}
```
