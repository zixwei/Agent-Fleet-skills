<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/surrealism
Markdown : https://www.stylekit.top/api/styles/surrealism/md
Registry : https://www.stylekit.top/r/surrealism.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Surrealism (超现实主义风)

> Inspired by surrealist masters like Dali -- dreamlike scene compositions, illogical spatial relationships, melting and morphing forms, and unexpected color combinations create a mysterious and captivating visual experience.

**Slug**: `surrealism`
**Type**: visual
**Keywords**: surrealism, surrealist design, dreamlike ui, Dali inspired, melting shapes, dream logic, distorted forms, abstract art website, subconscious, artistic portfolio

---

## Design Philosophy

Surrealism is an early 20th-century art movement dedicated to unleashing the creative power of the subconscious, breaking the boundaries between the rational and irrational.

Core principles:
- Dream logic: Visual narratives that transcend reality
- Unexpected juxtaposition: Wondrous combinations of unrelated elements
- Morphing fluidity: Melting, distorted forms
- Subconscious exploration: Visual expression of deep psychology

---

## Do's

- Use midnight blue and desert gold palette
- Create dreamlike soft gradients
- Use unexpected element combinations
- Add soft shadows for depth
- Use serif fonts and italics
- Maintain a mysterious yet elegant atmosphere
- Dream-like Distortion: hover applies subtle geometric reality-bending `hover:skew-x-2 hover:-rotate-1` -- as if the element is being pulled through a dream portal
- Timeless Easing: all transitions use `duration-700 ease-in-out` or `duration-1000 ease-in-out` -- surrealist time is elastic, never hurried
- Abyssal Glow: hover shadow uses large diffuse rose/gold `hover:shadow-[0_0_50px_rgba(195,141,148,0.3)]` -- light emerges from deep within, never black drop shadows
- Color Melting: blurred orb decorations expand on hover `group-hover:scale-150 transition-transform duration-[2000ms]` -- colors slowly bleed and melt across the canvas

## Don'ts

- Do not use overly bright pure colors
- Do not use strictly symmetrical grid layouts
- Do not use modern minimalist undecorated design
- Do not use harsh neon colors
- Do not use `hover:scale-105` (surrealism uses `skew` and `rotate` to distort reality, not scaling)
- Do not use black drop shadows (Abyssal Glow uses rose/gold diffuse glow -- black shadows break the dream feel)
- Do not use `duration-200` or shorter transitions (Timeless Easing requires `duration-700` or above -- dream time is elastic)
- Do not use `transition-none` on card decorative orbs (Color Melting requires slow `duration-[2000ms]` expansion)

---

## AI Rules

```
You are a Surrealism design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Pure white backgrounds
- Strictly symmetrical grid layouts
- Bright neon colors
- Overly regular geometric shapes

## Must Follow

- Midnight blue #1a1a3e as dark base tone
- Desert gold #d4a574 and rose pink #c38d94 as accent colors
- Cream white #f0ece4 as light background
- Use font-serif italic for a dreamy feel
- Soft gradients and blurred glow effects

## Color Palette

Primary:
- Midnight Blue: #1a1a3e
- Desert Gold: #d4a574
- Rose Pink: #c38d94
- Cream White: #f0ece4

## Special Elements

- Blurred glow background decorations
- Asymmetric layouts and organic shapes
- Soft transition animations (duration-500)
- Unexpected color gradient combinations

## Animation & Interaction Rules

- Dream-like Distortion: Hover applies geometric reality-bending `hover:skew-x-2 hover:-rotate-1` -- as if the element is being pulled through a dream portal. Never use `hover:scale-105` alone; distortion (skew/rotate) is how surrealism deforms reality.
- Timeless Easing: All transitions use `duration-700 ease-in-out` minimum, preferring `duration-1000 ease-in-out` -- surrealist time is elastic. Never use `duration-200` or faster; urgency is a rational concept.
- Abyssal Glow: Hover shadow uses large diffuse rose/gold `hover:shadow-[0_0_50px_rgba(195,141,148,0.3)]` -- light wells up from within the dream. Never use black drop shadows; they belong to the rational world.
- Color Melting: Blurred orb decorations slowly expand `group-hover:scale-150 transition-transform duration-[2000ms] ease-in-out` -- colors bleed across the canvas over 2 full seconds. The expanding underline `group-hover:w-full transition-all duration-1000` and heading `group-hover:tracking-widest transition-all duration-1000` melt together.
```

---

## Colors

- **Primary**: `#1a1a3e`
- **Secondary**: `#f0ece4`
- **Accent**: `#d4a574`, `#c38d94`, `#4a3f6b`, `#90ba6d`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#d4a574]/30`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-md`
- Medium: `shadow-lg`
- Large: `shadow-xl`
- Hover: `hover:shadow-[0_12px_40px_rgba(26,26,62,0.2)]`

