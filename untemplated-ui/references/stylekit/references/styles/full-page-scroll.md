<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/full-page-scroll
Markdown : https://www.stylekit.top/api/styles/full-page-scroll/md
Registry : https://www.stylekit.top/r/full-page-scroll.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Full Page Scroll (全屏滚动布局)

> Immersive scrolling experience where each screen fills the entire viewport, switching complete scenes on scroll. Ideal for brand stories, product introductions, and portfolio showcases.

**Slug**: `full-page-scroll`
**Type**: layout
**Keywords**: full page scroll, fullscreen sections, scroll snap, one page website, immersive scrolling, section-based layout, brand storytelling, scroll-driven, presentation website, product showcase

---

## Design Philosophy

Full Page Scroll is a layout approach that expands each content block to fill the entire viewport, creating a cinematic narrative experience.

Core principles:
- Immersive experience: Each screen is a complete visual scene
- Narrative rhythm: Scrolling equals page-turning, controlling information pacing
- Focused attention: Only one core message displayed at a time
- Memorable: Scene-based presentation is easier to remember

---

## Do's

- Each section set to min-h-screen or h-screen
- Use scroll-snap for smooth snapping scroll-snap-type: y mandatory
- Center content vertically and horizontally flex items-center justify-center
- Add scroll indicators and page navigation dots
- Use CSS scroll-behavior: smooth
- Consider adding enter/exit animations
- Provide skip or quick navigation options
- Sections use group class, content elements use group-hover for parallax effects
- Navigation dots expand from circle to capsule on hover (hover:h-6) to hint interactive hierarchy
- Background radial gradient scales to 110% on group-hover (breathing background)
- Content layers use different delays (delay-0 / delay-75 / delay-150) to create staggered parallax

## Don'ts

- Do not let content overflow beyond viewport height (should not need scrolling to see everything)
- Do not omit scroll indicators (users may not know to scroll down)
- Do not use overly complex animations causing performance issues
- Do not lock scroll for too long
- Do not ignore mobile experience
- Do not use the same transition delay for all content elements (staggering is required for depth perception)

---

## AI Rules

```
You are a frontend expert specializing in Full Page Scroll layout. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Do NOT let content overflow beyond viewport height
- Do NOT omit scroll indicators
- Do NOT use heavy animations that hurt performance
- Do NOT lock scroll for too long
- Do NOT ignore mobile experience
- Do NOT use the same transition delay for all content elements (staggering is mandatory for parallax depth)

## Must Follow

- Container: h-screen overflow-y-auto scroll-snap-type: y mandatory
- Sections: min-h-screen snap-start group (MUST use group class for hover parallax)
- Content: centered with flex items-center justify-center
- Navigation: fixed capsule dots on right side (hover:h-6 to expand)
- Scroll indicator: at bottom of first section
- Smooth scrolling: scroll-behavior: smooth

## Section Structure

Each section:
- min-h-screen (full viewport height)
- snap-start (snap to section start)
- group (required for group-hover parallax)
- overflow-hidden (required for breathing background)
- Content centered both ways
- Distinct background color/gradient
- Number indicator (01, 02, etc.)

## Animation & Interaction Rules

- Staggered Parallax: Content layers inside a group section must use DIFFERENT transition delays to create depth. Use delay-0 for the eyebrow/label (fastest, frontmost), delay-75 for the heading (middle layer), delay-150 for body text (slowest, deepest). All use group-hover:-translate-y-N with transition-transform duration-700 ease-out. This creates the illusion that elements are on different Z-planes flying toward the viewer as the section is hovered/focused.
- Breathing Background: Every section includes an absolute background div (radial-gradient or other atmospheric effect) with group-hover:scale-110 transition-transform duration-1000 ease-out. The scale is slow (1000ms) and subtle -- creates a "room breathing" or "portal opening" sensation without being jarring.
- Capsule Nav Dots: Side navigation dots are circles (w-3 h-3 rounded-full) by default. On hover: hover:h-6 (the dot extends vertically into a capsule/pill shape). The active section's dot is permanently tall (h-10 rounded-full). These indicate section hierarchy and interactivity without needing labels.
- Heading Scale: The main heading uses group-hover:scale-105 in addition to translation -- creates a subtle zoom-in that reinforces the "content approaching" cinematic parallax.
- Scroll Indicator: animate-bounce, positioned absolute bottom-8 left-1/2 -translate-x-1/2. Always present on the first section.
- Easing: Content parallax uses duration-700 ease-out. Background breathing uses duration-1000 ease-out. Nav dots use duration-300.

## Navigation

Side dots:
- Fixed position on right side, vertical center
- Active: w-3 h-10 rounded-full bg-white (tall capsule)
- Inactive: w-3 h-3 rounded-full bg-white/30 hover:bg-white/80 hover:h-6 (expands to capsule on hover)
- transition-all duration-300 for smooth shape morph

## Self-Check

After generating code, verify:
1. All sections have group class
2. Content elements inside sections have DIFFERENT delay values (delay-0, delay-75, delay-150)
3. Each section has a breathing background div (group-hover:scale-110)
4. Navigation dots use hover:h-6 to morph into capsules
5. Active nav dot is permanently h-10 (tall capsule)
6. All sections are exactly viewport height (min-h-screen)
7. Scroll snapping enabled (scroll-snap-type y mandatory on container)
```

