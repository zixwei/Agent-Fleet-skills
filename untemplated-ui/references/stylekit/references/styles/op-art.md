<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/op-art
Markdown : https://www.stylekit.top/api/styles/op-art/md
Registry : https://www.stylekit.top/r/op-art.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Op Art (欧普艺术)

> Op Art movement style that uses geometric patterns to create optical illusions and a sense of motion. Black-and-white contrast at its core, supplemented by vibrating color pairs.

**Slug**: `op-art`
**Type**: visual
**Keywords**: op art, optical art, optical illusion, Bridget Riley, Victor Vasarely, geometric patterns, black and white, moire patterns, concentric circles, checkerboard, visual vibration, 1960s art

---

## Design Philosophy

Op Art (Optical Art) emerged in the 1960s, championed by Bridget Riley and Victor Vasarely. It uses precisely calculated geometric patterns to create visual illusions of movement, vibration, and depth on a two-dimensional surface, challenging the viewer's perceptual system.

The core of Op Art lies in "visual tension": when black and white alternate at specific frequencies and angles, the human eye perceives the illusion of motion. Concentric circles, checkerboards, moire fringes, and gradient lines -- these seemingly simple elements, after meticulous calculation, can make a static image come alive.

In terms of color, Op Art is grounded in the extreme contrast of pure black and pure white. When color is needed, "vibrating color pairs" are chosen -- red and blue, yellow and purple -- complementary colors that, when juxtaposed, produce an oscillating effect on the retina, giving the viewer a sense of restless energy.

In interface design, Op Art must be used with restraint. Large areas of optical patterns can easily cause visual fatigue, so they typically appear as localized decorations or background textures, paired with generous whitespace and clear information hierarchy.

Typography pursues minimalism and geometric precision: sans-serif fonts, uniform weight, and strict grid alignment. Text should not compete with optical patterns for attention but instead serve as a "safe island" in a sea of patterns -- clear, stable, and readable.

---

## Do's

