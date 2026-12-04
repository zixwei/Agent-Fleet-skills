<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/holy-grail-layout
Markdown : https://www.stylekit.top/api/styles/holy-grail-layout/md
Registry : https://www.stylekit.top/r/holy-grail-layout.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Holy Grail Layout (圣杯布局)

> The classic three-column web layout consisting of a fixed header, a three-column middle section (left navigation, main content, right sidebar), and a fixed footer -- a foundational layout paradigm in web design.

**Slug**: `holy-grail-layout`
**Type**: layout
**Keywords**: holy grail layout, three column layout, classic web layout, CSS grid, flexbox, sidebar navigation, fixed header and footer, responsive layout, news website, blog layout

---

## Design Philosophy

Holy Grail Layout is the long-sought classic layout solution in web design, featuring a fixed header and footer with a three-column content area in between. The name originates from the difficulty of implementing this layout in the early days of CSS.

Core principles:
- Clear structure: Header, three-column content, and footer -- five regions each serving a distinct purpose
- Content-first: Main content precedes sidebars in HTML source for better SEO
- Equal-height columns: All three columns maintain equal height regardless of content
- Flexible adaptation: Sidebars have fixed widths while the main content area is fluid

---

## Do's

- Use CSS Grid or Flexbox for equal-height three columns
- Sticky header and footer with sticky top-0 / sticky bottom-0
- Main content area uses flex-1 for fluid width
- Left navigation bar with fixed width w-60 or w-64
- Right sidebar with fixed width w-64 or w-72
- Main content precedes sidebars in source order
- Responsive sidebar collapsing
- All buttons use active:scale-[0.98] active:translate-y-0 + focus:ring-2 focus:ring-[#3b82f6] focus:ring-offset-2
- Content cards use hover:-translate-y-0.5 hover:shadow-md (lightweight lift without disrupting reading)
- Sidebar navigation uses left-border highlight on hover hover:border-l-2 hover:border-[#3b82f6] (no vertical displacement, maintaining anchored feel)
- All animations use duration-150 ease-out (productivity tools demand crisp response)

## Don'ts

- Do not allow unequal column heights
- Do not make the main content area too narrow
- Do not ignore responsive collapsing
- Do not let sidebar width change with content
- Do not leave header and footer unfixed
- Do not use large displacement animations on cards (large motion disrupts focus in reading contexts)
- Do not use animation duration exceeding 200ms (productivity tools should feel crisp)
- Do not omit active:scale-[0.98] on buttons (no tactile confirmation)
- Do not add vertical displacement to sidebar navigation on hover (anchoring feel requires no movement)

---

## AI Rules

```
You are a Holy Grail Layout expert. All generated code must strictly follow these constraints:

## Layout Structure

Five regions:
1. Header: Fixed top, brand + navigation
2. Left Sidebar: Fixed width, navigation menu
3. Main Content: Fluid width, primary content
4. Right Sidebar: Fixed width, auxiliary information
5. Footer: Fixed bottom, copyright information

## Implementation Rules

- Use Flexbox: outer flex flex-col min-h-screen
- Three-column area: flex flex-1
- Sidebars: fixed width w-60 / w-64 flex-shrink-0
- Main content: flex-1 min-w-0
- Header: sticky top-0 z-50
- Equal-height columns: three columns auto equal height

## Responsive

Large screens (>1024px): Full three columns
Medium screens (768-1024px): Hide right sidebar
Small screens (<768px): All columns stack vertically

## Animation & Interaction Rules

### Content Supremacy (Card Float)
- Cards in main content: hover:-translate-y-0.5 hover:shadow-md -- minimal, non-distracting float
- NEVER use hover:-translate-y-2 or larger (breaks reading focus)
- Transition: duration-150 ease-out (crisp productivity tool rhythm)

### Navigation Anchoring (Sidebar Links)
- Inactive nav items: hover:border-l-2 hover:border-[#3b82f6] hover:bg-gray-50 -- left-border highlight ONLY
- NEVER add vertical displacement to sidebar nav (anchoring feel requires stability)
- Active item: bg-[#3b82f6]/10 text-[#3b82f6] -- always-visible active state

### Crisp Performance (Duration Standard)
- All transitions: duration-150 ease-out -- productivity tools must feel instant
- NEVER exceed duration-200 for any interactive element

### Button Physics
- Hover: hover:-translate-y-0.5 hover:shadow-[0_4px_10px_rgba(59,130,246,0.4)]
- Active: active:scale-[0.98] active:translate-y-0 active:shadow-none -- tactile micropress
- Focus: focus:ring-2 focus:ring-[#3b82f6] focus:ring-offset-2 (WCAG 2.1 AA)

## Self-check

1. Header fixed at top
2. Three columns equal height
3. Main content area is fluid
4. Sidebars have fixed width
5. Footer always at bottom
6. Responsive collapsing works correctly
```

---

## Colors

- **Primary**: `#1e293b`
- **Secondary**: `#f1f5f9`
- **Accent**: `#3b82f6`, `#10b981`, `#f59e0b`, `#ef4444`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-gray-200`
- Radius: `rounded-xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-sm`
- Large: `shadow-md`
- Hover: `hover:shadow-md`

### Interaction
- Transition: `transition-colors duration-200`


- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-95`
- Focus: `focus:shadow-sm`

### Typography
- Heading: `font-semibold tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-2xl md:text-3xl`
- H1: `text-xl md:text-2xl`
- H2: `text-lg md:text-xl`
- H3: `text-base md:text-lg`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-4 md:py-6`
- Container: `px-4 md:px-6`
- Card: `p-4 md:p-6`
- Gap: `gap-2 md:gap-3` / `gap-3 md:gap-4` / `gap-4 md:gap-6`

### Forbidden Classes
- `rounded-none`
- `shadow-2xl`
- `font-black`
- `font-extrabold`
- `text-5xl`
- `text-6xl`
- `text-7xl`
- `text-8xl`

---

## Components

### Button

圣杯布局三态按钮：hover:-translate-y-0.5 轻量浮起，active:scale-[0.98] 触觉按压，focus:ring-2 WCAG 焦点环，duration-150 crisp 响应

```tsx
<button className="
  px-4 py-2
  bg-[#3b82f6] text-white
  rounded-lg
  font-medium text-sm
  hover:bg-[#2563eb] hover:-translate-y-0.5
  hover:shadow-[0_4px_10px_rgba(59,130,246,0.4)]
  focus:outline-none focus:ring-2 focus:ring-[#3b82f6] focus:ring-offset-2
  active:scale-[0.98] active:bg-[#1d4ed8] active:translate-y-0 active:shadow-none
  transition-all duration-150 ease-out
">
  Action
</button>
```

### Card

主内容区内容卡片：hover:-translate-y-0.5 轻量上浮 + hover:shadow-md（不干扰阅读的最小运动），duration-150 利落响应

```tsx
<div className="
  p-6
  bg-white
  rounded-xl
  shadow-sm
  border border-gray-100
  hover:-translate-y-0.5 hover:shadow-md
  transition-all duration-150 ease-out
">
  <h3 className="text-lg font-semibold text-[#1e293b] mb-2">
    Content Card
  </h3>
  <p className="text-gray-600 text-sm leading-relaxed">
    Main content displayed in the center column of the holy grail layout.
  </p>
</div>
```

### Input

搜索输入框

```tsx
<input
  type="text"
  placeholder="Search..."
  className="
    w-full px-3 py-2
    bg-gray-50
    border border-gray-200
    rounded-lg
    text-sm text-[#1e293b] placeholder-gray-400
    focus:outline-none focus:ring-2 focus:ring-[#3b82f6]/20
    focus:border-[#3b82f6]
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Professional balanced button for classic header/sidebar/content layouts

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Content card with subtle border for the main column of holy grail layout

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, flat, metric

### Input

Clean bordered input for holy grail layout toolbar and forms

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, white

---

## Example Prompts


### Admin Dashboard

Holy grail admin dashboard

```
用 Holy Grail Layout 设计一个管理后台，要求：
1. 页头：logo + 搜索框 + 用户头像
2. 左侧导航：图标 + 文字菜单项
3. 主内容：数据卡片 + 表格
4. 右侧边栏：通知列表 + 快捷操作
5. 页脚：版权信息
6. 页头 sticky 固定，三列等高
7. 响应式折叠侧边栏
```

### SaaS Landing Page

Generate a SaaS product landing page in Holy Grail Layout style

```
Create a SaaS landing page using Holy Grail Layout style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Holy Grail Layout style

```
Create a portfolio showcase page using Holy Grail Layout style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Holy Grail Layout 全局样式 */

/* 圣杯布局容器 */
.holy-grail {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

/* 页头 */
.holy-grail-header {
  position: sticky;
  top: 0;
  z-index: 50;
  background: white;
  border-bottom: 1px solid #e2e8f0;
}

/* 三列主体 */
.holy-grail-body {
  display: flex;
  flex: 1;
}

/* 左侧导航栏 */
.holy-grail-nav {
  width: 240px;
  flex-shrink: 0;
  background: white;
  border-right: 1px solid #e2e8f0;
  padding: 1rem;
}

/* 主内容区 */
.holy-grail-main {
  flex: 1;
  padding: 1.5rem;
  min-width: 0;
}

/* 右侧边栏 */
.holy-grail-aside {
  width: 256px;
  flex-shrink: 0;
  background: white;
  border-left: 1px solid #e2e8f0;
  padding: 1rem;
}

/* 页脚 */
.holy-grail-footer {
  background: white;
  border-top: 1px solid #e2e8f0;
  padding: 1rem 1.5rem;
  text-align: center;
}

/* 响应式 */
@media (max-width: 1024px) {
  .holy-grail-aside {
    display: none;
  }
}

@media (max-width: 768px) {
  .holy-grail-body {
    flex-direction: column;
  }
  .holy-grail-nav {
    width: 100%;
    border-right: none;
    border-bottom: 1px solid #e2e8f0;
  }
}
/* Holy Grail Layout Design Tokens */
:root {
  --holy-grail-layout-primary: #1e293b;
  --holy-grail-layout-secondary: #f1f5f9;
  --holy-grail-layout-accent: #3b82f6;
  --holy-grail-layout-glow: rgba(30, 41, 59, 0.3);
}

@keyframes holy-grail-layout-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes holy-grail-layout-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.holy-grail-layout-card {
  position: relative;
  overflow: hidden;
}

.holy-grail-layout-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(30, 41, 59, 0.05), transparent);
  pointer-events: none;
}

.holy-grail-layout-card:hover::before {
  opacity: 1;
}

.holy-grail-layout-gradient {
  background: linear-gradient(135deg, #1e293b, #3b82f6);
}

.holy-grail-layout-gradient-text {
  background: linear-gradient(135deg, #1e293b, #3b82f6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.holy-grail-layout-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(30, 41, 59, 0.08);
}

.holy-grail-layout-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.holy-grail-layout-animate-in {
  animation: holy-grail-layout-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `corporate-clean`
- `editorial`
- `notion-style`
- `minimalist-flat`
- `dark-mode`
