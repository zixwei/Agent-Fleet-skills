<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/hero-fullscreen
Markdown : https://www.stylekit.top/api/styles/hero-fullscreen/md
Registry : https://www.stylekit.top/r/hero-fullscreen.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Fullscreen Hero (全屏英雄区布局)

> A hero section layout with fullscreen images or video backgrounds that captures attention through stunning visuals, ideal for brand showcases, product launches, and event promotions.

**Slug**: `hero-fullscreen`
**Type**: layout
**Keywords**: fullscreen hero, hero section, hero image, video background, fullscreen background image, 100vh, above the fold, immersive landing page, brand showcase, product launch page

---

## Design Philosophy

Fullscreen Hero is a layout approach centered on visual impact, using fullscreen images or video to create an immersive first impression.

Core principles:
- First impression: Capture visitors immediately with stunning visuals
- Brand expression: Convey brand identity through imagery
- Focus on essentials: Highlight the most important information and actions
- Emotional connection: Build emotional resonance through visuals

---

## Do's

- Use h-screen or min-h-screen to ensure fullscreen coverage
- Use object-cover on images to maintain aspect ratio fill
- Add gradient or semi-transparent overlays to ensure text readability
- Position content absolutely or center with flex
- Provide scroll indicators to guide users downward
- Mute and autoplay video backgrounds
- Provide fallback solutions (image replacing video)
- Primary CTA button hover:-translate-y-1 + hover:shadow-[0_8px_28px_rgba(0,0,0,0.5)] (gravity float effect)
- Feature cards use group class + hover:-translate-y-2 + hover:shadow-[0_16px_40px_rgba(0,0,0,0.5)]
- Icon container group-hover:scale-110 micro-interaction
- All buttons active:scale-[0.98] active:translate-y-0 + focus:ring-2 focus:ring-white/80 focus:ring-offset-2

## Don'ts

- Do NOT place text directly on complex backgrounds without an overlay
- Do NOT use low-quality or stretched images
- Do NOT ignore mobile responsiveness
- Do NOT fill the entire space with content and no whitespace
- Do NOT autoplay video with sound
- Do NOT omit active:scale-[0.98] on buttons (buttons without tactile confirmation feel terrible on fullscreen backgrounds)
- Do NOT omit group class on cards (icon group-hover:scale-110 micro-interaction depends on group)

---

## AI Rules

```
You are a frontend expert specializing in Fullscreen Hero layout. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Do NOT place text on busy backgrounds without overlay
- Do NOT use low-quality or stretched images
- Do NOT ignore mobile responsiveness
- Do NOT fill entire viewport with no breathing room
- Do NOT autoplay video with sound

## Must Follow

- Container: min-h-screen or h-screen
- Background: object-cover for images
- Overlay: gradient or solid for text readability
- Content: centered with max-width constraint
- Scroll indicator: at bottom of hero
- Navigation: absolute positioned, transparent

## Structure

Layers (bottom to top):
1. Background image/video (absolute, full cover)
2. Overlay (gradient or solid color)
3. Content (relative z-10, centered)
4. Navigation (absolute top)
5. Scroll indicator (absolute bottom)

## Background Options

Image:
- object-fit: cover
- Full viewport coverage
- High quality, relevant imagery

Video:
- Muted, autoplay, loop
- Fallback poster image
- Pause on mobile (optional)

Overlay types:
- Solid: bg-black/50
- Gradient: from-black/80 via-transparent to-black/30
- Color: bg-brand/70 mix-blend-multiply

## Content

- Badge/label (optional)
- Main headline (large, bold)
- Subheadline (medium)
- CTA buttons (prominent)
- Max-width container (4xl recommended)

## Responsive

Mobile:
- Smaller text sizes
- Stacked CTA buttons
- Simpler background (may hide video)

Desktop:
- Full visual impact
- Side-by-side buttons
- All animations enabled

## Animation & Interaction Rules

### Gravity Focus (CTA Button)
- Resting: shadow-[0_4px_14px_rgba(0,0,0,0.3)]
- Hover: hover:-translate-y-1 hover:shadow-[0_8px_28px_rgba(0,0,0,0.5)] -- gravity float with shadow burst
- Active: active:scale-[0.98] active:translate-y-0 active:shadow-[0_2px_8px_rgba(0,0,0,0.3)] -- tactile press
- Focus: focus:ring-2 focus:ring-white/80 focus:ring-offset-2 focus:ring-offset-black/50

### Floating Glass (Feature Cards)
- Always use group class on card container
- Hover: hover:-translate-y-2 hover:shadow-[0_16px_40px_rgba(0,0,0,0.5)] -- dramatic float
- Icon container: group-hover:scale-110 transition-transform duration-300 ease-out

### Text Reveal on Hover
- h3: group-hover:text-white/95 transition-colors duration-200
- p: group-hover:text-white/85 transition-colors duration-200

### Tactile Confirmation
- All buttons: active:scale-[0.98] -- required for perceived responsiveness on dark overlay
- Duration: 200ms ease-out for all interactive elements

## Self-Check

After generating code, verify:
1. Hero is full viewport height
2. Text is readable on background
3. Overlay provides contrast
4. Scroll indicator visible
5. Mobile layout works
```

