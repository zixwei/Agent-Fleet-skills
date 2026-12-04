<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/shoujo-manga
Markdown : https://www.stylekit.top/api/styles/shoujo-manga/md
Registry : https://www.stylekit.top/r/shoujo-manga.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Shoujo Manga (少女漫画风)

> The distinctive romantic aesthetics of shoujo manga, featuring screentone texture backgrounds, flower frame decorations, ribbon banner titles, multi-point sparkle effects, lace borders, and heart elements, presented in a pink-dominant palette for a dreamy, soft visual experience.

**Slug**: `shoujo-manga`
**Type**: visual
**Keywords**: shoujo manga, shojo aesthetic, manga style ui, screentone pattern, sakura pink, kawaii design, romantic anime, sparkle effects, ribbon banner, flower frame, pastel pink palette, girly aesthetic

---

## Design Philosophy

Shoujo Manga style originates from the classic visual language of Japanese girls' manga, with romance, dreaminess, and soft beauty at its core.

Core principles:
- Screentone texture: Screentone dot patterns as signature decorative backgrounds for panels and areas
- Flower frame borders: Five-petal flowers as panel corner decorations, creating a picture frame feel
- Ribbon banners: Ribbon banners as chapter titles and dividers
- Multi-point sparkles: 4/6/8-point sparkle stars in gold for a dreamy effect
- Lace borders: Scalloped lace borders as card top/bottom decorations
- Manga panels: Asymmetric manga panel grid simulating manga page layout
- Cherry blossom petals: Cherry blossom petals as scattered decorative elements

---

## Do's

