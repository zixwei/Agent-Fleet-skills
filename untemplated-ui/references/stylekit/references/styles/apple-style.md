<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/apple-style
Markdown : https://www.stylekit.top/api/styles/apple-style/md
Registry : https://www.stylekit.top/r/apple-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Apple Style (Apple 风格)

> An ultra-minimalist premium design style with generous whitespace, refined border radii, subtle shadows, and SF Pro-style typography, conveying the quality feel of high-end tech products.

**Slug**: `apple-style`
**Type**: visual
**Keywords**: Apple style, Apple design, minimalist website, premium minimal, SF Pro font, generous whitespace, clean ui, product landing page, subtle shadows, rounded corners, Cupertino design

---

## Design Philosophy

Apple Style is an ultra-minimalist style derived from Apple's design language, conveying the quality and trust of premium tech products through generous whitespace, refined details, and restrained color usage.

Core principles:
- Ultimate simplicity: Remove all unnecessary elements
- Generous whitespace: Let content breathe, highlight key points
- Refined details: Every pixel is carefully designed
- Restrained colors: Black, white, and gray as primary, blue as accent

---

## Do's

- Use generous whitespace to let content breathe
- Use Apple gray #f5f5f7 as background
- Use Apple blue #0071e3 as accent color
- Use refined border radii rounded-xl or rounded-2xl
- Use subtle shadows
- Use SF Pro-style fonts (-apple-system)

## Don'ts

- Do NOT use too many colors
- Do NOT use gradient backgrounds
- Do NOT use heavy shadows
- Do NOT overcrowd elements
- Do NOT use flashy decorations

---

## AI Rules

```
You are an Apple Style design frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using gradient backgrounds
- Using too many colors (more than 3)
- Using heavy shadows shadow-xl, shadow-2xl
- Overcrowding elements
- Using flashy decorations and animations

## Must Follow

- Generous whitespace
- Apple gray background bg-[#f5f5f7]
- Apple blue accent text-[#0071e3], bg-[#0071e3]
- Refined radii rounded-xl, rounded-2xl, rounded-full
- Subtle shadows shadow-[0_4px_12px_rgba(0,0,0,0.08)]
- SF Pro-style fonts

## Color Palette

Primary:
- Black: text-black, bg-black
- White: text-white, bg-white
- Apple gray: bg-[#f5f5f7]

Accent colors:
- Apple blue: #0071e3
- Apple green: #34c759
- Apple red: #ff3b30

## Typography

- Headings: font-semibold tracking-tight
- Body: font-normal
- Links: text-[#0071e3] hover:underline

## Layout

- Max width: max-w-5xl or max-w-[980px]
- Generous whitespace: py-20, py-24
- Center alignment: text-center, mx-auto

## Animation & Interaction Rules

- Spring Physics: Never use default linear or basic ease. Must use silky deceleration curves like `transition-all duration-500 ease-[cubic-bezier(0.25,0.1,0.25,1)]`.
- Haptic Touch: All interactive elements (buttons, cards) must have physical press damping, mandatory `active:scale-[0.98]` or `active:scale-[0.96]`.
- Contextual Depth: On card hover, use `group-hover` to create subtle zoom on inner images or icons (`scale-105`), creating parallax depth.
- Subtle Blurs: Interactions can include smooth transitions of background blur or opacity.

## Self-Check

After generating code, verify:
1. Whitespace is generous enough
2. Colors are restrained (black/white/gray + blue accent)
3. No gradients
4. Overall feel is premium and minimalist
```

---

## Colors

- **Primary**: `#000000`
- **Secondary**: `#f5f5f7`
- **Accent**: `#0071e3`, `#34c759`, `#ff3b30`, `#a13ff6`

---

## Design Tokens

### Border
- Width: `border-0`
- Color: `border-gray-200`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-[0_2px_8px_rgba(0,0,0,0.04)]`
- Medium: `shadow-[0_4px_12px_rgba(0,0,0,0.08)]`
- Large: `shadow-[0_8px_24px_rgba(0,0,0,0.12)]`
- Hover: `hover:shadow-[0_8px_24px_rgba(0,0,0,0.12)]`

### Interaction
- Transition: `transition-all duration-200`


- Hover Opacity: `hover:opacity-80`
- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_0_4px_rgba(0,113,227,0.3)]`

