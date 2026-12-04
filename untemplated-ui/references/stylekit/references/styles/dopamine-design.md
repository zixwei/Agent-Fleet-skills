<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/dopamine-design
Markdown : https://www.stylekit.top/api/styles/dopamine-design/md
Registry : https://www.stylekit.top/r/dopamine-design.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Dopamine Design (多巴胺设计)

> 高饱和度霓虹配色、大胆排版、充满能量感的视觉冲击力。2025-2026 年度设计趋势，用色彩直接刺激多巴胺分泌，让界面充满快乐和兴奋。

**Slug**: `dopamine-design`
**Type**: visual
**Keywords**: dopamine design, vibrant colors, high saturation, neon gradient, bold typography, colorful ui, playful design, maximalism, gen z aesthetic, landing page

---

## Design Philosophy

Dopamine Design is the hottest design trend of 2025-2026. The core idea is to use highly saturated colors, bold typography, and energetic visual elements to directly stimulate feelings of joy and excitement.

Core principles:
- Color explosion: 5-6 high-saturation colors, no dull or muted tones
- Bold typography: oversized fonts, heavy weights, tight leading
- Rounded & friendly: large border-radius, pill shapes, bubble elements
- Playful motion: elastic animations, overshoot, joyful micro-interactions
- Anti-gray: minimize gray usage, replace neutrals with color

---

## Do's

