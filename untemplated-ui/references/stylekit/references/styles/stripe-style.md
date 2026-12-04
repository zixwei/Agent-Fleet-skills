<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/stripe-style
Markdown : https://www.stylekit.top/api/styles/stripe-style/md
Registry : https://www.stylekit.top/r/stripe-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Stripe Style (Stripe 风格)

> A refined and professional fintech style featuring Stripe purple as the primary color, complemented by gradient grid backgrounds, elegant card shadows, and smooth animations, ideal for payment products and developer tools.

**Slug**: `stripe-style`
**Type**: visual
**Keywords**: Stripe design, Stripe style website, fintech ui, SaaS landing page, gradient mesh, payment page design, developer tools, purple gradient, layered card shadows, tech startup landing page

---

## Design Philosophy

Stripe Style is a refined design style originating from Stripe, known for its signature purple and professional visual language. Through gradient grid backgrounds, elegant card shadows, and smooth animations, it conveys trust and technical prowess.

Core principles:
- Professional trust: Refined design conveys reliability
- Technical feel: Grid backgrounds and code elements showcase technical capability
- Brand consistency: Stripe purple runs throughout the entire design
- Smooth experience: Subtle animations enhance interactivity

---

## Do's

- Use Stripe purple #635bff as the primary color
- Add gradient grid backgrounds for a technical feel
- Use refined multi-layer shadows
- Maintain moderate border radii rounded-lg or rounded-xl
- Use smooth transition animations
- Use dark backgrounds for code blocks
- Fluid SaaS Motion: button hover uses `hover:-translate-y-0.5 transition-all duration-[300ms] ease-out` -- SaaS products feel responsive but never jarring, always smooth and controlled
- Floating Matrix: card hover lifts with `hover:-translate-y-1 hover:shadow-[0_12px_30px_rgba(0,0,0,0.08)] transition-all duration-[400ms] ease-out` -- the card floats up as if becoming interactive
- Liquid Gradient Focus: button uses inset highlight `shadow-[0_2px_5px_rgba(99,91,255,0.4),inset_0_1px_0_rgba(255,255,255,0.2)]` -- simulates light catching the convex surface of a real button
- Hairline Crispness: active press uses `active:scale-[0.98] active:translate-y-0 active:shadow-[inset_0_2px_4px_rgba(0,0,0,0.2)]` -- button physically depresses on click, inset shadow replaces outer glow

## Don'ts

- Do NOT use overly vibrant color schemes
- Do NOT use excessively large border radii
- Do NOT use rough shadows
- Do NOT ignore grid background elements
- Do NOT use unprofessional fonts
- Do NOT use `hover:scale-*` (Stripe buttons only float up, never scale -- scaling breaks the precision feel)
- Do NOT omit inset highlight shadow (Liquid Gradient Focus is the core of Stripe button texture, cannot be omitted)
- Do NOT use `ease-in-out` or `ease` (Stripe animations are always `ease-out` -- fast departure, gentle landing)
- Do NOT keep outer shadow in active state (Hairline Crispness requires only inset shadow on active)

---

## AI Rules

