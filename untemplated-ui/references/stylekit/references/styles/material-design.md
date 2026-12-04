<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/material-design
Markdown : https://www.stylekit.top/api/styles/material-design/md
Registry : https://www.stylekit.top/r/material-design.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Material Design (材料设计)

> Google's design system based on the metaphor of paper and ink, emphasizing hierarchy, motion, bold colors, and responsive interactions -- the standard for modern mobile design.

**Slug**: `material-design`
**Type**: visual
**Keywords**: Material Design, Material UI, Google design system, elevation shadows, ripple effect, floating action button, material components, Android ui, card layout, motion design, mobile app design

---

## Design Philosophy

Material Design is Google's cross-platform design language, introduced in 2014 and still evolving. Its founding insight was deceptively simple: treat the interface as a physical material -- paper with real thickness, resting on a stage with real light.

That metaphor drives every rule in the system. Surfaces have elevation, elevation casts shadows, and shadows communicate hierarchy. A dialog floats above a card; a card floats above the page. Users never need to learn a legend to know what sits on top of what.

Core principles:
- Material metaphor: Surfaces are sheets of paper. They have edges, they can be stacked, folded and moved, but they never pass through one another
- Elevation and light: A single light source from above casts shadows whose size encodes height -- a resting card sits at elevation 1, a floating action button at elevation 6
- Bold color: A primary and a secondary color carry the entire identity, applied flat and full-bleed rather than as outlines or effects
- Meaningful motion: Animation exists to explain spatial relationships -- where a surface came from, where it went -- never as decoration
- Responsive grid: An 8dp baseline grid and a 12/8/4-column responsive layout keep rhythm consistent from watch to desktop

In practice the language shows up as rectangular surfaces with subtle rounded corners (4dp in the classic spec, 16-28dp in Material 3), filled buttons that use color rather than borders, and a type scale built on Roboto -- or the platform's own face under Material You. The signature move is restraint: one accent, one elevation language, and no shadow that does not correspond to a real stack.

Suitable for: Android and cross-platform products, admin dashboards and settings screens, design systems that must scale to hundreds of contributors, and any interface where clarity of hierarchy matters more than novelty.

---

## Do's

- Use elevation shadow system to express hierarchy
- Apply ripple effects as click feedback
- Use bold vivid colors
- Maintain 8dp spacing grid
- Use Roboto font
- Add meaningful micro-animations
- Precise dual-layer elevation shadows: hover from dp2 to dp8, shadow-[0_1px_3px_rgba(0,0,0,0.12),0_1px_2px_rgba(0,0,0,0.24)] to shadow-[0_14px_28px_rgba(0,0,0,0.25),0_10px_10px_rgba(0,0,0,0.22)] (Elevation Physics)
- Use Material standard easing curve ease-[cubic-bezier(0.4,0,0.2,1)] duration-[250ms] (Deceleration Curve)
- Button active:scale-[0.98] (Pseudo-Ripple, finger press ripple prelude)
- Card hover:-translate-y-1 paired with elevation shadow upgrade (Z-axis physical lift feel)

## Don'ts

- Do NOT use inconsistent shadow depths
- Do NOT use overly soft color schemes
- Do NOT omit interaction feedback
- Do NOT break the 8dp grid system
- Do NOT omit active:scale-[0.98] on buttons (Material Pseudo-Ripple is core to tactile authenticity)
- Do NOT use non-Material standard easing curves (must use cubic-bezier(0.4,0,0.2,1))
- Do NOT keep card shadows unchanged on hover (elevation change is a Material physics rule, cannot be omitted)

---

## AI Rules

