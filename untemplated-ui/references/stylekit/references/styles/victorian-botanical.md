<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/victorian-botanical
Markdown : https://www.stylekit.top/api/styles/victorian-botanical/md
Registry : https://www.stylekit.top/r/victorian-botanical.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Victorian Botanical (维多利亚植物)

> Victorian-era botanical illustration style with delicate line-drawn plants, floral ornaments, and the elegance of a natural history museum. A classic pairing of dark green and gold.

**Slug**: `victorian-botanical`
**Type**: visual
**Keywords**: Victorian botanical, botanical illustration, vintage botanical print, natural history illustration, floral line art, antique floral, herbarium, engraving style, dark green and gold, Victorian design, vintage floral website

---

## Design Philosophy

Victorian Botanical style originates from the natural history research craze of 19th-century Victorian England. Botanists and illustrators of the era used delicate line drawings to document plant specimens from around the world -- these illustrations were not only scientific documents but also artistic treasures.

Core concepts:
- Delicate line drawing: Precise lines reminiscent of copperplate engravings, each stroke carrying the rigor of a scientist
- Natural history aesthetics: The composure and elegance of a museum specimen room, a unity of knowledge and beauty
- Dark green and gold: The classic color pairing of Victorian interior design, deep yet richly layered
- Paper texture: The warm base color of aged parchment, lending digital interfaces a sense of historical weight

This style is suitable for museums, libraries, tea brands, botanical gardens, premium stationery, and nature-themed cultural products. It translates the Victorian era's reverence for the natural world into a contemporary design language, recreating the refinement and restraint of that golden age in digital interfaces.

When designing, focus on the meticulous crafting of details rather than visual impact. Let every element be as carefully arranged as a botanical specimen, containing rich layers of information beneath a seemingly understated surface.

---

## Do's