- Use pink as the dominant color (sakura pink #ffb7c5)
- Add screentone texture background (radial-gradient for dot patterns)
- Use flower icon Flower2 as panel corner decorations
- Use ribbon banners (ribbon banner with clip-path tails) as chapter titles
- Add multi-point sparkle effects (gold #fde68a dots with glow shadow)
- Use lace scallop borders (radial-gradient for wave edges)
- Use rounded design (rounded-full buttons, rounded-2xl cards, rounded-3xl panels)
- Keep light backgrounds (pearl white #fff5f7, white #ffffff)
- Use asymmetric manga panel grid layout (grid-cols-12 span mixing)
- Interactions use soft expansion and pink glow halo, simulating shoujo manga heartbeat feel (Dokidoki Bounce)
- Screentone texture can slightly brighten or shift on hover, enhancing page-turning feel
- Active state uses soft bounce-back and low-impact feedback, maintaining dreamy tone

## Don'ts

- No dark or dark-toned backgrounds
- No sharp or pointed corners (rounded-none, rounded-sm)
- No brutalist-style thick borders
- No monospace fonts font-mono
- No strong hard shadows or RGB split shadows
- No pure black or dark gray backgrounds
- No short, stiff 100ms animations or mechanical press-down feedback
- No high-contrast hard light replacing soft-focus pastel shadows

---

## AI Rules

```
You are a Shoujo Manga design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Dark colors or dark backgrounds (bg-black, bg-gray-900, bg-slate-900)
- Sharp corners (rounded-sm, rounded-none)
- Brutalist style elements (thick borders border-4+, hard offset shadows)
- Monospace fonts (font-mono)
- RGB split shadows or neon glow effects
- CMY color scheme (cyan, magenta, yellow on black)

## Must Follow

- Pink-dominant palette: sakura pink #ffb7c5, pearl white #fff5f7
- Fully rounded elements: rounded-full (buttons), rounded-2xl (cards), rounded-3xl (panels)
- Soft sans-serif fonts: font-sans font-bold for headings, font-sans for body
- Gentle colored shadows: shadow-[0_4px_15px_color/opacity]
- Light backgrounds: bg-[#fff5f7] or bg-white/80
- Border width: border-2 for panels, border for inputs

## Color Palette

Primary:
- Sakura Pink: #ffb7c5 (main accent, buttons, borders)
- Pearl White: #fff5f7 (card backgrounds)
- Lavender Purple: #c4b5fd (secondary accent)
- Gold Sparkle: #fde68a (sparkle effects, decorative)
- Rose: #fecdd3 (tertiary, subtle accents)

## Unique Elements

- Screentone dot pattern: radial-gradient(circle, #ffb7c5 0.6px, transparent 0.6px) with 10px spacing at ~6% opacity
- Flower frame corners: Lucide Flower2 icons positioned at absolute corners of panels
- Ribbon banner titles: clip-path polygon tails with soft pink background for section headers
- Sparkle stars: gold #fde68a dots with glow shadow (shadow-[0_0_8px_#fde68a])
- Lace scallop borders: radial-gradient wave pattern at top/bottom of form cards
- Manga panel grid: asymmetric grid-cols-12 layout with col-span mixing for panel arrangement
- Cherry blossom petals: rotated rounded-[50%_0_50%_50%] divs as floating decorations

## Animation & Interaction Rules
- Dokidoki Bounce: Hover uses soft scale-105 and slow expansion, expressing a heartbeat-like rhythm.
- Soft Focus Glow: Use large-area low-opacity pink shadows, avoiding hard-edge high-contrast glow.
- Screentone Shimmer: Screentone texture increases opacity or shifts slightly on hover, enhancing manga page-turning feel.
- Soft Squish: Active only uses gentle scale-95, no mechanical hard press-down.
```

---

## Colors

- **Primary**: `#ffb7c5`
- **Secondary**: `#fff5f7`
- **Accent**: `#c4b5fd`, `#fde68a`, `#fecdd3`, `#f8a9d7`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#ffb7c5]/20`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-[0_2px_10px_#ffb7c520]`
- Medium: `shadow-[0_4px_15px_#ffb7c530]`
- Large: `shadow-[0_4px_20px_#ffb7c540]`
- Hover: `hover:shadow-[0_8px_30px_#ffb7c540]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_12px_#ffb7c540]`

### Typography
- Heading: `font-sans font-bold`
- Body: `font-sans leading-relaxed`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-none`
- `rounded-sm`
- `border-4`
- `border-8`
- `font-mono`
- `bg-black`
- `bg-[#0a0a0a]`
- `bg-gray-900`
- `bg-slate-900`
- `shadow-[3px_3px`
- `shadow-[4px_4px`
- `border-l-2 border-[`
- `uppercase tracking-widest`

---

## Components

### Button

少女漫画风格药丸按钮，带粉色光晕阴影

```tsx
<button className="
  px-10 py-3.5
  bg-[#ffb7c5] text-white
  font-sans font-bold tracking-wide
  rounded-full
  shadow-[0_8px_20px_rgba(255,183,197,0.4)]
  hover:bg-[#ff9eb3]
  hover:shadow-[0_15px_30px_rgba(255,183,197,0.6)]
  hover:-translate-y-1
  hover:scale-105
  active:scale-95
  active:shadow-[0_4px_10px_rgba(255,183,197,0.4)]
  transition-all duration-300 ease-out
">
  Sakura Bloom
</button>
```

### Card

漫画面板卡片，带网点纹理和花朵边角装饰

```tsx
<div className="
  group relative overflow-hidden
  p-10
  bg-[#fff5f7]
  border-[3px] border-[#ffb7c5]/30
  rounded-3xl
  shadow-[0_10px_30px_rgba(255,183,197,0.15)]
  hover:border-[#ffb7c5]/60
  hover:shadow-[0_20px_50px_rgba(255,183,197,0.3)]
  hover:-translate-y-2
  transition-all duration-500 ease-out
">
  <div className="absolute inset-0 pointer-events-none group-hover:opacity-10 transition-opacity duration-500"
    style={{
      backgroundImage: "radial-gradient(circle, #ffb7c5 1.5px, transparent 1px)",
      backgroundSize: "12px 12px",
      opacity: 0.05,
    }}
  />
  <div className="relative z-10">
    <div className="w-12 h-12 mx-auto mb-4 rounded-full bg-gradient-to-br from-[#ffb7c5] to-[#f5a5b8] shadow-inner group-hover:scale-110 group-hover:rotate-12 transition-transform duration-500 ease-out" />
    <h3 className="text-2xl font-sans font-bold text-[#ff9eb3] mb-3 group-hover:text-[#ff7a98] transition-colors duration-300 text-center">
      Spring Memory
    </h3>
    <p className="text-[#718096] font-medium leading-relaxed group-hover:text-[#4a5568] transition-colors duration-300 text-center">
      A gentle breeze carries cherry blossoms and soft daydreams across the page.
    </p>
  </div>
</div>
```

### Input

少女漫画风格药丸输入框，带粉色焦点光晕

```tsx
<input
  type="text"
  placeholder="Your name..."
  className="
    w-full px-5 py-3
    bg-[#fff5f7]
    border border-[#ffb7c5]/25
    rounded-full
    text-[#4a5568] placeholder-[#ffb7c5]/40
    font-sans
    focus:border-[#ffb7c5]
    focus:shadow-[0_0_12px_#ffb7c540]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Soft pill-shaped button with pink tones, colored glow shadow, and scale hover

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, gold, rose, outline

### Card

Soft manga panel card with screentone background, flower corner icons, and pink-tinted shadow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]
- `screentone` (boolean): Screentone BG

**Variants**: default, lavender, gold, panel

### Input

Soft pill-shaped input with pink focus glow on pearl background

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, lavender, white

### Sakura Badge

Circular badge with soft pink gradient and petal-like border

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: pink, lavender, gold

### Sparkle Panel

Panel with sparkle/glitter border decoration

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, romantic, dreamy

### Ribbon Banner

Decorative ribbon-shaped banner

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: pink, lavender, gold

### Heart Progress

Progress bar with heart-shaped fill aesthetic

**Parameters**:
- `value` (select): Value [default: 50]

**Variants**: love, friendship, magic

### Flow Frame

Decorative frame with flowing floral border

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, sakura, rose

---

## Example Prompts


### Shoujo Manga Character Page

Romantic page with screentone texture, flower frame borders, and ribbon banner titles

```
Use Shoujo Manga style to create a character profile page:
1. Background: soft pink-to-white gradient with screentone dot pattern overlay
2. Hero: manga panel frame with flower (Flower2) icons at corners and screentone bg
3. Section titles: ribbon banners with clip-path pointed tails
4. Cards: manga panel grid with asymmetric layout (grid-cols-12), screentone backgrounds
5. Form: love letter diary with lace scallop border at top and bottom
6. Decorations: scattered cherry blossom petals and gold sparkle star dots throughout
7. Buttons: pill-shaped (rounded-full) with pink glow shadows
```

### SaaS Landing Page

Generate a SaaS product landing page in Shoujo Manga style

```
Create a SaaS landing page using Shoujo Manga style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Shoujo Manga style

```
Create a portfolio showcase page using Shoujo Manga style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Shoujo Manga Global Styles */

:root {
  --shoujo-pink: #ffb7c5;
  --shoujo-pearl: #fff5f7;
  --shoujo-lavender: #c4b5fd;
  --shoujo-gold: #fde68a;
  --shoujo-rose: #fecdd3;
}

/* Screentone dot pattern overlay */
.shoujo-screentone::before {
  content: "";
  position: absolute;
  inset: 0;
  background-image: radial-gradient(circle, var(--shoujo-pink) 0.6px, transparent 0.6px);
  background-size: 10px 10px;
  opacity: 0.06;
  pointer-events: none;
}

/* Floating petals animation */
.shoujo-petals::before,
.shoujo-petals::after {
  content: "";
  position: absolute;
  width: 12px;
  height: 12px;
  background: var(--shoujo-pink);
  border-radius: 50% 0 50% 50%;
  opacity: 0.3;
  animation: shoujoFloat 6s ease-in-out infinite;
}
.shoujo-petals::after {
  width: 8px;
  height: 8px;
  animation-delay: -3s;
  animation-duration: 8s;
}
@keyframes shoujoFloat {
  0%, 100% { transform: translateY(0) rotate(0deg); }
  50% { transform: translateY(-20px) rotate(180deg); }
}

/* Sparkle star glow */
.shoujo-sparkle {
  position: relative;
}
.shoujo-sparkle::after {
  content: "";
  position: absolute;
  top: -4px;
  right: -4px;
  width: 8px;
  height: 8px;
  background: var(--shoujo-gold);
  border-radius: 50%;
  box-shadow: 0 0 8px var(--shoujo-gold);
  animation: shoujoSparkle 2s ease-in-out infinite;
}
@keyframes shoujoSparkle {
  0%, 100% { opacity: 0.4; transform: scale(0.8); }
  50% { opacity: 1; transform: scale(1.2); }
}

/* Ribbon banner with clip-path tails */
.shoujo-ribbon {
  position: relative;
  display: inline-block;
  padding: 4px 40px;
  background: rgba(255, 183, 197, 0.15);
  border-radius: 2px;
}
.shoujo-ribbon::before,
.shoujo-ribbon::after {
  content: "";
  position: absolute;
  top: 0;
  bottom: 0;
  width: 12px;
}
.shoujo-ribbon::before {
  left: -12px;
  background: rgba(255, 183, 197, 0.1);
  clip-path: polygon(100% 0, 100% 100%, 0 50%);
}
.shoujo-ribbon::after {
  right: -12px;
  background: rgba(255, 183, 197, 0.1);
  clip-path: polygon(0 0, 0 100%, 100% 50%);
}

/* Lace scallop border */
.shoujo-lace {
  position: relative;
}
.shoujo-lace::before {
  content: "";
  position: absolute;
  top: -4px;
  left: 16px;
  right: 16px;
  height: 8px;
  background-image: radial-gradient(circle at 50% 100%, white 6px, transparent 6px),
    radial-gradient(circle at 50% 100%, var(--shoujo-pink) 7px, transparent 7px);
  background-size: 16px 8px;
  opacity: 0.3;
}

/* Soft glow */
.shoujo-glow {
  box-shadow: 0 0 20px rgba(255, 183, 197, 0.3);
}
```
