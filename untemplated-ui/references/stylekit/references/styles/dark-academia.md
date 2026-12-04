<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/dark-academia
Markdown : https://www.stylekit.top/api/styles/dark-academia/md
Registry : https://www.stylekit.top/r/dark-academia.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Dark Academia (暗黑学院风)

> Classical university libraries, leather-bound books, classical literature, and vintage campus aesthetics. Deep brown and dark green palette with antique gold accents -- a warm and contemplative scholarly atmosphere.

**Slug**: `dark-academia`
**Type**: visual
**Keywords**: dark academia, dark academia aesthetic, classical library, Gothic, vintage scholarly, leather texture, antique gold, Victorian, serif typography, literary website, moody brown palette

---

## Design Philosophy

Dark Academia is an aesthetic movement centered on classical education, literature, and architecture, blending Greco-Roman culture, Gothic architecture, and Victorian-era scholarly atmosphere.

Core principles:
- Scholarly classicism: The solemn beauty of classical university buildings and libraries
- Literary atmosphere: The romance of leather-bound antique books and handwritten scripts
- Warm serenity: Earth tones create a warm yet introspective atmosphere
- Knowledge worship: The ultimate reverence for learning, reading, and wisdom

---

## Do's

- Use deep brown, dark green, and antique gold as primary colors
- Use cream white as background or text base color
- Use serif fonts to convey classical scholarly feel
- Create a warm, serene, and introspective atmosphere
- Use subtle shadows and borders
- Add paper texture or leather texture hints

## Don'ts

- Do not use vivid neon colors
- Do not use modern tech-feel design
- Do not use overly flashy animation effects
- Do not use cold blue-gray tones

---

## AI Rules

```
You are a Dark Academia design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Vivid neon colors
- Modern tech-feel design
- Overly flashy animation effects
- Cold blue-gray tones

## Must Follow

- Deep brown and dark green palette bg-[#3d2b1f], bg-[#2d4a3e]
- Antique gold decorations text-[#8b7355], border-[#8b7355]
- Cream white background bg-[#f5f0e1]
- Serif fonts font-serif
- Subtle shadows shadow-sm
- Warm atmosphere

## Color Palette

Primary:
- Deep Brown: #3d2b1f
- Dark Green: #2d4a3e
- Antique Gold: #8b7355
- Cream White: #f5f0e1
- Dark Umber: #5c4033

## Special Elements

- Paper texture backgrounds
- Book spine decorative lines
- Classical divider lines
- Serif typography

## Animation & Interaction Rules

- Library Stillness: No jumping, scaling, or any frivolous displacement (like `translate`). The interface should maintain the composure of ancient tomes.
- Candlelight Reveal: Hover may use extremely soft radial glow or inner shadow changes, simulating candlelight approaching -- brightness changes must be restrained.
- Antique Slowness: Transitions should use `duration-700` to `duration-1000` with `ease-in-out` for a weighty sense of time.
- Ink & Gold: Text and decorative lines transition slowly between ink black and antique gold, without high-contrast flashing or sudden inversions.
```

---

## Colors

- **Primary**: `#3d2b1f`
- **Secondary**: `#2d4a3e`
- **Accent**: `#8b7355`, `#f5f0e1`, `#5c4033`, `#647f53`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#8b7355]/30`
- Radius: `rounded`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-md`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-[1.01]`

- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_0_8px_rgba(139,115,85,0.2)]`

### Typography
- Heading: `font-serif tracking-wide`
- Body: `font-serif leading-relaxed`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-7xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `bg-[#0a0a0a]`
- `bg-black`
- `text-[#ff00ff]`
- `text-[#00ffff]`
- `shadow-[0_0_`
- `bg-[#ff`
- `bg-[#00ff`
- `text-pink-`
- `text-cyan-`
- `text-purple-`
- `neon`
- `glow`

---

## Components

### Button

暗黑学院风格按钮

```tsx
<button className="
  px-10 py-4
  bg-[#3d2b1f]
  border border-[#8b7355]/45
  text-[#f5f0e1]/85 font-serif tracking-[0.15em]
  rounded-sm
  shadow-[0_4px_10px_rgba(61,43,31,0.2)]
  hover:bg-[#322317]
  hover:text-[#f5f0e1]
  hover:border-[#8b7355]/80
  hover:shadow-[0_8px_18px_rgba(61,43,31,0.35)]
  active:bg-[#24190f]
  transition-all duration-700 ease-in-out
">
  Read More
</button>
```

### Card

暗黑学院风格卡片

```tsx
<div className="group relative p-10
  bg-[#f5f0e1]
  border border-[#8b7355]/25
  rounded-sm
  shadow-[inset_0_0_35px_rgba(139,115,85,0.05),0_4px_14px_rgba(61,43,31,0.05)]
  hover:border-[#8b7355]/55
  hover:shadow-[inset_0_0_60px_rgba(139,115,85,0.14),0_8px_24px_rgba(61,43,31,0.1)]
  transition-all duration-1000 ease-in-out
  overflow-hidden
">
  <div className="absolute inset-0 opacity-0 group-hover:opacity-100 bg-[radial-gradient(circle_at_top_right,rgba(245,230,180,0.2),transparent_55%)] transition-opacity duration-1000 ease-in-out pointer-events-none" />
  <div className="relative">
    <div className="w-12 h-px bg-[#8b7355]/40 mb-6 group-hover:w-24 group-hover:bg-[#8b7355] transition-all duration-1000 ease-in-out" />
    <h3 className="text-3xl font-serif text-[#3d2b1f] mb-4 tracking-wide group-hover:text-[#2d2016] transition-colors duration-700">
    Classical Literature
    </h3>
    <p className="text-[#3d2b1f]/70 font-serif leading-relaxed group-hover:text-[#3d2b1f]/90 transition-colors duration-700">
      In the quiet of the library, dust motes drift through candlelight over weathered pages.
    </p>
  </div>
</div>
```

### Input

暗黑学院风格输入框

```tsx
<input
  type="text"
  placeholder="Search the archives..."
  className="
    w-full px-6 py-4
    bg-[#f5f0e1]/80
    border border-[#8b7355]/30
    text-[#3d2b1f] placeholder-[#8b7355]/50
    font-serif rounded
    focus:border-[#8b7355]
    focus:shadow-[0_0_8px_rgba(139,115,85,0.2)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Scholarly button with serif typography, muted earth tones and warm academic aesthetic

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Warm scholarly card with parchment tones and subtle borders

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, dark, green

### Input

Warm scholarly input with parchment background and muted border

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, dark

### Leather Panel

Panel styled to look like aged leather binding

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, green

### Wax Seal Badge

Circular badge styled as a wax seal

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

### Book Spine Tab

Tab styled like a book spine label

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: brown, green, burgundy

### Fleuron Divider

Decorative divider with fleuron (typographic ornament)

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### Reading Progress

Progress bar styled like a page marker bookmark

**Parameters**:
- `value` (select): Value [default: 75]

**Variants**: default

### Manuscript Card

Card with lined paper effect like a manuscript page

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

### Candle Glow

Decorative candle with animated glow effect

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default

---

## Example Prompts


### Classical Library Catalog

Dark academia style library

```
用 Dark Academia 风格创建一个古典图书馆页面，要求：
1. 背景：温暖的奶白色纸张质感
2. 标题：深棕色衬线字体
3. 卡片：微妙边框和阴影
4. 添加书脊装饰线
5. 整体温暖沉静的学术氛围
```

### SaaS Landing Page

Generate a SaaS product landing page in Dark Academia style

```
Create a SaaS landing page using Dark Academia style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Dark Academia style

```
Create a portfolio showcase page using Dark Academia style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Dark Academia 全局样式 */

:root {
  --da-brown: #3d2b1f;
  --da-green: #2d4a3e;
  --da-gold: #8b7355;
  --da-cream: #f5f0e1;
  --da-dark: #5c4033;
}

/* 纸张质感 */
.da-parchment {
  background-color: var(--da-cream);
  background-image: url("data:image/svg+xml,%3Csvg width='100' height='100' viewBox='0 0 100 100' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.65' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100' height='100' filter='url(%23noise)' opacity='0.03'/%3E%3C/svg%3E");
}

/* 皮革质感 */
.da-leather {
  background-color: var(--da-brown);
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.3);
}

/* 书脊装饰 */
.da-spine {
  border-left: 4px solid var(--da-gold);
  padding-left: 1rem;
}

/* 古典分割线 */
.da-divider {
  border: none;
  height: 1px;
  background: linear-gradient(
    to right,
    transparent,
    var(--da-gold),
    transparent
  );
  margin: 2rem 0;
}
@keyframes dark-academia-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes dark-academia-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.dark-academia-card {
  position: relative;
  overflow: hidden;
}

.dark-academia-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(61, 43, 31, 0.05), transparent);
  pointer-events: none;
}

.dark-academia-card:hover::before {
  opacity: 1;
}

.dark-academia-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(61, 43, 31, 0.08);
}

.dark-academia-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.dark-academia-animate-in {
  animation: dark-academia-fade-in 0.5s ease-out both;
}
```
