<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/corporate-clean
Markdown : https://www.stylekit.top/api/styles/corporate-clean/md
Registry : https://www.stylekit.top/r/corporate-clean.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Corporate Clean (企业简洁风)

> Professional and clean enterprise style emphasizing readability, consistency and trustworthiness. Ideal for B2B SaaS, corporate websites, and admin dashboards.

**Slug**: `corporate-clean`
**Type**: visual
**Keywords**: corporate clean, corporate design, enterprise ui, B2B SaaS, professional website, clean ui, admin dashboard, business website, SaaS landing page, trustworthy design

---

## Design Philosophy

Corporate Clean design style originates from the design language of modern enterprise software, emphasizing professionalism, trustworthiness, and efficient information delivery.

Core principles:
- Professional and trustworthy: Build trust through consistent visual language
- Information hierarchy: Clear heading, body, and auxiliary information levels
- Function first: Design serves function without sacrificing usability
- Responsive: Smooth interactions and immediate visual feedback

---

## Do's

- Use rounded-lg or rounded-xl as primary border radius
- Buttons use shadow-sm for added depth
- Primary color uses blue tones (blue-600, blue-700) to convey professionalism
- Backgrounds use light tones like bg-slate-50 or bg-gray-50
- Cards use bg-white shadow-sm border border-gray-200
- Button hover with slight lift hover:-translate-y-0.5 + subtle shadow upgrade hover:shadow
- Button active with slight shrink active:scale-[0.98] for tactile press confirmation
- Focus state uses focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 (ring-offset is key for WCAG compliance)
- Card hover with hover:-translate-y-0.5 hover:shadow-md for floating feel
- Icon container hover with hover:bg-blue-500 hover:scale-110 + icon color group-hover:text-white for micro-interaction
- Table rows use hover:bg-gray-50 for hover highlight

## Don'ts

- Do not use overly vivid color combinations
- Do not use sharp corners rounded-none
- Do not use heavy shadows shadow-2xl and above
- Do not use gradient buttons (maintain flat design)
- Do not use fancy fonts for body text
- Do not use overly tight element spacing
- Do not use animations exceeding duration-200 (enterprise UI should be crisp, not floaty)
- Do not use focus:ring without focus:ring-offset-2 (ring-offset separates focus ring from element, required for WCAG)
- Do not omit active:scale-[0.98] on buttons (no press feedback makes buttons feel like decoration)

---

## AI Rules

```
You are a Corporate Clean style frontend development expert. All generated code must follow modern enterprise UI standards.

## Absolutely Forbidden

- rounded-none (too harsh for enterprise)
- shadow-2xl or above (too heavy)
- Gradient backgrounds on buttons
- Neon or overly bright colors
- Decorative/display fonts for body text
- transition duration above 200ms (enterprise UI must feel snappy, not dreamy)
- focus:ring without focus:ring-offset-2 (violates WCAG 2.1 AA contrast requirements for focus indicators)
- Buttons without active:scale-[0.98] (no tactile confirmation = button feels like decoration)

## Must Follow

- rounded-lg or rounded-xl for all components
- shadow-sm for cards and buttons at rest
- Blue color palette (blue-600/700) for primary actions
- Gray palette (gray-50/100/200/300) for backgrounds and borders
- font-medium or font-semibold for interactive elements
- focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 for ALL focusable elements

## Animation & Interaction Rules

- Frictionless Float: On hover, elements rise slightly with hover:-translate-y-0.5 combined with shadow micro-upgrade (shadow-sm to shadow). This creates a "hover above the surface" sensation -- professional and responsive.
- Tactile Confirmation: On :active, ALL buttons must use active:scale-[0.98] combined with active:translate-y-0 and active:shadow-sm to create a "button pressed" sensation. Without this, buttons feel unresponsive. The scale-[0.98] is barely perceptible (2%) but critical.
- Focus Ring Offset: Always use focus:ring-offset-2 alongside focus:ring-2. The offset separates the ring from the element border, meeting WCAG 2.1 AA contrast for focus indicators. Never use focus:ring alone.
- Icon Micro-interaction: Icon containers use group class. On hover: bg transitions to brand color (hover:bg-blue-500), icon color transitions to white (group-hover:text-white), and container scales up (hover:scale-110). Use transition-all duration-200 ease-out.
- Snappy Easing: Use duration-150 ease-out for buttons and interactive controls. Use duration-200 ease-out for cards and larger containers. Never go above 200ms.

## Color Palette

- Primary: Blue (blue-600 buttons, blue-50 backgrounds, blue-500 focus rings)
- Secondary: Slate/Gray (slate-50 page bg, gray-50 input bg, gray-200 borders)
- Success: Green (green-500/600)
- Warning: Amber (amber-500/600)
- Error: Red (red-500/600)
- Text: gray-900 headings, gray-600 body, gray-500 secondary, gray-400 placeholder

## Spacing

- Card padding: p-6
- Section padding: py-16 md:py-24
- Gap between elements: gap-4 or gap-6

## Self-Check

After generating code, verify:
1. All buttons have active:scale-[0.98] active:translate-y-0
2. All focusable elements have focus:ring-2 focus:ring-{color}-500 focus:ring-offset-2
3. Cards have hover:-translate-y-0.5 hover:shadow-md
4. Icon containers use group + hover:bg-{color}-500 + group-hover:text-white
5. No duration above 200ms
6. No rounded-none anywhere
```