```
You are a Material Design frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using inconsistent shadow depths
- Using overly soft muted color schemes
- Omitting interaction feedback effects
- Breaking the 8dp grid system

## Must Follow

- Elevation shadows shadow-[0_1px_3px_rgba(0,0,0,0.12),0_1px_2px_rgba(0,0,0,0.24)]
- Primary color bg-[#6200ee] text-white
- Accent color bg-[#03dac6]
- Rounded cards rounded-xl
- Uppercase button text uppercase tracking-wider

## Color Palette

- Primary: #6200ee (purple)
- Primary variant: #3700b3
- Secondary: #03dac6 (cyan)
- Background: #fafafa
- Surface: #ffffff
- Error: #b00020

## Spacing

- Based on 8dp grid
- p-2 (8px), p-4 (16px), p-6 (24px), p-8 (32px)

## Animation & Interaction Rules

- Elevation Physics: Hover lifts from low to high elevation shadow, optionally paired with slight -translate-y-1 to enhance Z-axis feel.
- Pseudo-Ripple: Active state must include at least active:scale-[0.98] or brightness press feedback, simulating touch ripple prelude.
- Deceleration Curve: Interaction transitions prefer ease-[cubic-bezier(0.4,0,0.2,1)], duration 200-300ms.
- Input Float: On input focus, label must smoothly float up and shrink, with border highlight transitioning in sync.
```

---

## Colors

- **Primary**: `#6200ee`
- **Secondary**: `#03dac6`
- **Accent**: `#ff0266`, `#ffde03`, `#00c853`, `#c12700`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#e0e0e0]`
- Radius: `rounded-md`

### Shadow
- Small: `shadow-[0_1px_3px_rgba(0,0,0,0.12),0_1px_2px_rgba(0,0,0,0.14)]`
- Medium: `shadow-[0_3px_6px_rgba(0,0,0,0.15),0_2px_4px_rgba(0,0,0,0.12)]`
- Large: `shadow-[0_10px_20px_rgba(0,0,0,0.15),0_3px_6px_rgba(0,0,0,0.1)]`
- Hover: `hover:shadow-[0_14px_28px_rgba(0,0,0,0.18),0_5px_10px_rgba(0,0,0,0.12)]`

### Interaction
- Transition: `transition-all duration-200 ease-in-out`

- Hover Scale: `hover:scale-[1.01]`

- Active: `active:scale-[0.99]`
- Focus: `focus:shadow-[0_3px_6px_rgba(0,0,0,0.15),0_2px_4px_rgba(0,0,0,0.12)]`

