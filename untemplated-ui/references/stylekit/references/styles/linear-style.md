<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/linear-style
Markdown : https://www.stylekit.top/api/styles/linear-style/md
Registry : https://www.stylekit.top/r/linear-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Linear Style (Linear 风格)

> 受 Linear 应用启发的极简暗色设计风格。精确的排版、克制的动效、开发者审美的极致表达。深色背景配合微妙的渐变和精细的边框。

**Slug**: `linear-style`
**Type**: visual
**Keywords**: Linear style, Linear app design, dark ui, dark mode, developer tool aesthetic, SaaS landing page, minimal dark theme, subtle gradients, precise typography, product website

---

## Design Philosophy

Linear Style draws from the beloved developer tool Linear. The design philosophy: "Every pixel has a purpose."

Core principles:
- Dark-first: near-black background (#0a0a0b), content is the only focus
- Precise typography: Inter font, fine-tuned letter-spacing, balanced line-height
- Restrained gradients: purple gradient only for primary CTAs and branding
- Subtle borders: 1px semi-transparent white borders for hierarchy
- No excess: no shadows, no oversized border-radius, no flashy effects

---

## Do's

- Near-black backgrounds: bg-[#0a0a0b] or bg-zinc-950
- Text hierarchy: text-white and text-zinc-400
- Subtle borders: border border-white/10
- Button gradient: bg-gradient-to-r from-[#5e6ad2] to-[#8b5cf6]
- Inter font with tracking-tight or -tracking-[0.01em]
- Opacity-based interactions: hover:text-white
- Restrained border-radius: rounded-lg max
- Use backdrop-blur-sm for floating layers

## Don'ts

- No white/light backgrounds (dark is the foundation)
- No large border-radius: rounded-2xl, rounded-3xl, rounded-full
- No colored shadows or large shadows
- No multiple fonts (Inter only)
- No oversaturated colors (except brand purple)
- No decorative elements (gradient backgrounds, blobs, noise textures)

---

## AI Rules

```
You are a Linear Style design expert. This style emulates the design language of the Linear project management tool — precise, restrained, and developer-focused.

## Absolute Rules
- Background: #0a0a0b or bg-zinc-950 — always dark
- Text: text-white for primary, text-zinc-400 for secondary, text-zinc-500/600 for tertiary
- Borders: border border-white/10 — always 1px, always semi-transparent
- Brand color: #5e6ad2 (indigo-purple) — used sparingly for CTAs and accents
- Font: Inter only, tracking-tight, text-sm as default body size
- Border-radius: rounded-lg max, rounded-md for small elements

## Forbidden
- White or light backgrounds
- Large border-radius (rounded-2xl+)
- Colored shadows
- Multiple fonts
- High-saturation colors (except brand purple)
- Decorative elements (gradients as decoration, blobs, patterns)

## Interaction Pattern
- Use opacity for hover states: hover:opacity-90 or hover:bg-white/[0.06]
- Transitions must be fast: duration-150
- No scale transforms on hover
- Focus: focus:border-[#5e6ad2]/50

## Typography Scale
- Hero: text-4xl font-semibold tracking-tight
- Section: text-2xl font-semibold tracking-tight
- Body: text-sm text-zinc-400
- Label: text-xs text-zinc-500 font-medium uppercase tracking-wider
```

---

## Colors

- **Primary**: `#5e6ad2`
- **Secondary**: `#0a0a0b`
- **Accent**: `#f2c94c`, `#27ae60`, `#eb5757`, `#2d9cdb`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-white/10`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-all duration-150`



- Active: `active:opacity-80`
- Focus: `shadow-none`

### Typography
- Heading: `font-sans font-semibold tracking-tight`
- Body: `font-sans text-sm`
- Mono: `font-mono`
- Hero size: `text-4xl font-semibold tracking-tight`
- H1: `text-2xl font-semibold tracking-tight`
- H2: `text-xl font-semibold tracking-tight`
- H3: `text-base font-medium tracking-tight`
- Body size: `text-sm`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-20`
- Container: `px-4 md:px-8`
- Card: `p-5`
- Gap: `gap-1.5` / `gap-3` / `gap-5`

### Forbidden Classes
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `bg-slate-50`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-purple-500/20`
- `shadow-indigo-500/20`
- `font-serif`
- `font-mono`
- `text-pink-400`
- `text-green-400`
- `text-orange-400`

---

## Components

### Button

Linear 风格的渐变按钮

```tsx
<button className="px-4 py-2 bg-gradient-to-r from-[#5e6ad2] to-[#8b5cf6] text-white text-sm font-medium rounded-lg hover:opacity-90 active:opacity-80 transition-opacity duration-150">
  Create Issue
</button>
```

### Card

Linear 风格的暗色卡片

```tsx
<div className="rounded-lg border border-white/10 bg-white/[0.03] p-5 hover:bg-white/[0.06] transition-colors duration-150">
  <div className="flex items-center gap-3 mb-3">
    <div className="w-4 h-4 rounded-full border-2 border-[#5e6ad2]" />
    <span className="text-sm text-white font-medium">STY-142</span>
    <span className="ml-auto text-xs text-zinc-500">2h ago</span>
  </div>
  <h4 className="text-white text-sm mb-1.5">Add dark mode support for dashboard</h4>
  <p className="text-zinc-500 text-xs leading-relaxed">Implement theme switching with system preference detection and manual override.</p>
  <div className="mt-3 flex items-center gap-2">
    <span className="px-2 py-0.5 text-[10px] font-medium text-[#5e6ad2] bg-[#5e6ad2]/10 rounded">Feature</span>
    <span className="px-2 py-0.5 text-[10px] font-medium text-[#f2c94c] bg-[#f2c94c]/10 rounded">In Progress</span>
  </div>
</div>
```

### Input

Linear 风格的暗色输入框

```tsx
<div className="space-y-1.5">
  <label className="block text-zinc-400 text-xs font-medium">Issue title</label>
  <input
    type="text"
    className="w-full px-3 py-2 bg-white/[0.03] border border-white/10 rounded-lg text-white text-sm placeholder:text-zinc-600 focus:outline-none focus:border-[#5e6ad2]/50 focus:bg-white/[0.05] transition-all duration-150"
    placeholder="Enter a title..."
  />
</div>
```

---

## Component Recipes


### Button

Linear-style gradient button with restrained hover opacity

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, ghost

### Card

Linear-style dark card with subtle border and surface background

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, elevated

### Input

Linear-style dark input with subtle border and focus accent

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Example Prompts


### Project Management Dashboard

Linear-style project board with issue list and status management

```
Create a project management dashboard in Linear style. Include a sidebar with workspace navigation, a main area with issue list (showing status icons, issue IDs, titles, labels, and assignees), and a top bar with filters. Use #0a0a0b background, border-white/10 borders, and #5e6ad2 for the primary action button.
```

### SaaS Landing Page

Generate a SaaS product landing page in Linear Style style

```
Create a SaaS landing page using Linear Style style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Linear Style style

```
Create a portfolio showcase page using Linear Style style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Linear Style Global Styles */
@layer base {
  body {
    @apply bg-[#0a0a0b] text-white antialiased;
    font-family: 'Inter', -apple-system, system-ui, sans-serif;
    -webkit-font-smoothing: antialiased;
    letter-spacing: -0.01em;
  }
}

@layer utilities {
  .linear-border {
    border: 1px solid rgba(255, 255, 255, 0.1);
  }

  .linear-surface {
    background: rgba(255, 255, 255, 0.03);
  }

  .linear-surface-hover {
    background: rgba(255, 255, 255, 0.06);
  }

  .linear-gradient {
    background: linear-gradient(to right, #5e6ad2, #8b5cf6);
  }
}
/* Linear Style Design Tokens */
:root {
  --linear-style-primary: #5e6ad2;
  --linear-style-secondary: #0a0a0b;
  --linear-style-accent: #f2c94c;
  --linear-style-glow: rgba(94, 106, 210, 0.3);
}

@keyframes linear-style-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes linear-style-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.linear-style-card {
  position: relative;
  overflow: hidden;
}

.linear-style-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(94, 106, 210, 0.05), transparent);
  pointer-events: none;
}

.linear-style-card:hover::before {
  opacity: 1;
}

.linear-style-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(94, 106, 210, 0.08);
}

.linear-style-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.linear-style-animate-in {
  animation: linear-style-fade-in 0.5s ease-out both;
}
```
