<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/memphis
Markdown : https://www.stylekit.top/api/styles/memphis/md
Registry : https://www.stylekit.top/r/memphis.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Memphis (孟菲斯风格)

> An 80s Italian design movement featuring bold geometric shapes, vivid contrasting colors, irregular forms, and playful patterns that break traditional design rules.

**Slug**: `memphis`
**Type**: visual
**Keywords**: Memphis design, Memphis Group, 80s design, postmodern design, geometric shapes, squiggle patterns, clashing colors, playful ui, Ettore Sottsass, retro pop, bold patterns

---

## Design Philosophy

Memphis is a design movement founded in the 1980s by Italian designer Ettore Sottsass, known for breaking traditions and embracing chaos and playfulness.

Core principles:
- Rebellion against tradition: Breaking the seriousness of functionalist design
- Bold contrasting colors: Vivid, high-contrast color combinations
- Geometric shapes: Free combinations of circles, triangles, and wavy lines
- Playfulness: Design should be fun and delightful

---

## Do's

- Use vivid contrasting color combinations
- Add geometric shape decorations (circles, triangles, waves)
- Use thick borders border-4
- Irregular layouts and shapes
- Add dot, stripe, and wave patterns
- Use bold sans-serif fonts
- Cards use group class, inner geometric decorations move in different directions on hover (Playful Chaos, playground liveliness)
- Button active:translate-x-[6px] active:translate-y-[6px] active:shadow-none (Toy Button Physics, toy key tactile feel)
- Titles and text instantly switch to high-saturation contrasting colors on group-hover (Pop Swap, pop color inversion), using transition-colors duration-150
- All animations use duration-150 ease-out, maintaining pop toy crispness
- Button hover changes color and increases shadow: hover:bg-pink-400 hover:shadow-[8px_8px_0px_#000] (contrasting pop reinforcement)

## Don'ts

- Do NOT use monotone, low-saturation color schemes
- Do NOT use overly symmetrical and orderly layouts
- Do NOT use thin borders
- Do NOT omit geometric decorative elements
- Do NOT keep geometric decorations static on hover (loses the soul of Memphis playground)
- Do NOT keep shadow on button active state (pressing down should fully flatten, active:shadow-none is mandatory)
- Do NOT use displacement to reduce shadow on button hover (should increase shadow + change color, not move toward shadow direction)

---

## AI Rules

```
You are a Memphis design style frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using monotone, low-saturation color schemes
- Using overly symmetrical and orderly layouts
- Using thin borders border
- Omitting geometric decorative elements

## Must Follow

- Vivid contrasting colors bg-yellow-400, bg-pink-300, bg-cyan-400
- Thick borders border-4 border-black
- Hard-edge shadows shadow-[6px_6px_0px_#000]
- Geometric decorations (circles, triangles, squares)
- Bold fonts font-black, font-bold

## Color Palette

Primary:
- Red: #ff6b6b, bg-red-500
- Yellow: #feca57, bg-yellow-400
- Cyan: #48dbfb, bg-cyan-400
- Pink: #ff9ff3, bg-pink-300
- Green: #1dd1a1, bg-green-400

## Decorative Elements

- Circles rounded-full
- Triangles (using border)
- Squares rotate-45
- Wave, dot, and stripe patterns

## Animation & Interaction Rules

- Playful Chaos: Card inner decorative geometries use group class, each moving independently in different directions (circle: group-hover:translate-x-4 group-hover:-translate-y-2; triangle: group-hover:-translate-x-2 group-hover:rotate-12), uniform direction is forbidden.
- Toy Button Physics: Button active state active:translate-x-[6px] active:translate-y-[6px] active:shadow-none, simulating toy key fully flattening.
- Pop Swap: Hover instantly switches to high-saturation contrasting color (hover:bg-pink-400), transition-colors duration-150, gradient transitions are forbidden.
- Snappy Motion: All animations duration-150 ease-out, maintaining pop toy crispness.
```

---

## Colors

- **Primary**: `#ff6b6b`
- **Secondary**: `#feca57`
- **Accent**: `#48dbfb`, `#ff9ff3`, `#1dd1a1`, `#5f27cd`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-black`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[3px_3px_0px_0px_rgba(0,0,0,1)] md:shadow-[5px_5px_0px_0px_rgba(0,0,0,1)]`
- Medium: `shadow-[5px_5px_0px_0px_rgba(0,0,0,1)] md:shadow-[8px_8px_0px_0px_rgba(0,0,0,1)]`
- Large: `shadow-[8px_8px_0px_0px_rgba(0,0,0,1)] md:shadow-[12px_12px_0px_0px_rgba(0,0,0,1)]`
- Hover: `hover:shadow-[2px_2px_0px_0px_rgba(0,0,0,1)]`

### Interaction
- Transition: `transition-all duration-200`
- Hover Translate: `hover:translate-x-[3px] hover:translate-y-[3px]`


- Active: `active:translate-x-[5px] active:translate-y-[5px]`
- Focus: `focus:shadow-[5px_5px_0px_0px_rgba(0,0,0,1)]`

### Typography
- Heading: `font-black tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-24 lg:py-32`
- Container: `px-4 md:px-8 lg:px-16`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `border`
- `border-[0.5px]`
- `border-gray-200`
- `border-gray-300`
- `border-slate-200`
- `bg-gray-50`
- `bg-gray-100`
- `bg-slate-50`
- `text-gray-400`
- `text-gray-500`
- `shadow-sm`
- `shadow`
- `shadow-md`
- `opacity-50`
- `opacity-60`

---

## Components

### Button

孟菲斯风格按钮，波普换色 + 玩具按键触感

```tsx
<button className="
  group relative px-8 py-4
  bg-yellow-400
  border-4 border-black
  text-black font-black uppercase
  shadow-[6px_6px_0px_#000]
  hover:bg-pink-400
  hover:shadow-[8px_8px_0px_#000]
  hover:-translate-y-1 hover:-rotate-2
  active:translate-x-[6px] active:translate-y-[6px]
  active:shadow-none
  transition-all duration-150 ease-out
">
  <span className="absolute -top-3 -right-3 w-6 h-6 bg-red-500 rounded-full border-2 border-black group-hover:scale-125 transition-transform duration-150" />
  <span className="absolute -bottom-2 -left-2 w-4 h-4 bg-cyan-400 border-2 border-black group-hover:-translate-x-2 group-hover:rotate-45 transition-all duration-150" />
  Click Me!
</button>
```

### Card

孟菲斯风格卡片，Playful Chaos 几何各自独立运动 + Pop Swap 撞色反转

```tsx
<div className="
  group relative p-8
  bg-pink-300
  border-4 border-black
  shadow-[8px_8px_0px_#000]
  hover:shadow-[12px_12px_0px_#000]
  hover:-translate-y-2 hover:-rotate-1
  transition-all duration-200 ease-out
  cursor-pointer
">
  {/* Decorative shapes — each moves in a different direction (Playful Chaos) */}
  <div className="absolute -top-4 -left-4 w-10 h-10 bg-yellow-400 rounded-full border-2 border-black group-hover:translate-x-4 group-hover:-translate-y-2 transition-transform duration-200 ease-out" />
  <div className="absolute -bottom-3 -right-3 w-0 h-0 border-l-[20px] border-l-transparent border-b-[30px] border-b-cyan-400 border-r-[20px] border-r-transparent group-hover:-translate-x-2 group-hover:translate-y-2 group-hover:rotate-12 transition-all duration-200 ease-out" />

  <h3 className="text-2xl font-black text-black mb-3 group-hover:text-white transition-colors duration-150">
    MEMPHIS
  </h3>
  <p className="text-black/80 font-medium group-hover:bg-yellow-400 group-hover:text-black transition-colors duration-150 px-1">
    Bold, colorful, and fun!
  </p>
</div>
```

### Input

孟菲斯风格输入框

```tsx
<input
  type="text"
  placeholder="Type here..."
  className="
    w-full px-6 py-4
    bg-white
    border-4 border-black
    text-black font-bold placeholder-gray-400
    shadow-[4px_4px_0px_#48dbfb]
    focus:shadow-[4px_4px_0px_#ff6b6b]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Bold Memphis button with thick border, hard shadow, and bright colors

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Colorful Memphis card with thick border and hard offset shadow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, yellow, cyan

### Input

Memphis-style input with thick border and colored offset shadow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, red

### Squiggle Divider

Divider with Memphis-style squiggly line pattern

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, colorful, bold

### Shape Card

Card decorated with random Memphis geometric shapes

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, pastel, bold

### Pattern Badge

Badge with Memphis pattern background

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: dots, stripes, zigzag

---

## Example Prompts


### Creative Studio Website

Bold and fun creative website

```
用 Memphis 风格创建一个创意工作室官网，要求：
1. 背景：多彩渐变 + 几何装饰
2. 标题：粗体 + 多层阴影
3. 卡片：粗边框 + 硬阴影
4. 按钮：鲜艳撞色
5. 添加圆形、三角形装饰
```

### SaaS Landing Page

Generate a SaaS product landing page in Memphis style

```
Create a SaaS landing page using Memphis style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Memphis style

```
Create a portfolio showcase page using Memphis style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Memphis 全局样式 */

:root {
  --memphis-red: #ff6b6b;
  --memphis-yellow: #feca57;
  --memphis-cyan: #48dbfb;
  --memphis-pink: #ff9ff3;
  --memphis-green: #1dd1a1;
  --memphis-purple: #5f27cd;
}

/* 孟菲斯阴影 */
.memphis-shadow {
  box-shadow: 6px 6px 0px #000;
}

/* 波浪线背景 */
.memphis-waves {
  background-image: url("data:image/svg+xml,%3Csvg width='100' height='20' viewBox='0 0 100 20' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M0 10 Q25 0 50 10 T100 10' stroke='%23000' stroke-width='2' fill='none'/%3E%3C/svg%3E");
  background-repeat: repeat-x;
}

/* 点状图案 */
.memphis-dots {
  background-image: radial-gradient(#000 2px, transparent 2px);
  background-size: 20px 20px;
}

/* 条纹图案 */
.memphis-stripes {
  background-image: repeating-linear-gradient(
    45deg,
    transparent,
    transparent 10px,
    #000 10px,
    #000 12px
  );
}
@keyframes memphis-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes memphis-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.memphis-card {
  position: relative;
  overflow: hidden;
}

.memphis-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(255, 107, 107, 0.05), transparent);
  pointer-events: none;
}

.memphis-card:hover::before {
  opacity: 1;
}

.memphis-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 107, 107, 0.08);
}

.memphis-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.memphis-animate-in {
  animation: memphis-fade-in 0.5s ease-out both;
}
```
