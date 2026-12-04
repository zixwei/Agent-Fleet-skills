<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/mobile-editorial
Markdown : https://www.stylekit.top/api/styles/mobile-editorial/md
Registry : https://www.stylekit.top/r/mobile-editorial.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Mobile Editorial (移动编辑风)

> A mobile editorial style that compresses magazine rhythm into a phone screen with serif headlines, warm paper surfaces, and modular content cards.

**Slug**: `mobile-editorial`
**Type**: visual
**Keywords**: mobile editorial, content app, magazine layout, community, serif headlines, warm paper

---

## Design Philosophy

Mobile Editorial 把手机 App 当作一本可以被滑动阅读的袖珍杂志。内容不是堆在卡片里，而是通过标题、图片、摘要和留白建立节奏。

核心原则：
- 标题负责个性，正文负责阅读
- 一屏只突出一个主要故事或行动
- 颜色克制，珊瑚色只用于动作和强调
- 评论与收藏作为内容旁注出现
- 用稳定的底部导航保持方向感

---

## Do's

- 使用有性格的衬线标题与清晰的无衬线正文搭配
- 采用暖白纸张背景和细线分割内容层级
- 移动端使用单列流、横向专题卡和底部导航
- 使用珊瑚色作为唯一强行动色
- 让评论、作者和发布时间成为内容旁注
- 为长内容提供清晰的阅读进度和折叠层级

## Don'ts

- 不要使用过多强调色破坏编辑节奏
- 不要让标题、按钮和标签争夺同一视觉焦点
- 不要用大面积渐变替代内容层级
- 不要在手机端强行塞入桌面多列布局
- 不要让正文小于 15px 或行高过紧

---

## AI Rules

```
STYLE: Mobile Editorial

MUST USE:
- Warm paper background #fffdf8 and ink text #24211f
- Distinctive serif display headlines paired with readable sans-serif body text
- Single-column mobile reading flow with clear title, summary, metadata, and action order
- Fine separators, generous vertical rhythm, and one coral action color
- Comments, author, and save actions presented as content annotations
- Stable bottom navigation for mobile orientation

MUST AVOID:
- Multiple competing accent colors
- Desktop multi-column layouts forced onto phones
- Tiny body text or compressed line-height
- Decorative gradients replacing editorial hierarchy

INTERACTION:
- Use restrained transitions and underline or color changes for links
- Preserve reading position when expanding comments or details
- Keep actions at least 44px tall on touch devices

COLOR ROLES:
- Paper: #fffdf8
- Ink: #24211f
- Action: #e97b61
- Supporting accents: #c5d8c1, #e9d7a9, #d7c4e8
```

---

## Colors

- **Primary**: `#24211f`
- **Secondary**: `#fffdf8`
- **Accent**: `#e97b61`, `#c5d8c1`, `#e9d7a9`, `#d7c4e8`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#24211f]`
- Radius: `rounded-md`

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
<button className="px-5 py-3 rounded-full bg-[#e97b61] text-white font-medium hover:bg-[#d9644e] active:scale-[0.98] transition-colors">Read the story</button>
```

### Card

Card component in this style.

```tsx
<article className="bg-[#fffdf8] border-y border-[#24211f]/15 py-5"><p className="text-xs uppercase tracking-[0.18em] text-[#e97b61] mb-3">Field note · 06 min</p><h3 className="font-serif text-2xl text-[#24211f] mb-2">The quiet power of a good palette</h3><p className="text-sm leading-7 text-[#24211f]/65">A modular story card designed for reading, saving, and returning later.</p></article>
```

### Input

Input component in this style.

```tsx
<input className="w-full bg-[#fffdf8] border-b border-[#24211f]/25 px-1 py-3 text-[#24211f] placeholder:text-[#24211f]/45 focus:outline-none focus:border-[#e97b61]" placeholder="Search the archive" />
```

---

## Component Recipes


### Button

Mobile Editorial style button

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Mobile Editorial style card

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, outlined

### Input

Mobile Editorial style input

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Global CSS

```css
:root { --editorial-paper: #fffdf8; --editorial-ink: #24211f; --editorial-coral: #e97b61; --editorial-line: rgba(36,33,31,0.16); }
.editorial-reading { text-wrap: balance; }
.editorial-bottom-nav { padding-bottom: max(0.75rem, env(safe-area-inset-bottom)); border-top: 1px solid var(--editorial-line); }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }
```