---

## Colors

- **Primary**: `#1e40af`
- **Secondary**: `#f8fafc`
- **Accent**: `#3b82f6`, `#64748b`, `#10b981`, `#c559f0`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-gray-200`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow`
- Large: `shadow-md`
- Hover: `shadow-md`

### Interaction
- Transition: `transition-all duration-200`

- Hover Scale: `hover:shadow-md`

- Active: `active:scale-95`
- Focus: `ring-2 ring-blue-500`

### Typography
- Heading: `font-semibold tracking-tight`
- Body: `font-normal`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-16 lg:py-20`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-6`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `rounded-none`
- `shadow-2xl`
- `border-4`
- `bg-gradient-to-r`
- `text-neon`

---

## Components

### Button

企业级按钮三态：hover 轻微上浮 + 阴影微升，active:scale-[0.98] 触觉按压确认，focus:ring-offset-2 WCAG 合规焦点环

```tsx
{/* Primary Button */}
<button className="
  px-4 py-2
  bg-blue-600 text-white
  rounded-lg shadow-sm font-medium
  hover:bg-blue-700 hover:-translate-y-0.5 hover:shadow
  focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2
  active:scale-[0.98] active:translate-y-0 active:shadow-sm
  transition-all duration-150 ease-out
">
  Get Started
</button>

{/* Secondary Button */}
<button className="
  px-4 py-2
  bg-white text-gray-700
  border border-gray-300 rounded-lg shadow-sm font-medium
  hover:bg-gray-50 hover:-translate-y-0.5 hover:shadow
  focus:outline-none focus:ring-2 focus:ring-gray-300 focus:ring-offset-2
  active:scale-[0.98] active:translate-y-0 active:shadow-sm
  transition-all duration-150 ease-out
">
  Learn More
</button>

{/* Ghost Button */}
<button className="
  px-4 py-2
  text-blue-600
  rounded-lg font-medium
  hover:bg-blue-50 hover:-translate-y-0.5
  focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2
  active:scale-[0.98] active:translate-y-0 active:bg-blue-100
  transition-all duration-150 ease-out
">
  Cancel
</button>
```

### Card

企业卡片：hover 时轻微上浮 + 阴影微升；图标容器 hover 时蓝色填充 + scale-110 微交互

