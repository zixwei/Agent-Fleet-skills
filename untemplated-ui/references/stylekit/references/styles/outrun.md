<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/outrun
Markdown : https://www.stylekit.top/api/styles/outrun/md
Registry : https://www.stylekit.top/r/outrun.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Outrun (Outrun 复古未来)

> 80s sunsets, palm tree silhouettes, sports cars, grid horizons, and retro wave aesthetics. Magenta and purple neon with cyan skies -- brimming with speed and nostalgic futurism.

**Slug**: `outrun`
**Type**: visual
**Keywords**: outrun, synthwave, retrowave, 80s retro, neon sunset, grid horizon, palm trees, retro futurism, vaporwave, Miami Vice, chrome text, arcade

---

## Design Philosophy

Outrun is a visual aesthetic rooted in 80s pop culture, named after the eponymous video game. It fuses sunsets, sports cars, palm trees, and neon lights into an eternal retro-futuristic visual language.

Core principles:
- Sunset drive: An eternal road trip under the orange-pink-purple sunset sky
- Neon speed: Magenta and purple neon lights expressing speed and passion
- Grid horizon: Perspective grid floor extending toward an infinite horizon
- Palm silhouettes: Black palm trees set against gradient skies

---

## Do's

- Use magenta, purple, and cyan neon palette
- Add sunset gradient sky background
- Use perspective grid floor effect
- Add neon glow effects
- Use bold sans-serif fonts
- Add palm tree or sports car silhouette elements
- Interactions layer dual neon glow: hover:shadow-[0_0_20px_#ff006e,0_0_40px_#00d4ff] (Dual Neon Glow)
- Grid or scanlines use bg-position shift on hover to create a rushing-toward-horizon feel (Perspective Drive)
- Active state includes slight screen flash (active:bg-[#ff006e]/20) with short press feedback

## Don'ts

- Do not use bright white backgrounds
- Do not use modern minimalist style
- Do not omit neon glow effects
- Do not use soft low-saturation palette
- Do not use single-color glow only (Outrun must have magenta+cyan chromatic dispersion layers)
- Do not use completely static grid backgrounds (lacking speed illusion loses the style's core)

---

## AI Rules

```
You are an Outrun retro-futuristic design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Bright white backgrounds
- Modern minimalist design
- Omitting neon glow effects
- Formal fonts

## Must Follow

- Magenta-purple-cyan palette from-[#ff006e], from-[#a020f0], text-[#00d4ff]
- Dark backgrounds bg-[#0a0a0a]
- Neon glow shadow-[0_0_20px_rgba(255,0,110,0.5)]
- Grid background decorations
- Sunset gradient from-[#ff6b35] via-[#ff006e] to-[#a020f0]

## Color Palette

Primary:
- Magenta: #ff006e
- Purple: #a020f0
- Cyan: #00d4ff
- Black: #0a0a0a
- Orange: #ff6b35

## Special Elements

- Perspective grid floor
- Sunset sun
- Palm tree silhouettes
- Scanline effects

## Animation & Interaction Rules

- Perspective Drive: Grid or scanlines create a high-speed forward-rush illusion through bg-position shift on hover.
- Dual Neon Glow: Hover glow layers at least magenta and cyan dual shadows for retro neon chromatic dispersion.
- CRT Jitter: Active state allows brief flashing and slight press-down, simulating vintage screen feedback.
- Horizon Tilt: Card interactions can pair with very slight lift and bottom light band enhancement for horizon momentum.
```

---

## Colors

- **Primary**: `#ff006e`
- **Secondary**: `#a020f0`
- **Accent**: `#00d4ff`, `#0a0a0a`, `#ff6b35`, `#9f9aff`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#ff006e]/50`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[0_0_8px_rgba(255,0,110,0.4)] md:shadow-[0_0_12px_rgba(255,0,110,0.4)]`
- Medium: `shadow-[0_0_16px_rgba(255,0,110,0.5)] md:shadow-[0_0_24px_rgba(255,0,110,0.5)]`
- Large: `shadow-[0_0_24px_rgba(255,0,110,0.6)] md:shadow-[0_0_40px_rgba(255,0,110,0.6)]`
- Hover: `hover:shadow-[0_0_32px_rgba(0,212,255,0.7)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_20px_rgba(0,212,255,0.6)]`

### Typography
- Heading: `font-bold tracking-widest uppercase`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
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
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `bg-[#f5f0e8]`
- `text-black`
- `text-gray-900`
- `border-black`
- `shadow-[2px_2px_0px`
- `shadow-[4px_4px_0px`
- `bg-amber-`
- `bg-stone-`
- `bg-yellow-`
- `text-amber-`
- `text-stone-`

---

## Components

### Button

Outrun 风格按钮，双霓虹色散与扫描线位移反馈

```tsx
<button className="
  group relative px-10 py-4
  bg-gradient-to-b from-[#110022] to-[#0a0a0a]
  text-[#00d4ff] font-black uppercase tracking-[0.2em]
  rounded-sm
  border border-[#ff006e]
  shadow-[0_0_15px_rgba(255,0,110,0.5)]
  hover:text-white hover:border-[#00d4ff]
  hover:shadow-[0_0_25px_rgba(0,212,255,0.8),inset_0_0_15px_rgba(255,0,110,0.4)]
  active:scale-95 active:bg-[#ff006e]/20
  transition-all duration-300
  overflow-hidden
">
  <div className="absolute inset-0 bg-[repeating-linear-gradient(0deg,transparent,transparent_2px,#ff006e_2px,#ff006e_4px)] opacity-10 group-hover:[background-position:0_8px] transition-all duration-300" />
  <span className="relative z-10 drop-shadow-[0_0_5px_currentColor]">Drive</span>
</button>
```

### Card

Outrun 风格卡片，地平线网格与日落霓虹响应

```tsx
<div className="
  group relative p-8
  bg-[#0a0a0a]/90
  rounded-sm
  border-t border-[#ff006e]/50
  border-b-4 border-b-[#00d4ff]/80
  shadow-[0_0_30px_rgba(255,0,110,0.2)]
  hover:shadow-[0_10px_40px_rgba(0,212,255,0.4)]
  hover:-translate-y-1
  transition-all duration-300
  backdrop-blur-md overflow-hidden cursor-crosshair
">
  <div className="absolute bottom-0 left-0 w-full h-1/2 bg-[linear-gradient(transparent_50%,rgba(0,212,255,0.2)_50%)] bg-[length:100%_4px] opacity-30 group-hover:opacity-60 group-hover:[background-position:0_12px] transition-all duration-500 [transform:perspective(100px)_rotateX(60deg)]" />
  <div className="relative z-10">
    <div className="w-12 h-12 rounded-full bg-gradient-to-b from-[#ff6b35] via-[#ff006e] to-[#a020f0] mb-4 shadow-[0_0_15px_rgba(255,107,53,0.6)] group-hover:scale-110 group-hover:shadow-[0_0_25px_rgba(255,107,53,0.8)] transition-all duration-300" />
    <h3 className="text-3xl font-black text-transparent bg-clip-text bg-gradient-to-b from-white to-[#00d4ff] mb-2 tracking-wider">
      NIGHT CITY
    </h3>
    <p className="text-[#ff006e] font-mono text-sm uppercase tracking-widest group-hover:text-[#ff6b35] transition-colors">
      &gt; Grid simulation active
    </p>
  </div>
</div>
```

### Input

Outrun 风格输入框

```tsx
<input
  type="text"
  placeholder="Enter destination..."
  className="
    w-full px-6 py-4
    bg-[#0a0a0a]/60
    rounded-lg
    border border-[#a020f0]/50
    text-[#00d4ff] placeholder-[#a020f0]/50
    shadow-[0_0_10px_rgba(160,32,240,0.2)]
    focus:border-[#00d4ff]
    focus:shadow-[0_0_20px_rgba(0,212,255,0.4)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Outrun retrowave button with neon glow, bold sans-serif and sunset gradient aesthetic

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Dark retro-futuristic card with neon magenta border glow and outrun palette

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, cyan, sunset

### Input

Neon-glow input on dark surface with outrun retrowave color scheme

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, neon

### Neon Glow Panel

Dark panel with animated neon border glow effect

**Parameters**:
- `glowIntensity` (select): Glow Intensity [default: medium]

**Variants**: magenta, cyan, purple

### Chrome Text

Metallic chrome gradient text with reflective shine effect

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

### Sunset Progress

Progress bar with sunset gradient colors and neon glow

**Parameters**:
- `value` (select): Value [default: 75]

**Variants**: default

### Neon Toggle

Toggle switch with neon glow effect when active

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### VHS Badge

Retro VHS-style badge with tracking lines effect

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: rec, play, pause

### Grid Divider

Horizontal divider with perspective grid pattern

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

---

## Example Prompts


### Retro Racing Interface

80s style racing game UI

```
用 Outrun 风格创建一个复古赛车界面，要求：
1. 背景：日落渐变 + 网格地板
2. 标题：霓虹发光效果
3. 按钮：洋红霓虹边框
4. 添加太阳和棕榈树剪影
5. 整体复古未来速度感
```

### SaaS Landing Page

Generate a SaaS product landing page in Outrun style

```
Create a SaaS landing page using Outrun style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Outrun style

```
Create a portfolio showcase page using Outrun style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Outrun 全局样式 */

:root {
  --outrun-magenta: #ff006e;
  --outrun-purple: #a020f0;
  --outrun-cyan: #00d4ff;
  --outrun-black: #0a0a0a;
  --outrun-orange: #ff6b35;
}

/* 霓虹发光 */
.outrun-glow {
  text-shadow:
    0 0 10px var(--outrun-magenta),
    0 0 20px var(--outrun-magenta),
    0 0 40px var(--outrun-magenta);
}

/* 网格地板 */
.outrun-grid {
  background-image:
    linear-gradient(90deg, rgba(255, 0, 110, 0.3) 1px, transparent 1px),
    linear-gradient(rgba(255, 0, 110, 0.3) 1px, transparent 1px);
  background-size: 60px 30px;
  transform: perspective(500px) rotateX(60deg);
  transform-origin: bottom;
}

/* 日落渐变 */
.outrun-sunset {
  background: linear-gradient(
    to bottom,
    #0a0a0a 0%,
    #2d0a4e 30%,
    #ff006e 60%,
    #ff6b35 100%
  );
}

/* 扫描线 */
.outrun-scanlines::after {
  content: "";
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    0deg,
    rgba(0, 0, 0, 0.15) 0px,
    rgba(0, 0, 0, 0.15) 1px,
    transparent 1px,
    transparent 2px
  );
  pointer-events: none;
}
@keyframes outrun-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes outrun-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.outrun-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 0, 110, 0.08);
}

.outrun-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.outrun-animate-in {
  animation: outrun-fade-in 0.5s ease-out both;
}
```