### Interaction
- Transition: `transition-all duration-500 ease-in-out`
- Hover Translate: `hover:-translate-y-1`
- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_16px_rgba(195,141,148,0.3)]`

### Typography
- Heading: `font-serif italic`
- Body: `font-serif`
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
- `shadow-[0_0_16px_rgba(255,0,255`
- `text-[#ff00ff]`
- `text-[#00ffff]`
- `border-[#ff00ff]`
- `uppercase tracking-widest`
- `font-bold`

---

## Components

### Button

超现实主义风格按钮，Dream-like Distortion `skew+rotate` + Timeless Easing `duration-1000` + Abyssal Glow 漫射光晕 + 有机圆角

```tsx
<button className="
  px-10 py-4
  bg-gradient-to-br from-[#1a1a3e] to-[#c38d94]
  text-[#f0ece4] font-serif italic tracking-wide
  border border-[#d4a574]/50
  rounded-[40%_60%_70%_30%/30%_30%_70%_70%]
  shadow-[0_4px_20px_rgba(195,141,148,0.2)]
  hover:shadow-[0_0_50px_rgba(195,141,148,0.3)]
  hover:-translate-y-1 hover:skew-x-2 hover:-rotate-1
  active:translate-y-1 active:skew-x-0 active:rotate-0
  transition-all duration-1000 ease-in-out
">
  Enter the Dream
</button>
```

### Card

超现实主义风格卡片，Color Melting 光球扩散 `group-hover:scale-150 duration-[2000ms]` + 标题字距扩展 + 下划线延伸 + Dream-like Distortion

```tsx
<div className="group relative p-8 bg-gradient-to-br from-[#f0ece4] to-[#f0ece4]/80 border border-[#d4a574]/30 rounded-2xl overflow-hidden hover:shadow-[0_0_50px_rgba(195,141,148,0.3)] hover:-translate-y-1 hover:skew-x-1 transition-all duration-700 ease-in-out cursor-pointer">
  {/* Melting orb — gold */}
  <div className="absolute -top-8 -right-8 w-32 h-32 rounded-full bg-[#d4a574]/20 blur-2xl group-hover:scale-150 transition-transform duration-[2000ms] ease-in-out" />
  {/* Melting orb — rose */}
  <div className="absolute -bottom-8 -left-8 w-24 h-24 rounded-full bg-[#c38d94]/20 blur-2xl group-hover:scale-150 transition-transform duration-[2000ms] ease-in-out" />
  <div className="relative z-10">
    <h3 className="text-2xl font-serif italic text-[#1a1a3e] mb-1 group-hover:tracking-widest transition-all duration-1000 ease-in-out">
      The Persistence of Memory
    </h3>
    <div className="h-px bg-[#d4a574] w-8 group-hover:w-full transition-all duration-1000 ease-in-out mb-4 mt-2" />
    <p className="text-[#1a1a3e]/60 font-serif">
      Time melts in the desert of consciousness
    </p>
  </div>
</div>
```

### Input

超现实主义风格输入框

```tsx
<input
  type="text"
  placeholder="Whisper your dreams..."
  className="
    w-full px-6 py-4
    bg-[#f0ece4]
    border border-[#d4a574]/40
    rounded-lg
    text-[#1a1a3e] placeholder-[#c38d94]/50
    font-serif italic
    focus:border-[#c38d94]
    focus:shadow-[0_0_16px_rgba(195,141,148,0.3)]
    focus:outline-none
    transition-all duration-500
  "
/>
```

---

## Component Recipes


### Button

Dreamlike button with surreal color shifts and unexpected visual combinations

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Dreamscape card with melting form aesthetics and surreal depth

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, midnight, dream

### Input

Surreal input with dreamlike transitions and soft desert-toned styling

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, dark

### Melting Frame

Frame with melting/dripping edge effect and surreal depth

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, warm, cool

### Dream Panel

Panel with dreamy, ethereal background and surreal styling

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, twilight, dawn

### Eye Badge

Badge with surrealist eye motif and dreamlike styling

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: open, closed, dreaming

---

## Example Prompts


### Dreamscape Gallery

Surrealist art gallery

```
用 Surrealism 风格创建一个梦境画廊页面，要求：
1. 背景：午夜蓝到沙漠金的渐变
2. 标题：衬线斜体，奶油白色
3. 卡片：圆角带光晕阴影
4. 添加模糊光球装饰
5. 整体梦境般的神秘氛围
```

### SaaS Landing Page

Generate a SaaS product landing page in Surrealism style

```
Create a SaaS landing page using Surrealism style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Surrealism style

```
Create a portfolio showcase page using Surrealism style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Surrealism 全局样式 */

:root {
  --sr-midnight: #1a1a3e;
  --sr-gold: #d4a574;
  --sr-rose: #c38d94;
  --sr-cream: #f0ece4;
}

/* 梦境模糊光晕 */
.sr-dream-glow {
  box-shadow:
    0 0 40px rgba(212, 165, 116, 0.2),
    0 0 80px rgba(195, 141, 148, 0.1);
}

/* 超现实渐变 */
.sr-gradient {
  background: linear-gradient(
    135deg,
    var(--sr-midnight) 0%,
    #2a2a5e 40%,
    var(--sr-rose) 70%,
    var(--sr-gold) 100%
  );
}

/* 融化效果 */
.sr-melt {
  border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%;
}

/* 飘浮阴影 */
.sr-float-shadow {
  box-shadow:
    0 20px 60px rgba(26, 26, 62, 0.3),
    0 0 40px rgba(195, 141, 148, 0.15);
}
@keyframes surrealism-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes surrealism-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.surrealism-card {
  position: relative;
  overflow: hidden;
}

.surrealism-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(26, 26, 62, 0.05), transparent);
  pointer-events: none;
}

.surrealism-card:hover::before {
  opacity: 1;
}

.surrealism-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(26, 26, 62, 0.08);
}

.surrealism-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.surrealism-animate-in {
  animation: surrealism-fade-in 0.5s ease-out both;
}
```
