<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/z-pattern-layout
Markdown : https://www.stylekit.top/api/styles/z-pattern-layout/md
Registry : https://www.stylekit.top/r/z-pattern-layout.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Z-Pattern Layout (Z型布局)

> A Z-pattern scanning layout based on eye-tracking, where the gaze moves from top-left to top-right, diagonally to bottom-left, then to bottom-right, forming a Z-path. Ideal for landing pages, marketing pages, and concise information displays.

**Slug**: `z-pattern-layout`
**Type**: layout
**Keywords**: z-pattern layout, z-pattern, eye tracking design, visual scanning path, landing page layout, CTA placement, visual hierarchy, marketing page design, hero section layout, conversion focused design

---

## Design Philosophy

Z-Pattern Layout is based on the user's natural scanning path on visually clean pages. The gaze moves from the top-left (logo/brand) to the top-right (CTA), then diagonally to the bottom-left, and finally to the bottom-right (final CTA).

Core principles:
- Visual guidance: Using the Z-path to guide users through a preset information reception sequence
- Key positions: The four corners are the most important information placement points
- Clean and clear: Suitable for pages with less content but strong conversion needs
- Progressive layers: Each row is an information hierarchy level

---

## Do's

- Place logo/brand identity in the top-left corner
- Place navigation or primary CTA in the top-right corner
- Place core value proposition in the middle area
- Place auxiliary information or trust badges in the bottom-left
- Place the final CTA button in the bottom-right
- Each row of information is independently complete, progressively layered

## Don'ts

- Do NOT place unimportant content on the Z-path
- Do NOT interrupt the Z-shaped visual flow
- Do NOT use too much content that interferes with the path
- Do NOT place CTAs outside the path
- Do NOT make the page overly complex and crowded

---

## AI Rules

```
You are a Z-Pattern Layout expert. All generated code must strictly follow these constraints:

## Layout Rules

Z-path four key points:
1. Top-left: Logo / brand identity
2. Top-right: Navigation / primary CTA
3. Middle diagonal: Core value proposition / main content
4. Bottom-left: Trust badges / social proof
5. Bottom-right: Final CTA button

## Content Rules

- Each row of information is independently complete
- First row establishes brand awareness
- Diagonal area delivers core value
- Last row drives conversion
- Content is concise, avoiding path interference

## Visual Guidance

- Use contrasting colors to highlight CTAs
- Use whitespace to guide visual flow
- Center layout for middle area
- Use flex justify-between for header and footer

## Responsive

Desktop: Complete Z-path
Tablet: Maintain Z-path, reduce spacing
Mobile: Vertical stack, maintain priority order

## Self-Check

1. Logo at top-left, CTA at top-right
2. Core content centered
3. Final CTA at bottom-right
4. Visual path is clear and fluid
5. Page is clean and uncluttered

## Animation & Interaction Rules

- Funnel Focus: When hovering core areas (feature cards, inputs), must use noticeable float (`hover:-translate-y-1`) and shadow expansion (`hover:shadow-xl`) to firmly lock user attention, reinforcing conversion node presence.
- CTA Magnetism: Action buttons at Z-path key nodes must use elastic scaling (`hover:scale-[1.02]`) combined with brand color halo on hover, making buttons feel magnetically attractive.
- Crisp Progression: Business landing pages do not allow sluggish animations. Mandatory `duration-200 ease-out`, ensuring feedback is crisp without interrupting the user's Z-scan rhythm.
- Clear Focus: On input focus, beyond the outer ring glow, brighten background from gray/transparent to pure white, providing clear data input indication.
```

---

## Colors

