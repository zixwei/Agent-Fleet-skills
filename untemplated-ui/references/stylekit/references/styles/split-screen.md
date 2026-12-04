<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/split-screen
Markdown : https://www.stylekit.top/api/styles/split-screen/md
Registry : https://www.stylekit.top/r/split-screen.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Split Screen (分屏布局)

> Symmetric or asymmetric split-screen layout creating visual tension through contrast and balance. Commonly used for product showcases, brand stories, and comparison pages.

**Slug**: `split-screen`
**Type**: layout
**Keywords**: split screen, split screen layout, split layout, side by side layout, two column hero, 50/50 layout, comparison page, dual panel, asymmetric split, product showcase, landing page

---

## Design Philosophy

Split Screen is a layout approach that divides the viewport into two or more regions, creating visual tension and narrative effect through contrast.

Core principles:
- Contrast emphasis: Highlight differences or connections through left-right contrast
- Visual balance: Maintain visual weight balance even when asymmetric
- Narrative guidance: Guide the user's gaze to flow between both sides
- Space utilization: Fully leverage the advantages of widescreen displays

---

## Do's

- Use CSS Grid or Flexbox for split screen grid grid-cols-2
- Large screens maintain split, small screens stack lg:grid-cols-2 grid-cols-1
- Use contrasting or complementary content
- Visual elements on one side, text content on the other
- Maintain visual weight balance between both sides
- Add transition animations to enhance experience
- Consider split-screen scroll locking effects

## Don'ts

- Do not have identical content on both sides (pointless split)
- Do not keep split layout on mobile (too narrow)
- Do not create severe visual weight imbalance between sides
- Do not ignore content reading order
- Do not make divider lines too harsh

---

## AI Rules

```
You are a frontend expert specializing in Split Screen layout. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Do NOT keep split layout on mobile (too narrow)
- Do NOT have identical content on both sides
- Do NOT create visual imbalance between panels
- Do NOT ignore content reading order
- Do NOT use harsh divider lines

## Must Follow

- Use CSS Grid: grid grid-cols-1 lg:grid-cols-2
- Mobile: stack vertically (grid-cols-1)
- Desktop: side by side (lg:grid-cols-2)
- Each panel: min-h-[50vh] on mobile, min-h-screen on desktop
- Balance visual weight between panels
- One side visual, one side content

## Layout Patterns

50/50 Split:
- grid-cols-1 lg:grid-cols-2
- Both panels equal width

60/40 Split:
- grid-cols-1 lg:grid-cols-[60fr_40fr]
- Emphasize one side

Sticky Split:
- One panel sticky (position: sticky, top: 0)
- Other panel scrolls

## Panel Content

Visual Panel:
- Full background image/color/video
- Minimal text overlay
- Center-aligned content

Content Panel:
- Ample padding (p-8 lg:p-16)
- Left-aligned text
- Clear hierarchy

## Responsive

Mobile: Stack vertically, visual panel first
Tablet: May start splitting at md:
Desktop: Full split with proper ratios

## Animation & Interaction Rules

- Counter-Weight Focus: Hover one panel while the opposite panel gently desaturates or fades in prominence.
- Sharp Editorial Cuts: Button hover uses direct black-white inversion with short duration and no gradient easing tricks.
- Screen-Spanning Lines: Center divider or split seam can briefly intensify on focus change, but motion stays minimal.
- Static Text: Descriptive text blocks must stay position-stable; avoid translate or scale on body copy.

## Self-Check

After generating code, verify:
1. Mobile layout stacks properly
2. Panels have contrasting content
3. Visual balance maintained
4. Reading order makes sense
5. Transitions are smooth
```

---

## Colors

- **Primary**: `#0f0f0f`
- **Secondary**: `#ffffff`
- **Accent**: `#ff4757`, `#2ed573`, `#1e90ff`, `#ffa502`

---

## Design Tokens

### Border
- Width: `border-0`
- Color: `border-zinc-300`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-all duration-500`


- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-95`
- Focus: `shadow-none`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base md:text-lg`
- Small: `text-sm`

### Spacing
- Section: `py-0`
- Container: `px-8 md:px-12 lg:px-16`
- Card: `p-8 lg:p-16`
- Gap: `gap-2 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`

---

## Components

### Button

分屏布局中的对比按钮

```tsx
<div className="flex gap-4">
  <button className="
    px-8 py-4
    bg-black text-white
    font-semibold
    border-2 border-black
    hover:bg-white hover:text-black
    transition-colors duration-150 ease-out
  ">
    Left Option
  </button>
  <button className="
    px-8 py-4
    bg-white text-black
    border-2 border-black
    font-semibold
    hover:bg-black hover:text-white
    transition-colors duration-150 ease-out
  ">
    Right Option
  </button>
