<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/cyber-chinese
Markdown : https://www.stylekit.top/api/styles/cyber-chinese/md
Registry : https://www.stylekit.top/r/cyber-chinese.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Cyber Chinese (赛博中华风)

> A collision and fusion of traditional Chinese aesthetics with cyberpunk sci-fi -- vermilion and gold paired with neon blue-purple, dragon-phoenix seals intertwined with neon lanterns in a futuristic Eastern fantasy.

**Slug**: `cyber-chinese`
**Type**: visual
**Keywords**: cyber chinese, chinese cyberpunk, guochao, neo-chinese style, oriental futurism, neon lantern, vermilion and gold, dragon phoenix motif, east asian web design, futuristic oriental

---

## Design Philosophy

Cyber Chinese is a fusion of traditional Chinese aesthetics with cyberpunk sci-fi style, reinterpreting classic Eastern elements with neon light effects on a dark base.

Core principles:
- Ancient meets modern: Traditional vermilion and gold coexist with neon blue and purple
- Eastern future: Dragon-phoenix totems and seal patterns are cyber-reconstructed
- Neon lanterns: Traditional lantern forms emit cybernetic glow
- Sharp lines: Right-angled bold forms embody tech feel

---

## Do's

- Use vermilion #d4553a and gold #c9a227 as primary colors
- Pair with neon blue #00d4ff and neon purple #a020f0
- Use sharp right-angled no-rounded-corner forms
- Add neon glow effects
- Incorporate traditional Chinese pattern elements (seals, cloud motifs)
- Dark backgrounds as main base tone
- Interaction effects maintain ceremonial feel: hover brightens gold borders and neon, active presses down 1-2px
- May use brief scan light bands or cloud-motif shimmer on hover/focus to reinforce Eastern cyber feedback

## Don'ts

- Do not use bright white backgrounds
- Do not use soft rounded forms
- Do not omit neon glow effects
- Do not use overly Western decorative elements
- Do not use spring-bounce, playful jitter, or large-scale animations
- Do not use transitions slower than 400ms on control components

---

## AI Rules

```
You are a Cyber Chinese design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Bright white backgrounds
- Soft rounded forms (rounded-lg, rounded-full)
- Omitting neon glow effects
- Overly Western decorative elements
- Emoji

## Must Follow

- Vermilion #d4553a and gold #c9a227 as primary colors
- Neon blue #00d4ff and neon purple #a020f0 as secondary colors
- Dark black background bg-[#0a0a0a]
- Sharp no-rounded-corners rounded-none
- Neon glow effects shadow-[0_0_Xpx_rgba(...)]
- Traditional Chinese pattern elements

## Animation & Interaction Rules

- Interaction rhythm should be short and restrained: 180-300ms, preferring combined transitions of transform, box-shadow, and border-color
- Hover focuses on "neon warming": border and glow intensify, allowing 1-2px slight lift, no large displacement
- Active must convey "seal press" feedback: press down 1-3px or slight scale to 0.98, with synchronized glow tightening
- Scan light bands/cloud-motif shimmer should be trigger-based short animations (hover/focus), avoiding infinite loops that create noise
- No spring-bounce, cute jitter, slow fade-in/out, or other interactions conflicting with the bold cyber tone

## Color Palette

Primary:
- Vermilion: #d4553a
- Gold: #c9a227
- Dark Black: #0a0a0a
- Neon Blue: #00d4ff
- Neon Purple: #a020f0

## Special Elements

- Seal patterns
- Dragon-phoenix totems
- Cloud motif decorations
- Lantern forms
- Cyber grid
```

---

## Colors

- **Primary**: `#d4553a`
- **Secondary**: `#c9a227`
- **Accent**: `#00d4ff`, `#a020f0`, `#0a0a0a`, `#9f9aff`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4553a]/40`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[0_0_8px_rgba(212,85,58,0.3)] md:shadow-[0_0_12px_rgba(212,85,58,0.3)]`
- Medium: `shadow-[0_0_16px_rgba(212,85,58,0.4)] md:shadow-[0_0_20px_rgba(212,85,58,0.4)]`
- Large: `shadow-[0_0_24px_rgba(212,85,58,0.5)] md:shadow-[0_0_36px_rgba(212,85,58,0.5)]`
- Hover: `hover:shadow-[0_0_24px_rgba(201,162,39,0.6)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_16px_rgba(0,212,255,0.5)]`

### Typography
- Heading: `font-bold tracking-wider`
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
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `text-black`
- `bg-pink-`
- `bg-green-`
- `bg-amber-`
- `shadow-[2px_2px_0px`
- `shadow-[4px_4px_0px`

---

## Components

### Button

赛博中华风格按钮

```tsx
<button className="
  group relative px-8 py-4 overflow-hidden
  bg-[#d4553a] rounded-none
  border border-[#c9a227]
  text-white font-bold tracking-wider
  shadow-[0_0_16px_rgba(212,85,58,0.5)]
  hover:-translate-y-[1px]
  hover:shadow-[0_0_28px_rgba(201,162,39,0.55),0_0_40px_rgba(0,212,255,0.2)]
  hover:border-[#00d4ff]/70
  active:translate-y-[2px]
  active:shadow-[0_0_12px_rgba(212,85,58,0.4)]
  transition-[transform,box-shadow,border-color] duration-220 ease-out
">
  <span className="relative z-10">Enter</span>
  <span className="pointer-events-none absolute inset-y-0 -left-1/3 w-1/3 bg-gradient-to-r from-transparent via-[#00d4ff]/25 to-transparent skew-x-[-20deg] transition-transform duration-300 group-hover:translate-x-[420%]" />
</button>
```

