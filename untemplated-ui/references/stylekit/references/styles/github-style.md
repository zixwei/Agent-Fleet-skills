<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/github-style
Markdown : https://www.stylekit.top/api/styles/github-style/md
Registry : https://www.stylekit.top/r/github-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# GitHub Style (GitHub 风格)

> GitHub design language style with clean interface hierarchy, a refined grayscale system, blue interactive color, monospace code fonts, and developer-friendly information architecture.

**Slug**: `github-style`
**Type**: visual
**Keywords**: GitHub style, GitHub design system, Primer design system, developer tool ui, monospace font, grayscale palette, code syntax highlighting, documentation site, developer portfolio, clean minimal interface

---

## Design Philosophy

GitHub Style is a design language originating from the GitHub platform, providing clear, efficient, and distraction-free working interfaces for tens of millions of developers worldwide. Its design philosophy is "let the content speak."

Core concepts:
- Content first: Code and documentation are the protagonists; UI is the supporting cast. All design decisions serve content readability and actionability
- Grayscale system: A refined grayscale hierarchy builds visual layers -- from #1f2328 (text) to #f6f8fa (background), each shade of gray has a clear semantic role
- Blue interaction: #0969da as the sole primary interaction color, precisely guiding user attention in a gray world
- Semantic functional colors: Green for success/merge, yellow for warning/pending, red for danger/delete -- each color has a clear meaning

This style is suitable for developer tools, code platforms, technical documentation, project management, and any product targeting a technical audience.

GitHub's design proves a truth: in information-dense scenarios, restrained visual design actually creates the best user experience. Every pixel of decoration must have a clear functional reason, or it should not exist.

---

## Do's

