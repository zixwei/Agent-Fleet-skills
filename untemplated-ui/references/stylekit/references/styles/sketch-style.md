<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/sketch-style
Markdown : https://www.stylekit.top/api/styles/sketch-style/md
Registry : https://www.stylekit.top/r/sketch-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Sketch Style (铅笔手绘风)

> A design style simulating pencil hand-drawing, with irregular line borders, paper texture backgrounds, handwritten font feel, sketch shadows, and doodle decorations, conveying a warm and approachable handcrafted texture.

**Slug**: `sketch-style`
**Type**: visual
**Keywords**: hand-drawn ui, sketch style, pencil sketch, doodle design, sketchy borders, handwritten font, paper texture, sketchbook aesthetic, notebook style, wireframe sketch, hand-drawn portfolio

---

## Design Philosophy

Sketch Style is a design style simulating hand-drawn pencil sketches, injecting warm handcrafted texture into digital interfaces through irregular lines, paper textures, and handwritten-feel elements.

Core principles:
- Handcrafted feel: Lines and shapes don't pursue perfect alignment, preserving the irregularity of hand-drawing
- Paper texture: Warm beige backgrounds simulating sketchbook paper
- Pencil lines: Borders use uneven hand-drawn style lines
- Sketch shadows: Using cross-hatching to simulate shadow effects

---

## Do's