---

## Colors

- **Primary**: `#ffffff`
- **Secondary**: `#000000`
- **Accent**: `#ff6b6b`, `#4ecdc4`, `#ffe66d`, `#6c5ce7`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-white`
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
- Focus: `focus:ring-2 focus:ring-white/50`

### Typography
- Heading: `font-bold leading-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-5xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-lg md:text-xl lg:text-2xl`
- Small: `text-sm md:text-base`

### Spacing
- Section: `py-0`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-8 md:p-10`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `bg-zinc-50`
- `bg-gray-50`
- `text-zinc-900`
- `text-gray-900`
- `border-gray-200`
- `border-zinc-200`

---

## Components

### Button

全屏英雄区 CTA 按钮：重力浮起（hover:-translate-y-1）+ 阴影爆破，active:scale-[0.98] 触觉按压，focus 环在深色背景下可见

```tsx
<div className="flex flex-col sm:flex-row gap-4">
  {/* Primary CTA — gravity float + shadow burst */}
  <button className="
    px-8 py-4
    bg-white text-black
    font-semibold text-lg
    rounded-full
    shadow-[0_4px_14px_rgba(0,0,0,0.3)]
    hover:bg-white/95 hover:-translate-y-1
    hover:shadow-[0_8px_28px_rgba(0,0,0,0.5)]
    focus:outline-none focus:ring-2 focus:ring-white/80 focus:ring-offset-2 focus:ring-offset-black/50
    active:scale-[0.98] active:translate-y-0 active:shadow-[0_2px_8px_rgba(0,0,0,0.3)]
    transition-all duration-200 ease-out
  ">
    Get Started
  </button>
  {/* Ghost CTA */}
  <button className="
    px-8 py-4
    bg-transparent text-white
    font-semibold text-lg
    rounded-full
    border-2 border-white
    hover:bg-white/15 hover:-translate-y-1
    hover:shadow-[0_8px_28px_rgba(0,0,0,0.3)]
    focus:outline-none focus:ring-2 focus:ring-white/60 focus:ring-offset-2 focus:ring-offset-black/50
    active:scale-[0.98] active:translate-y-0
    transition-all duration-200 ease-out
  ">
    Learn More
  </button>
</div>
```

### Card

英雄区特性卡片：group 类触发图标 group-hover:scale-110 微交互，hover:-translate-y-2 重力上浮配阴影爆破

```tsx
<div className="
  group
  p-8
  bg-white/10 backdrop-blur-sm
  rounded-2xl
  border border-white/20
  hover:bg-white/15 hover:border-white/30
  hover:-translate-y-2
  hover:shadow-[0_16px_40px_rgba(0,0,0,0.5)]
  transition-all duration-300 ease-out
  cursor-pointer
">
  <div className="
    w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center mb-4
    group-hover:scale-110 transition-transform duration-300 ease-out
  ">
    <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
    </svg>
  </div>
  <h3 className="text-xl font-semibold text-white mb-2 group-hover:text-white/95 transition-colors duration-200">
    Feature Title
  </h3>
  <p className="text-white/70 group-hover:text-white/85 transition-colors duration-200">
    Brief description of the feature.
  </p>
</div>
```

### Input

英雄区的邮箱收集表单

```tsx
<form className="flex flex-col sm:flex-row gap-3 w-full max-w-md">
  <input
    type="email"
    placeholder="Enter your email"
    className="
      flex-1 px-6 py-4
      bg-white/10 backdrop-blur-sm
      border border-white/30
      rounded-full
      text-white placeholder-white/60
      focus:outline-none focus:ring-2 focus:ring-white/50
    "
  />
  <button className="
    px-8 py-4
    bg-white text-black
    font-semibold
    rounded-full
    hover:bg-white/90
    transition-colors
    whitespace-nowrap
  ">
    Subscribe
  </button>
</form>
```