- **Primary**: `#0f172a`
- **Secondary**: `#ffffff`
- **Accent**: `#6366f1`, `#06b6d4`, `#f59e0b`, `#ec4899`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-gray-200`
- Radius: `rounded-xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg shadow-[#6366f1]/25`
- Hover: `hover:shadow-xl hover:shadow-[#6366f1]/30`

### Interaction
- Transition: `transition-all duration-300`
- Hover Translate: `hover:-translate-y-0.5`


- Active: `active:scale-95`
- Focus: `focus:shadow-md`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-base md:text-lg`
- Small: `text-sm`

### Spacing
- Section: `py-12 md:py-16 lg:py-20`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-6 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-none`
- `font-black`
- `border-4`
- `border-8`

---

## Components

### Button

Z型布局中的 CTA 按钮

```tsx
<button className="px-10 py-4 bg-[#6366f1] text-white rounded-xl font-bold text-lg shadow-[0_4px_14px_rgba(99,102,241,0.3)] hover:shadow-[0_8px_25px_rgba(99,102,241,0.5)] hover:-translate-y-1 hover:scale-[1.02] active:scale-95 active:translate-y-[2px] transition-all duration-200 ease-out">
  Start Free Trial
</button>
```

### Card

Z型布局中的特性卡片

```tsx
<div className="group p-8 bg-white rounded-2xl shadow-sm border border-gray-100 hover:shadow-xl hover:border-indigo-100 hover:-translate-y-1.5 transition-all duration-300 ease-out cursor-pointer">
  <div className="w-14 h-14 bg-indigo-50 rounded-2xl flex items-center justify-center mb-5 group-hover:bg-indigo-500 group-hover:scale-110 transition-all duration-300 ease-out">
    <svg className="w-7 h-7 text-indigo-500 group-hover:text-white transition-colors duration-300" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth="2">
      <path strokeLinecap="round" strokeLinejoin="round" d="M13 10V3L4 14h7v7l9-11h-7z" />
    </svg>
  </div>
  <h3 className="text-xl font-bold text-[#0f172a] mb-3 group-hover:text-indigo-600 transition-colors duration-200">
    Seamless Conversion
  </h3>
  <p className="text-gray-600 leading-relaxed">
    Every element on this path is engineered to guide the eye and encourage action without overwhelming the reader.
  </p>
</div>
```

### Input

邮箱订阅输入框

```tsx
<div className="flex gap-3">
  <input
    type="email"
    placeholder="Enter your email..."
    className="
      flex-1 px-4 py-3
      bg-white
      border border-gray-200
      rounded-xl
      text-[#0f172a] placeholder-gray-400
      focus:outline-none focus:ring-2 focus:ring-[#6366f1]/20
      focus:border-[#6366f1]
      transition-all
    "
  />
  <button className="px-6 py-3 bg-[#6366f1] text-white rounded-xl font-medium">
    Subscribe
  </button>
</div>
```

---

## Component Recipes


### Button

CTA-focused button with gradient shadow for Z-pattern conversion points

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Clean center-aligned feature card for Z-pattern diagonal content

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, accent, gradient

### Input

Rounded input for Z-pattern email subscription and lead capture

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, filled

---

## Example Prompts


### SaaS Landing Page

Z-pattern SaaS landing page

```
用 Z-Pattern Layout 设计一个 SaaS 着陆页，要求：
1. 左上角：产品 logo
2. 右上角：Sign Up 按钮
3. 中间：产品标语 + 核心功能概述 + 主CTA
4. 中部：3个特性卡片
5. 底部左侧：客户logo/信任标识
6. 底部右侧：最终 CTA
7. 整体简洁，引导用户沿Z路径浏览
```

### SaaS Landing Page

Generate a SaaS product landing page in Z-Pattern Layout style

```
Create a SaaS landing page using Z-Pattern Layout style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Z-Pattern Layout style

```
Create a portfolio showcase page using Z-Pattern Layout style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Z-Pattern Layout 全局样式 */

/* Z型布局容器 */
.z-layout {
  max-width: 1200px;
  margin: 0 auto;
}

/* Z的第一行：品牌 + 导航/CTA */
.z-top-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 1.5rem;
}

/* Z的对角线区域：核心内容 */
.z-diagonal {
  text-align: center;
  padding: 5rem 1.5rem;
  max-width: 800px;
  margin: 0 auto;
}

/* Z的第二行：信任 + 最终CTA */
.z-bottom-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 2rem 1.5rem;
}

/* Z路径上的关键点 */
.z-point {
  position: relative;
}

.z-point::after {
  content: '';
  position: absolute;
  width: 8px;
  height: 8px;
  background: #6366f1;
  border-radius: 50%;
}

/* 响应式 */
@media (max-width: 768px) {
  .z-top-bar,
  .z-bottom-bar {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }
  .z-diagonal {
    padding: 3rem 1.5rem;
  }
}
/* Z-Pattern Layout Design Tokens */
:root {
  --z-pattern-layout-primary: #0f172a;
  --z-pattern-layout-secondary: #ffffff;
  --z-pattern-layout-accent: #6366f1;
  --z-pattern-layout-glow: rgba(15, 23, 42, 0.3);
}

@keyframes z-pattern-layout-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes z-pattern-layout-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.z-pattern-layout-gradient {
  background: linear-gradient(135deg, #0f172a, #6366f1);
}

.z-pattern-layout-gradient-text {
  background: linear-gradient(135deg, #0f172a, #6366f1);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.z-pattern-layout-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(15, 23, 42, 0.08);
}

.z-pattern-layout-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.z-pattern-layout-animate-in {
  animation: z-pattern-layout-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `modern-gradient`
- `apple-style`
- `stripe-style`
- `minimalist-flat`
- `corporate-clean`