---

## Colors

- **Primary**: `#000000`
- **Secondary**: `#ffffff`
- **Accent**: `#6366f1`, `#ec4899`, `#14b8a6`, `#f59e0b`

---

## Design Tokens

### Border
- Width: `border-0`
- Color: `border-white/20`
- Radius: `rounded-full`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-all duration-300`


- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-95`
- Focus: `shadow-none`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-5xl lg:text-7xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-lg md:text-xl lg:text-2xl`
- Small: `text-sm md:text-base`

### Spacing
- Section: `py-0`
- Container: `px-6 md:px-8 lg:px-12`
- Card: `p-8 md:p-12`
- Gap: `gap-2 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `border-gray-200`
- `border-gray-300`
- `text-zinc-900`

---

## Components

### Button

引导用户滚动的按钮

```tsx
<button className="
  absolute bottom-8 left-1/2 -translate-x-1/2
  flex flex-col items-center gap-2
  text-white/70 hover:text-white
  transition-colors
  animate-bounce
">
  <span className="text-sm uppercase tracking-widest">Scroll</span>
  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 14l-7 7m0 0l-7-7m7 7V3" />
  </svg>
</button>
```

### Card

单屏展示内容容器：group-hover 时背景呼吸（radial gradient scale-110），内容层错落视差（delay-0 / delay-75 / delay-150）

```tsx
<section className="
  relative min-h-screen
  snap-start flex items-center justify-center
  p-8
  bg-gradient-to-br from-indigo-900 via-purple-900 to-black
  overflow-hidden
  group
">
  {/* Breathing background glow — expands on group-hover */}
  <div className="
    absolute inset-0
    bg-[radial-gradient(ellipse_60%_50%_at_50%_50%,rgba(99,102,241,0.3),transparent)]
    group-hover:scale-110
    transition-transform duration-1000 ease-out
    pointer-events-none
  " />

  <div className="relative z-10 max-w-5xl text-center text-white cursor-default">
    {/* Eyebrow — fastest parallax layer */}
    <span className="
      inline-block
      text-sm uppercase tracking-widest opacity-60 mb-4
      group-hover:-translate-y-2
      transition-transform duration-700 ease-out
      delay-0
    ">
      Chapter 01
    </span>
    {/* Heading — medium parallax */}
    <h2 className="
      text-5xl lg:text-7xl font-bold mb-6
      group-hover:scale-105 group-hover:-translate-y-2
      transition-all duration-700 ease-out
      delay-75
    ">
      Immersive Narrative
    </h2>
    {/* Body — slowest parallax layer */}
    <p className="
      text-xl lg:text-2xl opacity-80 max-w-2xl mx-auto
      group-hover:-translate-y-1
      transition-transform duration-700 ease-out
      delay-150
    ">
      This full-screen section captures the entire viewport, creating a cinematic, story-like experience.
    </p>
  </div>
</section>
```

### Input

全屏联系页面的表单

```tsx
<form className="w-full max-w-md space-y-6">
  <div>
    <input
      type="text"
      placeholder="Your Name"
      className="
        w-full px-0 py-4
        bg-transparent
        border-b border-white/30
        text-white text-lg
        placeholder-white/50
        focus:outline-none focus:border-white
        transition-colors
      "
    />
  </div>
  <div>
    <input
      type="email"
      placeholder="Your Email"
      className="
        w-full px-0 py-4
        bg-transparent
        border-b border-white/30
        text-white text-lg
        placeholder-white/50
        focus:outline-none focus:border-white
        transition-colors
      "
    />
  </div>
  <button className="
    w-full py-4 mt-8
    bg-white text-black
    font-semibold
    hover:bg-white/90
    transition-colors
  ">
    Send Message
  </button>
</form>
```

