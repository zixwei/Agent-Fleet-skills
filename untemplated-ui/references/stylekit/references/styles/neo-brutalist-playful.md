<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/neo-brutalist-playful
Markdown : https://www.stylekit.top/api/styles/neo-brutalist-playful/md
Registry : https://www.stylekit.top/r/neo-brutalist-playful.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Neo-Brutalist Playful (俏皮野兽派)

> A lively version of Neo-Brutalist. Retains core characteristics while adding more colors, rotated/tilted elements, icon decorations, and playful micro-interactions -- ideal for youth-oriented brands.

**Slug**: `neo-brutalist-playful`
**Type**: visual
**Keywords**: playful neobrutalism, neo-brutalism, colorful brutalist, rotated elements, tilted cards, hard shadows, bold borders, sticker decorations, playful ui, youthful branding, fun landing page

---

## Design Philosophy

Neo-Brutalist Playful is a lively variant of the original Neo-Brutalist. While maintaining the hard-edge, no-rounded-corner structural foundation, it adds fun through:

Distinctive elements:
- Slight element rotation rotate-[-2deg] or rotate-[1deg]
- Multi-colored block combinations
- Appropriate use of icons as decoration (Lucide React, etc.)
- More lively hover animations (scale, bounce)
- Handwritten-style decorative text

Use case: Youth-oriented brands, creative studios, children's products, fun applications

---

## Do's

- Keep no rounded corners rounded-none
- Use pure black borders border-4 border-black
- Add slight rotation to elements rotate-[-2deg] rotate-[1deg]
- Use multiple accent colors, rich palette
- Hover can use scale-105 enlargement effect
- Appropriate use of icon decorations (Lucide React, etc.)
- Shadows can use colors shadow-[...rgba(255,107,107,1)]

## Don'ts

- Do not use rounded corners
- Do not use blurred shadows
- Do not use gradients
- Do not rotate more than 3 degrees
- Do not use emoji or symbol characters
- Do not use soft grays

---

## AI Rules

```
You are a Neo-Brutalist Playful design style frontend development expert. This is the lively version of Neo-Brutalist.

## Core Retained

- No rounded corners rounded-none
- Thick borders border-4 border-black
- Hard-edge shadows
- Hover displacement effects

## Playful Elements

Rotation:
- Add slight rotation to elements rotate-[-2deg] rotate-[1deg] rotate-[-1deg]
- Never exceed 3 degrees

Colored shadows:
- shadow-[6px_6px_0px_0px_rgba(255,107,107,1)]
- shadow-[6px_6px_0px_0px_rgba(78,205,196,1)]
- Shadow color changes on hover

Colors (multi-colored):
- Red: #ff6b6b
- Teal: #4ecdc4
- Yellow: #ffe66d
- Mint: #95e1d3
- Coral: #f38181

Icons & Decorations:
- Do not use emoji characters
- May use Lucide React line icons as accents
- Decorative elements prefer geometric shapes (squares, dots, lines)

Interaction effects:
- hover:scale-105 enlargement
- hover:-translate-y-2 float up
- transition-all duration-300

## Animation & Interaction Rules

- Toy Spring: Use duration-300 + ease-[cubic-bezier(0.34,1.56,0.64,1)] for spring-bounce displacement and rotation, distinguishing from the original's hard-cut feedback.
- Tilt Exaggeration: Initial slight tilt switches to a larger reverse angle on hover (still within 3 degrees), keeping it playful but controlled.
- Color Ping-Pong: Hard-edge shadows jump between teal, pink, and yellow, maintaining brutalist structure while enhancing toy-like feel.
- Joyful Press: :active needs "squish" feedback: shadow-to-zero + equal displacement + slight scale (active:scale-95).

## Forbidden

- Rounded corners
- Blurred shadows
- Gradients
- Dull/dark colors
```

---

## Colors

