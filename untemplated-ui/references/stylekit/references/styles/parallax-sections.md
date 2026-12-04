<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/parallax-sections
Markdown : https://www.stylekit.top/api/styles/parallax-sections/md
Registry : https://www.stylekit.top/r/parallax-sections.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Parallax Sections (视差滚动)

> An immersive layout creating depth parallax effects through fixed backgrounds and scrolling content, with each full-screen section having its own background layer. Ideal for brand stories, product showcases, and immersive experience pages.

**Slug**: `parallax-sections`
**Type**: layout
**Keywords**: parallax sections, parallax scrolling website, background-attachment fixed, full-screen sections, immersive landing page, brand story website, scroll depth effect, hero parallax, layered backgrounds, scroll animation

---

## Design Philosophy

Parallax Sections creates depth through differential scrolling speeds between background and foreground, letting users experience a layered visual journey while scrolling.

Core principles:
- Depth layering: Fixed backgrounds with scrolling content create a three-dimensional spatial feel
- Immersive experience: Each section stands as its own scene, like flipping through a picture book
- Rhythm control: Full-screen sections control the user's browsing pace
- Visual focus: Each section highlights one primary information point

---

## Do's

- Use bg-fixed to create fixed background parallax effect
- Each section uses min-h-screen full-screen height
- Content areas use semi-transparent backgrounds bg-white/90 for readability
- Use sticky top-0 for sticky scroll effects
- Background images use bg-cover bg-center to maintain proportions
- Transition sections use gradient or blur effects
- Interactions prioritize opacity and blur changes to express depth of field, avoiding large displacement animations that cause dizziness
- Cards can add slow sweep light layers (Glass Glare) to enhance lens reflection feel
- Uniformly use longer easing duration-500/700 for cinematic narrative rhythm

## Don'ts

- No insufficient contrast between background images and content
- No inconsistent section heights that break rhythm
- No excessive parallax layers causing performance issues
- No ignoring mobile parallax degradation handling
- No overly dense content that breaks focus
- No large vertical card hover jumps (background already has displacement, foreground should be restrained)
- No short, abrupt animations (would break immersive narrative)

---

## AI Rules

```
You are a Parallax Sections layout expert. Generated code must follow:

## Layout Rules
- Each section uses min-h-screen full-screen height
- Backgrounds use bg-fixed bg-cover bg-center
- Content uses semi-transparent backgrounds (bg-white/90 or bg-black/40 depending on scene) with backdrop-blur
- Navigation uses fixed + backdrop-blur-lg

## Forbidden
- Using bg-scroll (breaks parallax effect)
- Inconsistent section heights
- Insufficient contrast between background and content

## Animation & Interaction Rules
- Decoupled Depth: Foreground cards avoid large Y-axis floating, prioritize opacity and blur to reinforce depth of field feedback.
- Glass Glare: Can use gradient sweep layers that slowly appear on hover, simulating lens reflection.
- Cinematic Slowness: Interaction rhythm uses duration-500 to 700, maintaining narrative continuity and immersion.
- Immersive Focus: Active feedback prioritizes background brightness changes, avoiding obvious scaling that breaks layout stability.

## Layout & Spacing
- Section padding: py-16 md:py-24
- Card padding: p-6 md:p-8
- Gap between cards: gap-6 md:gap-8
- Max content width: max-w-6xl mx-auto

## Responsive Design
- Mobile-first approach with Tailwind breakpoints
- Stack elements vertically on mobile (flex-col), row on desktop (md:flex-row)
- Reduce font sizes on mobile: text-3xl md:text-5xl for headings
- Touch-friendly targets: min 44px for interactive elements

## Self-Check Verification
After generating code, verify:
1. All interactive elements have hover/focus/active states
2. Color contrast meets WCAG 2.1 AA (4.5:1 for text)
3. Layout is responsive across breakpoints
4. Typography hierarchy is clear (h1 > h2 > h3 > body)
5. Spacing is consistent using the defined scale
6. All animations respect prefers-reduced-motion
```

---

## Colors

- **Primary**: `#1e3a5f`
- **Secondary**: `#f8fafc`
- **Accent**: `#3b82f6`, `#93c5fd`, `#0ea5e9`, `#c559f0`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-white/20`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-lg`
- Medium: `shadow-xl`
- Large: `shadow-2xl`
- Hover: `hover:shadow-2xl`

### Interaction
- Transition: `transition-all duration-300`


