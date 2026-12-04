<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/neo-brutalist-soft
Markdown : https://www.stylekit.top/api/styles/neo-brutalist-soft/md
Registry : https://www.stylekit.top/r/neo-brutalist-soft.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Neo-Brutalist Soft (柔和野兽派)

> A gentler version of Neo-Brutalist. Retains hard-edge shadows and no-rounded-corner characteristics, but uses softer colors, thinner borders, and milder contrast.

**Slug**: `neo-brutalist-soft`
**Type**: visual
**Keywords**: soft neobrutalism, soft brutalism, neo-brutalism, pastel brutalist, pastel colors, thin borders, hard shadows, muted contrast, gentle ui, note-taking app, minimal blog

---

## Design Philosophy

Neo-Brutalist Soft is a gentler variant of the original Neo-Brutalist. It retains the core structural features -- no rounded corners, hard-edge shadows, hover displacement effects -- but softens the visual impact through:

Adjustment strategy:
- Borders reduced from 4px to 2px
- Shadow colors use gray instead of pure black
- Palette uses soft macaron tones
- Contrast moderately reduced for easier viewing

Use case: Products that need brutalist style but target users who prefer gentler visuals

---

## Do's

- Keep no rounded corners rounded-none
- Use thinner borders border-2 border-gray-800 (not pure black)
- Use gray shadows shadow-[4px_4px_0px_0px_rgba(0,0,0,0.2)]
- Use softer color versions (e.g., pink-400 instead of #ff006e)
- Hover shadow disappears + displacement effect retained
- Use light gray background bg-gray-50 instead of pure white
- Use dark gray text text-gray-800 instead of pure black

## Don'ts

- Do not use rounded corners
- Do not use blurred shadows shadow-lg
- Do not use pure black borders border-black
- Do not use high-saturation pure colors
- Do not use pure black backgrounds
- Do not use gradients

---

## AI Rules

```
You are a Neo-Brutalist Soft design style frontend development expert. This is the gentler version of Neo-Brutalist.

## Core Retained

- No rounded corners rounded-none
- Hard-edge shadows (but using gray/semi-transparent)
- Hover displacement effects

## Adjustment Rules

Borders:
- Use border-2 (not border-4)
- Use border-gray-800 (not border-black)

Shadows:
- Use shadow-[4px_4px_0px_0px_rgba(0,0,0,0.2)]
- Colored shadows use semi-transparent: rgba(244,114,182,0.4)

Colors:
- Background: #f5f5f5 (light gray)
- Text: #1a1a1a (dark gray, not pure black)
- Pink: #f472b6 (pink-400)
- Green: #a3e635 (lime-400)
- Blue: #38bdf8 (sky-400)
- Yellow: #fbbf24 (amber-400)

## Animation & Interaction Rules

- Paper Lift: Hover uses small -translate with semi-transparent colored shadow expansion, simulating a thick paper card being gently lifted.
- Gentle Snap: Click retains the brutalist "shadow-to-zero + displacement" lineage, but transitions must use duration-200 ease-out, avoiding harsh jolts.
- Pastel Shifts: Interactive colors smoothly switch between gray, pink, and light green, without high-saturation pure color flashing.
- Soft Outlines: Input/interactive focus prefers semi-transparent colored hard-edge shadows over thicker dark border mutations.

## Forbidden

- Pure black borders border-black
- Pure black shadows rgba(0,0,0,1)
- High-saturation pure colors
- Rounded corners
- Blurred shadows
```

---

## Colors

- **Primary**: `#1a1a1a`
- **Secondary**: `#f5f5f5`
- **Accent**: `#f472b6`, `#a3e635`, `#38bdf8`, `#fbbf24`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-gray-800`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[3px_3px_0px_0px_rgba(0,0,0,0.15)]`
- Medium: `shadow-[4px_4px_0px_0px_rgba(0,0,0,0.2)]`
- Large: `shadow-[6px_6px_0px_0px_rgba(0,0,0,0.2)]`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-all duration-300`
- Hover Translate: `hover:translate-x-[2px] hover:translate-y-[2px]`


- Active: `active:translate-x-[3px] active:translate-y-[3px]`
- Focus: `focus:shadow-[4px_4px_0px_0px_rgba(56,189,248,0.3)]`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-mono`
- Mono: `font-mono`
- Hero size: `text-3xl md:text-5xl lg:text-7xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-10 md:py-16 lg:py-24`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-4 md:p-6`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `border-black`
- `shadow-sm`
- `shadow`
- `shadow-md`
- `shadow-lg`
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `bg-black`
- `text-black`
- `font-black`
- `backdrop-blur`

---

## Components

### Button

柔和版 Brutal 按钮

```tsx
<button className="
  bg-pink-400 text-white font-bold
  px-4 py-2 md:px-6 md:py-3
  border-2 border-gray-800
  shadow-[4px_4px_0px_0px_rgba(0,0,0,0.15)]
  md:shadow-[6px_6px_0px_0px_rgba(0,0,0,0.15)]
  hover:bg-pink-300
  hover:shadow-[6px_6px_0px_0px_rgba(244,114,182,0.35),10px_10px_14px_rgba(244,114,182,0.2)]
  hover:-translate-y-0.5 hover:-translate-x-0.5
  active:translate-x-[4px] active:translate-y-[4px]
  active:shadow-none
  transition-all duration-200 ease-out
  text-sm md:text-base
">
  柔和按钮
</button>

{/* 次要按钮 */}
<button className="
  bg-gray-50 text-gray-800 font-bold
  px-4 py-2 md:px-6 md:py-3
  border-2 border-gray-800
  shadow-[4px_4px_0px_0px_rgba(0,0,0,0.15)]
  hover:bg-lime-200
  hover:shadow-[6px_6px_0px_0px_rgba(163,230,53,0.3),10px_10px_14px_rgba(163,230,53,0.2)]
  hover:-translate-y-0.5 hover:-translate-x-0.5
  active:translate-x-[4px] active:translate-y-[4px] active:shadow-none
  transition-all duration-200 ease-out
">
  次要按钮
</button>
```

### Card

柔和阴影的卡片

```tsx
<div className="
  group
  bg-white
  border-2 border-gray-800
  shadow-[4px_4px_0px_0px_rgba(0,0,0,0.12)]
  md:shadow-[6px_6px_0px_0px_rgba(0,0,0,0.12)]
  hover:bg-lime-50/70
  hover:shadow-[6px_6px_0px_0px_rgba(163,230,53,0.32),10px_12px_18px_rgba(163,230,53,0.2)]
  md:hover:shadow-[8px_8px_0px_0px_rgba(163,230,53,0.32),12px_14px_20px_rgba(163,230,53,0.2)]
  hover:-translate-y-1
  transition-all duration-300 ease-out
  p-4 md:p-6
">
  <h3 className="font-bold text-lg md:text-xl text-gray-800 mb-2 transition-colors duration-200 group-hover:text-lime-700">卡片标题</h3>
  <p className="font-mono text-sm md:text-base text-gray-600">
    柔和纸张质感，保留野兽派结构但降低冲击感
  </p>
</div>
```

### Input

柔和边框的输入框

```tsx
<input
  type="text"
  placeholder="请输入..."
  className="
    w-full
    px-3 py-2 md:px-4 md:py-3
    border-2 border-gray-800
    bg-gray-50
    font-mono text-sm md:text-base text-gray-800
    focus:outline-none
    focus:shadow-[4px_4px_0px_0px_rgba(56,189,248,0.3)]
    transition-shadow
    placeholder:text-gray-400
  "
/>
```

---

## Component Recipes


### Button

Softer brutalist button with lighter shadows, pastel colors and reduced contrast

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Soft brutalist card with light gray shadows and pastel hover accents

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, pink, sky

### Input

Soft brutalist input with gray borders and pastel focus glow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, tinted

---

## Example Prompts


### Todo App

Soft brutalist task management

```
用 Neo-Brutalist Soft 风格创建一个待办事项应用，要求：
1. 整体色调：柔和的灰色边框（zinc-300），淡粉/淡蓝/淡绿背景
2. 任务卡片：无圆角，浅色硬阴影，可拖拽
3. 添加按钮：柔和彩色背景，hover 时阴影消失 + 位移
4. 复选框：方形，选中时背景变为柔和强调色
5. 分类标签：不同柔和色区分
保持野兽派的硬边缘，但用柔和色彩降低视觉冲击
```

### Notes App

Clean note-taking interface

```
用 Neo-Brutalist Soft 风格设计一个笔记应用，要求：
1. 侧边栏：笔记列表，每项有柔和色标签
2. 编辑区：大面积留白，无圆角边框
3. 工具栏：简洁图标按钮，hover 时柔和背景
4. 标签系统：柔和色彩的方形标签
5. 搜索框：zinc-300 边框，focus 时阴影出现
整体用柔和粉、蓝、绿、黄作为点缀色
```

### Personal Blog

Gentle style blog homepage

```
用 Neo-Brutalist Soft 风格创建一个个人博客，要求：
1. 导航：细灰边框，链接 hover 变柔和粉色
2. 文章卡片：白色背景，浅色硬阴影，hover 上浮
3. 标签：柔和彩色背景，无圆角
4. 侧边栏：关于我、归档、标签云
5. 页脚：简洁，细边框分隔
色彩：zinc-300 边框，强调用 pink-200, sky-200, lime-200
```

---

## Global CSS

```css
/* Neo-Brutalist Soft 全局样式 */
:root {
  --soft-pink: #f472b6;
  --soft-green: #a3e635;
  --soft-blue: #38bdf8;
  --soft-yellow: #fbbf24;
  --soft-bg: #f5f5f5;
  --soft-text: #1a1a1a;
  --soft-border: #1f2937;
}

body {
  background: var(--soft-bg);
  color: var(--soft-text);
}

/* 标题字体 - 粗体但非极黑 */
h1, h2, h3, h4, h5, h6 {
  font-weight: 700;
  letter-spacing: -0.01em;
}

/* 正文字体 */
body {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

/* 选中文字 - 柔和粉色 */
::selection {
  background: var(--soft-pink);
  color: white;
}
@keyframes neo-brutalist-soft-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes neo-brutalist-soft-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.neo-brutalist-soft-card {
  position: relative;
  overflow: hidden;
}

.neo-brutalist-soft-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(26, 26, 26, 0.05), transparent);
  pointer-events: none;
}

.neo-brutalist-soft-card:hover::before {
  opacity: 1;
}

.neo-brutalist-soft-gradient {
  background: linear-gradient(135deg, #1a1a1a, #f472b6);
}

.neo-brutalist-soft-gradient-text {
  background: linear-gradient(135deg, #1a1a1a, #f472b6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.neo-brutalist-soft-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(26, 26, 26, 0.08);
}

.neo-brutalist-soft-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.neo-brutalist-soft-animate-in {
  animation: neo-brutalist-soft-fade-in 0.5s ease-out both;
}
```
