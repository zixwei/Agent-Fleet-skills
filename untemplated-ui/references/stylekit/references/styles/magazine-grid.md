<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/magazine-grid
Markdown : https://www.stylekit.top/api/styles/magazine-grid/md
Registry : https://www.stylekit.top/r/magazine-grid.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Magazine Grid (杂志网格布局)

> Multi-column grid layout inspired by print magazines, creating rich visual hierarchy through varied content block sizes. Ideal for news, blogs, and content aggregation.

**Slug**: `magazine-grid`
**Type**: layout
**Keywords**: magazine grid, magazine layout, editorial design, multi-column grid, CSS grid, news website design, blog layout, featured article, visual hierarchy, print-inspired, responsive grid

---

## Design Philosophy

Magazine Grid borrows the typographic wisdom of traditional print magazines, creating professional editorial effects through multi-column and mixed-size content blocks.

Core principles:
- Visual hierarchy: Large images grab attention, small blocks fill in details
- Scan-friendly: Readers can quickly browse to find content of interest
- Spatial rhythm: Alternating large and small creates reading rhythm
- Professionalism: Conveys authority and credibility

---

## Do's

- Use CSS Grid to create complex grids grid-template-areas
- Featured content uses larger grid areas col-span-2 row-span-2
- Maintain baseline alignment and consistent spacing
- Use different sized content blocks to create hierarchy
- Mobile switches to single column or simplified grid
- Add clear category labels and timestamps
- Consider reserving space for ad placements
- All article cards use group class to trigger child element linkage
- Images default to grayscale-[20%], group-hover:grayscale-0 group-hover:scale-105 (Color Awakening, instant full-color eye-catch)
- Category label followed by decorative line: w-4 h-px group-hover:w-12 transition-all duration-300 ease-out (Editorial Stretch, typographic skeleton extension)
- Title group-hover:text-red-600 transition-colors duration-200 ease-out (Crisp Typographic Shift, clean color switch)

## Don'ts

- Do not make all content blocks the same size
- Do not ignore mobile layout adaptation
- Do not overcrowd content without whitespace
- Do not use inconsistent category labels
- Do not ignore image cropping ratios
- Do not apply any displacement animations to body text paragraphs (reading stability first)
- Do not use glow or shadow effects on title hover (should directly switch colors, clean and crisp)

---

## AI Rules

```
You are a frontend expert specializing in Magazine Grid layout. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Do NOT make all content blocks same size
- Do NOT ignore mobile responsive layout
- Do NOT overcrowd content without whitespace
- Do NOT use inconsistent category styling
- Do NOT ignore image aspect ratios

## Must Follow

- Use CSS Grid: grid-cols-1 md:grid-cols-2 lg:grid-cols-4
- Featured content: col-span-2 row-span-2
- Consistent gaps: gap-6
- Category labels on all articles
- Image hover effects
- Line clamping for excerpts

## Grid Structure

Desktop (4 columns):
- Featured: 2x2 grid area
- Regular: 1x1 grid cells
- Mix large and small for variety

Tablet (2 columns):
- Featured: 2x1 or 1x2
- Regular: 1x1

Mobile (1 column):
- All items full width
- Stack vertically

## Article Card

Required elements:
1. Image with aspect ratio
2. Category label (colored)
3. Title (clamped)
4. Excerpt (optional, clamped)
5. Meta (author, date, read time)

## Category Colors

Use distinct colors per category:
- Tech: blue
- Business: green
- Culture: amber
- Opinion: purple
- Featured: red

## Animation & Interaction Rules

- Color Awakening: Default images can have slight grayscale (e.g. grayscale-[20%]), restoring full color and scale-105 on hover.
- Editorial Stretch: Category label decorative line can smoothly extend from w-4 to w-12, emphasizing typographic skeleton.
- Crisp Typographic Shift: Title hover directly switches to primary color (e.g. red-600), using duration-200 ease-out.
- Readability First: Body text paragraphs must not have displacement animations, ensuring reading stability and scanning efficiency.

## Self-Check

After generating code, verify:
1. Featured item is larger
2. Grid has visual variety
3. Categories are labeled
4. Mobile layout works
5. Images have proper ratios
```

---

## Colors

- **Primary**: `#1a1a1a`
- **Secondary**: `#fafafa`
- **Accent**: `#e63946`, `#2a9d8f`, `#e9c46a`, `#264653`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-zinc-200`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-sm`
- Large: `shadow-md`
- Hover: `hover:shadow-md`

### Interaction
- Transition: `transition-all duration-300`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-sm`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-3xl md:text-4xl lg:text-5xl`
- H1: `text-2xl md:text-3xl lg:text-4xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-8 md:py-12 lg:py-16`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-4 md:p-6`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-none`
- `border-4`
- `border-8`
- `shadow-2xl`
- `font-black`

---

## Components

### Button

文章分类的标签按钮，带有 Editorial Stretch 装饰线延伸效果

```tsx
<div className="group flex items-center gap-2">
  <span className="
    inline-block
    px-3 py-1
    text-xs font-semibold uppercase tracking-wider
    text-red-600
    bg-red-50
    rounded
  ">
    Technology
  </span>
  <span className="block w-4 h-px bg-red-600 group-hover:w-12 transition-all duration-300 ease-out" />
</div>
```

### Card

杂志风格的文章卡片