- Hover Opacity: `hover:opacity-100`
- Active: `active:scale-95`
- Focus: `focus:shadow-xl`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-sans leading-relaxed`
- Mono: `font-mono`
- Hero size: `text-6xl md:text-8xl`
- H1: `text-5xl md:text-7xl`
- H2: `text-4xl md:text-5xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-lg md:text-xl`
- Small: `text-sm`

### Spacing
- Section: `py-0`
- Container: `px-6 md:px-12`
- Card: `p-8 md:p-12`
- Gap: `gap-4` / `gap-8` / `gap-12`

### Forbidden Classes
- `bg-scroll`
- `rounded-none`
- `shadow-none`

---

## Components

### Button

带模糊背景的沉浸式按钮，强调玻璃态光学变化

```tsx
<button className="
  px-10 py-4
  bg-white/10 backdrop-blur-md
  text-white
  uppercase tracking-widest
  rounded-full
  font-medium
  border border-white/20
  hover:bg-white/30 hover:border-white/50
  hover:shadow-[0_0_30px_rgba(255,255,255,0.2)]
  active:bg-white/5
  transition-all duration-500 ease-out
">
  Explore Story
</button>
```

### Card

半透明背景内容卡片，强调景深与玻璃反光层

```tsx
<div className="
  group relative p-10 md:p-14
  bg-black/40 backdrop-blur-md
  rounded-2xl
  border border-white/10
  hover:bg-black/60 hover:border-white/30 hover:backdrop-blur-xl
  transition-all duration-700 ease-out
  max-w-2xl
  overflow-hidden
">
  <div className="absolute inset-0 bg-gradient-to-br from-white/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-700 pointer-events-none" />
  <h3 className="text-4xl font-light text-white mb-6 tracking-wide group-hover:drop-shadow-[0_0_10px_rgba(255,255,255,0.4)] transition-all duration-500">The Parallax View</h3>
  <p className="text-white/70 leading-relaxed text-lg font-light group-hover:text-white/90 transition-colors duration-500">
    Scroll to reveal layered storytelling. Foreground stays calm while background depth keeps moving.
  </p>
</div>
```

### Input

模糊背景的输入框

```tsx
<input
  type="email"
  className="
    w-full px-6 py-4
    bg-white/20 backdrop-blur-md
    text-white placeholder-white/60
    rounded-full
    border border-white/30
    focus:border-white/60 focus:outline-none
    transition-colors
  "
  placeholder="Enter your email"
/>
```

---

## Component Recipes


### Button

Floating button with blur background for parallax sections

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: glass, solid, outline

### Card

Semi-transparent content card with blur effect

**Parameters**:
- `padding` (select): Padding [default: md]
- `width` (select): Width [default: md]

**Variants**: light, dark, glass

### Input

Glass input for immersive parallax sections

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: glass, solid, dark

### Parallax Section

Full-screen section with fixed background for parallax effect

**Parameters**:
- `overlay` (select): Overlay [default: dark]
- `contentAlign` (select): Content Alignment [default: center]

**Variants**: default, sticky

### Navigation

Fixed floating navigation with blur background

**Parameters**:
- `density` (select): Density [default: comfortable]

**Variants**: glass, solid

### Transition Divider

Gradient divider between parallax sections

**Parameters**:
- `height` (select): Height [default: md]

**Variants**: gradient, solid, fade

---

## Example Prompts


### SaaS Landing Page

Generate a SaaS product landing page in Parallax Sections style

```
Create a SaaS landing page using Parallax Sections style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Parallax Sections style

```
Create a portfolio showcase page using Parallax Sections style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Parallax Sections 全局样式 */
.parallax-sections {
  --ps-primary: #1e3a5f;
  --ps-light: #93c5fd;
  --ps-accent: #3b82f6;
}

.parallax-section {
  background-attachment: fixed;
  background-size: cover;
  background-position: center;
}
@keyframes parallax-sections-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes parallax-sections-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.parallax-sections-card {
  position: relative;
  overflow: hidden;
}

.parallax-sections-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(30, 58, 95, 0.05), transparent);
  pointer-events: none;
}

.parallax-sections-card:hover::before {
  opacity: 1;
}

.parallax-sections-gradient {
  background: linear-gradient(135deg, #1e3a5f, #3b82f6);
}

.parallax-sections-gradient-text {
  background: linear-gradient(135deg, #1e3a5f, #3b82f6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.parallax-sections-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(30, 58, 95, 0.08);
}

.parallax-sections-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.parallax-sections-animate-in {
  animation: parallax-sections-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `hero-fullscreen`
- `full-page-scroll`
- `editorial`
- `modern-gradient`