```
You are a Stripe Style design frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using non-Stripe brand colors as primary
- Using excessively large radii rounded-3xl, rounded-full (except buttons)
- Using rough single-layer shadows
- Ignoring grid background elements
- Using unprofessional color schemes

## Must Follow

- Primary color Stripe purple #635bff
- Dark text #0a2540
- Background color #f6f9fc
- Refined multi-layer shadows
- Moderate radii rounded-lg, rounded-xl
- Smooth transition animations

## Color Palette

Primary:
- Stripe purple: bg-[#635bff], text-[#635bff]
- Dark blue: text-[#0a2540]
- Background: bg-[#f6f9fc]

Accent colors:
- Cyan: #00d4ff
- Light purple: #7a73ff
- Bright cyan: #80e9ff

## Shadows

Card shadow:
shadow-[0_2px_4px_rgba(0,0,0,0.04),0_8px_16px_rgba(0,0,0,0.08)]

Button shadow:
shadow-[0_2px_4px_rgba(99,91,255,0.2),0_4px_8px_rgba(99,91,255,0.2)]

## Grid Background

Use CSS linear gradients to create grid:
background-image: linear-gradient(to right, rgba(99,91,255,0.1) 1px, transparent 1px),
                  linear-gradient(to bottom, rgba(99,91,255,0.1) 1px, transparent 1px);
background-size: 40px 40px;

## Self-Check

After generating code, verify:
1. Stripe purple used as primary color
2. Shadows are refined and multi-layered
3. Grid background elements present
4. Overall feel is professional and trustworthy

## Animation & Interaction Rules

- Fluid SaaS Motion: Button hover uses `hover:-translate-y-0.5 transition-all duration-[300ms] ease-out` -- SaaS feels responsive but never jarring. Never use `ease-in-out` (too slow) or instantaneous cuts.
- Floating Matrix: Card hover lifts with `hover:-translate-y-1 hover:shadow-[0_12px_30px_rgba(0,0,0,0.08)] transition-all duration-[400ms] ease-out`. The icon area uses `group-hover:scale-110 transition-transform duration-[400ms]` -- the card becomes interactive, the icon celebrates.
- Liquid Gradient Focus: Button uses inset highlight `shadow-[0_2px_5px_rgba(99,91,255,0.4),inset_0_1px_0_rgba(255,255,255,0.2)]` at rest, maintained on hover -- simulates convex glass surface catching light. Never use a flat-color button with no shadow.
- Hairline Crispness: Active press is `active:scale-[0.98] active:translate-y-0 active:shadow-[inset_0_2px_4px_rgba(0,0,0,0.2)]` -- the button physically depresses. The outer glow disappears; only the inset concave shadow remains.
```

---

## Colors

- **Primary**: `#635bff`
- **Secondary**: `#0a2540`
- **Accent**: `#00d4ff`, `#7a73ff`, `#80e9ff`, `#9f9aff`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-gray-200`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[0_1px_2px_rgba(0,0,0,0.05)]`
- Medium: `shadow-[0_2px_4px_rgba(0,0,0,0.04),0_8px_16px_rgba(0,0,0,0.08)]`
- Large: `shadow-[0_4px_8px_rgba(0,0,0,0.06),0_16px_32px_rgba(0,0,0,0.1)]`
- Hover: `hover:shadow-[0_4px_8px_rgba(0,0,0,0.06),0_16px_32px_rgba(0,0,0,0.1)]`

### Interaction
- Transition: `transition-all duration-200`
- Hover Translate: `hover:-translate-y-0.5`


- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_0_3px_rgba(99,91,255,0.3)]`

### Typography
- Heading: `font-semibold text-[#0a2540]`
- Body: `text-gray-600`
- Mono: `font-mono text-sm`
- Hero size: `text-5xl md:text-7xl`
- H1: `text-4xl md:text-5xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base`
- Small: `text-sm`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-8`
- Card: `p-6 md:p-8`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `rounded-3xl`
- `shadow-inner`
- `bg-gradient-to-br from-pink`
- `text-pink`

---

## Components

### Button

Stripe 风格按钮，Liquid Gradient Focus 内嵌高光 + Fluid SaaS Motion `duration-[300ms] ease-out` + Hairline Crispness active 下压感

```tsx
<button className="
  px-6 py-2.5
  bg-[#635bff]
  rounded-lg
  text-white font-medium text-sm
  shadow-[0_2px_5px_rgba(99,91,255,0.4),inset_0_1px_0_rgba(255,255,255,0.2)]
  hover:bg-[#5851ea]
  hover:shadow-[0_4px_10px_rgba(99,91,255,0.5),inset_0_1px_0_rgba(255,255,255,0.2)]
  hover:-translate-y-0.5
  active:scale-[0.98] active:translate-y-0
  active:shadow-[inset_0_2px_4px_rgba(0,0,0,0.2)]
  transition-all duration-[300ms] ease-out
">
  Get Started
</button>
```

### Card

Stripe 风格卡片，Floating Matrix `hover:-translate-y-1` 上浮 + 图标区域 `group-hover:scale-110 duration-[400ms]` + 深化阴影

```tsx
<div className="group p-6 bg-white rounded-xl shadow-[0_2px_10px_rgba(0,0,0,0.06),0_4px_20px_rgba(0,0,0,0.04)] hover:-translate-y-1 hover:shadow-[0_12px_30px_rgba(0,0,0,0.08),0_4px_10px_rgba(0,0,0,0.04)] transition-all duration-[400ms] ease-out cursor-pointer">
  <div className="w-10 h-10 bg-[#635bff]/10 rounded-lg flex items-center justify-center mb-4 transition-transform duration-[400ms] ease-out group-hover:scale-110">
    <svg className="w-5 h-5 text-[#635bff]" viewBox="0 0 20 20" fill="currentColor">
      <path d="M4 4a2 2 0 00-2 2v8a2 2 0 002 2h12a2 2 0 002-2V8a2 2 0 00-2-2H4z"/>
    </svg>
  </div>
  <h3 className="text-lg font-semibold text-[#0a2540] mb-2">
    Payments
  </h3>
  <p className="text-[#425466] text-sm leading-relaxed">
    Accept payments online with a complete platform
  </p>
</div>
```

### Input

Stripe 风格输入框

```tsx
<input
  type="text"
  placeholder="Card number"
  className="
    w-full px-4 py-3
    bg-white
    border border-gray-300
    rounded-lg
    text-[#0a2540] placeholder-gray-400
    shadow-[0_1px_2px_rgba(0,0,0,0.05)]
    focus:outline-none focus:ring-2 focus:ring-[#635bff] focus:border-transparent
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Stripe-inspired button with rounded-full, gradient, refined shadow and white text

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Stripe-inspired card with white background, rounded corners and generous padding

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, accent, gradient

### Input

Clean Stripe-style input with rounded corners and refined focus ring

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, white

---

## Example Prompts


### Payment Page

Stripe-style payment form

```
用 Stripe Style 创建一个支付页面，要求：
1. 背景：浅灰色 + 网格图案
2. 支付卡片：白色背景，精致阴影
3. 表单：卡号、有效期、CVV 输入框
4. 按钮：Stripe 紫，悬停上浮效果
5. 安全标识：锁图标和安全文字
```

### Developer Docs

Stripe-style API documentation

```
用 Stripe Style 设计一个开发者文档页面，要求：
1. 左侧：导航菜单，API 端点列表
2. 右侧：代码示例，深色背景
3. 标题：清晰的层级结构
4. 代码块：语法高亮，复制按钮
5. 整体：专业、技术感强
```

### Portfolio Showcase

Generate a portfolio showcase in Stripe Style style

```
Create a portfolio showcase page using Stripe Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Stripe Style 全局样式 */

:root {
  --stripe-purple: #635bff;
  --stripe-purple-light: #7a73ff;
  --stripe-dark: #0a2540;
  --stripe-cyan: #00d4ff;
  --stripe-bg: #f6f9fc;
  --stripe-grid: rgba(99, 91, 255, 0.1);
}

/* 网格背景 */
.stripe-grid-bg {
  background-image:
    linear-gradient(to right, var(--stripe-grid) 1px, transparent 1px),
    linear-gradient(to bottom, var(--stripe-grid) 1px, transparent 1px);
  background-size: 40px 40px;
}

/* Stripe 风格卡片阴影 */
.stripe-card {
  box-shadow:
    0 2px 4px rgba(0, 0, 0, 0.04),
    0 8px 16px rgba(0, 0, 0, 0.08);
  transition: box-shadow 0.3s ease;
}

.stripe-card:hover {
  box-shadow:
    0 4px 8px rgba(0, 0, 0, 0.06),
    0 16px 32px rgba(0, 0, 0, 0.1);
}

/* Stripe 风格按钮 */
.stripe-button {
  background: var(--stripe-purple);
  box-shadow:
    0 2px 4px rgba(99, 91, 255, 0.2),
    0 4px 8px rgba(99, 91, 255, 0.2);
  transition: all 0.2s ease;
}

.stripe-button:hover {
  transform: translateY(-2px);
  box-shadow:
    0 4px 8px rgba(99, 91, 255, 0.3),
    0 8px 16px rgba(99, 91, 255, 0.2);
}

/* 代码块样式 */
.stripe-code {
  background: var(--stripe-dark);
  border-radius: 8px;
  font-family: 'SF Mono', SFMono-Regular, Consolas, 'Liberation Mono', Menlo, monospace;
}
@keyframes stripe-style-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes stripe-style-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.stripe-style-card {
  position: relative;
  overflow: hidden;
}

.stripe-style-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(99, 91, 255, 0.05), transparent);
  pointer-events: none;
}

.stripe-style-card:hover::before {
  opacity: 1;
}

.stripe-style-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(99, 91, 255, 0.08);
}

.stripe-style-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.stripe-style-animate-in {
  animation: stripe-style-fade-in 0.5s ease-out both;
}
```
