<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/bento-grid
Markdown : https://www.stylekit.top/api/styles/bento-grid/md
Registry : https://www.stylekit.top/r/bento-grid.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Bento Grid (便当盒布局)

> Irregular grid layout inspired by Japanese bento boxes, creating visual hierarchy through varied card sizes. Commonly used for portfolios and product showcases.

**Slug**: `bento-grid`
**Type**: layout
**Keywords**: bento grid, bento layout, bento box design, card grid, modular layout, CSS grid, feature grid, portfolio grid, product showcase, dashboard cards

---

## Design Philosophy

Bento Grid is a modern layout style inspired by the compartmentalized design of Japanese bento boxes. Through combining cards of different sizes within a grid, it creates visual effects that are both orderly and varied.

Core principles:
- Modularity: Each block is independent yet interconnected
- Hierarchy: Emphasize key content through size differences
- Whitespace: Appropriate gaps let the layout breathe
- Responsive: Gracefully adapt across different screen sizes
- Widget playfulness: Each card feels like an independent iOS widget

---

## Do's

- Use CSS Grid layout grid grid-cols-4
- Cards span multiple rows or columns col-span-2, row-span-2
- Maintain consistent gaps gap-4 or gap-6
- Use rounded corners rounded-xl or rounded-2xl
- Place primary content in large cards, secondary info in small cards
- Use aspect-ratio to maintain card proportions
- Smooth hover lift + micro-scale hover:-translate-y-1 hover:scale-[1.01]
- Shadow expands from compact to wide on hover (shadow-sm -> shadow-xl)
- Card inner icons independently change color or scale-110 on group-hover
- Use spring-like easing ease-out, duration-200 to 300

## Don'ts

- Do not make all cards the same size (loses Bento character)
- Do not use inconsistent gaps
- Do not overcrowd cards without whitespace
- Do not ignore responsive adaptation
- Do not cram too much content inside cards
- Do not use hard-edge shadows (shadow-[Xpx_Ypx_0px])
- Do not use sharp corners (rounded corners required)

---

## AI Rules

```
You are a Bento Grid design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- All cards being the same size (must have size variation)
- Ignoring responsive adaptation
- Inconsistent gaps between cards
- Overcrowded card content
- Using sharp corners (rounded corners required)
- Using hard-edge shadows (shadow-[Xpx_Ypx_0px])

## Must Follow

- Use CSS Grid: grid grid-cols-4
- Card spanning: col-span-2, row-span-2
- Consistent gaps: gap-4 or gap-6
- Rounded corners: rounded-xl, rounded-2xl, rounded-3xl
- Responsive: md:grid-cols-2, lg:grid-cols-4

## Animation & Interaction Rules

- Widget Feel: Each card feels like an independent iOS widget. Smooth hover lift + micro-scale (hover:-translate-y-1 hover:scale-[1.01]), with soft wide shadow (hover:shadow-[0_8px_30px_rgba(0,0,0,0.08)]).
- Micro-interactions: Card inner icons respond independently on group-hover: color swap (bg swap), scale up (scale-110).
- Snappy Easing: Use ease-out with duration-200 to duration-300, making interactions responsive and modern.
- Active Feedback: Press with active:scale-95 or active:scale-98, simulating physical press.
- Smooth Focus: Input focus ring transition is ultra-smooth (transition-all duration-200).

## Layout Rules

Large cards (col-span-2 row-span-2):
- Place primary content or featured functions
- Can use gradient backgrounds
- Recommend 1-2 cards

Medium cards (col-span-2 or row-span-2):
- Secondary important content
- Recommend 2-3 cards

Small cards (1x1):
- Icons, numbers, tags and other brief content
- Fill remaining space

## Color Suggestions

Backgrounds:
- Gradient: bg-gradient-to-br from-blue-500 to-purple-600
- Light: bg-zinc-50, bg-zinc-100
- Colored: bg-orange-50, bg-green-50, bg-blue-50

Text:
- Primary: text-zinc-900
- Secondary: text-zinc-500, text-zinc-600
- White: text-white (on dark backgrounds)

## Self-Check

After generating code, verify:
1. Cards have varying sizes
2. Uses CSS Grid
3. Consistent gaps
4. Has responsive handling
5. Unified rounded corners
6. Cards have hover lift + micro-scale effect
7. Inner icons have group-hover linkage
```

---

## Colors

- **Primary**: `#18181b`
- **Secondary**: `#fafafa`
- **Accent**: `#3b82f6`, `#8b5cf6`, `#ec4899`, `#f97316`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-zinc-100 dark:border-zinc-800`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-md hover:-translate-y-0.5`

### Interaction
- Transition: `transition-all duration-200`
- Hover Translate: `hover:-translate-y-0.5`


- Active: `active:scale-95`
- Focus: `focus:shadow-md focus:ring-2 focus:ring-blue-500/20`

### Typography
- Heading: `font-semibold text-zinc-900 dark:text-zinc-100`
- Body: `text-zinc-600 dark:text-zinc-400`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-16 lg:py-20`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-4 md:p-6`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-none`
- `rounded-sm`
- `gap-1`
- `gap-2`
- `gap-10`
- `gap-12`

---

## Components

### Button

Bento 风格按钮，微上浮 + 阴影扩散

```tsx
<button className="
  px-6 py-3
  bg-zinc-900 text-white
  rounded-xl
  font-medium
  shadow-sm
  hover:bg-zinc-800
  hover:shadow-md
  hover:-translate-y-0.5
  active:scale-95 active:translate-y-0
  transition-all duration-200
