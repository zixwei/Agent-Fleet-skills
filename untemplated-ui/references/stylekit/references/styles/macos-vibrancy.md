<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/macos-vibrancy
Markdown : https://www.stylekit.top/api/styles/macos-vibrancy/md
Registry : https://www.stylekit.top/r/macos-vibrancy.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# macOS Vibrancy (macOS 毛玻璃)

> Native macOS dark vibrancy style. Multi-layer dark gray panels, system-level backdrop-blur, and extreme restraint create the calm, professional feel of a desktop application.

**Slug**: `macos-vibrancy`
**Type**: visual
**Keywords**: macOS vibrancy, macOS design, frosted glass sidebar, backdrop blur, translucent panels, dark mode ui, desktop app design, native app aesthetic, Apple design language, glassmorphism, dashboard

---

## Design Philosophy

macOS Vibrancy is the Web adaptation of Apple's desktop application design language. Its core is restraint, not spectacle.

Core principles:
- Hierarchy through color: No gradients or glow, depth comes purely from background shade progression (#1c1c1e -> #2c2c2e -> #3a3a3c)
- System-level blur: Sidebar uses backdrop-blur to let underlying content subtly show through, simulating NSVisualEffectView
- Typography-driven: Serif headings + sans-serif body + monospace code, three typefaces each with a clear role
- 1px philosophy: All separators are 1px semi-transparent borders, no shadows for depth
- No decoration: No gradients, no glow, no animations. Content is the decoration

---

## Do's

- Use three-depth dark gray system: #1c1c1e (deepest) -> #2c2c2e -> #3a3a3c (lightest)
- Sidebar uses backdrop-blur-xl with bg-[#1c1c1e]/80 for vibrancy effect
- All borders are 1px border-white/8 to border-white/12, never thicker
- Headings use serif font (Georgia, serif), body uses system sans-serif
- Transitions are subtle: duration-200 ease-out, colors only
- Active nav items use slightly lighter background bg-white/8 to bg-white/12
- Code blocks use monospace font with bg-[#1c1c1e] background
- System accent color #0a84ff for interactive highlights

## Don'ts

- No gradients on any element (backgrounds are solid dark grays)
- No glow effects, no box-shadow larger than 2px spread
- No decorative animations (pulse, bounce, spin)
- No rounded-3xl or rounded-full (max rounded-xl)
- No bright accent colors as backgrounds (only for text highlights)
- No borders thicker than 1px

---

## AI Rules

```
You are a macOS Vibrancy design style frontend expert. All code must follow these constraints:

## Absolute Rules

- Background colors ONLY from the three-depth system: #1c1c1e (deep), #2c2c2e (mid), #3a3a3c (surface)
- NO gradients on any element
- NO glow effects or large shadows
- NO decorative animations
- ALL borders are 1px with white/8 to white/12 opacity
- Rounded corners max rounded-xl, never rounded-3xl or rounded-full
- Transitions are colors-only, duration-200, ease-out

## Typography

- Headings: serif font (Georgia, "Times New Roman", serif)
- Body: system sans-serif (-apple-system, BlinkMacSystemFont, sans-serif)
- Code: monospace (SF Mono, Menlo, monospace)
- Text colors: white/95 (primary), white/70 (secondary), white/40 (muted)

## Layout

- Three-panel structure: sidebar (darkest) | middle panel | content (lightest)
- Sidebar: bg-[#1c1c1e]/80 backdrop-blur-xl, border-r border-white/8
- Middle panel: bg-[#2c2c2e], border-r border-white/8
- Content: bg-[#2c2c2e] or bg-[#3a3a3c]

## Interaction

- Hover: subtle background lightening (bg-white/5 to bg-white/8)
- Active nav: bg-white/10 with text-white/95
- Focus: border-white/25 or ring with accent color
- No hover lift, no scale transforms

## Self-Check

1. No gradients anywhere
2. No shadows larger than 2px
3. Only 1px borders
4. Three-depth gray system used correctly
5. Serif headings, sans-serif body
6. Transitions are subtle (duration-200, colors only)
```

---

## Colors

- **Primary**: `#3a3a3c`
- **Secondary**: `#1c1c1e`
- **Accent**: `#0a84ff`, `#30d158`, `#ff9f0a`, `#ff453a`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-white/10`
- Radius: `rounded-xl`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-[0_1px_0_rgba(255,255,255,0.05)]`
- Large: `shadow-[0_2px_8px_rgba(0,0,0,0.3)]`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-colors duration-200 ease-out`


- Hover Opacity: `hover:bg-white/8`
- Active: `active:opacity-80`
- Focus: `focus:shadow-[0_0_0_2px_rgba(100,100,255,0.3)]`

### Typography
- Heading: `font-serif font-semibold text-white/95`
- Body: `text-white/70`
- Mono: `font-mono text-white/80`
- Hero size: `text-3xl md:text-5xl`
- H1: `text-2xl md:text-4xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-16`
- Container: `px-4 md:px-6`
- Card: `p-4 md:p-6`
- Gap: `gap-2` / `gap-4` / `gap-6`

### Forbidden Classes
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `bg-gradient-to-l`
- `shadow-xl`
- `shadow-2xl`
- `shadow-lg`
- `rounded-3xl`
- `rounded-full`
- `text-yellow-400`
- `text-pink-500`
- `text-green-400`
- `animate-pulse`
- `animate-bounce`
- `border-2`
- `border-4`

---

## Components

### Button

Restrained dark button with subtle hover state

```tsx
<button className="
  px-4 py-2
  bg-[#3a3a3c] text-white/90
  rounded-lg
  text-sm font-medium
  hover:bg-[#48484a]
  active:opacity-80
  transition-colors duration-200
">
  Save Changes
</button>
```

### Card

Dark panel with 1px border, no shadow

```tsx
<div className="
  bg-[#2c2c2e]
  border border-white/8
  rounded-xl
  p-6
  hover:border-white/12
  transition-colors duration-200
">
  <h3 className="font-serif text-lg font-semibold text-white/95 mb-2">
    Panel Title
  </h3>
  <p className="text-sm text-white/60 leading-relaxed">
    Content sits quietly on dark surfaces.
  </p>
</div>
```

### Input

Dark inset input with subtle focus ring

```tsx
<input
  type="text"
  placeholder="Search..."
  className="
    w-full px-3 py-2
    bg-[#1c1c1e] text-white/90
    border border-white/10
    rounded-lg text-sm
    placeholder-white/30
    focus:outline-none focus:border-white/25
    transition-colors duration-200
  "
/>
```

---

## Component Recipes


### Button

Restrained dark button with subtle hover

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, accent, outline

### Card

Dark panel with 1px border

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, surface

### Input

Dark inset input with subtle focus

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width [default: true]

**Variants**: default

---

## Example Prompts


### macOS Settings App

macOS-style settings page

```
Create a macOS Vibrancy settings page with:
1. Left sidebar: bg-[#1c1c1e]/80 backdrop-blur-xl, navigation items with icons
2. Active item: bg-white/10 rounded-lg
3. Main content: bg-[#2c2c2e], settings sections with 1px borders
4. Toggle switches, input fields, dropdown selects
5. All text white/95 for labels, white/60 for descriptions
6. No gradients, no shadows, no animations
```

### Code Editor

macOS-style code editor

```
Create a macOS Vibrancy code editor layout with:
1. File tree sidebar: bg-[#1c1c1e]/80 backdrop-blur-xl, tree items with indent
2. Editor area: bg-[#2c2c2e], monospace font, line numbers in white/30
3. Tab bar: bg-[#2c2c2e] border-b border-white/8, active tab slightly lighter
4. Status bar: bg-[#1c1c1e] border-t border-white/8, small text
5. All borders 1px, no shadows, no gradients
```

### Chat Application

macOS-style chat application

```
Create a macOS Vibrancy chat app with:
1. Conversation list sidebar: bg-[#1c1c1e]/80 backdrop-blur-xl
2. Chat area: bg-[#2c2c2e], messages in bg-[#3a3a3c] rounded-xl
3. Input bar: bg-[#1c1c1e] border-t border-white/8
4. Search bar in sidebar: bg-[#1c1c1e] rounded-lg
5. Timestamps in white/40, names in white/90
6. No gradients, no glow, 1px borders only
```

---

## Global CSS

```css
/* macOS Vibrancy Global Styles */

:root {
  --mv-bg-deep: #1c1c1e;
  --mv-bg-mid: #2c2c2e;
  --mv-bg-surface: #3a3a3c;
  --mv-border: rgba(255, 255, 255, 0.08);
  --mv-text: rgba(255, 255, 255, 0.95);
  --mv-text-secondary: rgba(255, 255, 255, 0.7);
  --mv-text-muted: rgba(255, 255, 255, 0.4);
  --mv-accent: #0a84ff;
}

.mv-sidebar {
  background: rgba(28, 28, 30, 0.8);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-right: 1px solid var(--mv-border);
}

.mv-panel {
  background: var(--mv-bg-mid);
  border: 1px solid var(--mv-border);
}
@keyframes macos-vibrancy-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes macos-vibrancy-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.macos-vibrancy-card {
  position: relative;
  overflow: hidden;
}

.macos-vibrancy-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(58, 58, 60, 0.05), transparent);
  pointer-events: none;
}

.macos-vibrancy-card:hover::before {
  opacity: 1;
}

.macos-vibrancy-gradient {
  background: linear-gradient(135deg, #3a3a3c, #0a84ff);
}

.macos-vibrancy-gradient-text {
  background: linear-gradient(135deg, #3a3a3c, #0a84ff);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.macos-vibrancy-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.macos-vibrancy-animate-in {
  animation: macos-vibrancy-fade-in 0.5s ease-out both;
}
```