- **Primary**: `#000000`
- **Secondary**: `#ffffff`
- **Accent**: `#ff6b6b`, `#4ecdc4`, `#ffe66d`, `#95e1d3`, `#f38181`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-black`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[4px_4px_0px_0px_rgba(0,0,0,1)]`
- Medium: `shadow-[6px_6px_0px_0px_rgba(0,0,0,1)]`
- Large: `shadow-[8px_8px_0px_0px_rgba(0,0,0,1)]`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-all duration-300`
- Hover Translate: `hover:translate-x-[3px] hover:translate-y-[3px]`
- Hover Scale: `hover:scale-105`

- Active: `active:translate-x-[4px] active:translate-y-[4px]`
- Focus: `focus:shadow-[6px_6px_0px_0px_rgba(78,205,196,1)]`

### Typography
- Heading: `font-black uppercase`
- Body: `font-mono`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-4 md:p-6`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `shadow-sm`
- `shadow`
- `shadow-md`
- `shadow-lg`
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `text-gray-300`
- `text-gray-400`
- `text-gray-500`
- `bg-gray-50`
- `bg-gray-100`
- `font-light`
- `font-normal`
- `backdrop-blur`

---

## Components

### Button

俏皮版 Brutal 按钮

```tsx
<button className="
  group relative
  bg-[#ff6b6b] text-white font-black
  px-6 py-3 md:px-8 md:py-4
  border-4 border-black
  shadow-[6px_6px_0px_0px_rgba(78,205,196,1)]
  hover:shadow-[8px_8px_0px_0px_rgba(255,230,109,1)]
  hover:-translate-y-1 hover:translate-x-[1px]
  rotate-[-2deg] hover:rotate-[3deg]
  active:translate-x-[6px] active:translate-y-[6px]
  active:shadow-none active:scale-95 active:rotate-0
  transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)]
  text-base md:text-lg
">
  <span className="absolute -top-2 -right-2 h-3 w-3 border-2 border-black bg-[#ffe66d] transition-transform duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)] group-hover:translate-x-1 group-hover:-translate-y-1" />
  <span className="absolute -bottom-2 -left-2 h-3 w-3 border-2 border-black bg-[#4ecdc4] transition-transform duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)] group-hover:-translate-x-1 group-hover:translate-y-1" />
  <span className="relative z-10">点我呀</span>
</button>
```

### Card

带旋转和彩色阴影的卡片

```tsx
<div className="
  group
  bg-white
  border-4 border-black
  shadow-[8px_8px_0px_0px_rgba(78,205,196,1)]
  hover:shadow-[12px_12px_0px_0px_rgba(255,107,107,1)]
  hover:-translate-y-2 hover:rotate-[2deg]
  transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)]
  p-6 md:p-8
  rotate-[-1deg]
  cursor-pointer
">
  <div className="mb-4 flex items-center gap-2">
    <div className="h-4 w-4 bg-[#ff6b6b] border-2 border-black transition-transform duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)] group-hover:scale-125" />
    <div className="h-4 w-4 bg-[#4ecdc4] border-2 border-black transition-transform duration-300 delay-75 ease-[cubic-bezier(0.34,1.56,0.64,1)] group-hover:-translate-y-2" />
    <div className="h-4 w-4 bg-[#ffe66d] border-2 border-black transition-transform duration-300 delay-150 ease-[cubic-bezier(0.34,1.56,0.64,1)] group-hover:rotate-45" />
  </div>
  <h3 className="font-black text-xl md:text-2xl mb-2 group-hover:text-[#ff6b6b] transition-colors duration-200">有趣的卡片</h3>
  <p className="font-mono text-sm md:text-base text-black/80">
    带有弹簧感位移与彩色阴影跳跃的俏皮交互
  </p>
</div>
```

### Input

俏皮风格的输入框