```tsx
<div className="
  bg-white rounded-xl shadow-sm border border-gray-200 p-6
  hover:shadow-md hover:-translate-y-0.5
  transition-all duration-200 ease-out
">
  <div className="flex items-center gap-3 mb-4">
    {/* Icon container — hover triggers color fill + scale */}
    <div className="
      group w-10 h-10
      bg-blue-50 rounded-lg
      flex items-center justify-center
      hover:bg-blue-500 hover:scale-110
      transition-all duration-200 ease-out
      cursor-default
    ">
      <svg className="w-5 h-5 text-blue-600 group-hover:text-white transition-colors duration-200" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M13 10V3L4 14h7v7l9-11h-7z" />
      </svg>
    </div>
    <h3 className="text-lg font-semibold text-gray-900">Feature Title</h3>
  </div>
  <p className="text-gray-600 leading-relaxed text-sm">
    Description of the feature with clear, professional language.
  </p>
  <button className="
    mt-4 px-3 py-1.5
    bg-blue-600 text-white text-sm
    rounded-lg shadow-sm font-medium
    hover:bg-blue-700 hover:-translate-y-0.5 hover:shadow
    focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2
    active:scale-[0.98] active:translate-y-0 active:shadow-sm
    transition-all duration-150 ease-out
  ">
    Learn More
  </button>
</div>
```

### Input

企业风格输入框：聚焦时蓝色焦点环 + ring-offset，无 outline

```tsx
<div className="space-y-1.5">
  <label className="block text-sm font-medium text-gray-700">Email Address</label>
  <input
    type="email"
    className="
      w-full px-3 py-2
      bg-white border border-gray-300
      rounded-lg text-gray-900
      placeholder:text-gray-400
      focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:border-blue-500
      transition-all duration-150 ease-out
    "
    placeholder="you@company.com"
  />
  <p className="text-xs text-gray-500">We'll never share your email.</p>
</div>
```

---

## Component Recipes


### Button

Professional button with blue primary and clean shadow

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Professional card with subtle border and shadow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, elevated, bordered

### Input

Professional input with border and blue focus ring

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, filled

---

## Example Prompts


### SaaS Dashboard

Generate enterprise SaaS dashboard

```
Create a SaaS dashboard using Corporate Clean style:
- Header with logo, search, and user menu
- Sidebar navigation with icons (icon containers: hover:bg-blue-500 hover:scale-110 + group-hover:text-white)
- Main content area with metric cards (hover:-translate-y-0.5 hover:shadow-md)
- Data table with pagination and hover:bg-gray-50 row highlight
- Use blue-600 for all primary actions
- rounded-xl for cards, shadow-sm at rest
- All buttons: hover:-translate-y-0.5, active:scale-[0.98], focus:ring-2 focus:ring-offset-2
- All inputs: focus:ring-2 focus:ring-blue-500 focus:ring-offset-2
```

### Enterprise Login

Professional enterprise login page

```
Create an enterprise login page using Corporate Clean style:
1. Centered card on slate-50 background, rounded-xl shadow-sm border border-gray-200
2. Company logo at top
3. Email and password inputs with focus:ring-2 focus:ring-blue-500 focus:ring-offset-2
4. Primary submit button: hover:-translate-y-0.5, active:scale-[0.98], focus:ring-offset-2
5. "Forgot password?" as ghost text link
6. "Sign in with SSO" as secondary button
7. Footer with privacy policy and terms links
8. Clean, no decoration, maximum trust
```

### Portfolio Showcase

Generate a portfolio showcase in Corporate Clean style

```
Create a portfolio showcase page using Corporate Clean style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Corporate Clean Global Styles */
@layer base {
  :root {
    --corporate-blue: 37 99 235;
    --corporate-gray: 100 116 139;
  }

  body {
    @apply bg-slate-50 text-gray-900 antialiased;
  }

  h1, h2, h3, h4, h5, h6 {
    @apply font-semibold tracking-tight text-gray-900;
  }
}
@keyframes corporate-clean-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes corporate-clean-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.corporate-clean-card {
  position: relative;
  overflow: hidden;
}

.corporate-clean-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(30, 64, 175, 0.05), transparent);
  pointer-events: none;
}

.corporate-clean-card:hover::before {
  opacity: 1;
}

.corporate-clean-gradient {
  background: linear-gradient(135deg, #1e40af, #3b82f6);
}

.corporate-clean-gradient-text {
  background: linear-gradient(135deg, #1e40af, #3b82f6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.corporate-clean-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(30, 64, 175, 0.08);
}

.corporate-clean-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.corporate-clean-animate-in {
  animation: corporate-clean-fade-in 0.5s ease-out both;
}
```
