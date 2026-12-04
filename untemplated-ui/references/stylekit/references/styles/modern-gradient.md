<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/modern-gradient
Markdown : https://www.stylekit.top/api/styles/modern-gradient/md
Registry : https://www.stylekit.top/r/modern-gradient.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Modern Gradient (现代渐变风)

> Vibrant modern gradient style with colorful gradient backgrounds, glass-textured cards, and dynamic lighting effects. Ideal for startups, digital products, and event pages.

**Slug**: `modern-gradient`
**Type**: visual
**Keywords**: modern gradient, gradient design, gradient background, mesh gradient, vibrant colors, glass cards, dynamic lighting, colorful ui, startup landing page, SaaS website, hero section

---

## Design Philosophy

Modern Gradient style creates visual impact and vitality through rich gradient colors and lighting effects.

Core principles:
- Visual vitality: Gradient colors bring dynamism and energy
- Depth and layers: Create depth through gradients and transparency
- Modern tech: Convey an innovative and cutting-edge brand image
- Emotional resonance: Colors evoke positive emotional responses

---

## Do's

- Use bg-gradient-to-r from-violet-500 via-purple-500 to-fuchsia-500 and similar gradients
- Cards use backdrop-blur-xl bg-white/10 glass effect
- Buttons use gradient + hover gradient shift effect
- Dark backgrounds bg-slate-950 or bg-[#1e1b4b]
- Text uses bg-gradient-to-r bg-clip-text text-transparent gradient effect
- Use rounded-2xl or rounded-3xl corners
- Add glow orb effects blur-3xl opacity-30 as decoration

## Don'ts

- Do not use solid color backgrounds (main areas)
- Do not use monotone gray schemes
- Do not use sharp corners rounded-none
- Do not use old-style gradients (e.g. vertical button gradients)
- Do not overuse gradients causing visual clutter
- Do not use dark text on dark gradients

---

## AI Rules

```
STYLE: Modern Gradient
TYPE: Vibrant, energetic gradient design

MUST USE:
- Gradient backgrounds: bg-gradient-to-r from-violet-500 to-fuchsia-500
- Glass morphism cards: backdrop-blur-xl bg-white/10 border-white/20
- Dark base background: bg-slate-950 or bg-[#1e1b4b]
- Gradient text: bg-gradient-to-r bg-clip-text text-transparent
- Colored shadows: shadow-violet-500/25
- Large rounded corners: rounded-2xl, rounded-3xl
- Glow orbs for decoration: blur-3xl opacity-30

MUST AVOID:
- Solid color backgrounds (main areas)
- Monotone gray schemes
- Sharp corners (rounded-none)
- Old-style gradients (vertical button gradients)
- Visual clutter from too many gradients
- Dark text on dark gradients

COLOR COMBOS:
- Violet to Fuchsia: from-violet-500 to-fuchsia-500
- Cyan to Blue: from-cyan-500 to-blue-500
- Pink to Orange: from-pink-500 to-orange-500
- Multi-color: from-violet-500 via-fuchsia-500 to-cyan-500

TYPOGRAPHY:
- Headings: White or gradient text
- Body: text-white/70 or text-white/80
- Font weight: font-medium to font-semibold

## Animation & Interaction Rules

- Gradient Flow: Gradient interactions should include color band shifting (e.g. bg-[length:200%_auto] + hover:bg-right), avoid static brightening/darkening.
- Neon Dispersion: On hover, colored shadow spread radius increases significantly, reinforcing futuristic glow halo.
- Zero-Gravity Float: Cards and buttons can slightly lift and micro-scale, recommend duration-500 + ease-out.
- Luminous Borders: Semi-transparent borders brighten to brand color opacity on hover, creating edges lit by internal light.
```

---

## Colors

- **Primary**: `#8b5cf6`
- **Secondary**: `#1e1b4b`
- **Accent**: `#06b6d4`, `#ec4899`, `#f59e0b`, `#8587ff`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-white/20`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-lg shadow-violet-500/20`
- Medium: `shadow-xl shadow-violet-500/25`
- Large: `shadow-2xl shadow-violet-500/30`
- Hover: `shadow-2xl shadow-violet-500/40`

### Interaction
- Transition: `transition-all duration-300`

- Hover Scale: `hover:scale-[1.02]`
- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-95`
- Focus: `ring-2 ring-violet-500/50`

### Typography
- Heading: `font-bold`
- Body: `font-normal`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-20 md:py-32`
- Container: `px-4 md:px-8`
- Card: `p-6 md:p-8`
- Gap: `gap-4` / `gap-6 md:gap-8` / `gap-8 md:gap-16`

### Forbidden Classes
- `bg-white`
- `bg-gray-50`
- `bg-slate-50`
- `shadow-sm`
- `shadow-md`
- `text-gray-900`
- `text-black`
- `rounded-none`

---

## Components

### Button

Modern Gradient 风格的渐变按钮

```tsx
// Primary Gradient Button
<button className="px-8 py-4 bg-gradient-to-r from-violet-500 via-fuchsia-500 to-violet-500 bg-[length:200%_auto] text-white rounded-2xl font-bold tracking-wide shadow-[0_8px_20px_rgba(167,139,250,0.3)] hover:bg-right hover:shadow-[0_15px_30px_rgba(217,70,239,0.4)] hover:-translate-y-1 hover:scale-[1.02] active:scale-95 transition-all duration-500 ease-out">
  Get Started
</button>

// Outline Gradient Button
<button className="px-6 py-3 rounded-2xl font-medium relative group hover:-translate-y-1 hover:scale-[1.02] transition-all duration-500 ease-out">
  <span className="absolute inset-0 bg-gradient-to-r from-violet-500 to-fuchsia-500 rounded-2xl" />
  <span className="absolute inset-[2px] bg-slate-950 rounded-[14px] group-hover:bg-slate-900 transition-colors duration-500" />
  <span className="relative bg-gradient-to-r from-violet-400 to-fuchsia-400 bg-clip-text text-transparent">
    Learn More
  </span>
</button>

// Glass Button
<button className="px-6 py-3 backdrop-blur-xl bg-white/10 border border-white/20 text-white rounded-2xl font-medium hover:bg-white/20 hover:border-violet-400/50 hover:shadow-[0_12px_30px_rgba(139,92,246,0.28)] hover:-translate-y-1 transition-all duration-500 ease-out">
  Explore
</button>
```

### Card

Modern Gradient 风格的玻璃卡片

```tsx
<div className="group backdrop-blur-xl bg-white/10 border border-white/20 rounded-3xl p-8 hover:bg-white/15 hover:border-violet-400/50 hover:shadow-[0_20px_50px_rgba(167,139,250,0.18)] hover:-translate-y-2 hover:scale-[1.02] transition-all duration-500 ease-out cursor-pointer">
  <div className="w-14 h-14 bg-gradient-to-br from-violet-500 to-fuchsia-500 rounded-2xl flex items-center justify-center mb-6 group-hover:scale-110 group-hover:rotate-12 transition-transform duration-500 ease-out">
    <Icon className="w-7 h-7 text-white" />
  </div>
  <h3 className="text-xl font-semibold text-white mb-3">Feature Title</h3>
  <p className="text-white/70 leading-relaxed group-hover:text-white/85 transition-colors duration-500">
    Stunning visual effects with modern gradient aesthetics and fluid color flow.
  </p>
</div>
```

### Input

Modern Gradient 风格的输入框

```tsx
<div className="space-y-2">
  <label className="block text-sm font-medium text-white/70">Email Address</label>
  <input
    type="email"
    className="w-full px-5 py-3.5 backdrop-blur-xl bg-white/10 border border-white/20 rounded-2xl text-white placeholder:text-white/40 focus:outline-none focus:border-violet-500/50 focus:ring-2 focus:ring-violet-500/20 transition-all duration-300"
    placeholder="you@example.com"
  />
</div>
```

---

## Component Recipes


### Button

Vibrant gradient button with colored shadow and glass variant

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Glass-style card with backdrop blur on dark gradient background

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, gradient, solid

### Input

Translucent glass input for dark gradient backgrounds

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, frosted

---

## Example Prompts


### Startup Landing

Generate modern startup landing page

```
Create a startup landing using Modern Gradient style:
- Full-width hero with animated gradient background
- Floating glass cards with features
- Gradient CTAs with shadow glow
- Stats section with gradient numbers
- Testimonials in glass cards
- Dark footer with gradient accents
- Add decorative glow orbs
```

### SaaS Landing Page

Generate a SaaS product landing page in Modern Gradient style

```
Create a SaaS landing page using Modern Gradient style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Modern Gradient style

```
Create a portfolio showcase page using Modern Gradient style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Modern Gradient Global Styles */
@layer base {
  body {
    @apply bg-slate-950 text-white antialiased;
  }
}

/* Gradient text utility */
.gradient-text {
  @apply bg-gradient-to-r from-violet-400 via-fuchsia-400 to-pink-400 bg-clip-text text-transparent;
}

/* Glow orb decoration */
.glow-orb {
  @apply absolute blur-3xl opacity-30 pointer-events-none;
}

/* Animated gradient background */
@keyframes gradient-shift {
  0%, 100% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
}

.animated-gradient {
  background-size: 200% 200%;
  animation: gradient-shift 8s ease infinite;
}
/* Modern Gradient Design Tokens */
:root {
  --modern-gradient-primary: #8b5cf6;
  --modern-gradient-secondary: #1e1b4b;
  --modern-gradient-accent: #06b6d4;
  --modern-gradient-glow: rgba(139, 92, 246, 0.3);
}

.modern-gradient-card {
  position: relative;
  overflow: hidden;
}

.modern-gradient-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(139, 92, 246, 0.05), transparent);
  pointer-events: none;
}

.modern-gradient-card:hover::before {
  opacity: 1;
}

.modern-gradient-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(139, 92, 246, 0.08);
}

.modern-gradient-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.modern-gradient-animate-in {
  animation: modern-gradient-fade-in 0.5s ease-out both;
}
```
