<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/soft-utility
Markdown : https://www.stylekit.top/api/styles/soft-utility/md
Registry : https://www.stylekit.top/r/soft-utility.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Soft Utility (柔和工具风)

> A soft utility style for frequently used mobile tools, balancing efficiency and warmth with calm surfaces, clear state colors, and friendly hierarchy.

**Slug**: `soft-utility`
**Type**: visual
**Keywords**: utility app, mobile app, productivity, status colors, soft hierarchy, frequent use

---

## Design Philosophy

Soft Utility 面向每天都会打开的工具型 App。它保留柔和色彩和圆润触感，但让状态、输入、筛选和确认拥有比装饰更高的权重。

核心原则：
- 先让用户完成任务，再表达风格
- 颜色承担状态，不用颜色替代文字
- 控件有明确的默认、聚焦、完成和错误状态
- 主要动作固定在拇指容易到达的位置
- 信息密度适中，避免空洞的装饰

---

## Do's

- 使用深青色作为主行动色，保证按钮和正文可读
- 用薄荷、杏色、蓝色区分状态和模块，而不是装饰性铺色
- 在移动端采用底部操作栏和清晰的返回路径
- 所有输入控件提供 focus、error、success 和 disabled 状态
- 使用 rounded-xl 到 rounded-2xl，保持密度而不过度可爱
- 为常用操作提供一键完成和可撤销反馈

## Don'ts

- 不要用低对比度文字承载关键任务信息
- 不要为了柔和而移除边界、分隔和状态反馈
- 不要把工具型页面做成纯展示卡片墙
- 不要使用过度弹跳或影响效率的动画
- 不要让主操作在不同页面随意改变位置

---

## AI Rules

```
STYLE: Soft Utility

MUST USE:
- Deep teal primary actions with pale surfaces and distinct state colors
- Rounded-xl to rounded-2xl controls that preserve information density
- Mobile-first bottom action bars and thumb-reachable primary actions
- Explicit default, focus, success, error, disabled, and loading states
- Status colors paired with text or icons; never communicate meaning by color alone
- Fast, restrained motion that supports task completion

MUST AVOID:
- Low-contrast text for task-critical information
- Turning a tool screen into a decorative card gallery
- Removing boundaries or state feedback in the name of softness
- Bouncy animations that slow down repeated actions

INTERACTION:
- Use 160-240ms transitions and scale-[0.98] on press
- Keep primary controls in a consistent location across screens
- Provide undo or confirmation for destructive actions

COLOR ROLES:
- Surface: #f4f8f6
- Text: #203b40
- Primary: #2d5b63
- Success/support: #a9d8cc
- Notice: #f3c98b
- Secondary states: #e6b7b0 and #b8c9ed
```

---

## Colors

- **Primary**: `#2d5b63`
- **Secondary**: `#f4f8f6`
- **Accent**: `#a9d8cc`, `#f3c98b`, `#e6b7b0`, `#b8c9ed`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#2d5b63]`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-md`

### Interaction
- Transition: `transition-all duration-200`


- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-md`

### Typography
- Heading: `font-semibold tracking-tight`
- Body: `font-sans`

- Hero size: `text-4xl md:text-6xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-10 md:py-20`
- Container: `px-4 md:px-8`
- Card: `p-5 md:p-6`
- Gap: `gap-2 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes


---

## Components

### Button

Button component in this style.

```tsx
<button className="px-5 py-3 rounded-2xl bg-[#2d5b63] text-white font-semibold shadow-md shadow-[#2d5b63]/20 hover:bg-[#234b52] active:scale-[0.98] transition-colors">Complete task</button>
```

### Card

Card component in this style.

```tsx
<section className="rounded-2xl bg-[#f4f8f6] border border-[#2d5b63]/15 p-5"><div className="flex items-center gap-3 mb-4"><span className="h-10 w-10 rounded-xl bg-[#a9d8cc]" /><div><h3 className="font-semibold text-[#203b40]">Today’s focus</h3><p className="text-xs text-[#557077]">3 tasks remaining</p></div></div><div className="h-2 rounded-full bg-[#d9e8e3] overflow-hidden"><div className="h-full w-2/3 rounded-full bg-[#2d5b63]" /></div></section>
```

### Input

Input component in this style.

```tsx
<input className="w-full rounded-2xl bg-white border border-[#2d5b63]/20 px-4 py-3 text-[#203b40] placeholder:text-[#557077]/60 focus:outline-none focus:ring-4 focus:ring-[#a9d8cc]/50" placeholder="Add a task" />
```

---

## Component Recipes


### Button

Soft Utility style button

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Soft Utility style card

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, outlined

### Input

Soft Utility style input

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Global CSS

```css
:root { --utility-surface: #f4f8f6; --utility-ink: #203b40; --utility-primary: #2d5b63; --utility-mint: #a9d8cc; --utility-apricot: #f3c98b; }
.utility-status { min-height: 0.5rem; border-radius: 9999px; }
.utility-bottom-bar { padding-bottom: max(0.75rem, env(safe-area-inset-bottom)); }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }
```
