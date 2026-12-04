<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/pixel-art
Markdown : https://www.stylekit.top/api/styles/pixel-art/md
Registry : https://www.stylekit.top/r/pixel-art.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Pixel Art (像素艺术风)

> A retro 8-bit pixel game style with no border radii, pixelated borders, hard-edge shadows, and vivid 8-bit color palettes, ideal for games, retro apps, and indie developer projects.

**Slug**: `pixel-art`
**Type**: visual
**Keywords**: pixel art, 8-bit design, retro game website, pixelated ui, pixel font, hard-edge shadows, 8-bit color palette, image-rendering pixelated, arcade style, indie game website

---

## Design Philosophy

Pixel Art is a retro design style originating from early video games, evoking nostalgic feelings for classic games through pixelated visual elements, hard-edge shadows, and vivid 8-bit color palettes.

Core principles:
- Pixel feel: All elements present pixelated sharp edges
- Hard-edge shadows: Pure color offset shadows simulate pixel effects
- 8-bit palette: Classic game console color palettes
- Nostalgic emotion: Evoke fond memories of classic games

---

## Do's

- Use no border radii rounded-none
- Use thick borders border-4
- Use hard-edge shadows shadow-[4px_4px_0_color]
- Use 8-bit palette colors
- Use pixel fonts or monospace fonts
- Shadow disappears and element displaces on button press
- Absolute Zero: use `transition-none` throughout -- pixel games run on a state machine, all visual state changes are instantaneous hard cuts
- Palette Swap: hover directly replaces the primary palette color with another 8-bit color (e.g., `hover:bg-[#29adff]` replacing red with blue), no gradients or opacity fades
- Pixel Perfect Drop: active state must be `active:translate-x-[4px] active:translate-y-[4px] active:shadow-none` -- displacement amount MUST exactly equal the shadow offset size

## Don'ts

- Do NOT use any border radii
- Do NOT use gradients
- Do NOT use soft shadows
- Do NOT use overly complex colors
- Do NOT use thin borders
- Do NOT use any transition-* except transition-none (pixel games are state machines, not animation engines)
- Do NOT use opacity transitions or intermediate states in Palette Swap (color switches must be hard cuts)
- Do NOT make active displacement smaller than shadow offset (Pixel Perfect Drop requires exact alignment, otherwise pixel feel is broken)

---

## AI Rules