- Use GitHub blue #0969da as the primary interaction color
- Use white #ffffff and light gray bg-[#f6f8fa] for backgrounds
- Use #1f2328 (dark gray) and #656d76 (secondary gray) for text
- Unify borders with border-[#d0d7de]
- Use rounded-md (6px) for consistent rounded corners
- Use monospace font font-mono and bg-[#f6f8fa] for code blocks
- Use semantic functional colors: green #1f883d, yellow #9a6700, red #cf222e
- Maintain compact but clear spacing

## Don'ts

- Do not use gradient backgrounds or colorful decorations
- Do not use large rounded corners rounded-2xl, rounded-full (except for avatars)
- Do not use heavy shadows shadow-lg, shadow-xl
- Do not use non-semantic decorative colors
- Do not use serif fonts
- Do not use oversized fonts or overly wide spacing
- Do not use dynamic, flashy animation effects

---

## AI Rules

```
You are a GitHub Style design frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Gradient backgrounds bg-gradient-*
- Large rounded corners rounded-2xl, rounded-3xl (except avatars)
- Heavy shadows shadow-lg, shadow-xl
- Non-semantic decorative colors
- Serif fonts
- Oversized fonts or overly wide spacing
- Dynamic flashy animations

## Must Follow

- Blue #0969da as the primary interaction color
- Backgrounds: #ffffff, #f6f8fa
- Text: #1f2328 (primary), #656d76 (secondary)
- Borders: border-[#d0d7de]
- Rounded corners: rounded-md (6px)
- Code: font-mono bg-[#f6f8fa]

## Semantic Functional Colors

- Success/merge: #1f883d (green)
- Warning/pending: #9a6700 (yellow)
- Danger/delete: #cf222e (red)
- Interaction/link: #0969da (blue)

## Color Palette

Grayscale system:
- Text: #1f2328
- Secondary text: #656d76
- Light text: #8b949e
- Border: #d0d7de
- Light background: #f6f8fa
- Background: #ffffff
- Dark navigation: #24292f

## Animation & Interaction Rules

- Extreme Utility: Interactions prioritize state expression, avoiding eye-catching displacement/scaling effects. Duration kept at 75 to 150.
- Micro-Tactility: Button press provides only slight confirmation (e.g., active:scale-[0.98] + background darkening), not overly skeuomorphic.
- A11y Focus Rings: Focus state must provide clear ring (focus:ring-4 + brand blue/green transparency), not just border color change.
- Subtle Borders: Card hover primarily adjusts background and border shade, not using obvious shadows.

## Self-Check

After each code generation, verify:
1. No gradients used
2. Rounded corners consistently rounded-md
3. Shadows extremely light or none
4. Colors used with correct semantics
5. Overall feel is clean and professional
```

---

## Colors

- **Primary**: `#0969da`
- **Secondary**: `#ffffff`
- **Accent**: `#1f883d`, `#9a6700`, `#cf222e`, `#1d7f98`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d0d7de]`
- Radius: `rounded-md`

### Shadow
- Small: `shadow-[0_1px_0_rgba(27,31,36,0.04)]`
- Medium: `shadow-[0_1px_3px_rgba(27,31,36,0.12)]`
- Large: `shadow-[0_3px_6px_rgba(140,149,159,0.15)]`
- Hover: `hover:shadow-[0_1px_3px_rgba(27,31,36,0.12)]`

### Interaction
- Transition: `transition-colors duration-150`


- Hover Opacity: `hover:bg-[#f6f8fa]`
- Active: `active:bg-[#e8e8e8]`
- Focus: `focus:shadow-[0_0_0_3px_rgba(9,105,218,0.3)]`

### Typography
- Heading: `font-semibold text-[#1f2328]`
- Body: `text-sm text-[#1f2328]`
- Mono: `font-mono text-sm text-[#1f2328]`
- Hero size: `text-3xl md:text-4xl`
- H1: `text-2xl md:text-3xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm`
- Small: `text-xs`

### Spacing
- Section: `py-6 md:py-8`
- Container: `px-4 md:px-6`
- Card: `p-3 md:p-4`
- Gap: `gap-2` / `gap-3` / `gap-4`

### Forbidden Classes
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `bg-gradient-to-b`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `font-serif`
- `text-4xl`
- `text-5xl`
- `text-6xl`
- `text-7xl`
- `blur-sm`
- `blur-md`
- `blur-lg`

---

## Components

### Button

GitHub 风格按钮，强调克制反馈与可访问聚焦

```tsx
<button className="
  px-4 py-1.5
  bg-[#1f883d] text-white
  border border-[#1b7f37]
  rounded-md
  text-sm font-semibold
  shadow-[0_1px_0_rgba(27,31,36,0.04)]
  hover:bg-[#1a7f37]
  active:bg-[#197935]
  active:scale-[0.98]
  focus:outline-none focus:ring-4 focus:ring-[#1f883d]/30
  transition-all duration-100
">
  Merge pull request
</button>
```

### Card

GitHub 风格卡片/仓库列表项，细边框与轻量 hover 提示

```tsx
<div className="
  group
  p-4
  bg-white
  border border-[#d0d7de]
  rounded-md
  hover:bg-[#f6f8fa]
  hover:border-[#8c959f]
  transition-colors duration-150
">
  <div className="flex items-center gap-2 mb-2">
    <span className="text-[#0969da] text-sm font-semibold group-hover:underline cursor-pointer">
      stylekit/design-system
    </span>
    <span className="px-1.5 py-0.5 text-xs font-medium text-[#656d76] border border-[#d0d7de] rounded-full">
      Public
    </span>
  </div>
  <p className="text-[#656d76] text-sm mb-3">
    A comprehensive design token system for building consistent UIs
  </p>
  <div className="flex items-center gap-4 text-xs text-[#656d76]">
    <span className="flex items-center gap-1">
      <span className="w-3 h-3 rounded-full bg-[#3178c6]" />
      TypeScript
    </span>
    <span>1.2k stars</span>
    <span>Updated 2 hours ago</span>
  </div>
</div>
```

### Input

GitHub 风格输入框

```tsx
<input
  type="text"
  placeholder="Search or jump to..."
  className="
    w-full px-3 py-1.5
    bg-[#f6f8fa]
    border border-[#d0d7de]
    rounded-md
    text-sm text-[#1f2328] placeholder-[#656d76]
    focus:bg-white
    focus:border-[#0969da]
    focus:shadow-[0_0_0_3px_rgba(9,105,218,0.3)]
    focus:outline-none
    transition-all duration-150
  "
/>
```

---

## Component Recipes


### Button

Clean professional button with subtle borders, system fonts, and GitHub-like styling

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, danger, outline

### Card

Clean card with subtle border, white background, and minimal shadow like GitHub panels

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, muted

### Input

Clean input with subtle border, white background, and blue focus ring like GitHub forms

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, contrast

---

## Example Prompts


### Repository Homepage

Repository page in GitHub style

```
用 GitHub Style 创建一个仓库首页，要求：
1. 顶部：深色导航栏，搜索框
2. 仓库信息：名称、描述、语言标签
3. 文件列表：表格布局，悬停高亮
4. README 展示区：白色背景，代码块
5. 右侧：About 面板、贡献者头像
```

### Issue List

Issue tracking in GitHub style

```
用 GitHub Style 设计一个 Issue 列表页，要求：
1. 筛选栏：Open/Closed 切换，标签筛选
2. Issue 列表：标题、标签、作者、时间
3. 标签使用语义色：bug(红)、enhancement(蓝)、help-wanted(绿)
4. 分页控件：简洁的页码导航
5. 整体简洁、信息密度适中
```

### Portfolio Showcase

Generate a portfolio showcase in GitHub Style style

```
Create a portfolio showcase page using GitHub Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* GitHub Style 全局样式 */

:root {
  --gh-blue: #0969da;
  --gh-green: #1f883d;
  --gh-yellow: #9a6700;
  --gh-red: #cf222e;
  --gh-fg: #1f2328;
  --gh-fg-muted: #656d76;
  --gh-bg: #ffffff;
  --gh-bg-subtle: #f6f8fa;
  --gh-border: #d0d7de;
  --gh-nav-bg: #24292f;
}

/* 基础文字样式 */
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
  color: var(--gh-fg);
  line-height: 1.5;
  font-size: 14px;
}

/* 代码块 */
.gh-code {
  font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace;
  font-size: 85%;
  background: var(--gh-bg-subtle);
  border-radius: 6px;
  padding: 0.2em 0.4em;
}

/* 仓库名称链接 */
.gh-repo-link {
  color: var(--gh-blue);
  font-weight: 600;
  text-decoration: none;
}
.gh-repo-link:hover {
  text-decoration: underline;
}

/* 标签/徽章 */
.gh-label {
  display: inline-block;
  padding: 0 7px;
  font-size: 12px;
  font-weight: 500;
  line-height: 18px;
  border: 1px solid transparent;
  border-radius: 2em;
}

/* 分隔线 */
.gh-divider {
  border: none;
  border-top: 1px solid var(--gh-border);
  margin: 1rem 0;
}
@keyframes github-style-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes github-style-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.github-style-card {
  position: relative;
  overflow: hidden;
}

.github-style-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(9, 105, 218, 0.05), transparent);
  pointer-events: none;
}

.github-style-card:hover::before {
  opacity: 1;
}

.github-style-gradient {
  background: linear-gradient(135deg, #0969da, #1f883d);
}

.github-style-gradient-text {
  background: linear-gradient(135deg, #0969da, #1f883d);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.github-style-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(9, 105, 218, 0.08);
}

.github-style-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.github-style-animate-in {
  animation: github-style-fade-in 0.5s ease-out both;
}
```
