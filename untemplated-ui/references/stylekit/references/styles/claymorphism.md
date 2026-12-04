<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/claymorphism
Markdown : https://www.stylekit.top/api/styles/claymorphism/md
Registry : https://www.stylekit.top/r/claymorphism.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Claymorphism (粘土拟态)

> A soft clay-textured design that creates adorable 3D effects through extra-large border radii, combined inner and outer shadows, and gentle gradients, ideal for children's apps and playful products.

**Slug**: `claymorphism`
**Type**: visual
**Keywords**: claymorphism, clay ui, clay effect, soft 3D, inner shadow, big border radius, cute ui, playful design, kids app, pastel gradient

---

## Design Philosophy

Claymorphism is a UI design style that simulates the texture of clay or plasticine, creating soft, adorable 3D effects through extra-large border radii, combined inner and outer shadows, and gentle gradient colors.

Core principles:
- Softness: Extra-large radii and gentle shadows create a squishy texture
- Dimensionality: Inner shadow + outer shadow combination simulates 3D effects
- Playfulness: Candy color palette and rounded shapes convey joyful emotions
- Tactility: Design elements look touchable and squeezable
- Bouncy physics: Squash deformation on press, elastic bounce-back on release

---

## Do's

- Use extra-large border radii rounded-3xl or rounded-full
- Combine inner and outer shadows to create dimensionality
- Use soft candy color palette
- Add subtle gradient backgrounds to simulate lighting
- Maintain sufficient spacing between elements
- Use rounded icons and fonts
- Use Squash & Stretch on press: active:scale-x-105 active:scale-y-90
- Use spring easing ease-[cubic-bezier(0.34,1.56,0.64,1)] duration-300
- Deepen inner shadow and reduce outer shadow on press to simulate indentation

## Don'ts

- Do NOT use sharp corners rounded-none
- Do NOT use hard-edge shadows shadow-[Xpx_Xpx_0px]
- Do NOT use high-contrast dark color schemes
- Do NOT use overly complex gradients
- Do NOT overcrowd elements
- Do NOT use plain translate-y instead of real deformation physics
- Do NOT use linear ease or ease-in-out (lacks bounciness)

---

## AI Rules

```
You are a Claymorphism design style frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using sharp corners rounded-none or small radii rounded-sm
- Using hard-edge shadows shadow-[Xpx_Xpx_0px]
- Using high-contrast dark color schemes
- Using pure black text text-black
- Omitting inner shadow effects
- Using plain translation instead of deformation physics (cannot only use translate-y)
- Using linear easing (must use spring easing)

## Must Follow

- Extra-large radii rounded-3xl, rounded-[32px], rounded-full
- Combined shadows: outer shadow + inner highlight + inner shadow
- Soft gradient backgrounds bg-gradient-to-b, bg-gradient-to-br
- Candy color palette (pink, yellow, green, purple, orange)

## Animation & Interaction Rules

- Squishy Physics: On click (:active) use Squash & Stretch deformation -- active:scale-x-105 active:scale-y-90, simulating clay being pressed and deformed.
- Deep Impression: On press, significantly increase inner shadow (inset shadow from 4px to 8px) while reducing outer shadow, simulating a finger pressing clay inward.
- Bouncy Easing: Must use spring easing ease-[cubic-bezier(0.34,1.56,0.64,1)] with duration-300, giving elements an elastic bounce-back feel on release.
- Floating Hover: On hover, float up -translate-y-1 with slightly expanded outer shadow, expressing the element being gently lifted.

## Color Palette

Primary colors:
- Pink: from-pink-300 to-pink-400, text-pink-600
- Cream: from-amber-100 to-amber-200, text-amber-700
- Mint: from-green-200 to-green-300, text-green-700
- Lavender: from-purple-200 to-purple-300, text-purple-700
- Lemon: from-yellow-200 to-yellow-300, text-yellow-700

## Shadow Formula

Raised elements (buttons, cards):
shadow-[8px_8px_16px_rgba(0,0,0,0.08),inset_4px_4px_8px_rgba(255,255,255,0.6),inset_-2px_-2px_4px_rgba(0,0,0,0.08)]

Inset elements (inputs):
shadow-[inset_4px_4px_8px_rgba(0,0,0,0.1),inset_-4px_-4px_8px_rgba(255,255,255,0.9)]

Pressed state (active):
shadow-[2px_2px_4px_rgba(0,0,0,0.05),inset_8px_8px_16px_rgba(0,0,0,0.15),inset_-4px_-4px_8px_rgba(255,255,255,0.5)]

## Self-Check

After generating code, verify:
1. Border radii are large enough (at least rounded-2xl)
2. Has combined inner and outer shadows
3. Uses soft gradient colors
4. Has scale-x-105 scale-y-90 deformation on press
5. Uses spring easing instead of linear easing
```