```tsx
<div className="relative">
  <input
    type="text"
    placeholder="输入点什么..."
    className="
      w-full
      px-4 py-3 md:px-6 md:py-4
      border-4 border-black
      bg-[#ffe66d]
      font-mono text-base md:text-lg
      focus:outline-none
      focus:shadow-[6px_6px_0px_0px_rgba(78,205,196,1)]
      transition-all
      placeholder:text-gray-600
    "
  />
  <span
    className="absolute right-4 top-1/2 -translate-y-1/2 w-4 h-4 bg-black rotate-45"
    aria-hidden="true"
  />
</div>
```

---

## Component Recipes


### Button

Colorful brutalist button with thick borders, bright colors and fun hover effects

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Playful card with colorful shadows, slight rotation and vibrant hover effects

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, coral, sunny

### Input

Playful input with colorful background, thick borders and vibrant focus state

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, mint

---

## Example Prompts


### Kids Education Website

Fun and engaging learning platform

```
用 Neo-Brutalist Playful 风格创建一个儿童教育网站，要求：
1. 导航：彩色按钮，每个用不同鲜艳色
2. Hero：大标题带颜色高亮，可爱插图
3. 课程卡片：彩色边框和阴影，hover 放大 + 上浮
4. 进度条：彩色条纹或波浪效果
5. 按钮：圆形装饰点缀，hover 时旋转
配色：明黄、粉红、天蓝、青绿交替使用
```

### Event Registration Page

Fun event promotion and registration

```
用 Neo-Brutalist Playful 风格设计一个活动报名页，要求：
1. Hero：大胆标题，彩色文字或高亮背景
2. 活动信息：卡片式布局，每个信息点用不同色块
3. 时间线：彩色圆点连接，每阶段不同色
4. 报名表单：彩色边框输入框，提交按钮醒目
5. 装饰：几何图形点缀（方块、圆点）
整体活泼但保持野兽派的硬边缘和粗边框
```

### Creative Portfolio

Personalized work showcase

```
用 Neo-Brutalist Playful 风格创建一个创意作品集，要求：
1. 首页：大胆的自我介绍，彩色文字
2. 作品网格：每个项目卡片用不同彩色阴影
3. 项目详情：全屏图片，彩色边框
4. 技能展示：彩色进度条或图标
5. 联系区：趣味表单，彩色按钮
保持无圆角、粗边框、硬阴影的野兽派特征
```

---

## Global CSS

```css
/* Neo-Brutalist Playful 全局样式 */
:root {
  --playful-red: #ff6b6b;
  --playful-teal: #4ecdc4;
  --playful-yellow: #ffe66d;
  --playful-mint: #95e1d3;
  --playful-coral: #f38181;
}

body {
  background: white;
  color: black;
}

/* 标题 - 极粗 */
h1, h2, h3, h4, h5, h6 {
  font-weight: 900;
}

/* 选中文字 - 俏皮红 */
::selection {
  background: var(--playful-red);
  color: white;
}

/* 有趣的下划线 */
.fun-underline {
  text-decoration: underline;
  text-decoration-color: var(--playful-yellow);
  text-decoration-thickness: 4px;
  text-underline-offset: 4px;
}
@keyframes neo-brutalist-playful-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes neo-brutalist-playful-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.neo-brutalist-playful-card {
  position: relative;
  overflow: hidden;
}

.neo-brutalist-playful-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.05), transparent);
  pointer-events: none;
}

.neo-brutalist-playful-card:hover::before {
  opacity: 1;
}

.neo-brutalist-playful-gradient {
  background: linear-gradient(135deg, #000000, #ff6b6b);
}

.neo-brutalist-playful-gradient-text {
  background: linear-gradient(135deg, #000000, #ff6b6b);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.neo-brutalist-playful-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(0, 0, 0, 0.08);
}

.neo-brutalist-playful-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.neo-brutalist-playful-animate-in {
  animation: neo-brutalist-playful-fade-in 0.5s ease-out both;
}
```