### Card

赛博中华风格卡片

```tsx
<div className="
  group relative p-8
  bg-[#0a0a0a]/90
  rounded-none
  border border-[#d4553a]/40
  shadow-[0_0_16px_rgba(212,85,58,0.3)]
  hover:-translate-y-[2px]
  hover:border-[#00d4ff]/60
  hover:shadow-[0_0_24px_rgba(0,212,255,0.3),0_0_36px_rgba(212,85,58,0.25)]
  active:translate-y-[1px]
  transition-[transform,box-shadow,border-color] duration-250 ease-out
">
  <div className="pointer-events-none absolute inset-0 opacity-0 transition-opacity duration-200 group-hover:opacity-100 bg-[linear-gradient(90deg,transparent,rgba(0,212,255,0.08),transparent)]" />
  <h3 className="text-2xl font-bold text-[#c9a227] mb-3">
    CYBER ORIENT
  </h3>
  <p className="text-[#00d4ff]/70">
    Where tradition meets tomorrow
  </p>
</div>
```

### Input

赛博中华风格输入框

```tsx
<input
  type="text"
  placeholder="Enter text..."
  className="
    w-full px-6 py-4
    bg-[#0a0a0a]/80
    border border-[#c9a227]/40
    text-[#00d4ff] placeholder-[#c9a227]/40
    focus:border-[#00d4ff]
    focus:shadow-[0_0_16px_rgba(0,212,255,0.5)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Cyberpunk-infused Chinese button with neon accents, vermilion tones and angular design

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Cyberpunk Chinese card with neon border glow and traditional-meets-futuristic palette

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, neon, gold

### Input

Cyberpunk Chinese input with angular design and neon focus states

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, vermilion

### Lantern Badge

Badge styled like a Chinese lantern with neon glow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: red, gold, jade

### Dragon Scroll

Scroll-shaped panel with dragon motif border and neon accents

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, imperial, jade

### Seal Stamp

Square seal/stamp badge in Chinese chop style with neon glow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: red, gold, jade

### Pagoda Panel

Panel with pagoda-inspired tiered header and neon accents

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, imperial, night

### Cloud Motif

Decorative divider with traditional Chinese cloud pattern styling

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, golden, jade

---

## Example Prompts


### Oriental Cyberpunk Landing

Brand page fusing Chinese tradition with cyberpunk

```
用 Cyber Chinese 风格创建一个东方赛博落地页，要求：
1. 背景：深黑 + 赛博网格
2. 标题：朱红金黄渐变 + 霓虹发光
3. 装饰：印章、云纹、灯笼元素
4. 按钮：朱红底色 + 金色边框
5. 整体东方未来科幻感
```

### SaaS Landing Page

Generate a SaaS product landing page in Cyber Chinese style

```
Create a SaaS landing page using Cyber Chinese style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Cyber Chinese style

```
Create a portfolio showcase page using Cyber Chinese style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Cyber Chinese 全局样式 */

:root {
  --cc-vermilion: #d4553a;
  --cc-gold: #c9a227;
  --cc-black: #0a0a0a;
  --cc-neon-blue: #00d4ff;
  --cc-neon-purple: #a020f0;
}

/* 霓虹发光 */
.cc-neon-glow {
  text-shadow:
    0 0 10px var(--cc-neon-blue),
    0 0 20px var(--cc-neon-blue),
    0 0 40px var(--cc-neon-blue);
}

/* 朱红霓虹 */
.cc-vermilion-glow {
  text-shadow:
    0 0 10px var(--cc-vermilion),
    0 0 20px var(--cc-vermilion);
}

/* 印章样式 */
.cc-seal {
  border: 2px solid var(--cc-vermilion);
  padding: 0.5em;
  transform: rotate(5deg);
  color: var(--cc-vermilion);
  font-weight: bold;
}

/* 赛博网格 */
.cc-grid {
  background-image:
    linear-gradient(90deg, rgba(212, 85, 58, 0.1) 1px, transparent 1px),
    linear-gradient(rgba(201, 162, 39, 0.1) 1px, transparent 1px);
  background-size: 60px 60px;
}

/* 灯笼阴影 */
.cc-lantern-glow {
  box-shadow:
    0 0 20px rgba(212, 85, 58, 0.4),
    0 0 40px rgba(201, 162, 39, 0.2);
}
@keyframes cyber-chinese-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes cyber-chinese-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.cyber-chinese-card {
  position: relative;
  overflow: hidden;
}

.cyber-chinese-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(212, 85, 58, 0.05), transparent);
  pointer-events: none;
}

.cyber-chinese-card:hover::before {
  opacity: 1;
}

.cyber-chinese-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(212, 85, 58, 0.08);
}

.cyber-chinese-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.cyber-chinese-animate-in {
  animation: cyber-chinese-fade-in 0.5s ease-out both;
}
```