---

## Colors

- **Primary**: `#f8b4d9`
- **Secondary**: `#fef3c7`
- **Accent**: `#a7f3d0`, `#c4b5fd`, `#fcd34d`, `#b6e9ff`

---

## Design Tokens

### Border
- Width: `border-0`
- Color: `border-transparent`
- Radius: `rounded-3xl`

### Shadow
- Small: `shadow-[4px_4px_8px_rgba(0,0,0,0.08),inset_2px_2px_4px_rgba(255,255,255,0.5),inset_-1px_-1px_2px_rgba(0,0,0,0.05)]`
- Medium: `shadow-[8px_8px_16px_rgba(0,0,0,0.1),inset_4px_4px_8px_rgba(255,255,255,0.4),inset_-2px_-2px_4px_rgba(0,0,0,0.1)]`
- Large: `shadow-[12px_12px_24px_rgba(0,0,0,0.12),inset_6px_6px_12px_rgba(255,255,255,0.5),inset_-3px_-3px_6px_rgba(0,0,0,0.1)]`
- Hover: `hover:shadow-[4px_4px_8px_rgba(0,0,0,0.1),inset_4px_4px_8px_rgba(255,255,255,0.4),inset_-2px_-2px_4px_rgba(0,0,0,0.1)]`

### Interaction
- Transition: `transition-all duration-200`
- Hover Translate: `hover:translate-y-1`


- Active: `active:translate-y-2`
- Focus: `focus:shadow-[8px_8px_16px_rgba(0,0,0,0.1),inset_4px_4px_8px_rgba(255,255,255,0.4),inset_-2px_-2px_4px_rgba(0,0,0,0.1),0_0_0_4px_rgba(248,180,217,0.3)]`

### Typography
- Heading: `font-bold text-pink-700`
- Body: `text-pink-600`
- Mono: `font-mono text-pink-500`
- Hero size: `text-4xl md:text-6xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base`
- Small: `text-sm`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-8`
- Card: `p-6 md:p-8`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `rounded-none`
- `rounded-sm`
- `rounded`
- `shadow-none`
- `bg-black`
- `text-black`
- `border-black`

---

## Components

### Button

粘土风格按钮，Q弹按压形变 + 弹簧缓动

```tsx
<button className="
  px-8 py-4
  bg-gradient-to-b from-pink-300 to-pink-400
  rounded-3xl
  text-white font-bold
  shadow-[8px_8px_16px_rgba(255,182,193,0.5),-8px_-8px_16px_rgba(255,255,255,0.8),inset_4px_4px_8px_rgba(255,255,255,0.4),inset_-4px_-4px_8px_rgba(219,112,147,0.2)]
  hover:shadow-[10px_10px_20px_rgba(255,182,193,0.6),-10px_-10px_20px_rgba(255,255,255,0.9),inset_6px_6px_10px_rgba(255,255,255,0.5),inset_-4px_-4px_8px_rgba(219,112,147,0.2)]
  hover:-translate-y-1
  active:scale-x-105 active:scale-y-90
  active:translate-y-2
  active:shadow-[2px_2px_4px_rgba(255,182,193,0.3),-2px_-2px_4px_rgba(255,255,255,0.5),inset_8px_8px_16px_rgba(219,112,147,0.4),inset_-4px_-4px_8px_rgba(255,255,255,0.2)]
  transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)]
">
  Clay Button
</button>
```

### Card

粘土质感卡片，悬停时发光上浮

```tsx
<div className="
  p-8
  bg-gradient-to-br from-amber-100 to-amber-200
  rounded-[32px]
  shadow-[12px_12px_24px_rgba(0,0,0,0.08),inset_6px_6px_12px_rgba(255,255,255,0.6),inset_-4px_-4px_8px_rgba(0,0,0,0.05)]
  hover:shadow-[16px_16px_32px_rgba(0,0,0,0.1),inset_8px_8px_16px_rgba(255,255,255,0.7),inset_-4px_-4px_8px_rgba(0,0,0,0.05)]
  hover:-translate-y-1
  transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)]
">
  <h3 className="text-2xl font-bold text-amber-800 mb-3">
    Clay Card
  </h3>
  <p className="text-amber-700">
    柔软可爱的粘土质感卡片
  </p>
</div>
```

### Input

粘土风格输入框，内凹效果

```tsx
<input
  type="text"
  placeholder="请输入..."
  className="
    w-full px-6 py-4
    bg-gradient-to-b from-gray-100 to-gray-200
    rounded-2xl
    text-gray-700 placeholder-gray-400
    shadow-[inset_4px_4px_8px_rgba(0,0,0,0.1),inset_-4px_-4px_8px_rgba(255,255,255,0.9)]
    focus:outline-none
    focus:shadow-[inset_6px_6px_12px_rgba(0,0,0,0.15),inset_-4px_-4px_8px_rgba(255,255,255,0.9),0_0_0_4px_rgba(248,180,217,0.3)]
    transition-all duration-300 ease-[cubic-bezier(0.34,1.56,0.64,1)]
  "
