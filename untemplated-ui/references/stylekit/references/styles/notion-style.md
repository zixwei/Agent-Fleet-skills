<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/notion-style
Markdown : https://www.stylekit.top/api/styles/notion-style/md
Registry : https://www.stylekit.top/r/notion-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Notion Style (Notion 风格)

> A minimalist and clean document tool style emphasizing content readability and functionality, using subtle borders, gentle hover effects, and clear typographic hierarchy.

**Slug**: `notion-style`
**Type**: visual
**Keywords**: Notion style, Notion ui, document tool, minimal ui, clean design, note-taking app, productivity tool, workspace ui, sidebar navigation, kanban board, subtle borders, typography hierarchy

---

## Design Philosophy

Notion Style is a minimalist design style originating from the Notion app, emphasizing content readability and intuitive functionality. Through subtle visual elements and clear hierarchical structure, it lets users focus on the content itself.

Core principles:
- Content first: Design serves content, never overshadowing it
- Functional clarity: Every element has a clear functional purpose
- Subtle interactions: Hover and click feedback are gentle and natural
- Clear hierarchy: Information levels distinguished through font size and color

---

## Do's

- Use Notion's signature beige background #f7f6f3
- Use subtle borders border-gray-200
- Use light gray background for hover effects hover:bg-gray-100
- Maintain clear typographic hierarchy
- Use system font stack for readability
- Use clean linear-style icons
- Cards use group class, hover reveals drag handle from opacity-0 to opacity-100 (Drag Handle Illusion, Notion's signature UX pattern)
- Hover background only shifts from #f7f6f3 to #efedea (Block Highlighting, extremely low signal-to-noise ratio feedback)
- Active state only deepens background to #e3e1db, no displacement or scaling allowed (Micro-click, restrained tactile feel for document tools)
- All transitions duration-150, maintaining the instant responsiveness of an efficiency tool
- Buttons use transparent background bg-transparent, hover:bg-[#efedea] active:bg-[#e3e1db] (Ultimate Restraint, no float no scale)

## Don'ts

- Do NOT use large border radii rounded-2xl or larger
- Do NOT use gradient backgrounds
- Do NOT use heavy shadows
- Do NOT use overly vibrant colors
- Do NOT over-decorate
- Do NOT use any translate or scale animations (breaks reading stability of document tools)
- Do NOT add border changes or shadow jumps on hover (signal-to-noise ratio too high, distracts user focus on content)
- Do NOT use hover:-translate-y-* float effects on buttons (Notion is a flat document, no floating feel)

---

## AI Rules

```
You are a Notion Style design frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using large radii rounded-2xl, rounded-3xl, rounded-full
- Using gradient backgrounds bg-gradient-*
- Using heavy shadows shadow-xl, shadow-2xl
- Using overly vibrant colors
- Excessive decoration and animation

## Must Follow

- Notion beige background bg-[#f7f6f3]
- Subtle borders border border-gray-200
- Small radii rounded-md or rounded-lg
- Gentle hover hover:bg-gray-100
- Clear typographic hierarchy

## Color Palette

Primary:
- Text: text-[#37352f] (Notion dark gray)
- Background: bg-white, bg-[#f7f6f3]
- Border: border-gray-200

Accent colors:
- Blue: text-[#2eaadc], bg-blue-50
- Red: text-[#eb5757], bg-red-50
- Green: text-[#0f7b6c], bg-green-50
- Yellow: text-[#dfab01], bg-yellow-50

## Interactions

- Hover: hover:bg-[#efedea] (Block Highlighting, extremely low signal-to-noise)
- Selected: bg-[#e3e1db] (Micro-click, only deepens background)
- Focus: focus:ring-2 focus:ring-blue-500/30

## Animation & Interaction Rules

- Ultimate Restraint: Strictly prohibit any translate or scale animations; document tools require absolute visual stability.
- Block Highlighting: Hover background shifts from #f7f6f3 to #efedea (about 5% brightness change), transition-colors duration-150, signal-to-noise ratio intentionally kept extremely low.
- Drag Handle Illusion: Cards/list items use group class, left-side drag handle opacity-0 group-hover:opacity-100 transition-opacity duration-150, this is Notion's signature UX pattern.
- Micro-click: Active state only deepens background to #e3e1db, no other visual changes, embodying the restraint of an efficiency tool.

## Self-Check

After generating code, verify:
1. No gradients used
2. Moderate radii (rounded-md or rounded-lg)
3. Gentle shadows (shadow-sm or shadow-md)
4. Overall feel is clean and refreshing
```

---

## Colors

- **Primary**: `#37352f`
- **Secondary**: `#ffffff`
- **Accent**: `#2eaadc`, `#eb5757`, `#0f7b6c`, `#a083ff`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-gray-200`
- Radius: `rounded-md`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-md`

### Interaction
- Transition: `transition-colors duration-150`


- Hover Opacity: `hover:bg-gray-100`
- Active: `active:scale-95`
- Focus: `focus:shadow-sm`

### Typography
- Heading: `font-semibold text-gray-900`
- Body: `text-gray-700`
- Mono: `font-mono text-gray-600 text-sm`
- Hero size: `text-4xl md:text-5xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base`
- Small: `text-sm`

### Spacing
- Section: `py-12 md:py-16`
- Container: `px-4 md:px-6`
- Card: `p-4 md:p-6`
- Gap: `gap-2` / `gap-4` / `gap-6`

### Forbidden Classes
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-2xl`
- `bg-gradient-to-r`
- `bg-gradient-to-br`

---

## Components

### Button

Notion 风格按钮，极度克制的 Block Highlighting + Micro-click 反馈

```tsx
<button className="
  px-3 py-1.5
  bg-transparent
  rounded
  text-sm font-medium text-[#37352f]
  hover:bg-[#efedea]
  active:bg-[#e3e1db]
  transition-colors duration-150
  flex items-center gap-2
">
  <svg className="w-4 h-4 text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M12 4v16m8-8H4" />
  </svg>
  New page
</button>
```

### Card

Notion 风格卡片，Drag Handle Illusion + Block Highlighting，零位移零缩放

```tsx
<div className="
  group p-3 -ml-3
  rounded-md
  hover:bg-[#efedea]
  transition-colors duration-150
  cursor-pointer flex gap-2
">
  {/* Drag handle — revealed on hover (Drag Handle Illusion) */}
  <div className="flex-none pt-0.5 opacity-0 group-hover:opacity-100 transition-opacity duration-150 select-none">
    <span className="text-gray-400 text-sm cursor-grab">⋮⋮</span>
  </div>
  <div>
    <h3 className="text-lg font-semibold text-[#37352f] mb-1 group-hover:underline decoration-gray-300 underline-offset-4">
      Page Title
    </h3>
    <p className="text-gray-500 text-sm">
      A simple description of the content
    </p>
  </div>
</div>
```

### Input

Notion 风格输入框

```tsx
<input
  type="text"
  placeholder="Type something..."
  className="
    w-full px-3 py-2
    bg-white
    border border-gray-200
    rounded-md
    text-gray-900 placeholder-gray-400
    focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Minimal Notion-style button with no border, subtle hover state and clean typography

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Simple Notion-style card with divider lines and minimal shadow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, flat, elevated

### Input

Borderless Notion-style input with bottom underline on focus and clean typography

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, bordered

---

## Example Prompts


### Documentation Page

Notion-style documentation layout

```
用 Notion Style 创建一个文档页面，要求：
1. 左侧：固定侧边栏，米色背景，页面列表
2. 右侧：主内容区，白色背景
3. 标题：大号字体，可编辑感
4. 内容块：段落、列表、代码块
5. 悬停效果：微妙的背景色变化
```

### Task Board

Notion-style kanban board

```
用 Notion Style 设计一个任务看板，要求：
1. 多列布局：To Do, In Progress, Done
2. 任务卡片：白色背景，微妙边框，小圆角
3. 拖拽指示：悬停时显示抓取光标
4. 添加按钮：简洁的 + 图标
5. 标签：彩色小标签（蓝、红、绿、黄）
```

### Portfolio Showcase

Generate a portfolio showcase in Notion Style style

```
Create a portfolio showcase page using Notion Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Notion Style 全局样式 */

:root {
  --notion-text: #37352f;
  --notion-text-gray: #9b9a97;
  --notion-bg: #ffffff;
  --notion-bg-gray: #f7f6f3;
  --notion-blue: #2eaadc;
  --notion-red: #eb5757;
  --notion-green: #0f7b6c;
  --notion-yellow: #dfab01;
  --notion-border: rgba(55, 53, 47, 0.09);
}

/* 基础文字样式 */
body {
  font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, "Apple Color Emoji", Arial, sans-serif;
  color: var(--notion-text);
  line-height: 1.5;
}

/* Notion 风格链接 */
.notion-link {
  color: var(--notion-text);
  text-decoration: underline;
  text-decoration-color: rgba(55, 53, 47, 0.4);
  text-underline-offset: 2px;
}

.notion-link:hover {
  text-decoration-color: var(--notion-text);
}

/* Notion 风格代码块 */
.notion-code {
  font-family: SFMono-Regular, Menlo, Consolas, "PT Mono", "Liberation Mono", Courier, monospace;
  font-size: 85%;
  background: rgba(135, 131, 120, 0.15);
  border-radius: 3px;
  padding: 0.2em 0.4em;
}

/* Notion 风格分割线 */
.notion-divider {
  border: none;
  border-top: 1px solid var(--notion-border);
  margin: 1rem 0;
}
@keyframes notion-style-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes notion-style-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.notion-style-card {
  position: relative;
  overflow: hidden;
}

.notion-style-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(55, 53, 47, 0.05), transparent);
  pointer-events: none;
}

.notion-style-card:hover::before {
  opacity: 1;
}

.notion-style-gradient {
  background: linear-gradient(135deg, #37352f, #2eaadc);
}

.notion-style-gradient-text {
  background: linear-gradient(135deg, #37352f, #2eaadc);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.notion-style-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(55, 53, 47, 0.08);
}

.notion-style-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.notion-style-animate-in {
  animation: notion-style-fade-in 0.5s ease-out both;
}
```