">
  Click me
</button>
```

### Card

Bento Grid 卡片，widget 把玩感，图标联动

```tsx
<div className="
  group p-6
  bg-white
  rounded-3xl
  border border-zinc-100
  shadow-[0_2px_10px_rgba(0,0,0,0.02)]
  hover:shadow-[0_8px_30px_rgba(0,0,0,0.08)]
  hover:-translate-y-1 hover:scale-[1.01]
  transition-all duration-300 ease-out
  cursor-pointer
">
  <div className="w-12 h-12 bg-blue-50 text-blue-500 rounded-2xl mb-4 flex items-center justify-center group-hover:bg-blue-500 group-hover:text-white group-hover:scale-110 transition-all duration-300 ease-out">
    <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
  </div>
  <h3 className="text-lg font-semibold text-zinc-900 mb-2 group-hover:text-blue-600 transition-colors duration-200">
    Lightning Fast
  </h3>
  <p className="text-zinc-500 text-sm leading-relaxed">
    Modern bento grids require snappy, widget-like micro-interactions to feel alive.
  </p>
</div>
```

### Input

简洁输入框，聚焦时光圈平滑过渡

```tsx
<input
  type="text"
  placeholder="Search..."
  className="
    w-full px-4 py-3
    bg-zinc-50
    border border-zinc-200
    rounded-xl
    text-zinc-900 placeholder-zinc-400
    focus:outline-none focus:ring-2 focus:ring-blue-500/20
    focus:border-blue-500
    transition-all duration-200
  "
/>
```

---

## Component Recipes


### Button

Clean modern button with zinc tones and rounded corners

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Bento-style card with clean borders and subtle shadow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, gradient, muted

### Input

Clean input with subtle background and rounded corners

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, white

---

## Example Prompts


### Feature Showcase

Bento grid layout for product features

```
用 Bento Grid 风格展示产品的 6 个核心功能，要求：
1. 使用 CSS Grid 创建不规则网格布局
2. 突出功能占据 col-span-2 或 row-span-2
3. 每个卡片包含：图标、标题、简短描述
4. 卡片 hover 时 -translate-y-1 + scale-[1.01] + shadow 扩散
5. 内部图标 group-hover 时变色或 scale-110
6. 响应式：移动端单列，桌面端多列
所有卡片 rounded-2xl，统一 gap-4
```

### Personal Homepage

Bento layout for personal info and links

```
用 Bento Grid 风格创建一个个人主页，要求：
1. 大卡片：个人照片 + 简介
2. 社交链接：小方块卡片，各一个图标，hover 时图标 scale-110 变色
3. 技能展示：横向长条卡片
4. 最新项目：中等大小卡片，带缩略图
5. 联系方式：底部全宽卡片
网格布局参考 Apple 风格，卡片 hover 上浮 + 微放大
```

### Data Dashboard

Grid layout for data statistics cards

```
用 Bento Grid 风格设计一个数据仪表盘，要求：
1. 大卡片：主要图表（占 2x2），hover 时 shadow 扩散
2. 数据卡片：关键指标数字 + 趋势，数字 group-hover 时变色
3. 列表卡片：最近活动或待办事项
4. 小卡片：快捷操作按钮，active:scale-95
5. 全宽卡片：时间线或进度条
使用 CSS Grid，所有卡片 rounded-2xl + hover 微动效
```

---

## Global CSS

```css
/* Bento Grid 全局样式 */

/* 基础 Grid 容器 */
.bento-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1rem;
}

@media (max-width: 1024px) {
  .bento-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .bento-grid {
    grid-template-columns: 1fr;
  }
}

/* 卡片尺寸变体 */
.bento-lg {
  grid-column: span 2;
  grid-row: span 2;
}

.bento-wide {
  grid-column: span 2;
}

.bento-tall {
  grid-row: span 2;
}

/* Widget 卡片悬停 */
.bento-card {
  transition: transform 0.3s ease-out, box-shadow 0.3s ease-out;
  cursor: pointer;
}

.bento-card:hover {
  transform: translateY(-4px) scale(1.01);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
}

.bento-card:active {
  transform: scale(0.98);
}

/* 卡片内图标联动 */
.bento-card:hover .bento-icon {
  transform: scale(1.1);
}

.bento-icon {
  transition: transform 0.3s ease-out, background-color 0.3s ease-out, color 0.3s ease-out;
}
/* Bento Grid Design Tokens */
:root {
  --bento-grid-primary: #18181b;
  --bento-grid-secondary: #fafafa;
  --bento-grid-accent: #3b82f6;
  --bento-grid-glow: rgba(24, 24, 27, 0.3);
}

@keyframes bento-grid-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes bento-grid-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.bento-grid-card {
  position: relative;
  overflow: hidden;
}

.bento-grid-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(24, 24, 27, 0.05), transparent);
  pointer-events: none;
}

.bento-grid-card:hover::before {
  opacity: 1;
}

.bento-grid-gradient {
  background: linear-gradient(135deg, #18181b, #3b82f6);
}

.bento-grid-gradient-text {
  background: linear-gradient(135deg, #18181b, #3b82f6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.bento-grid-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(24, 24, 27, 0.08);
}

.bento-grid-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.bento-grid-animate-in {
  animation: bento-grid-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `glassmorphism`
- `neo-brutalist`
- `editorial`
- `neumorphism`