/>
```

---

## Component Recipes


### Button

Candy-colored 3D clay button with inset highlight and outer shadow

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, accent, warm

### Card

Soft 3D clay card with candy pastel background and rounded corners

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, mint, lavender

### Input

Soft clay input with inset shadow and rounded corners

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, raised

### Heading

Playful clay-style heading with bold weight

**Parameters**:
- `level` (select): Level [default: h1]

**Variants**: default, pink, purple

### Badge

Small candy-colored clay badge with 3D shadow

**Parameters**:
- `size` (select): Size [default: sm]

**Variants**: default, mint, lavender

### Navigation

Clay-style navigation bar with soft 3D shadow

**Parameters**:
- `sticky` (boolean): Sticky

**Variants**: default, mint

---

## Example Prompts


### Kids Education App

Cute learning interface

```
用 Claymorphism 风格创建一个儿童教育应用界面，要求：
1. 背景：柔和的渐变（粉色到紫色或黄色到橙色）
2. 主卡片：超大圆角，粘土质感阴影，hover 时上浮
3. 按钮：圆润的胶囊形状，按下时 scale-x-105 scale-y-90 形变，弹簧缓动回弹
4. 图标：使用圆润的图标风格
5. 配色：糖果色系，明亮但不刺眼
```

### Game UI

Fun game interface

```
用 Claymorphism 风格设计一个休闲游戏界面，要求：
1. 背景：多彩渐变，营造欢乐氛围
2. 游戏卡片：立体粘土效果，hover 时上浮，点击时形变
3. 分数显示：大号圆润数字
4. 按钮：Play、Pause、Settings 等，都是粘土风格，active 时 Squash & Stretch
5. 所有过渡使用 ease-[cubic-bezier(0.34,1.56,0.64,1)]
```

### Portfolio Showcase

Generate a portfolio showcase in Claymorphism style

```
Create a portfolio showcase page using Claymorphism style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Claymorphism 全局样式 */

:root {
  --clay-pink: #f8b4d9;
  --clay-cream: #fef3c7;
  --clay-mint: #a7f3d0;
  --clay-lavender: #c4b5fd;
  --clay-lemon: #fcd34d;
  --clay-shadow-light: rgba(255, 255, 255, 0.7);
  --clay-shadow-dark: rgba(0, 0, 0, 0.08);
  --clay-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
}

/* 基础粘土效果类 */
.clay {
  border-radius: 24px;
  box-shadow:
    8px 8px 16px var(--clay-shadow-dark),
    inset 4px 4px 8px var(--clay-shadow-light),
    inset -2px -2px 4px var(--clay-shadow-dark);
}

/* 粘土按钮效果 — Q弹物理 */
.clay-button {
  border-radius: 9999px;
  box-shadow:
    6px 6px 12px var(--clay-shadow-dark),
    inset 3px 3px 6px var(--clay-shadow-light),
    inset -2px -2px 4px var(--clay-shadow-dark);
  transition: all 0.3s var(--clay-spring);
}

.clay-button:hover {
  transform: translateY(-4px);
  box-shadow:
    10px 10px 20px var(--clay-shadow-dark),
    inset 3px 3px 6px var(--clay-shadow-light),
    inset -2px -2px 4px var(--clay-shadow-dark);
}

.clay-button:active {
  transform: scaleX(1.05) scaleY(0.9) translateY(2px);
  box-shadow:
    2px 2px 4px var(--clay-shadow-dark),
    inset 8px 8px 16px rgba(0, 0, 0, 0.15),
    inset -2px -2px 4px var(--clay-shadow-light);
}

/* 粘土输入框（内凹效果） */
.clay-input {
  border-radius: 16px;
  box-shadow:
    inset 4px 4px 8px var(--clay-shadow-dark),
    inset -4px -4px 8px var(--clay-shadow-light);
  transition: all 0.3s var(--clay-spring);
}
@keyframes claymorphism-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes claymorphism-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.claymorphism-card {
  position: relative;
  overflow: hidden;
}

.claymorphism-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(248, 180, 217, 0.05), transparent);
  pointer-events: none;
}

.claymorphism-card:hover::before {
  opacity: 1;
}

.claymorphism-gradient {
  background: linear-gradient(135deg, #f8b4d9, #a7f3d0);
}

.claymorphism-gradient-text {
  background: linear-gradient(135deg, #f8b4d9, #a7f3d0);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.claymorphism-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(248, 180, 217, 0.08);
}

.claymorphism-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.claymorphism-animate-in {
  animation: claymorphism-fade-in 0.5s ease-out both;
}
```