---

## Component Recipes


### Button

Large dramatic button for fullscreen hero call-to-action

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Glassmorphic overlay card for fullscreen hero feature sections

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, solid, dark

### Input

Glassmorphic input for hero section email capture forms

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, solid

---

## Example Prompts


### Product Launch

Impactful hero for product launch

```
Create a product launch fullscreen hero:
1. Full viewport height with product image background
2. Dark gradient overlay for text contrast
3. Badge: "Announcing [Product Name]"
4. Large headline with gradient text highlight
5. Subheadline describing key benefit
6. Two CTAs: "Pre-order Now" and "Learn More"
7. Scroll indicator at bottom
8. Transparent navbar at top
Modern, tech-forward aesthetic
```

### Brand Story

Fullscreen visual for brand

```
Create a brand story fullscreen hero:
1. Video background (lifestyle footage) with muted autoplay
2. Subtle overlay with brand color tint
3. Centered brand logo (large)
4. Brand tagline below logo
5. Single CTA: "Explore Our Story"
6. Social links at bottom corners
7. Sound toggle button (optional)
Elegant, premium brand feel
```

### Event Promotion

Event or conference promotion hero

```
Create an event promotion fullscreen hero:
1. Event venue/crowd image as background
2. Strong dark overlay for readability
3. Event name in large display font
4. Date and location prominently shown
5. Countdown timer to event
6. CTA: "Register Now" with early bird badge
7. Speaker photos strip at bottom (optional)
Energetic, exciting event atmosphere
```

---

## Global CSS

```css
/* Fullscreen Hero Global Styles */

/* Base hero container */
.hero-fullscreen {
  position: relative;
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

/* Background image/video */
.hero-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Video background */
.hero-video {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Overlay variations */
.hero-overlay {
  position: absolute;
  inset: 0;
}

.hero-overlay-dark {
  background: rgba(0, 0, 0, 0.5);
}

.hero-overlay-gradient {
  background: linear-gradient(
    to bottom,
    rgba(0, 0, 0, 0.3) 0%,
    transparent 50%,
    rgba(0, 0, 0, 0.7) 100%
  );
}

.hero-overlay-color {
  background: rgba(99, 102, 241, 0.7);
  mix-blend-mode: multiply;
}

/* Content container */
.hero-content {
  position: relative;
  z-index: 10;
  text-align: center;
  padding: 1rem;
  max-width: 64rem;
}

/* Scroll indicator animation */
@keyframes hero-bounce {
  0%, 100% {
    transform: translateY(0) translateX(-50%);
  }
  50% {
    transform: translateY(10px) translateX(-50%);
  }
}

.hero-scroll-indicator {
  position: absolute;
  bottom: 2rem;
  left: 50%;
  transform: translateX(-50%);
  animation: hero-bounce 2s infinite;
}

/* Parallax effect */
.hero-parallax {
  transform: translateZ(0);
  will-change: transform;
}

/* Ken Burns effect for images */
@keyframes kenburns {
  0% {
    transform: scale(1);
  }
  100% {
    transform: scale(1.1);
  }
}

.hero-kenburns .hero-bg {
  animation: kenburns 20s ease-out forwards;
}

.hero-fullscreen-filter { filter: brightness(1.05) contrast(1.02); }

.hero-fullscreen-focus { outline: 2px solid var(--hero-fullscreen-primary, currentColor); outline-offset: 2px; }

/* Additional techniques */
:root { --hero-fullscreen-radius: 0.75rem; --hero-fullscreen-transition: 0.3s ease; }

.hero-fullscreen-divider::after { content: ""; display: block; width: 3rem; height: 2px; margin-top: 0.5rem; background: var(--hero-fullscreen-primary, currentColor); }

.hero-fullscreen-slant { clip-path: polygon(0 0, 100% 0, 100% calc(100% - 3rem), 0 100%); }

.hero-fullscreen-glass { backdrop-filter: blur(8px) saturate(150%); -webkit-backdrop-filter: blur(8px) saturate(150%); }
```

---

## Compatible With

This style works well with:
- `glassmorphism`
- `modern-gradient`
- `cyberpunk-neon`
- `minimalist-flat`
- `dark-mode`