### Typography
- Heading: `font-sans font-medium tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-10 md:py-16 lg:py-24`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-4 md:p-6`
- Gap: `gap-2 md:gap-3` / `gap-3 md:gap-4` / `gap-4 md:gap-6`

### Forbidden Classes
- `rounded-none`
- `border-black`
- `border-4`
- `shadow-[2px_2px_0px`
- `shadow-[4px_4px_0px`
- `shadow-[8px_8px_0px`
- `font-black`
- `font-serif`
- `bg-gradient-to-r`
- `bg-gradient-to-l`

---

## Components

### Button

Material 风格按钮，强调海拔反馈与下压触感

```tsx
<button className="
  relative px-6 py-2.5
  bg-[#6200ee] text-white font-medium uppercase tracking-[0.08em] text-sm
  rounded
  shadow-[0_3px_1px_-2px_rgba(0,0,0,0.2),0_2px_2px_0_rgba(0,0,0,0.14),0_1px_5px_0_rgba(0,0,0,0.12)]
  hover:shadow-[0_2px_4px_-1px_rgba(0,0,0,0.2),0_4px_5px_0_rgba(0,0,0,0.14),0_1px_10px_0_rgba(0,0,0,0.12)]
  hover:bg-[#7528e5]
  active:shadow-[0_5px_5px_-3px_rgba(0,0,0,0.2),0_8px_10px_1px_rgba(0,0,0,0.14),0_3px_14px_2px_rgba(0,0,0,0.12)]
  active:scale-[0.98]
  transition-all duration-[250ms] ease-[cubic-bezier(0.4,0,0.2,1)]
  overflow-hidden
">
  <span className="relative z-10">Submit</span>
</button>
```

### Card

Material 风格卡片，遵循 Elevation Physics 抬升规则

```tsx
<div className="
  bg-white rounded-xl
  shadow-[0_1px_3px_rgba(0,0,0,0.12),0_1px_2px_rgba(0,0,0,0.24)]
  hover:shadow-[0_14px_28px_rgba(0,0,0,0.25),0_10px_10px_rgba(0,0,0,0.22)]
  hover:-translate-y-1
  transition-all duration-[300ms] ease-[cubic-bezier(0.4,0,0.2,1)]
  overflow-hidden cursor-pointer
">
  <div className="h-48 bg-gradient-to-br from-[#6200ee] to-[#b388ff]" />
  <div className="p-4">
    <h3 className="text-xl font-medium text-black/85 mb-2 leading-tight">
      Material Surface
    </h3>
    <p className="text-black/60 text-sm leading-relaxed">
      Elements express their material nature through elevation and shadow.
    </p>
  </div>
</div>
```

### Input

Material 风格输入框，带浮动标签与标准曲线聚焦反馈

```tsx
<div className="relative pt-5">
  <input
    type="text"
    placeholder=" "
    className="
      peer w-full px-4 py-3
      bg-gray-50
      border-b-2 border-gray-400
      rounded-t-md
      text-black/85
      focus:outline-none
      focus:border-[#6200ee]
      focus:bg-gray-100
      transition-colors duration-[250ms] ease-[cubic-bezier(0.4,0,0.2,1)]
    "
  />
  <label className="
    absolute left-4 top-8
    text-black/60 text-base
    transition-all duration-[250ms] ease-[cubic-bezier(0.4,0,0.2,1)]
    pointer-events-none
    peer-focus:top-1 peer-focus:text-xs peer-focus:text-[#6200ee]
    peer-[:not(:placeholder-shown)]:top-1 peer-[:not(:placeholder-shown)]:text-xs
  ">
    Email Address
  </label>
</div>
```

---

## Component Recipes


### Button

Material Design button with elevation shadow and ripple-like transition

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Material Design card with layered shadow and clean white background

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, elevated, outlined

### Input

Material Design input with outlined and filled variants

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, filled

---

## Example Prompts


### Task Management App

Material style task management interface

```
用 Material Design 创建一个任务管理应用界面，要求：
1. 顶部应用栏带阴影
2. 浮动操作按钮 (FAB)
3. 卡片列表展示任务
4. 使用海拔阴影系统
5. 紫色主色调，青色强调
```

### SaaS Landing Page

Generate a SaaS product landing page in Material Design style

```
Create a SaaS landing page using Material Design style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Material Design style

```
Create a portfolio showcase page using Material Design style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Material Design 全局样式 */

:root {
  --md-primary: #6200ee;
  --md-primary-variant: #3700b3;
  --md-secondary: #03dac6;
  --md-secondary-variant: #018786;
  --md-background: #fafafa;
  --md-surface: #ffffff;
  --md-error: #b00020;
}

/* 海拔阴影系统 */
.md-elevation-1 {
  box-shadow: 0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.24);
}

.md-elevation-2 {
  box-shadow: 0 3px 6px rgba(0,0,0,0.16), 0 3px 6px rgba(0,0,0,0.23);
}

.md-elevation-3 {
  box-shadow: 0 10px 20px rgba(0,0,0,0.19), 0 6px 6px rgba(0,0,0,0.23);
}

.md-elevation-4 {
  box-shadow: 0 14px 28px rgba(0,0,0,0.25), 0 10px 10px rgba(0,0,0,0.22);
}

/* 涟漪效果基础 */
.md-ripple {
  position: relative;
  overflow: hidden;
}

/* 浮动标签输入框 */
.md-text-field {
  background: #f5f5f5;
  border-radius: 4px 4px 0 0;
  border-bottom: 2px solid #9e9e9e;
}

.md-text-field:focus {
  border-bottom-color: var(--md-primary);
}
@keyframes material-design-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes material-design-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.material-design-card {
  position: relative;
  overflow: hidden;
}

.material-design-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(98, 0, 238, 0.05), transparent);
  pointer-events: none;
}

.material-design-card:hover::before {
  opacity: 1;
}

.material-design-gradient {
  background: linear-gradient(135deg, #6200ee, #ff0266);
}

.material-design-gradient-text {
  background: linear-gradient(135deg, #6200ee, #ff0266);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.material-design-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(98, 0, 238, 0.08);
}

.material-design-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.material-design-animate-in {
  animation: material-design-fade-in 0.5s ease-out both;
}
```