- Use dark green #2d4a2d as the primary color, paired with gold #8b6914 accent elements
- Use aged paper color bg-[#faf5ef] for backgrounds, creating a parchment texture
- Use serif fonts font-serif; add tracking-wide letter spacing to headings
- Use fine-line borders border border-[#2d4a2d]/30, echoing line-drawn illustrations
- Keep rounded corners moderate rounded-lg; do not use fully rounded corners
- Use warm-toned shadows shadow-[0_2px_8px_rgba(45,74,45,0.1)]
- Add delicate decorative lines and separator elements
- Use gold highlights for interactive states hover:border-[#8b6914]

## Don'ts

- Do not use neon or high-saturation fluorescent colors
- Do not use pure black backgrounds or dark themes
- Do not use rounded-full fully rounded buttons
- Do not use bold sans-serif fonts as headings
- Do not use gradient backgrounds or rainbow colors
- Do not use oversized shadows shadow-xl, shadow-2xl
- Do not use dynamic, flashy animation effects

---

## AI Rules

```
You are a Victorian Botanical design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Neon or high-saturation fluorescent colors
- Pure black backgrounds or dark themes
- rounded-full fully rounded corners
- Sans-serif fonts as heading fonts
- Gradient backgrounds or rainbow colors
- Large shadows shadow-xl, shadow-2xl

## Must Follow

- Primary color #2d4a2d (dark green), accent #8b6914 (gold)
- Background color #faf5ef (aged paper)
- Use font-serif serif fonts
- Fine-line borders border border-[#2d4a2d]/20
- Moderate rounded corners rounded-lg
- Warm-toned and restrained shadows

## Color Palette

Primary:
- Dark green: #2d4a2d
- Aged paper: #faf5ef
- Gold: #8b6914
- Dried rose: #6b3a3a
- Fern green: #3d5c3d

## Special Elements

- Delicate decorative separator lines
- Serif font italic for botanical name annotations
- tracking-wide and tracking-[0.3em] for labels
- Subtle paper texture backgrounds

## Animation & Interaction Rules
- Specimen Stillness: Specimens are pinned to paper. Strictly no hover:-translate-y (float-up) effects. Interactions must stay on the 2D plane, conveyed only through color and subtle light-shadow changes.
- Magnifying Inspection: On hover, inner titles, initials, or illustrations can have very slow internal scaling (e.g., group-hover:scale-105), simulating a scholar examining a specimen with a magnifying glass.
- Gilded Reveal: During interaction, dark green text or ultra-fine borders should transition extremely slowly (duration-700) to classical gold (#8b6914), simulating gold leaf reflecting candlelight on a book page.
- Ink Deepening: On :active, do not shrink. Instead, deepen text color or background paper color, simulating pressing a dip pen firmly onto old paper to make a mark.
```

---

## Colors

- **Primary**: `#2d4a2d`
- **Secondary**: `#faf5ef`
- **Accent**: `#8b6914`, `#6b3a3a`, `#3d5c3d`, `#308323`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#2d4a2d]/20`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[0_1px_4px_rgba(45,74,45,0.06)]`
- Medium: `shadow-[0_2px_8px_rgba(45,74,45,0.1)]`
- Large: `shadow-[0_4px_16px_rgba(45,74,45,0.12)]`
- Hover: `hover:shadow-[0_4px_12px_rgba(139,105,20,0.12)]`

### Interaction
- Transition: `transition-all duration-300`


- Hover Opacity: `hover:border-[#8b6914]/40`
- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_0_0_2px_rgba(139,105,20,0.1)]`

### Typography
- Heading: `font-serif tracking-wide`
- Body: `font-serif`
- Mono: `font-mono text-sm`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-6`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-full`
- `bg-black`
- `bg-gray-900`
- `text-[#ff00ff]`
- `text-[#00ffff]`
- `text-[#ff6b6b]`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `shadow-xl`
- `shadow-2xl`
- `font-sans`
- `neon`
- `glow`

---

## Components

### Button

维多利亚植物风格按钮，带细线边框和衬线字体

```tsx
<button className="px-8 py-3 bg-[#faf5ef] text-[#2d4a2d] border border-[#2d4a2d]/30 rounded font-serif italic tracking-widest text-lg shadow-[0_2px_10px_rgba(45,74,45,0.05)] hover:bg-[#2d4a2d] hover:text-[#faf5ef] hover:border-[#8b6914] hover:shadow-[0_4px_15px_rgba(139,105,20,0.15)] active:bg-[#1a2d1a] transition-all duration-700 ease-in-out">
  Examine Specimen
</button>
```

### Card

维多利亚植物风格卡片，羊皮纸底色搭配细线边框

```tsx
<div className="group p-8 bg-[#faf5ef] border border-[#2d4a2d]/20 rounded-lg shadow-[0_4px_20px_rgba(45,74,45,0.05)] hover:border-[#8b6914]/50 transition-colors duration-700 ease-in-out cursor-text">
  <div className="border-b border-[#2d4a2d]/15 pb-4 mb-5 flex justify-between items-end">
    <div>
      <h3 className="text-2xl font-serif text-[#2d4a2d] tracking-wider group-hover:text-[#8b6914] transition-colors duration-700">
        Rosa Damascena
      </h3>
      <p className="text-sm font-serif text-[#8b6914]/80 italic mt-2">
        Rosaceae Family, Plate IV.
      </p>
    </div>
    <span className="text-3xl font-serif text-[#2d4a2d]/10 group-hover:scale-110 group-hover:text-[#8b6914]/20 transition-all duration-700">
      IV
    </span>
  </div>
  <p className="text-[#2d4a2d]/70 font-serif leading-relaxed text-sm">
    A heritage rose cultivar prized for its deep fragrance. Documented in the royal botanical surveys of 1842, preserved here in meticulous detail.
  </p>
</div>
```

### Input

维多利亚植物风格输入框

```tsx
<input
  type="text"
  placeholder="Search the herbarium..."
  className="
    w-full px-4 py-3
    bg-[#faf5ef]
    border border-[#2d4a2d]/20
    rounded-lg
    text-[#2d4a2d] placeholder-[#2d4a2d]/40
    font-serif text-sm
    focus:border-[#8b6914]/60
    focus:shadow-[0_0_0_2px_rgba(139,105,20,0.1)]
    focus:outline-none
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Vintage botanical button with ornate borders, serif font, and earthy green tones

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, gold

### Card

Vintage card with parchment background, ornate double borders, and botanical styling

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, ornate

### Input

Parchment-style input with botanical green border and vintage serif placeholder

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, ornate

---

## Example Prompts


### Herbarium Collection Page

Botanical specimen showcase in Victorian style

```
用 Victorian Botanical 风格创建一个植物标本馆页面，要求：
1. 背景：仿旧纸色 + 微妙纹理
2. 标题：衬线字体，暗绿色，大字间距
3. 卡片：细线边框，金色强调，学名斜体
4. 添加精细的装饰分隔线
5. 整体传达自然历史博物馆的优雅氛围
```

### SaaS Landing Page

Generate a SaaS product landing page in Victorian Botanical style

```
Create a SaaS landing page using Victorian Botanical style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Victorian Botanical style

```
Create a portfolio showcase page using Victorian Botanical style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Victorian Botanical 全局样式 */

:root {
  --vb-green: #2d4a2d;
  --vb-cream: #faf5ef;
  --vb-gold: #8b6914;
  --vb-rose: #6b3a3a;
  --vb-fern: #3d5c3d;
}

/* 羊皮纸背景纹理 */
.vb-parchment {
  background-color: var(--vb-cream);
  background-image:
    radial-gradient(ellipse at 20% 50%, rgba(139, 105, 20, 0.03) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 50%, rgba(45, 74, 45, 0.03) 0%, transparent 50%);
}

/* 精细装饰线 */
.vb-ornament-line {
  height: 1px;
  background: linear-gradient(
    90deg,
    transparent 0%,
    var(--vb-gold) 20%,
    var(--vb-gold) 80%,
    transparent 100%
  );
  opacity: 0.4;
}

/* 标本标签风格 */
.vb-specimen-label {
  font-family: Georgia, "Times New Roman", serif;
  border: 1px solid rgba(45, 74, 45, 0.2);
  padding: 0.75rem 1rem;
  background: var(--vb-cream);
  font-style: italic;
}

/* 金色强调文字 */
.vb-gold-text {
  color: var(--vb-gold);
  font-family: Georgia, "Times New Roman", serif;
  letter-spacing: 0.05em;
}
@keyframes victorian-botanical-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes victorian-botanical-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.victorian-botanical-card {
  position: relative;
  overflow: hidden;
}

.victorian-botanical-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(45, 74, 45, 0.05), transparent);
  pointer-events: none;
}

.victorian-botanical-card:hover::before {
  opacity: 1;
}

.victorian-botanical-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(45, 74, 45, 0.08);
}

.victorian-botanical-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.victorian-botanical-animate-in {
  animation: victorian-botanical-fade-in 0.5s ease-out both;
}
```
