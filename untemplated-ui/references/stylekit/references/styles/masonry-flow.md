<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/masonry-flow
Markdown : https://www.stylekit.top/api/styles/masonry-flow/md
Registry : https://www.stylekit.top/r/masonry-flow.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Masonry Flow (瀑布流布局)

> Pinterest-style masonry layout with variable-height cards, achieved through CSS columns or masonry grid for a naturally flowing visual effect. Ideal for image galleries, portfolios, and social media.

**Slug**: `masonry-flow`
**Type**: layout
**Keywords**: masonry layout, masonry grid, Pinterest style, waterfall layout, CSS columns, variable height cards, image gallery, photo wall, portfolio grid, infinite scroll, responsive gallery

---

## Design Philosophy

Masonry Flow is a layout that mimics brickwork, where cards are arranged in columns with varying heights, creating a naturally flowing visual effect.

Core principles:
- Natural flow: Content height is determined by the content itself, no forced equal heights
- Space utilization: Maximize visible area usage, reduce wasted whitespace
- Visual rhythm: Irregular heights create an interesting visual cadence
- Infinite scroll: Naturally suited for load-more interaction patterns

---

## Do's

- Use CSS columns for simple masonry columns-2 md:columns-3 lg:columns-4
- Or use CSS Grid masonry (requires browser support) grid-rows-[masonry]
- Cards add break-inside-avoid to prevent content breaking
- Uniform card widths, height adapts to content
- Maintain consistent column gaps gap-4 or gap-6
- Add loading animations and lazy-loaded images
- Responsive column count columns-1 sm:columns-2 lg:columns-3
- Cards use group class, images inside overflow-hidden use group-hover:scale-105 duration-700 ease-out (Confined Zoom, never breaks container)
- Card hover: hover:-translate-y-1 hover:shadow-[0_15px_30px_rgba(0,0,0,0.08)] (Subtle Elevation, light without breaking masonry flow visual continuity)
- Action buttons translate-y-4 opacity-0 group-hover:translate-y-0 group-hover:opacity-100 transition-all duration-300 (Overlay Reveal, overlay drawer emergence)
- Filter buttons duration-200 for instant response (Action Snappiness)

## Don'ts

- Do not force all cards to equal height (loses masonry character)
- Do not use inconsistent card widths
- Do not use inconsistent spacing
- Do not ignore image loading states
- Do not use too many columns on small screens
- Do not let image zoom break the overflow-hidden container (Confined Zoom must maintain boundaries)
- Do not use harsh dark borders as hover feedback on cards (use shadows and displacement instead)
- Do not let hover displacement exceed -translate-y-1 (excessive lift breaks masonry flow visual continuity)

---

## AI Rules

```
You are a frontend expert specializing in Masonry Flow layout. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Do NOT make all cards the same height (defeats masonry purpose)
- Do NOT use inconsistent card widths
- Do NOT use inconsistent gaps
- Do NOT ignore image loading states
- Do NOT use too many columns on mobile

## Must Follow

- Use CSS columns: columns-2 md:columns-3 lg:columns-4
- Prevent break: break-inside-avoid on cards
- Consistent gap: gap-4 or column-gap equivalent
- Card widths: 100% of column
- Card heights: auto (content-driven)
- Responsive columns: reduce on smaller screens

## Layout Structure

Container:
- columns-1 sm:columns-2 lg:columns-3 xl:columns-4
- gap-4 (use column-gap and margin-bottom)

Card:
- break-inside-avoid
- mb-4 (margin bottom for spacing)
- rounded-xl overflow-hidden
- Full width within column

## Image Handling

- Always use aspect-ratio or height constraints
- Add loading="lazy" for performance
- Show placeholder during load
- Use object-cover for consistent fit

## Responsive

Mobile (< 640px): columns-1
Tablet (640px - 1024px): columns-2
Desktop (1024px+): columns-3 or columns-4

## Animation & Interaction Rules

- Confined Zoom: Image scaling must occur within overflow-hidden container, recommend group-hover:scale-105 + duration-700.
- Subtle Elevation: Hover displacement limited to -translate-y-1, using diffused shadow rather than hard borders to express focus.
- Overlay Reveal: Image overlay and action buttons use opacity + translate combination for gradual reveal, without changing card main dimensions.
- Action Snappiness: Top filter and category buttons use duration-200, ensuring fast switching feedback.

## Self-Check

After generating code, verify:
1. Cards have varying heights
2. Using break-inside-avoid
3. Consistent gaps
4. Images have aspect ratios
5. Responsive column count
```

---

## Colors

- **Primary**: `#1a1a2e`
- **Secondary**: `#f5f5f5`
- **Accent**: `#e94560`, `#16c79a`, `#ffd460`, `#7579e7`

---

## Design Tokens

