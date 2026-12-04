<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/pastel-ui
Markdown : https://www.stylekit.top/api/styles/pastel-ui/md
Registry : https://www.stylekit.top/r/pastel-ui.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Pastel App UI (粉彩应用风)

> A mobile-first pastel interface for community and content apps, using warm cream, lilac, mint, butter yellow, and coral to create a friendly but legible experience.

**Slug**: `pastel-ui`
**Type**: visual
**Keywords**: pastel app, mobile-first, community, soft UI, high readability, rounded cards, quick feedback

---

## Design Philosophy

Pastel App UI 不追求把所有元素都染成浅色，而是用暖奶油色托住内容，用少量粉彩色提示状态与情绪。它适合风格发现、生活方式、收藏和社区类手机应用。

核心原则：
- 颜色表达情绪，深色文字表达结构
- 卡片适合触摸，按钮拥有明确主次
- 评分、收藏和快捷反馈在首屏附近可见
- 移动端优先，底部导航保持稳定
- 柔和不等于低对比，正文和控件保持可读

---

## Do's

- 使用暖奶油色作为主背景，粉彩色只承担分组和状态提示
- 使用 rounded-2xl 到 rounded-3xl 的卡片与触控控件
- 移动端优先设计底部导航、单列信息流和拇指可达操作
- 将收藏、使用、评分和快捷反馈放在内容决策点附近
- 使用深灰或深紫文字保证正文对比度
- 用细边框和柔和阴影区分层级，避免大面积玻璃效果

## Don'ts

- 不要让浅色文字放在浅色背景上
- 不要使用荧光色或高饱和渐变覆盖整个页面
- 不要把所有卡片做成同一颜色和同一层级
- 不要把关键操作藏在页面最底部
- 不要使用过小的触控目标或密集的横向表格

---

## AI Rules

```
STYLE: Pastel App UI

MUST USE:
- Warm cream backgrounds with pastel accents reserved for grouping and state
- Deep plum or charcoal text for readable headings and body copy
- rounded-2xl to rounded-3xl touch surfaces
- Mobile-first single-column flows and a stable bottom navigation
- Visible save, use, rating, and quick-feedback actions near the decision point
- Soft borders and tinted shadows instead of heavy glass panels

MUST AVOID:
- Low-contrast light text on pastel backgrounds
- Full-page neon gradients or excessive glassmorphism
- Tiny touch targets and dense desktop tables on mobile
- Hiding core actions at the bottom of a long detail page

INTERACTION:
- Use 200-300ms transitions, subtle lift on hover, and scale-[0.98] on press
- Respect prefers-reduced-motion
- Keep the primary action reachable by the thumb

COLOR ROLES:
- Background: #fff8f0
- Primary action: #66508f
- Soft surfaces: #d9c7ff and #cbefdf
- Emotional accents: #ffe49a and #ffb5a7
- Text: #332d3d
```

---

## Colors

- **Primary**: `#66508f`
- **Secondary**: `#fff8f0`
- **Accent**: `#d9c7ff`, `#cbefdf`, `#ffe49a`, `#ffb5a7`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#66508f]`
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
<button className="px-5 py-3 rounded-2xl bg-[#66508f] text-white font-semibold shadow-lg shadow-[#66508f]/20 hover:-translate-y-0.5 active:scale-[0.98] transition-all">Use this style</button>
```

### Card

Card component in this style.

```tsx
<article className="rounded-3xl bg-[#cbefdf] p-5 border border-[#66508f]/10 shadow-sm"><p className="text-xs uppercase tracking-[0.16em] text-[#66508f]/70 mb-3">Featured</p><h3 className="text-xl font-semibold text-[#332d3d] mb-2">Calm discovery</h3><p className="text-sm leading-relaxed text-[#5b5364]">Soft color, clear hierarchy, and a friendly rhythm for mobile exploration.</p></article>
```

### Input

Input component in this style.

```tsx
<input className="w-full rounded-2xl bg-[#fff8f0] border border-[#66508f]/20 px-4 py-3 text-[#332d3d] placeholder:text-[#5b5364]/60 focus:outline-none focus:ring-4 focus:ring-[#ffb5a7]/40" placeholder="Search styles" />
```

---

## Component Recipes


### Button

Pastel App UI style button

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Pastel App UI style card

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, outlined

### Input

Pastel App UI style input

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Global CSS

```css
:root { --pastel-cream: #fff8f0; --pastel-lilac: #d9c7ff; --pastel-mint: #cbefdf; --pastel-butter: #ffe49a; --pastel-coral: #ffb5a7; --pastel-ink: #332d3d; }
.pastel-surface { background: var(--pastel-cream); color: var(--pastel-ink); }
.pastel-bottom-nav { padding-bottom: max(0.75rem, env(safe-area-inset-bottom)); }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }
```