```
You are a Pixel Art design style frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using any border radii rounded-* (must be rounded-none)
- Using gradients bg-gradient-*
- Using soft shadows shadow-lg, shadow-xl
- Using thin borders border, border-2
- Using non-8-bit palette colors

## Must Follow

- No border radii rounded-none
- Thick borders border-4 border-[#1a1c2c]
- Hard-edge shadows shadow-[4px_4px_0_#1a1c2c]
- 8-bit palette colors
- Uppercase letters uppercase
- Button press effects

## Color Palette (PICO-8)

Primary:
- Dark blue-black: #1a1c2c
- Light gray: #f4f4f4

Accent colors:
- Red: #ff004d
- Green: #00e436
- Blue: #29adff
- Yellow: #ffec27
- Orange: #ffa300
- Pink: #ff77a8
- Purple: #7e2553

## Shadows

Standard shadow: shadow-[4px_4px_0_#1a1c2c]
Hover shadow: shadow-[2px_2px_0_#1a1c2c]
Colored shadow: shadow-[4px_4px_0_#ff004d]

## Button Interaction

Normal: shadow-[4px_4px_0_#1a1c2c]
Hover: translate-x-1 translate-y-1 shadow-[2px_2px_0_#1a1c2c]
Pressed: translate-x-1 translate-y-1 shadow-none

## Self-Check

After generating code, verify:
1. No border radii anywhere
2. Using thick borders border-4
3. Using hard-edge shadows
4. Colors from 8-bit palette
5. Overall feel is retro and pixelated

## Animation & Interaction Rules

- Absolute Zero: Every element must use `transition-none` -- pixel games run on a state machine, not an animation engine. All visual changes are instantaneous hard cuts with no easing.
- Palette Swap: Hover replaces the primary palette color with another 8-bit color directly (e.g., `hover:bg-[#29adff]` replacing red with blue). Never use opacity transitions or intermediate states.
- Pixel Perfect Drop: Active state must be `active:translate-x-[4px] active:translate-y-[4px] active:shadow-none` -- the pixel displacement amount MUST exactly equal the shadow offset. Mismatched values break the illusion.
- Outline Focus: Focus state uses inner color shadow instead of modern ring glow: `focus:shadow-[inset_0_0_0_3px_#29adff]`.
```

---

## Colors

- **Primary**: `#1a1c2c`
- **Secondary**: `#f4f4f4`
- **Accent**: `#ff004d`, `#00e436`, `#29adff`, `#ffec27`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-[#1a1c2c]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[2px_2px_0_#1a1c2c]`
- Medium: `shadow-[4px_4px_0_#1a1c2c]`
- Large: `shadow-[6px_6px_0_#1a1c2c]`
- Hover: `hover:shadow-[2px_2px_0_#1a1c2c]`

### Interaction
- Transition: `transition-transform duration-100`
- Hover Translate: `hover:translate-x-1 hover:translate-y-1`


- Active: `active:translate-x-1 active:translate-y-1 active:shadow-none`
- Focus: `focus:shadow-[4px_4px_0_#1a1c2c]`

### Typography
- Heading: `font-bold uppercase tracking-wider text-[#1a1c2c]`
- Body: `text-[#1a1c2c]`
- Mono: `font-mono text-[#1a1c2c]`
- Hero size: `text-3xl md:text-5xl`
- H1: `text-2xl md:text-4xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-base`
- Small: `text-sm`

### Spacing
- Section: `py-12 md:py-20`
- Container: `px-4 md:px-8`
- Card: `p-4 md:p-6`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-gradient-to-r`
- `bg-gradient-to-br`

---

## Components

### Button

像素风格按钮，Palette Swap 硬切配色 + Pixel Perfect Drop 完全对齐位移

```tsx
<button className="
  px-6 py-3
  bg-[#ff004d]
  border-[4px] border-[#1a1c2c]
  rounded-none
  text-white font-bold uppercase tracking-widest
  shadow-[4px_4px_0_#1a1c2c]
  hover:bg-[#29adff]
  hover:shadow-[4px_4px_0_#ff004d]
  active:translate-x-[4px] active:translate-y-[4px]
  active:shadow-none
  transition-none
">
  START
</button>
```

### Card

像素风格卡片，Palette Swap 边框颜色切换 + 标题颜色硬切，全程 transition-none

```tsx
<div className="group p-6 bg-white border-[4px] border-[#1a1c2c] rounded-none shadow-[4px_4px_0_#1a1c2c] hover:border-[#ff004d] hover:shadow-[4px_4px_0_#ff004d] transition-none cursor-pointer">
  <h3 className="text-2xl font-bold uppercase text-[#1a1c2c] mb-2 group-hover:text-[#ff004d] transition-none">
    LEVEL 1
  </h3>
  <p className="text-[#5f574f] font-mono group-hover:text-[#1a1c2c] transition-none">
    PRESS START TO ENTER THE PIXEL WORLD.
  </p>
</div>
```

### Input

像素风格输入框

```tsx
<input
  type="text"
  placeholder="ENTER NAME..."
  className="
    w-full px-4 py-3
    bg-white
    border-4 border-[#1a1c2c]
    rounded-none
    text-[#1a1c2c] placeholder-[#8b8680]
    font-mono uppercase
    focus:outline-none focus:shadow-[inset_0_0_0_2px_#29adff]
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Retro pixel-style button with hard edges and 8-bit aesthetics

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Pixel grid card with retro game-style borders

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, accent, dark

### Input

Pixel-style input with sharp corners and mono font

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, dark

---

## Example Prompts


### Game Main Menu

Pixel art game menu

```
用 Pixel Art 风格创建一个游戏主菜单，要求：
1. 背景：深色 #1a1c2c
2. 标题：大号像素字体，黄色闪烁
3. 菜单项：START, OPTIONS, CREDITS
4. 按钮：红色背景，硬边阴影，按下效果
5. 装饰：像素化的星星或图案
```

### High Scores

Pixel art leaderboard

```
用 Pixel Art 风格设计一个得分排行榜，要求：
1. 标题：HIGH SCORES，黄色大字
2. 列表：排名、玩家名、分数
3. 边框：粗像素边框
4. 配色：使用 8-bit 调色板
5. 底部：返回按钮
```

### Portfolio Showcase

Generate a portfolio showcase in Pixel Art style

```
Create a portfolio showcase page using Pixel Art style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Pixel Art 全局样式 */

:root {
  --pixel-dark: #1a1c2c;
  --pixel-light: #f4f4f4;
  --pixel-red: #ff004d;
  --pixel-green: #00e436;
  --pixel-blue: #29adff;
  --pixel-yellow: #ffec27;
  --pixel-orange: #ffa300;
  --pixel-pink: #ff77a8;
  --pixel-purple: #7e2553;
}

/* 像素化渲染 */
.pixel-render {
  image-rendering: pixelated;
  image-rendering: crisp-edges;
}

/* 像素字体（需要引入 Press Start 2P 字体） */
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

.pixel-font {
  font-family: 'Press Start 2P', monospace;
}

/* 像素边框 */
.pixel-border {
  border: 4px solid var(--pixel-dark);
  border-radius: 0;
}

/* 像素阴影 */
.pixel-shadow {
  box-shadow: 4px 4px 0 var(--pixel-dark);
}

/* 像素按钮效果 */
.pixel-button {
  border: 4px solid var(--pixel-dark);
  border-radius: 0;
  box-shadow: 4px 4px 0 var(--pixel-dark);
  transition: all 0.1s ease;
}

.pixel-button:hover {
  transform: translate(2px, 2px);
  box-shadow: 2px 2px 0 var(--pixel-dark);
}

.pixel-button:active {
  transform: translate(4px, 4px);
  box-shadow: none;
}

/* 像素闪烁动画 */
@keyframes pixel-blink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0; }
}

.pixel-blink {
  animation: pixel-blink 1s step-end infinite;
}
.pixel-art-card {
  position: relative;
  overflow: hidden;
}

.pixel-art-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(26, 28, 44, 0.05), transparent);
  pointer-events: none;
}

.pixel-art-card:hover::before {
  opacity: 1;
}

.pixel-art-gradient {
  background: linear-gradient(135deg, #1a1c2c, #ff004d);
}

.pixel-art-gradient-text {
  background: linear-gradient(135deg, #1a1c2c, #ff004d);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.pixel-art-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(26, 28, 44, 0.08);
}

.pixel-art-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.pixel-art-animate-in {
  animation: pixel-art-fade-in 0.5s ease-out both;
}
```