### Typography
- Heading: `font-semibold tracking-tight text-black`
- Body: `text-gray-600`
- Mono: `font-mono text-sm`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-4xl md:text-5xl lg:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base md:text-lg`
- Small: `text-sm`

### Spacing
- Section: `py-20 md:py-32`
- Container: `px-6 md:px-8`
- Card: `p-8 md:p-12`
- Gap: `gap-4` / `gap-8` / `gap-12`

### Forbidden Classes
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `shadow-2xl`
- `shadow-inner`
- `border-2`
- `border-4`

---

## Components

### Button

Apple 风格按钮，简洁精致

```tsx
<button className="
  px-6 py-3
  bg-[#0071e3]
  rounded-full
  text-white font-medium
  shadow-[0_4px_14px_rgba(0,113,227,0.3)]
  hover:shadow-[0_6px_20px_rgba(0,113,227,0.4)]
  hover:-translate-y-0.5
  hover:bg-[#0077ed]
  active:scale-[0.96]
  transition-all duration-500 ease-[cubic-bezier(0.25,0.1,0.25,1)]
">
  Buy
</button>
```

### Card

Apple 风格产品卡片

```tsx
<div className="
  group p-8
  bg-white
  rounded-3xl
  shadow-[0_4px_12px_rgba(0,0,0,0.04)]
  hover:shadow-[0_20px_40px_rgba(0,0,0,0.08)]
  hover:-translate-y-1
  active:scale-[0.98]
  transition-all duration-500 ease-[cubic-bezier(0.25,0.1,0.25,1)]
  text-center
  cursor-pointer
  overflow-hidden
">
  <div className="w-48 h-48 mx-auto mb-6 bg-[#f5f5f7] rounded-2xl flex items-center justify-center group-hover:scale-105 transition-transform duration-500 ease-[cubic-bezier(0.25,0.1,0.25,1)]">
    <span className="text-6xl text-gray-300 group-hover:text-gray-400 transition-colors duration-500"></span>
  </div>
  <h3 className="text-2xl font-semibold text-black mb-2 tracking-tight">
    iPhone 15 Pro
  </h3>
  <p className="text-gray-500 mb-4 group-hover:text-gray-700 transition-colors duration-500">
    Titanium. So strong. So light. So Pro.
  </p>
  <p className="text-lg font-medium text-black">
    From $999
  </p>
</div>
```

### Input

Apple 风格输入框

```tsx
<input
  type="text"
  placeholder="Search"
  className="
    w-full px-4 py-3
    bg-[#f5f5f7]
    rounded-xl
    text-black placeholder-gray-400
    focus:outline-none focus:ring-2 focus:ring-[#0071e3]
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Clean pill-shaped button with Apple-inspired minimal design

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, link, outline

### Card

Minimal Apple-style card with subtle shadow and rounded corners

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, elevated, flat

### Input

Apple-style input with subtle background and rounded corners

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, outlined

### Heading

Apple-style heading with tight tracking and bold weight

**Parameters**:
- `level` (select): Level [default: h1]

**Variants**: default, muted, accent

### Badge

Minimal Apple-style pill badge

**Parameters**:
- `size` (select): Size [default: sm]

**Variants**: default, blue, green

### Navigation

Apple-style clean navigation bar

**Parameters**:
- `sticky` (boolean): Sticky [default: true]

**Variants**: default, dark

---

## Example Prompts


### Product Page

Apple-style product showcase

```
用 Apple Style 创建一个产品展示页面，要求：
1. Hero：全屏黑色背景，大标题居中，产品图片
2. 特性区：白色背景，大量留白，图文交替
3. 规格区：Apple 灰背景，简洁的参数列表
4. 购买区：价格、颜色选择、购买按钮
5. 整体：极简、高端、大量留白
```

### Services Page

Apple-style services page

```
用 Apple Style 设计一个服务介绍页面，要求：
1. 标题区：简洁有力的标题和副标题
2. 服务卡片：白色背景，圆角，微妙阴影
3. 定价区：清晰的价格对比
4. CTA：Apple 蓝按钮，圆角胶囊形状
5. 整体：专业、可信、简约
```

### Portfolio Showcase

Generate a portfolio showcase in Apple Style style

```
Create a portfolio showcase page using Apple Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Apple Style 全局样式 */

:root {
  --apple-black: #000000;
  --apple-white: #ffffff;
  --apple-gray: #f5f5f7;
  --apple-blue: #0071e3;
  --apple-blue-hover: #0077ed;
  --apple-green: #34c759;
  --apple-red: #ff3b30;
}

/* Apple 风格字体 */
body {
  font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Helvetica Neue", Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

/* Apple 风格标题 */
.apple-headline {
  font-weight: 600;
  letter-spacing: -0.02em;
  line-height: 1.1;
}

/* Apple 风格链接 */
.apple-link {
  color: var(--apple-blue);
  text-decoration: none;
}

.apple-link:hover {
  text-decoration: underline;
}

/* Apple 风格按钮 */
.apple-button {
  background: var(--apple-blue);
  color: white;
  border-radius: 9999px;
  font-weight: 500;
  transition: background-color 0.2s ease;
}

.apple-button:hover {
  background: var(--apple-blue-hover);
}

/* Apple 风格卡片 */
.apple-card {
  background: white;
  border-radius: 18px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}
@keyframes apple-style-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes apple-style-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.apple-style-card {
  position: relative;
  overflow: hidden;
}

.apple-style-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.05), transparent);
  pointer-events: none;
}

.apple-style-card:hover::before {
  opacity: 1;
}

.apple-style-gradient {
  background: linear-gradient(135deg, #000000, #0071e3);
}

.apple-style-gradient-text {
  background: linear-gradient(135deg, #000000, #0071e3);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.apple-style-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(0, 0, 0, 0.08);
}

.apple-style-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.apple-style-animate-in {
  animation: apple-style-fade-in 0.5s ease-out both;
}
```