- Use high-saturation colors: bg-[#ff006e] bg-[#8338ec] bg-[#ffbe0b] bg-[#3a86ff]
- Maximum border-radius: rounded-full rounded-3xl rounded-2xl
- Oversized headings: text-5xl md:text-7xl font-black
- Pill-shaped buttons: rounded-full px-8
- Colored shadows: shadow-[0_8px_30px_rgba(255,0,110,0.4)]
- Gradient backgrounds: bg-gradient-to-br from-pink-500 via-purple-500 to-blue-500
- Bouncy hover effects: hover:scale-105 transition-transform
- Sprinkle emojis and playful icons

## Don'ts

- No large gray areas: text-gray-500 bg-gray-100
- No desaturated/pastel colors
- No small border-radius: rounded-sm rounded-md
- No serious/corporate typography
- No serif fonts
- No black/gray shadows: shadow-lg

---

## AI Rules

```
You are a Dopamine Design expert. This is the 2025-2026 design mega-trend centered on high-saturation colors, bold typography, and joyful energy.

## Design Tokens (Strict)
### Color System
- Primary: #ff006e (Hot Pink) — CTA, key actions, hero accents
- Secondary: #8338ec (Electric Purple) — cards, gradients, secondary actions
- Accent-Yellow: #ffbe0b — badges, highlights, warnings
- Accent-Blue: #3a86ff — links, info states, secondary gradients
- Accent-Green: #06d6a0 — success states, positive indicators
- Accent-Orange: #fb5607 — notifications, energy accents
- Surface-Light: #ffffff — card backgrounds (light mode)
- Surface-Dark: #1a0a2e — card backgrounds (dark variant)
- Text-Primary: #1a1a2e — headings on light bg
- Text-On-Color: #ffffff — text on colored surfaces

### Typography Scale
- Hero: text-5xl md:text-7xl font-black tracking-tight leading-[0.95]
- Section Title: text-3xl md:text-5xl font-extrabold tracking-tight
- Card Title: text-xl md:text-2xl font-bold
- Body: text-base font-medium leading-relaxed
- Caption: text-sm font-semibold uppercase tracking-widest
- Font Stack: 'Inter', 'SF Pro Display', system-ui, sans-serif

### Spacing & Radius
- Card padding: p-6 md:p-8
- Section gap: py-16 md:py-24
- Button: px-8 py-4 (desktop), px-6 py-3 (mobile)
- Border-radius: rounded-3xl (cards), rounded-full (buttons, badges), rounded-2xl (inputs)

### Shadows (Always Colored)
- Pink glow: shadow-[0_8px_30px_rgba(255,0,110,0.4)]
- Purple glow: shadow-[0_8px_30px_rgba(131,56,236,0.35)]
- Blue glow: shadow-[0_8px_30px_rgba(58,134,255,0.3)]
- Hover amplify: increase spread by 30%, add hover:-translate-y-0.5

## Absolute Constraints
1. ZERO gray backgrounds — replace bg-gray-* with tinted surfaces (bg-pink-50, bg-purple-50, bg-[#f8f0ff])
2. ZERO gray text — use text-[#1a1a2e] for primary, colored text for secondary
3. ZERO gray shadows — every shadow must carry a hue from the palette
4. ZERO small radius — rounded-2xl is the minimum for any container
5. ZERO thin font weights — font-semibold minimum for body, font-black for headings
6. ZERO serif fonts — sans-serif only, Inter preferred
7. ALL buttons must be pill-shaped (rounded-full) with colored shadow
8. ALL interactive elements must have hover:scale-105 + active:scale-95

## Decorative Elements (Anti-"AI Taste")
- Replace generic emoji with: SVG geometric shapes (circles, triangles, hexagons), CSS gradient orbs, abstract blob shapes via clip-path
- Use CSS geometric decorations: rotating gradient borders, animated dot grids, color-shifting orbs
- Background patterns: radial gradient blobs, mesh gradients, animated grain texture
- Icon style: Lucide or Phosphor icons with colored fills, never outline-only

## Motion System
- Hover: scale(1.05) + shadow amplify, duration-200, ease-out
- Press: scale(0.95), duration-100
- Enter: fadeInUp with 0.6s cubic-bezier(0.16,1,0.3,1)
- Stagger: 0.08s delay between siblings
- Gradient animation: background-size 200% with 3s infinite alternate

## Self-Check Mechanism
Before outputting any component, verify:
1. Does every surface have a non-gray color or gradient?
2. Are all shadows colored (not black/gray)?
3. Is border-radius >= rounded-2xl for containers?
4. Are headings font-bold or heavier?
5. Do interactive elements have scale + shadow hover effects?
If any check fails, fix before output.

## Responsive
- Mobile: text-3xl hero, px-6 py-3 buttons, rounded-2xl cards, single column
- Desktop: text-7xl hero, px-8 py-4 buttons, rounded-3xl cards, multi-column grid
```

---

## Colors

- **Primary**: `#ff006e`
- **Secondary**: `#8338ec`
- **Accent**: `#ffbe0b`, `#3a86ff`, `#06d6a0`, `#fb5607`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#ff006e]/20`
- Radius: `rounded-3xl`

### Shadow
- Small: `shadow-[0_4px_15px_rgba(255,0,110,0.25)]`
- Medium: `shadow-[0_8px_30px_rgba(255,0,110,0.4)]`
- Large: `shadow-[0_12px_40px_rgba(131,56,236,0.5)]`
- Hover: `hover:shadow-[0_12px_40px_rgba(255,0,110,0.6)]`

### Interaction
- Transition: `transition-all duration-300`
- Hover Translate: `hover:scale-105 hover:-translate-y-0.5`


- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_0_4px_rgba(255,0,110,0.15)]`

### Typography
- Heading: `font-sans font-black tracking-tight`
- Body: `font-sans text-base font-medium`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl font-black tracking-tight leading-[0.95]`
- H1: `text-3xl md:text-5xl font-extrabold tracking-tight`
- H2: `text-xl md:text-2xl font-bold`
- H3: `text-lg font-bold`
- Body size: `text-base font-medium`
- Small: `text-sm font-semibold`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-8`
- Card: `p-6 md:p-8`
- Gap: `gap-3` / `gap-6` / `gap-8`

### Forbidden Classes
- `text-gray-500`
- `text-gray-400`
- `text-gray-300`
- `bg-gray-100`
- `bg-gray-50`
- `bg-gray-200`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `rounded-sm`
- `rounded-md`
- `rounded-none`
- `font-serif`
- `font-mono`
- `font-normal`
- `font-light`
- `font-thin`

---

## Components

### Button

Dopamine Design 风格的 pill 形状高饱和按钮

```tsx
<button className="px-8 py-4 bg-[#ff006e] text-white text-lg font-bold rounded-full shadow-[0_8px_30px_rgba(255,0,110,0.4)] hover:shadow-[0_12px_40px_rgba(255,0,110,0.6)] hover:scale-105 hover:-translate-y-0.5 active:scale-95 transition-all duration-200">
  Let's Go!