- Use paper-colored background bg-[#f5f0e8]
- Use irregular style borders border-2 border-dashed or wavy
- Use handwritten-style or serif fonts
- Use cross-hatching effects for shadows instead of solid colors
- Keep elements slightly tilted rotate-[-1deg] for hand-drawn feel
- Use pencil gray #2c2c2c as primary color
- Hover can simulate pencil shading: quickly transition from transparent to pencil gray background with inverted white text
- Title and link emphasis lines use dashed/wavy hand-drawn underlines instead of perfect straight lines
- Active state enhances press feel: reduce shadow and add slight tilt jitter

## Don'ts

- Do NOT use perfect straight lines and rounded corners
- Do NOT use pure white backgrounds (should use paper color)
- Do NOT use gradient effects
- Do NOT use glass blur effects
- Do NOT use overly saturated colors
- Do NOT use long smooth animations (hand-drawn feedback should be short and direct)
- Do NOT use overly regular hover changes (need to preserve rough brush stroke feel)

---

## AI Rules

```
You are a Sketch Style design frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using perfect straight-line borders border-solid (prefer border-dashed)
- Using pure white backgrounds bg-white
- Using gradients bg-gradient-*
- Using glass blur backdrop-blur
- Using perfect rounded corners rounded-xl, rounded-2xl
- Using overly saturated colors

## Must Follow

- Paper-colored background bg-[#f5f0e8]
- Dashed or irregular borders border-2 border-dashed border-[#2c2c2c]
- Serif italic fonts font-serif italic
- Slight tilt rotate-[-0.5deg] or rotate-[0.5deg]
- Pencil gray primary color #2c2c2c
- Hand-drawn feel shadows shadow-[3px_3px_0_rgba(44,44,44,0.15)]

## Color Palette

Primary:
- Pencil gray: #2c2c2c
- Paper beige: #f5f0e8

Accent colors (low saturation):
- Red: #e74c3c
- Blue: #3498db
- Green: #27ae60
- Yellow: #f39c12

## Special Effects

Paper texture: Using SVG texture backgrounds
Cross-hatching shadows: Line-style semi-transparent shadows
Hand-drawn annotations: Dashed circles, wavy underlines
Irregular arrangement: Elements slightly tilted

## Self-Check

After generating code, verify:
1. Using paper-colored background not pure white
2. Borders are dashed or irregular style
3. Text uses serif italic
4. Elements have slight tilt
5. Overall feel is like a hand-drawn sketchbook

## Animation & Interaction Rules

- Pencil Shading: Hover can quickly shade line elements to pencil gray with inverted white text, simulating pencil smudging.
- Stroke Jitter: Interactions allow slight rotation and displacement jitter, preserving hand-drawn brush stroke instability.
- Scribble Reveal: Text emphasis prioritizes dashed/wavy underlines or hand-drawn trajectory styles.
- Paper Press: Active state should reduce shadow and enhance tilt, expressing pen-tip paper-pressing damping feel.
```

---

## Colors

- **Primary**: `#2c2c2c`
- **Secondary**: `#f5f0e8`
- **Accent**: `#e74c3c`, `#3498db`, `#27ae60`, `#f39c12`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#2c2c2c]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[1px_1px_0px_rgba(44,44,44,0.3)]`
- Medium: `shadow-[2px_2px_0px_rgba(44,44,44,0.3)]`
- Large: `shadow-[3px_3px_0px_rgba(44,44,44,0.3)]`
- Hover: `hover:shadow-[2px_2px_0px_rgba(44,44,44,0.5)]`

### Interaction
- Transition: `transition-opacity duration-200`


- Hover Opacity: `hover:opacity-90`
- Active: `active:opacity-80`
- Focus: `focus:shadow-[2px_2px_0px_rgba(44,44,44,0.4)]`

### Typography
- Heading: `font-sans font-semibold tracking-normal`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-3xl md:text-5xl lg:text-6xl`
- H1: `text-2xl md:text-4xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-10 md:py-16 lg:py-24`
- Container: `px-4 md:px-6 lg:px-10`
- Card: `p-4 md:p-6`
- Gap: `gap-2 md:gap-3` / `gap-3 md:gap-5` / `gap-5 md:gap-8`

### Forbidden Classes
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-[#ff71ce]`
- `bg-[#01cdfe]`
- `bg-[#ff006e]`
- `bg-[#00ff00]`
- `text-[#ff71ce]`
- `text-[#01cdfe]`
- `text-[#ff006e]`
- `border-4`
- `font-black`
- `bg-gradient-to-r`
- `bg-gradient-to-l`

---

## Components

### Button

手绘风格按钮，不规则边框

```tsx
<button className="
  px-8 py-3
  bg-transparent
  text-[#2c2c2c] font-serif italic font-bold tracking-widest
  border-2 border-dashed border-[#2c2c2c]
  rounded-sm
  shadow-[4px_4px_0_rgba(44,44,44,0.15)]
  hover:bg-[#2c2c2c] hover:text-[#f5f0e8]
  hover:shadow-[6px_6px_0_rgba(44,44,44,0.25)]
  hover:-translate-y-1 hover:rotate-1
  active:translate-y-[4px] active:translate-x-[4px]
  active:rotate-[-2deg] active:shadow-none
  transition-all duration-150
">
  Sketch It
</button>
```

### Card

素描本风格卡片

```tsx
<div className="
  group p-8
  bg-[#f5f0e8]
  border-2 border-[#2c2c2c]
  rounded-sm
  -rotate-1
  relative
  shadow-[5px_5px_0_rgba(44,44,44,0.15)]
  hover:rotate-0
  hover:shadow-[8px_8px_0_rgba(44,44,44,0.2)]
  hover:-translate-y-1
  transition-all duration-200
  overflow-hidden
">
  <div className="absolute top-4 right-4 w-8 h-8 rounded-[40%_60%_70%_30%] border border-[#2c2c2c] opacity-0 group-hover:opacity-100 group-hover:scale-125 transition-all duration-300" />
  <div className="absolute top-4 right-4 w-8 h-8 rounded-[60%_40%_30%_70%] border border-[#2c2c2c] opacity-0 group-hover:opacity-100 group-hover:scale-110 transition-all duration-300 delay-75" />

  <h3 className="text-2xl font-serif italic font-bold text-[#2c2c2c] mb-4">
    Rough Draft
  </h3>
  <p className="text-[#555] font-serif leading-relaxed">
    Drawn with pencil, eraser, and intention. Imperfect lines still tell a clear story.
  </p>
</div>
```

### Input

手绘风格输入框

```tsx
<input
  type="text"
  placeholder="Write something..."
  className="
    w-full px-4 py-3
    bg-transparent
    border-0 border-b-2 border-dashed border-[#2c2c2c]
    text-[#2c2c2c] placeholder-[#999]
    font-serif italic
    focus:outline-none focus:border-solid focus:border-[#e74c3c]
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Hand-drawn feel button with dashed borders, pencil tones and subtle shadows

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Paper-like card with dashed borders and pencil-drawn aesthetic

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, torn, notebook

### Input

Pencil-sketch input with dashed border and warm paper background

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, underline

---

## Example Prompts


### Sketch Portfolio

Hand-drawn sketch portfolio

```
用 Sketch Style 风格创建一个个人作品集页面，要求：
1. 纸张纹理背景 #f5f0e8
2. 虚线边框卡片展示作品
3. 衬线斜体字体标题
4. 元素微微倾斜增加手绘感
5. 铅笔灰色主色调
6. 涂鸦装饰元素
```

### Sketch Notes

Hand-written notes blog page

```
用 Sketch Style 风格设计一个笔记/博客页面，要求：
1. 模仿素描本的纸张质感
2. 手写风格的标题和正文
3. 波浪下划线标记重点
4. 涂鸦圆圈标注关键点
5. 虚线分割线分隔内容
6. 铅笔素描风格的图标
```

### Portfolio Showcase

Generate a portfolio showcase in Sketch Style style

```
Create a portfolio showcase page using Sketch Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Sketch Style 全局样式 */

:root {
  --sketch-dark: #2c2c2c;
  --sketch-paper: #f5f0e8;
  --sketch-red: #e74c3c;
  --sketch-blue: #3498db;
  --sketch-green: #27ae60;
  --sketch-yellow: #f39c12;
}

/* 纸张纹理背景 */
.sketch-paper {
  background-color: var(--sketch-paper);
  background-image: url("data:image/svg+xml,%3Csvg width='6' height='6' viewBox='0 0 6 6' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%232c2c2c' fill-opacity='0.03' fill-rule='evenodd'%3E%3Cpath d='M5 0h1L0 6V5zM6 5v1H5z'/%3E%3C/g%3E%3C/svg%3E");
}

/* 手绘边框效果 */
.sketch-border {
  border: 2px dashed var(--sketch-dark);
  border-radius: 2px;
}

/* 交叉阴影效果 */
.sketch-shadow {
  box-shadow: 3px 3px 0 rgba(44, 44, 44, 0.15);
}

/* 手绘不规则效果 */
.sketch-wobbly {
  transform: rotate(-0.5deg);
}

.sketch-wobbly:nth-child(even) {
  transform: rotate(0.5deg);
}

/* 手写字体 */
.sketch-text {
  font-family: 'Georgia', 'Times New Roman', serif;
  font-style: italic;
}

/* 铅笔下划线 */
.sketch-underline {
  text-decoration: underline;
  text-decoration-style: wavy;
  text-decoration-color: var(--sketch-dark);
  text-underline-offset: 4px;
}

/* 涂鸦圆圈标记 */
.sketch-circle {
  border: 2px solid var(--sketch-dark);
  border-radius: 50%;
  transform: rotate(-2deg);
}
@keyframes sketch-style-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes sketch-style-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.sketch-style-card {
  position: relative;
  overflow: hidden;
}

.sketch-style-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(44, 44, 44, 0.05), transparent);
  pointer-events: none;
}

.sketch-style-card:hover::before {
  opacity: 1;
}

.sketch-style-gradient {
  background: linear-gradient(135deg, #2c2c2c, #e74c3c);
}

.sketch-style-gradient-text {
  background: linear-gradient(135deg, #2c2c2c, #e74c3c);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.sketch-style-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(44, 44, 44, 0.08);
}

.sketch-style-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.sketch-style-animate-in {
  animation: sketch-style-fade-in 0.5s ease-out both;
}
```