---

## Component Recipes


### Button

Bold full-viewport button with large sizing for immersive scroll sections

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Full-viewport section card with centered content and gradient backgrounds

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, dark, vibrant

### Input

Transparent underline input for full-page scroll contact sections

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, solid

---

## Example Prompts


### Brand Story Page

Full page scroll for brand history

```
Create a brand story page with full page scroll:
1. Container with scroll-snap-type: y mandatory
2. 5 sections, each min-h-screen with different gradient backgrounds
3. Section 1: Hero with brand name and tagline
4. Sections 2-4: Timeline moments with year, title, description
5. Section 5: CTA to explore more
6. Fixed navigation dots on right side
7. Scroll indicator on first section
Content centered, smooth transitions between sections
```

### Product Features

One feature per screen product intro

```
Create a product features page with full page scroll:
1. 4 full-screen sections with scroll snap
2. Each section: feature icon, headline, description, visual
3. Alternating dark/light backgrounds
4. Section entrance animations (fade up)
5. Progress indicator showing current section
6. Final section with pricing CTA
7. Skip button to jump to end
Use bold typography, centered content
```

### Portfolio Showcase

One project per screen portfolio

```
Create a portfolio showcase with full page scroll:
1. Hero section with name and role
2. Each project in full-screen section
3. Project sections: large image, title, description, link
4. Different color schemes per project
5. Navigation dots with project names on hover
6. Final section with contact form
7. Smooth scroll between sections
Use dramatic visuals, minimal text
```

---

## Global CSS

```css
/* Full Page Scroll Global Styles */

/* Main container with snap scroll */
.fullpage-container {
  height: 100vh;
  overflow-y: auto;
  scroll-snap-type: y mandatory;
  scroll-behavior: smooth;
}

/* Each section */
.fullpage-section {
  min-height: 100vh;
  scroll-snap-align: start;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Scroll indicator animation */
@keyframes bounce {
  0%, 100% {
    transform: translateY(0) translateX(-50%);
  }
  50% {
    transform: translateY(10px) translateX(-50%);
  }
}

.scroll-indicator {
  position: absolute;
  bottom: 2rem;
  left: 50%;
  transform: translateX(-50%);
  animation: bounce 2s infinite;
}

/* Navigation dots */
.fullpage-nav {
  position: fixed;
  right: 2rem;
  top: 50%;
  transform: translateY(-50%);
  z-index: 50;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.fullpage-nav-dot {
  width: 0.75rem;
  height: 0.75rem;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.3);
  transition: background 0.3s, transform 0.3s;
}

.fullpage-nav-dot:hover,
.fullpage-nav-dot.active {
  background: rgba(255, 255, 255, 1);
  transform: scale(1.2);
}

/* Section entrance animations */
.fullpage-section [data-animate] {
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.6s ease, transform 0.6s ease;
}

.fullpage-section.in-view [data-animate] {
  opacity: 1;
  transform: translateY(0);
}

/* Stagger children animations */
.fullpage-section.in-view [data-animate]:nth-child(1) { transition-delay: 0.1s; }
.fullpage-section.in-view [data-animate]:nth-child(2) { transition-delay: 0.2s; }
.fullpage-section.in-view [data-animate]:nth-child(3) { transition-delay: 0.3s; }
.fullpage-section.in-view [data-animate]:nth-child(4) { transition-delay: 0.4s; }
/* Full Page Scroll Design Tokens */
:root {
  --full-page-scroll-primary: #000000;
  --full-page-scroll-secondary: #ffffff;
  --full-page-scroll-accent: #6366f1;
  --full-page-scroll-glow: rgba(0, 0, 0, 0.3);
}

.full-page-scroll-card {
  position: relative;
  overflow: hidden;
}

.full-page-scroll-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.05), transparent);
  pointer-events: none;
}

.full-page-scroll-card:hover::before {
  opacity: 1;
}

.full-page-scroll-gradient {
  background: linear-gradient(135deg, #000000, #6366f1);
}

.full-page-scroll-gradient-text {
  background: linear-gradient(135deg, #000000, #6366f1);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.full-page-scroll-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(0, 0, 0, 0.08);
}

.full-page-scroll-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.full-page-scroll-animate-in {
  animation: full-page-scroll-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `glassmorphism`
- `modern-gradient`
- `cyberpunk-neon`
- `minimalist-flat`
- `geometric-bold`