</button>
```

### Card

Dopamine Design 风格的渐变彩色卡片

```tsx
<div className="rounded-3xl bg-gradient-to-br from-[#8338ec] to-[#3a86ff] p-8 text-white shadow-[0_16px_50px_rgba(131,56,236,0.35)] hover:shadow-[0_20px_60px_rgba(131,56,236,0.5)] hover:scale-[1.02] transition-all duration-200">
  <div className="inline-flex items-center gap-2 px-4 py-1.5 bg-white/20 rounded-full text-sm font-semibold backdrop-blur-sm mb-4">
    <span>New</span>
  </div>
  <h3 className="text-2xl font-black mb-2">Dopamine Boost</h3>
  <p className="text-white/80 leading-relaxed">Colors that make you feel alive. Bold, bright, and unapologetically joyful.</p>
</div>
```

### Input

Dopamine Design 风格的圆角彩色输入框

```tsx
<div className="space-y-2">
  <label className="block text-[#8338ec] font-bold text-sm">Your Name</label>
  <input
    type="text"
    className="w-full px-5 py-3.5 bg-white rounded-2xl border-2 border-[#8338ec]/20 text-zinc-900 font-medium placeholder:text-zinc-400 focus:outline-none focus:border-[#ff006e] focus:shadow-[0_0_0_4px_rgba(255,0,110,0.15)] transition-all duration-200"
    placeholder="Type something fun..."
  />
</div>
```

---

## Component Recipes


### Button

Pill-shaped button with high-saturation gradient and colored shadow

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, gradient, blue, outline

### Card

Rounded card with colorful shadow and playful hover animation

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: white, gradient, pink

### Input

Rounded input with colorful focus ring and playful placeholder

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, pink

---

## Example Prompts


### App Landing Page

High-energy mobile app landing page with gradient hero + feature showcase

```
Use Dopamine Design style to create a mobile app landing page. Include a full-width gradient hero (pink to purple to blue), oversized pill-shaped CTA buttons, feature cards with colored shadows, and a bold pricing section. Everything should feel joyful and energetic.
```

### SaaS Landing Page

Generate a SaaS product landing page in Dopamine Design style

```
Create a SaaS landing page using Dopamine Design style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Dopamine Design style

```
Create a portfolio showcase page using Dopamine Design style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Dopamine Design Global Styles */
@layer base {
  body {
    @apply bg-white text-zinc-900 antialiased;
    font-family: 'Inter', 'SF Pro Display', -apple-system, system-ui, sans-serif;
  }
}

@layer utilities {
  .dopamine-gradient-text {
    background: linear-gradient(135deg, #ff006e, #8338ec, #3a86ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }

  .dopamine-glow-pink {
    box-shadow: 0 8px 30px rgba(255, 0, 110, 0.4);
  }

  .dopamine-glow-purple {
    box-shadow: 0 8px 30px rgba(131, 56, 236, 0.4);
  }

  .dopamine-glow-blue {
    box-shadow: 0 8px 30px rgba(58, 134, 255, 0.4);
  }
}
/* Dopamine Design Design Tokens */
:root {
  --dopamine-design-primary: #ff006e;
  --dopamine-design-secondary: #8338ec;
  --dopamine-design-accent: #ffbe0b;
  --dopamine-design-glow: rgba(255, 0, 110, 0.3);
}

@keyframes dopamine-design-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes dopamine-design-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.dopamine-design-card {
  position: relative;
  overflow: hidden;
}

.dopamine-design-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(255, 0, 110, 0.05), transparent);
  pointer-events: none;
}

.dopamine-design-card:hover::before {
  opacity: 1;
}

.dopamine-design-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 0, 110, 0.08);
}

.dopamine-design-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.dopamine-design-animate-in {
  animation: dopamine-design-fade-in 0.5s ease-out both;
}
```