```tsx
<article className="group flex flex-col gap-4 cursor-pointer">
  <a href="#" className="block">
    <div className="relative overflow-hidden rounded-lg">
      <div
        aria-label="Article thumbnail"
        className="w-full aspect-[16/10] bg-[linear-gradient(135deg,#264653_0%,#2a9d8f_60%,#1a1a1a_100%)] grayscale-[20%] group-hover:grayscale-0 group-hover:scale-105 transition-all duration-500 ease-out"
      />
      <span className="absolute top-4 left-4 px-3 py-1 text-xs font-semibold uppercase bg-red-600 text-white rounded">
        Featured
      </span>
    </div>
    <div className="flex flex-col mt-1">
      <div className="flex items-center gap-2 mb-2">
        <span className="text-xs font-semibold uppercase tracking-wider text-red-600">Technology</span>
        <span className="w-4 h-px bg-red-600 group-hover:w-12 transition-all duration-300 ease-out" />
      </div>
      <h3 className="text-xl font-bold text-zinc-900 mb-2 leading-snug group-hover:text-red-600 transition-colors duration-200 ease-out">
        Article Title Goes Here
      </h3>
      <p className="text-zinc-600 text-sm mb-3 line-clamp-2">
        Brief excerpt of the article content that gives readers a preview...
      </p>
      <div className="flex items-center gap-3 text-sm text-zinc-500">
        <span>John Doe</span>
        <span>5 min read</span>
      </div>
    </div>
  </a>
</article>
```

### Input

杂志站点的搜索

```tsx
<div className="relative">
  <input
    type="text"
    placeholder="Search articles..."
    className="
      w-full px-4 py-3 pr-12
      bg-zinc-100
      border-0
      rounded-lg
      text-zinc-900
      placeholder-zinc-500
      focus:outline-none focus:ring-2 focus:ring-red-500/30
    "
  />
  <button className="absolute right-2 top-1/2 -translate-y-1/2 p-2 text-zinc-500 hover:text-zinc-700">
    <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
    </svg>
  </button>
</div>
```

---

## Component Recipes


### Button

Editorial-style button with serif influence and thin borders

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Magazine article card with editorial typography and reading-focused layout

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, featured, compact

### Input

Clean search input for magazine article filtering

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, underline

---

## Example Prompts


### News Homepage

Magazine style news homepage

```
Create a news homepage with magazine grid:
1. 4-column grid on desktop, 2 on tablet, 1 on mobile
2. Featured story spanning 2x2 with image overlay
3. Regular articles in grid with thumbnail, category, title
4. Category tabs: All, Politics, Tech, Business, Sports
5. Breaking news banner at top
6. Load more button at bottom
7. Sidebar with trending stories (optional)
Clean, professional news design with red accent
```

### Blog Listing

Magazine layout for blog posts

```
Create a blog listing with magazine grid:
1. Featured post with large image and gradient overlay
2. Regular posts in varied sizes (some 2-col wide)
3. Each post: image, category tag, title, excerpt, author
4. Mix of horizontal and vertical card layouts
5. Filter by category dropdown
6. Infinite scroll loading
7. Reading time indicator
Modern editorial style with serif headlines
```

### Content Hub

Aggregated content display

```
Create a content hub with magazine grid:
1. Mix of content types: articles, videos, podcasts
2. Video cards with play button overlay
3. Podcast cards with audio duration
4. Featured content section at top
5. "Editor's Picks" sidebar section
6. Newsletter signup card in grid
7. Trending topics tags
Multi-format content with clear type indicators
```

---

## Global CSS

```css
/* Magazine Grid Global Styles */

/* Base magazine grid */
.magazine-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
}

@media (min-width: 768px) {
  .magazine-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1024px) {
  .magazine-grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

/* Featured item spans */
.magazine-featured {
  grid-column: span 2;
  grid-row: span 2;
}

@media (max-width: 767px) {
  .magazine-featured {
    grid-column: span 1;
    grid-row: span 1;
  }
}

/* Article card styles */
.magazine-article {
  position: relative;
}

.magazine-article img {
  transition: transform 0.3s ease;
}

.magazine-article:hover img {
  transform: scale(1.05);
}

/* Category tags */
.magazine-category {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  border-radius: 0.25rem;
}

/* Category colors */
.magazine-category-tech { color: #3b82f6; background: #eff6ff; }
.magazine-category-business { color: #10b981; background: #ecfdf5; }
.magazine-category-culture { color: #f59e0b; background: #fffbeb; }
.magazine-category-opinion { color: #8b5cf6; background: #f5f3ff; }
.magazine-category-featured { color: white; background: #dc2626; }

/* Line clamp for excerpts */
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.line-clamp-3 {
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
/* Magazine Grid Design Tokens */
:root {
  --magazine-grid-primary: #1a1a1a;
  --magazine-grid-secondary: #fafafa;
  --magazine-grid-accent: #e63946;
  --magazine-grid-glow: rgba(26, 26, 26, 0.3);
}

@keyframes magazine-grid-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes magazine-grid-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.magazine-grid-card {
  position: relative;
  overflow: hidden;
}

.magazine-grid-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(26, 26, 26, 0.05), transparent);
  pointer-events: none;
}

.magazine-grid-card:hover::before {
  opacity: 1;
}

.magazine-grid-gradient {
  background: linear-gradient(135deg, #1a1a1a, #e63946);
}

.magazine-grid-gradient-text {
  background: linear-gradient(135deg, #1a1a1a, #e63946);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.magazine-grid-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(26, 26, 26, 0.08);
}

.magazine-grid-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.magazine-grid-animate-in {
  animation: magazine-grid-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `editorial`
- `minimalist-flat`
- `corporate-clean`
- `retro-vintage`
- `dark-mode`