- Use pure black-and-white high contrast bg-black text-white bg-white text-black
- Use geometric pattern elements -- concentric circles, stripes, checkerboards as decoration
- Use vibrating color pairs as accents text-[#ff3300] bg-[#0066ff] text-[#ffcc00]
- Use minimal sans-serif fonts font-sans font-medium
- Use strict grid alignment grid grid-cols-* items-center justify-center
- Maintain large areas of whitespace to balance the visual intensity of optical patterns
- Use border-2 border-black to emphasize geometric lines
- Use rounded-none to maintain sharp geometric edges
- Cards use group class; on hover, inner concentric circle decorations trigger rotation: group-hover:animate-[spin_4s_linear_infinite] (Illusion Generation -- static geometry becomes dynamic illusion)
- On hover, content area inverts black-and-white: hover:bg-black hover:text-white transition-colors duration-150 (Harsh Strobe -- extreme collision)
- Headings on group-hover apply perspective distortion: group-hover:-skew-x-12 transition-transform duration-150 (Warp & Distort -- spatial illusion)
- Active state instantly switches to warning red: active:bg-[#ff3300] active:border-[#ff3300] (Brutal Action -- blinding flash)

## Don'ts

- Do not use dense optical patterns over large areas causing visual fatigue
- Do not use soft gradients bg-gradient-to-r that weaken contrast
- Do not use soft shadows shadow-sm shadow-md that break the flat feel
- Do not use rounded corners rounded-lg rounded-xl rounded-full
- Do not use serif fonts font-serif
- Do not use more than two accent colors; keep black-and-white as the dominant palette
- Do not use semi-transparency or blur effects opacity-50 backdrop-blur
- Do not use smooth gradient transitions on hover (must be hard black-white cuts, duration-100 or duration-150)
- Do not keep optical patterns static on hover (rotation or motion effects are the source of illusion; static loses the Op Art essence)
- Do not use smooth transition colors on active state (warning red should flash instantly, not gradient)

---

## AI Rules

```
You are an Op Art design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Rounded corners rounded-lg rounded-xl rounded-full
- Soft shadows shadow-sm shadow-md shadow-lg
- Gradients bg-gradient-to-*
- Serif fonts font-serif
- Semi-transparency and blur effects opacity-50 backdrop-blur
- Dense optical patterns over large areas (causes visual fatigue)

## Must Follow

- Pure black bg-black text-black border-black
- Pure white bg-white text-white
- Sharp geometry rounded-none
- Sans-serif fonts font-sans font-medium
- Wide letter spacing tracking-wider tracking-[0.3em]
- Uppercase typography uppercase
- Large areas of whitespace to balance visual intensity
- Optical patterns as localized decoration, not full coverage

## Color Palette

Black and white dominant (90% area):
- Pure black: #000000
- Pure white: #ffffff

Vibrating color pairs (10% accents):
- Red: #ff3300
- Blue: #0066ff
- Yellow: #ffcc00

## Decorative Elements

- Concentric circle patterns
- Checkerboards
- Stripe patterns
- Moire fringes
- Geometric lines

## Animation & Interaction Rules

- Illusion Generation: Cards use group class; inner concentric circle decorations group-hover:animate-[spin_4s_linear_infinite], static geometry becomes dynamic illusion. Do not rotate in non-hover state (avoid visual pollution).
- Harsh Strobe: On hover, invert black-and-white hover:bg-black hover:text-white transition-colors duration-150. Must be a hard cut, no smooth gradients.
- Warp & Distort: Headings on group-hover apply skew distortion group-hover:-skew-x-12 transition-transform duration-150, creating spatial illusion.
- Brutal Action: Active state instantly switches to warning red active:bg-[#ff3300] active:border-[#ff3300], no transition, simulating a blinding flash.
```

---

## Colors

- **Primary**: `#000000`
- **Secondary**: `#ffffff`
- **Accent**: `#ff3300`, `#0066ff`, `#ffcc00`, `#5e6d00`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-black`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-[4px_4px_0_#000000]`
- Large: `shadow-[6px_6px_0_#000000]`
- Hover: `hover:shadow-[4px_4px_0_#000000]`

### Interaction
- Transition: `transition-colors duration-200`


- Hover Opacity: `hover:opacity-100`
- Active: `active:translate-x-[2px] active:translate-y-[2px]`
- Focus: `focus:shadow-[4px_4px_0_#000000]`

### Typography
- Heading: `font-sans font-bold uppercase tracking-[0.3em]`
- Body: `font-sans font-medium`
- Mono: `font-mono`
- Hero size: `text-6xl md:text-8xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-16 md:py-28 lg:py-36`
- Container: `px-6 md:px-12 lg:px-20`
- Card: `p-8`
- Gap: `gap-2 md:gap-4` / `gap-4 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `font-serif`
- `rounded-sm`
- `rounded`
- `rounded-md`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `shadow-sm`
- `shadow`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `bg-gradient-to-r`
- `bg-gradient-to-l`
- `bg-gradient-to-b`
- `bg-gradient-to-t`
- `backdrop-blur`
- `backdrop-blur-sm`
- `backdrop-blur-md`
- `backdrop-blur-lg`
- `italic`

---

## Components

### Button

欧普艺术风格按钮，Harsh Strobe 黑白硬切 + Brutal Action 警示红闪爆

```tsx
<button className="
  group relative px-12 py-4
  bg-black text-white
  font-sans font-black uppercase tracking-[0.4em] text-sm
  rounded-none
  border-4 border-black
  hover:bg-white hover:text-black
  active:bg-[#ff3300] active:text-white active:border-[#ff3300]
  transition-colors duration-100
  overflow-hidden
">
  <div className="absolute inset-0 bg-[repeating-linear-gradient(45deg,transparent,transparent_4px,black_4px,black_8px)] opacity-0 group-hover:opacity-10 transition-none" />
  <span className="relative z-10">Perceive</span>
</button>
```

### Card

欧普艺术风格卡片，Illusion Generation 同心圆旋转 + Harsh Strobe 黑白反转 + Warp & Distort 标题扭曲

```tsx
<div className="
  group relative p-10
  bg-white
  border-4 border-black
  rounded-none overflow-hidden
  hover:bg-black hover:text-white
  transition-colors duration-150
  cursor-crosshair
">
  {/* Concentric rings — spin on hover (Illusion Generation) */}
  <div className="absolute top-0 right-0 w-32 h-32 overflow-hidden opacity-30 group-hover:opacity-100 transition-opacity duration-150">
    <div className="w-64 h-64 -translate-x-16 -translate-y-16 group-hover:animate-[spin_4s_linear_infinite]">
      {[...Array(8)].map((_, i) => (
        <div
          key={i}
          className="absolute inset-0 border-[3px] border-black rounded-full group-hover:border-white"
          style={{ margin: `${i * 10}px` }}
        />
      ))}
    </div>
  </div>

  <div className="relative z-10">
    <div className="w-12 h-2 bg-[#ff3300] mb-6 group-hover:bg-white transition-colors duration-150" />
    <h3 className="text-xl font-sans font-black text-black tracking-wider mb-3 uppercase group-hover:text-white group-hover:-skew-x-12 transition-all duration-150">
      Optical
    </h3>
    <p className="text-black/60 font-sans leading-relaxed text-sm group-hover:text-white/70 group-hover:tracking-wider transition-all duration-300">
      The eye deceives. Geometry reveals truth hidden in plain sight.
    </p>
  </div>
</div>
```

### Input

欧普艺术风格输入框

```tsx
<input
  type="text"
  placeholder="TYPE HERE..."
  className="
    w-full px-5 py-3
    bg-white
    border-2 border-black
    rounded-none
    text-black placeholder-black/30
    font-sans font-medium tracking-wider text-sm uppercase
    focus:border-[#ff3300]
    focus:shadow-[4px_4px_0_#000000]
    focus:outline-none
    transition-all duration-200
  "
/>
```

---

## Component Recipes


### Button

High contrast black/white button with optical illusion patterns

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, accent

### Card

High contrast card with bold borders and optical patterns

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, inverted

### Input

High contrast input with bold black/white optical styling

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default

---

## Example Prompts


### Visual Art Exhibition Page

Op Art style exhibition showcase page

```
用 Op Art 风格创建一个艺术展览页面，要求：
1. 背景：纯白 + 局部黑白光学图案装饰
2. 标题：黑色无衬线大写 + 宽字距
3. 装饰：同心圆 + 条纹 + 棋盘格（克制使用）
4. 按钮：黑白反转悬停效果
5. 整体干净锐利，视觉张力集中在局部
```

### SaaS Landing Page

Generate a SaaS product landing page in Op Art style

```
Create a SaaS landing page using Op Art style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Op Art style

```
Create a portfolio showcase page using Op Art style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Op Art 全局样式 */

:root {
  --op-black: #000000;
  --op-white: #ffffff;
  --op-red: #ff3300;
  --op-blue: #0066ff;
  --op-yellow: #ffcc00;
}

/* 同心圆图案 */
.op-concentric {
  background-image: repeating-radial-gradient(
    circle at center,
    transparent 0px,
    transparent 8px,
    var(--op-black) 8px,
    var(--op-black) 10px
  );
}

/* 棋盘格 */
.op-checkerboard {
  background-image:
    linear-gradient(45deg, var(--op-black) 25%, transparent 25%),
    linear-gradient(-45deg, var(--op-black) 25%, transparent 25%),
    linear-gradient(45deg, transparent 75%, var(--op-black) 75%),
    linear-gradient(-45deg, transparent 75%, var(--op-black) 75%);
  background-size: 20px 20px;
  background-position: 0 0, 0 10px, 10px -10px, -10px 0px;
}

/* 条纹图案 */
.op-stripes {
  background-image: repeating-linear-gradient(
    0deg,
    var(--op-black) 0px,
    var(--op-black) 4px,
    var(--op-white) 4px,
    var(--op-white) 8px
  );
}

/* 莫尔条纹效果 */
.op-moire {
  background-image:
    repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.1) 2px, rgba(0,0,0,0.1) 4px),
    repeating-linear-gradient(90deg, transparent, transparent 2px, rgba(0,0,0,0.1) 2px, rgba(0,0,0,0.1) 4px);
}

/* 振动色彩边框 */
.op-vibrant-border {
  border: 3px solid var(--op-red);
  outline: 3px solid var(--op-blue);
  outline-offset: 3px;
}
@keyframes op-art-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes op-art-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.op-art-card {
  position: relative;
  overflow: hidden;
}

.op-art-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.05), transparent);
  pointer-events: none;
}

.op-art-card:hover::before {
  opacity: 1;
}

.op-art-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(0, 0, 0, 0.08);
}

.op-art-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.op-art-animate-in {
  animation: op-art-fade-in 0.5s ease-out both;
}
```