### Border
- Width: `border-0`
- Color: `border-zinc-200`
- Radius: `rounded-xl`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-lg`

### Interaction
- Transition: `transition-all duration-300`
- Hover Translate: `hover:-translate-y-1`
- Hover Scale: `hover:scale-[1.02]`

- Active: `active:scale-95`
- Focus: `focus:shadow-md`

### Typography
- Heading: `font-semibold tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-3xl md:text-4xl lg:text-5xl`
- H1: `text-2xl md:text-3xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-8 md:py-12 lg:py-16`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-4 md:p-5`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-none`
- `border-2`
- `border-4`
- `border-8`
- `shadow-[`
- `font-black`

---

## Components

### Button

瀑布流风格的简洁按钮，带有 Subtle Elevation 和 Action Snappiness 效果

```tsx
<button className="
  px-5 py-2.5
  bg-zinc-900 text-white
  rounded-lg
  font-medium text-sm
  shadow-sm
  hover:bg-zinc-700
  hover:-translate-y-0.5
  hover:shadow-[0_4px_12px_rgba(0,0,0,0.15)]
  focus:outline-none focus:ring-2 focus:ring-zinc-900/30 focus:ring-offset-2
  active:scale-[0.98] active:translate-y-0
  transition-all duration-200
">
  Load More
</button>
```

### Card

自适应高度瀑布流卡片，带内放大和覆盖操作浮现

```tsx
<div className="
  group break-inside-avoid mb-6
  bg-white rounded-2xl overflow-hidden
  shadow-sm
  hover:shadow-[0_20px_40px_rgba(0,0,0,0.06)]
  hover:-translate-y-1
  transition-all duration-300 ease-out
  cursor-pointer
">
  <div className="relative overflow-hidden bg-zinc-100">
    <img
      src="/placeholder.jpg"
      alt="Card image"
      className="w-full h-auto object-cover group-hover:scale-105 transition-transform duration-700 ease-out"
    />
    <div className="absolute inset-0 bg-gradient-to-b from-transparent via-transparent to-black/50 opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
    <button className="absolute bottom-4 right-4 px-4 py-2 bg-white/90 backdrop-blur text-zinc-900 text-sm font-bold rounded-full translate-y-4 opacity-0 group-hover:translate-y-0 group-hover:opacity-100 transition-all duration-300 ease-out hover:bg-white">
      Save
    </button>
  </div>
  <div className="p-4">
    <h3 className="font-semibold text-zinc-900 mb-1 group-hover:text-blue-600 transition-colors">
      Card Title
    </h3>
    <p className="text-zinc-500 text-sm">
      Description text that can be any length
    </p>
  </div>
</div>
```

### Input

瀑布流顶部的搜索框

```tsx
<div className="relative">
  <input
    type="text"
    placeholder="Search..."
    className="
      w-full pl-10 pr-4 py-3
      bg-zinc-100
      border-0
      rounded-full
      text-zinc-900 placeholder-zinc-400
      focus:outline-none focus:ring-2 focus:ring-zinc-900/10
      transition-all
    "
  />
  <svg className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-zinc-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
  </svg>
</div>
```

---

## Component Recipes


### Button

Clean modern button with rounded corners for masonry grid interfaces

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Masonry-ready card with break-inside-avoid and subtle shadow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, elevated, bordered

### Input

Rounded search input styled for masonry grid filtering

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, white

---

## Example Prompts


### Photo Gallery

Pinterest-style photo masonry gallery

```
Create a Pinterest-style photo gallery with masonry layout:
1. Use CSS columns for masonry: columns-2 md:columns-3 lg:columns-4
2. Cards with varying heights (aspect-[3/4], aspect-square, aspect-[4/5])
3. Each card: rounded-xl, overflow-hidden, shadow on hover
4. Image with lazy loading and hover scale effect
5. Optional overlay with title on hover
6. Filter tabs at top (All, Photos, Videos, etc.)
7. Load more button at bottom
All cards use break-inside-avoid, consistent gap-4
```

### Portfolio Showcase

Designer portfolio masonry layout

```
Create a designer portfolio with masonry flow:
1. Masonry grid with columns-1 md:columns-2 lg:columns-3
2. Project cards with different aspect ratios
3. Each card shows: project image, title, category tag
4. Hover effect: reveal project description
5. Mix of image cards and text-only cards
6. Category filter navigation
7. Smooth scroll to load more projects
Cards use break-inside-avoid, rounded-2xl, elegant shadows
```

### Social Feed Wall

Social media style content feed

```
Create a social media feed with masonry layout:
1. Masonry columns: columns-1 sm:columns-2 lg:columns-3
2. Mixed content cards: text posts, images, quotes, links
3. Each card has: avatar, username, timestamp, content, reactions
4. Image posts have varying aspect ratios
5. Text posts auto-height based on content
6. Hover to show action buttons (like, comment, share)
7. Infinite scroll loading indicator
Use break-inside-avoid, rounded-xl cards, subtle shadows
```

---

## Global CSS

```css
/* Masonry Flow Global Styles */

/* CSS Columns based masonry */
.masonry-grid {
  columns: 1;
  column-gap: 1rem;
}

@media (min-width: 640px) {
  .masonry-grid {
    columns: 2;
  }
}

@media (min-width: 1024px) {
  .masonry-grid {
    columns: 3;
  }
}

@media (min-width: 1280px) {
  .masonry-grid {
    columns: 4;
  }
}

/* Prevent card breaking */
.masonry-item {
  break-inside: avoid;
  margin-bottom: 1rem;
}

/* Card hover effects */
.masonry-item {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.masonry-item:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 24px rgba(0, 0, 0, 0.1);
}

/* Image loading placeholder */
.masonry-item img {
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}

@keyframes shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

/* Loaded state */
.masonry-item img.loaded {
  background: none;
  animation: none;
}
/* Masonry Flow Design Tokens */
:root {
  --masonry-flow-primary: #1a1a2e;
  --masonry-flow-secondary: #f5f5f5;
  --masonry-flow-accent: #e94560;
  --masonry-flow-glow: rgba(26, 26, 46, 0.3);
}

.masonry-flow-card {
  position: relative;
  overflow: hidden;
}

.masonry-flow-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(26, 26, 46, 0.05), transparent);
  pointer-events: none;
}

.masonry-flow-card:hover::before {
  opacity: 1;
}

.masonry-flow-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(26, 26, 46, 0.08);
}

.masonry-flow-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.masonry-flow-animate-in {
  animation: masonry-flow-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `glassmorphism`
- `minimalist-flat`
- `soft-ui`
- `natural-organic`
- `editorial`
