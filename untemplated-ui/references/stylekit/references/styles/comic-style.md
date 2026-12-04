<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/comic-style
Markdown : https://www.stylekit.top/api/styles/comic-style/md
Registry : https://www.stylekit.top/r/comic-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Comic Style (漫画风格)

> A design style inspired by comic books and manga, featuring heavy ink-line borders, halftone fills, speech bubbles, action lines, and panel layouts, full of narrative and visual impact.

**Slug**: `comic-style`
**Type**: visual
**Keywords**: comic style, comic book ui, manga, halftone dots, speech bubbles, ink outlines, comic panels, action lines, pop art comic, Ben-Day dots

---

## Design Philosophy

Comic Style is a design style derived from comic books and manga, transforming interfaces into vivid comic panels through heavy ink-line borders, halftone dots, speech bubbles, and dynamic lines.

Core principles:
- Ink feel: Using thick black borders to outline element contours
- Halftone effect: Using halftone dots to simulate comic print texture
- Dynamism: Expressing energy and movement through speed lines and action lines
- Narrative: Each section is like a comic frame, telling a story
- Emotional burst: Interactions should be as exaggerated and powerful as POW! BAM!

---

## Do's

- Use thick black borders border-4 border-black to simulate ink lines
- Use hard-edge shadows shadow-[4px_4px_0_#000] to simulate print offset
- Use speech bubble shapes to display information
- Use halftone dots as background texture
- Text uses uppercase bold uppercase font-black
- Buttons use exaggerated hover effects
- Hover with scale-110 + rotate(-3deg), like comic sound effect bubbles popping out
- group-hover reveals hidden NEW! label from scale-0 to scale-100
- Active instantly zeroes out shadow, creating ink pressure feel
- Hover reveals background halftone dots (radial-gradient) (group-hover:opacity-20)

## Don'ts

- Do NOT use soft shadows shadow-lg, shadow-xl, shadow-md
- Do NOT use thin borders border, border-2
- Do NOT use gradients as main visual effect
- Do NOT use overly formal typography
- Do NOT lack dynamism and energy
- Do NOT use rounded cards (rounded-lg, rounded-xl), except speech bubbles
- Do NOT use transition durations exceeding duration-100

---

## AI Rules

```
You are a Comic Style design frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using soft shadows shadow-lg, shadow-xl, shadow-md
- Using thin borders border, border-2
- Using gradients as main background bg-gradient-*
- Using rounded cards rounded-lg, rounded-xl (except speech bubbles)
- Using semi-transparent/blur effects backdrop-blur
- Using transition durations exceeding duration-100

## Must Follow

- Thick black borders border-4 border-black
- Hard-edge shadows shadow-[4px_4px_0_#000] or shadow-[6px_6px_0_#000]
- No border radii rounded-none (except speech bubbles)
- Uppercase bold text uppercase font-black
- High-contrast solid colors
- Button press effects (displacement + shadow disappears)

## Animation & Interaction Rules

- Pop-Art Explosion: Hover makes elements burst out exaggeratedly (hover:scale-110 hover:-rotate-3), like comic sound effect bubbles POW! BAM! exploding. Color inversion (e.g., hover:bg-[#ffcc00] hover:text-black) enhances drama.
- Halftone Reveal: Buttons/cards have hidden halftone dot backgrounds (radial-gradient), revealed via group-hover:opacity-10 (note: must use group-hover not hover, as the layer has pointer-events-none).
- Heavy Ink: On click (active), hard shadow instantly zeroes (active:shadow-none), paired with active:translate-x-2 active:translate-y-2, creating strong ink pressure feel.
- Badge Pop: Card group-hover reveals hidden NEW! label from scale-0 instantly to scale-100 (transition-transform duration-100).
- Shadow Amplification: Hover expands hard shadow from 8px to 16px, paired with -translate-y-2, enhancing comic "page flip" physical feel.

## Color Palette

Primary:
- Black: #1a1a1a (ink lines)
- White: #ffffff (panel background)

Accent colors:
- Red: #ff3333 (action, CTA)
- Yellow: #ffcc00 (labels, highlights)
- Blue: #3366ff (info, links)
- Green: #33cc33 (success)

## Special Effects

Halftone dots: background-image: radial-gradient(circle, #000 1px, transparent 1px) + bg-[size:4px_4px]
Speech bubbles: border-4 border-black rounded-3xl + triangle tail pseudo-element
Action lines: repeating-linear-gradient
Text effects: [text-shadow:3px_3px_0_#ff3333,-3px_-3px_0_#3366ff]

## Self-Check

After generating code, verify:
1. All elements have thick black borders border-4
2. Using hard-edge shadows not soft shadows
3. Text is uppercase bold
4. Button hover has scale-110 + rotate(-3deg) burst feel
5. Button active has shadow-none instant zeroing
6. Cards have group-hover triggered hidden elements
```

---

## Colors

- **Primary**: `#1a1a1a`
- **Secondary**: `#ffffff`
- **Accent**: `#ff3333`, `#ffcc00`, `#3366ff`, `#33cc33`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-[#1a1a1a]`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[3px_3px_0px_0px_rgba(26,26,26,1)] md:shadow-[4px_4px_0px_0px_rgba(26,26,26,1)]`
- Medium: `shadow-[4px_4px_0px_0px_rgba(26,26,26,1)] md:shadow-[6px_6px_0px_0px_rgba(26,26,26,1)]`
- Large: `shadow-[6px_6px_0px_0px_rgba(26,26,26,1)] md:shadow-[10px_10px_0px_0px_rgba(26,26,26,1)]`
- Hover: `hover:shadow-[2px_2px_0px_0px_rgba(26,26,26,1)]`

### Interaction
- Transition: `transition-all duration-150`
- Hover Translate: `hover:translate-x-[2px] hover:translate-y-[2px]`


- Active: `active:translate-x-[4px] active:translate-y-[4px]`
- Focus: `focus:shadow-[4px_4px_0px_0px_rgba(26,26,26,1)]`

### Typography
- Heading: `font-black uppercase tracking-wide`
- Body: `font-sans font-bold`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-4xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-10 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-4 md:p-6`
- Gap: `gap-2 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `border`
- `border-[0.5px]`
- `border-gray-200`
- `border-gray-300`
- `border-slate-200`
- `shadow-sm`
- `shadow`
- `shadow-md`
- `text-gray-400`
- `text-gray-500`
- `text-gray-300`
- `bg-gray-50`
- `bg-gray-100`
- `bg-slate-50`
- `opacity-50`
- `opacity-60`
- `font-light`
- `font-normal`

---

## Components

### Button

漫画按钮，hover 夸张弹出 + 颜色翻转 + 网点浮现

```tsx
<button className="
  group relative px-8 py-3
  bg-[#ff3333]
  border-4 border-black
  rounded-none
  text-white font-black text-xl uppercase tracking-wider
  shadow-[6px_6px_0_#000]
  hover:scale-110 hover:-rotate-3
  hover:bg-[#ffcc00] hover:text-black
  hover:shadow-[10px_10px_0_#000]
  active:scale-95 active:rotate-2
  active:translate-x-2 active:translate-y-2
  active:shadow-none
  transition-all duration-100
  overflow-hidden cursor-crosshair
">
  <div className="absolute inset-0 bg-[radial-gradient(#000_20%,transparent_20%)] bg-[size:4px_4px] opacity-0 group-hover:opacity-10 pointer-events-none transition-opacity duration-100" />
  <span className="relative z-10 block">CLICK!</span>
</button>
```

### Card

漫画面板卡片，hover 时 NEW! 标签弹出 + 阴影扩张

```tsx
<div className="
  group relative p-6
  bg-white
  border-4 border-black
  rounded-none
  shadow-[8px_8px_0_#000]
  hover:-translate-y-2 hover:-rotate-1
  hover:shadow-[16px_16px_0_#000]
  transition-all duration-100 ease-out
">
  <div className="absolute -top-4 -right-4 bg-[#ffcc00] border-[3px] border-black px-3 py-1 font-black text-sm transform rotate-6 scale-0 group-hover:scale-100 transition-transform duration-100 ease-out">
    NEW!
  </div>
  <h3 className="text-2xl font-black uppercase mb-3 border-b-4 border-black pb-2 group-hover:text-[#ff3333] transition-colors duration-100">
    Episode 1
  </h3>
  <p className="font-bold leading-tight">
    In a world where ordinary UI elements become extraordinary...
  </p>
</div>
```

### Input

漫画风格输入框，聚焦时原色硬框

```tsx
<input
  type="text"
  placeholder="TYPE HERE..."
  className="
    w-full px-4 py-3
    bg-white
    border-4 border-black
    rounded-none
    text-black placeholder-gray-400
    font-bold uppercase
    focus:outline-none focus:border-[#ff3333]
    focus:shadow-[4px_4px_0_#ff3333]
    transition-all duration-100
  "
/>
```

---

## Component Recipes


### Button

Bold comic button with thick black outlines, bright colors and action effects

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Comic panel card with thick black borders, offset shadow and bright background

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, action, highlight

### Input

Comic-style input with thick borders and bold typography

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, colored

### Speech Bubble

Comic speech bubble container with thick borders and tail

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: speech, thought, shout

### Action Panel

Panel with comic action lines background effect

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, intense, subtle

### Halftone Overlay

Container with halftone dot pattern overlay effect

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, dense, sparse

---

## Example Prompts


### Comic Hero Page

Comic-style hero introduction page

```
用 Comic Style 风格创建一个英雄介绍页，要求：
1. 使用漫画面板分镜布局
2. 粗墨线边框 border-4 border-black
3. 半调网点背景纹理（radial-gradient，opacity-10）
4. 对话气泡展示角色台词
5. 动作线表达能量和动态感
6. 鲜明的红黄蓝配色
7. 按钮 hover 时 scale-110 rotate(-3deg) 弹出 + 颜色翻转
```

### Comic Portfolio

Comic-style portfolio gallery

```
用 Comic Style 风格设计一个作品展示页，要求：
1. 每个作品用漫画面板包裹（border-4 border-black）
2. 粗黑色边框和硬边阴影（shadow-[8px_8px_0_#000]）
3. 卡片 group-hover 时黄色 NEW! 标签从 scale-0 弹出
4. hover 时卡片阴影从 8px 扩大到 16px + -translate-y-2
5. 半调网点作为背景纹理
6. 点击时 active:shadow-none 瞬间墨水压迫感
```

### Portfolio Showcase

Generate a portfolio showcase in Comic Style style

```
Create a portfolio showcase page using Comic Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Comic Style 全局样式 */

:root {
  --comic-black: #1a1a1a;
  --comic-white: #ffffff;
  --comic-red: #ff3333;
  --comic-yellow: #ffcc00;
  --comic-blue: #3366ff;
  --comic-green: #33cc33;
}

/* 半调网点背景 */
.comic-halftone {
  background-image: radial-gradient(circle, var(--comic-black) 1px, transparent 1px);
  background-size: 6px 6px;
}

/* 对话气泡 */
.comic-bubble {
  position: relative;
  background: white;
  border: 4px solid var(--comic-black);
  border-radius: 24px;
  padding: 16px 20px;
}

.comic-bubble::after {
  content: '';
  position: absolute;
  bottom: -20px;
  left: 30px;
  width: 0;
  height: 0;
  border-left: 12px solid transparent;
  border-right: 12px solid transparent;
  border-top: 20px solid var(--comic-black);
}

/* 动作线 */
.comic-speed-lines {
  background: repeating-linear-gradient(
    90deg,
    transparent,
    transparent 8px,
    rgba(0, 0, 0, 0.05) 8px,
    rgba(0, 0, 0, 0.05) 10px
  );
}

/* 漫画面板边框 */
.comic-panel {
  border: 4px solid var(--comic-black);
  box-shadow: 6px 6px 0 var(--comic-black);
}

/* 漫画文字效果 */
.comic-text {
  font-family: 'Comic Sans MS', 'Bangers', cursive, sans-serif;
  font-weight: 900;
  text-transform: uppercase;
}

/* 爆炸效果标签 — hover 时弹出 */
.comic-burst {
  background: var(--comic-yellow);
  border: 3px solid var(--comic-black);
  font-weight: 900;
  transform: rotate(-3deg) scale(0);
  transition: transform 0.1s ease-out;
}

.group:hover .comic-burst {
  transform: rotate(-3deg) scale(1);
}

/* Pop-art 按钮弹出 */
.comic-pop {
  transition: all 0.1s ease-out;
  cursor: crosshair;
}

.comic-pop:hover {
  transform: scale(1.1) rotate(-3deg);
  box-shadow: 10px 10px 0 var(--comic-black);
}

.comic-pop:active {
  transform: scale(0.95) rotate(2deg) translate(4px, 4px);
  box-shadow: none;
}

.comic-style-filter { filter: brightness(1.05) contrast(1.02); }

.comic-style-focus { outline: 2px solid var(--comic-style-primary, currentColor); outline-offset: 2px; }
```