</div>
```

### Card

分屏布局中的内容面板

```tsx
<div className="grid grid-cols-1 lg:grid-cols-2 min-h-[60vh] overflow-hidden">
  <article className="peer/left group relative min-h-[50vh] lg:min-h-[60vh] bg-black text-white p-8 lg:p-16 flex flex-col justify-center transition-all duration-500 ease-out hover:flex-[1.1]">
    <div className="absolute inset-0 bg-[radial-gradient(circle_at_30%_30%,rgba(255,255,255,0.14),transparent_55%)] scale-100 group-hover:scale-105 transition-transform duration-500 ease-out" />
    <div className="relative z-10">
      <span className="text-sm uppercase tracking-[0.22em] text-white/60 mb-4 block">Night Edit</span>
      <h2 className="text-4xl lg:text-5xl font-bold mb-6">Dark Mode</h2>
      <p className="text-lg text-white/70 mb-8 max-w-md">
        High-contrast visual treatment for dramatic storytelling.
      </p>
      <button className="self-start px-8 py-4 border-2 border-white text-white font-semibold hover:bg-white hover:text-black transition-colors duration-150 ease-out">
        Select Dark
      </button>
    </div>
  </article>

  <article className="peer/right relative min-h-[50vh] lg:min-h-[60vh] bg-white text-black p-8 lg:p-16 flex flex-col justify-center transition-all duration-500 ease-out peer-hover/left:opacity-55 hover:opacity-100 hover:flex-[1.1]">
    <div className="absolute inset-0 bg-[radial-gradient(circle_at_70%_30%,rgba(0,0,0,0.08),transparent_55%)] scale-100 hover:scale-105 transition-transform duration-500 ease-out" />
    <div className="relative z-10">
      <span className="text-sm uppercase tracking-[0.22em] text-zinc-500 mb-4 block">Day Edit</span>
      <h2 className="text-4xl lg:text-5xl font-bold mb-6">Light Mode</h2>
      <p className="text-lg text-zinc-600 mb-8 max-w-md">
        Editorial clarity for long-form reading and daylight ergonomics.
      </p>
      <button className="self-start px-8 py-4 border-2 border-black bg-black text-white font-semibold hover:bg-white hover:text-black transition-colors duration-150 ease-out">
        Select Light
      </button>
    </div>
  </article>
</div>
```

### Input

分屏表单中的输入框

```tsx
<input
  type="email"
  placeholder="Enter your email"
  className="
    w-full px-6 py-4
    bg-transparent
    border-b-2 border-zinc-300
    text-lg
    placeholder-zinc-400
    focus:outline-none focus:border-black
    transition-colors
  "
/>
```

---

## Component Recipes


### Button

High contrast button for split screen layouts with bold styling

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Split panel content card with generous padding and vertical centering

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, dark, accent

### Input

Minimal underline input for split screen forms

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, dark

---

## Example Prompts


### Brand Showcase

Visual on left, brand story on right

```
Create a brand showcase page with split screen:
1. Left panel: Full-height gradient background with large brand logo
2. Right panel: Brand story with heading, paragraphs, and CTA
3. Mobile: Stack with visual panel first
4. Desktop: 50/50 split with min-h-screen
5. Navigation fixed at top with mix-blend-difference
6. Smooth scroll to next section
Use grid grid-cols-1 lg:grid-cols-2, contrasting colors
```

### Product Comparison

Comparison of two products or options

```
Create a product comparison split screen:
1. Left panel: Product A with dark background, white text
2. Right panel: Product B with light background, dark text
3. Each side: product image, features list, price, CTA
4. Hover effect: hovered side expands slightly
5. Mobile: Stack with A on top
6. Center divider with "VS" badge
Use contrasting colors, balanced visual weight
```

### Portfolio Project

Project image on left, details on right

```
Create a portfolio project page with split screen:
1. Left panel: Sticky full-height project image gallery
2. Right panel: Scrollable project details
3. Right content: title, description, tech stack, links
4. Image gallery with navigation dots
5. Mobile: Image at top, details below
6. Previous/Next project navigation at bottom
Use sticky positioning for image, smooth scroll for details
```

---

## Global CSS

```css
/* Split Screen Global Styles */

/* Base split container */
.split-screen {
  display: grid;
  grid-template-columns: 1fr;
  min-height: 100vh;
}

@media (min-width: 1024px) {
  .split-screen {
    grid-template-columns: 1fr 1fr;
  }
}

/* Ratio variants */
.split-screen-60-40 {
  grid-template-columns: 1fr;
}

@media (min-width: 1024px) {
  .split-screen-60-40 {
    grid-template-columns: 60fr 40fr;
  }
}

.split-screen-40-60 {
  grid-template-columns: 1fr;
}

@media (min-width: 1024px) {
  .split-screen-40-60 {
    grid-template-columns: 40fr 60fr;
  }
}

/* Panel styles */
.split-panel {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 2rem;
}

@media (min-width: 1024px) {
  .split-panel {
    padding: 4rem;
  }
}

/* Sticky scroll effect */
.split-sticky {
  position: sticky;
  top: 0;
  height: 100vh;
}

/* Diagonal split */
.split-diagonal {
  clip-path: polygon(0 0, 100% 0, 85% 100%, 0 100%);
}

@media (min-width: 1024px) {
  .split-diagonal {
    clip-path: polygon(0 0, 100% 0, 85% 100%, 0 100%);
  }
}

/* Hover reveal effect */
.split-hover-left:hover ~ .split-hover-right {
  flex: 0.3;
}

.split-hover-right:hover {
  flex: 0.7;
}

.split-hover-left, .split-hover-right {
  flex: 0.5;
  transition: flex 0.5s ease;
}
/* Split Screen Design Tokens */
:root {
  --split-screen-primary: #0f0f0f;
  --split-screen-secondary: #ffffff;
  --split-screen-accent: #ff4757;
  --split-screen-glow: rgba(15, 15, 15, 0.3);
}

@keyframes split-screen-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes split-screen-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.split-screen-card {
  position: relative;
  overflow: hidden;
}

.split-screen-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(15, 15, 15, 0.05), transparent);
  pointer-events: none;
}

.split-screen-card:hover::before {
  opacity: 1;
}

.split-screen-gradient {
  background: linear-gradient(135deg, #0f0f0f, #ff4757);
}

.split-screen-gradient-text {
  background: linear-gradient(135deg, #0f0f0f, #ff4757);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.split-screen-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(15, 15, 15, 0.08);
}

.split-screen-animate-in {
  animation: split-screen-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `neo-brutalist`
- `minimalist-flat`
- `editorial`
- `modern-gradient`
- `geometric-bold`
