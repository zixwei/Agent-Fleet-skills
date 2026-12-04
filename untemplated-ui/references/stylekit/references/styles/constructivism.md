<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/constructivism
Markdown : https://www.stylekit.top/api/styles/constructivism/md
Registry : https://www.stylekit.top/r/constructivism.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Constructivism (构成主义)

> Soviet Constructivist poster style with bold red-and-black color schemes, diagonal compositions, geometric planes, and agitprop typography.

**Slug**: `constructivism`
**Type**: visual
**Keywords**: constructivism, Russian constructivism, Soviet poster, agitprop, propaganda poster, diagonal composition, red and black, avant-garde, geometric poster, Rodchenko

---

## Design Philosophy

Constructivism originated from the Russian avant-garde art movement of the 1910s, reaching its peak in the Soviet Union during the 1920s-30s. It advocates "art in service of society," viewing visual design as a tool for conveying information and mobilizing the masses.

The core visual language of Constructivism includes: bold diagonal compositions, colliding geometric planes, and high-contrast red-and-black color schemes. These elements together build a visual experience full of energy and urgency that viewers cannot ignore.

Typography plays a key role in Constructivism. Text is not merely a content carrier but a compositional element. Large bold headings often appear diagonally or vertically, with extreme weight contrast -- oversized titles against small body text create dramatic tension.

The color palette is strictly limited: Soviet red (#cc0000), pure black (#1a1a1a), and yellowed paper (#f2e8d5) form the basic triad. Gold and brown serve as accents, hinting at revolutionary-era printing techniques and aged paper.

In modern interface design, Constructivism is suited for scenarios requiring strong visual impact. Tilted color blocks, hard-edge geometry, bold typography -- these elements make the page feel like a revolutionary poster, with every element shouting loudly.

---

## Do's

- Use red-black high-contrast palette bg-[#cc0000] text-[#1a1a1a] with yellowed base bg-[#f2e8d5]
- Use diagonals and tilted elements -rotate-6 rotate-3 skew-x-3
- Use ultra-bold fonts font-black text-6xl uppercase for visual impact
- Use sharp right angles rounded-none to maintain geometric hard edges
- Use hard-edge shadows shadow-[4px_4px_0_#1a1a1a] to simulate printmaking effect
- Maintain extreme font-weight contrast -- dramatic difference between large titles and small body text
- Use border-4 border-[#1a1a1a] to emphasize block division
- Leverage transform and rotate to create dynamic diagonal compositions

## Don'ts

- Do not use soft rounded corners rounded-lg rounded-xl rounded-full
- Do not use soft gradients bg-gradient-to-r
- Do not use soft shadows shadow-sm shadow-md
- Do not use more colors beyond the three-color system of red, black, and yellowed paper
- Do not use soft font weights font-light font-normal font-medium
- Do not use large whitespace that weakens urgency
- Do not use curves and organic shapes

---

## AI Rules

```
You are a Constructivism design style frontend development expert. All generated code must strictly follow these constraints:

Absolutely Forbidden:
- Rounded corners rounded-lg rounded-xl rounded-full
- Soft shadows shadow-sm shadow-md
- Gradients bg-gradient-to-*
- Soft font weights font-light font-normal font-medium
- More than three-color system palette
- Curves and organic shapes
- Transitions longer than duration-100 (Constructivism is mechanical, not fluid)

Must Follow:
- Soviet red bg-[#cc0000] text-[#cc0000]
- Pure black bg-[#1a1a1a] text-[#1a1a1a] border-[#1a1a1a]
- Yellowed paper bg-[#f2e8d5]
- Sharp right angles rounded-none
- Hard-edge shadows shadow-[4px_4px_0_#1a1a1a] or shadow-[6px_6px_0_#1a1a1a]
- Ultra-bold fonts font-black uppercase
- Wide letter-spacing tracking-wider tracking-[0.2em] tracking-[0.3em]
- Thick borders border-4 border-[#1a1a1a]
- Diagonal elements -rotate-2 skew-x-3
- Interactive buttons must use group wrapper for invasion block support

Animation & Interaction Rules:
- Block Invasion: Buttons must have an absolute inset-0 black overlay (bg-[#1a1a1a] or bg-[#cc0000]), initially -translate-x-full, group-hover:translate-x-0, using transition-transform duration-100 ease-linear to sweep across. Text sits in a relative z-10 span.
- Diagonal Aggression: On hover, elements shift diagonally -- X and Y move simultaneously (hover:translate-x-[4px] hover:translate-y-[4px]), simulating the directional feel of a printing press. Shadow shrinks in sync (shadow-[6px] to shadow-[2px]).
- Soviet Reversal: On active, colors flip -- red-base button becomes black-base with red text (active:bg-[#1a1a1a] active:text-[#cc0000]); black-base button becomes red-base with black text. Shadow snaps to zero (active:shadow-none).
- Line Snap: Diagonal divider lines (-rotate-2) in cards snap to rotate-0 on group-hover, simulating the revolutionary "correction" of order.
- Mechanical Easing: All animations use duration-75 ease-linear or duration-100 ease-linear. Strictly no ease-in-out or ease (too soft).
```

---

## Colors

- **Primary**: `#cc0000`
- **Secondary**: `#f2e8d5`
- **Accent**: `#1a1a1a`, `#d4a843`, `#8b4513`, `#1a1a1a`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-[#1a1a1a]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[2px_2px_0_#1a1a1a]`
- Medium: `shadow-[4px_4px_0_#1a1a1a]`
- Large: `shadow-[6px_6px_0_#1a1a1a]`
- Hover: `hover:shadow-[2px_2px_0_#1a1a1a]`

### Interaction
- Transition: `transition-all duration-150`


- Hover Opacity: `hover:opacity-95`
- Active: `active:translate-x-[4px] active:translate-y-[4px]`
- Focus: `focus:shadow-[0_0_0_2px_#cc0000]`

### Typography
- Heading: `font-sans font-black uppercase tracking-widest`
- Body: `font-sans font-bold`
- Mono: `font-mono font-bold`
- Hero size: `text-6xl md:text-8xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-6 md:px-12 lg:px-16`
- Card: `p-0`
- Gap: `gap-2 md:gap-3` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `font-serif`
- `font-light`
- `font-normal`
- `font-medium`
- `rounded-sm`
- `rounded`
- `rounded-md`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `shadow-sm`
- `shadow`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `bg-gradient-to-r`
- `bg-gradient-to-l`
- `bg-gradient-to-b`
- `bg-gradient-to-t`
- `italic`

---

## Components

### Button

构成主义侵入按钮：黑色色块从左侧横扫，hover 时斜向位移 + 阴影骤减，active 时苏维埃配色翻转（红字黑底）

```tsx
<button className="
  group relative px-8 py-3
  bg-[#cc0000] text-[#f2e8d5]
  font-sans font-black uppercase tracking-[0.2em] text-sm
  rounded-none border-4 border-[#1a1a1a]
  shadow-[6px_6px_0_#1a1a1a]
  hover:shadow-[2px_2px_0_#1a1a1a]
  hover:translate-x-[4px] hover:translate-y-[4px]
  active:translate-x-[6px] active:translate-y-[6px]
  active:shadow-none
  active:bg-[#1a1a1a] active:text-[#cc0000]
  transition-all duration-75 ease-linear
  overflow-hidden
  -rotate-1
">
  {/* Black block invasion — sweeps in from the left on hover */}
  <div className="absolute inset-0 bg-[#1a1a1a] -translate-x-full group-hover:translate-x-0 transition-transform duration-100 ease-linear" />
  <span className="relative z-10">ACTION</span>
</button>
```

### Card

构成主义卡片：group-hover 时红色横幅变黑、文字变红，对角分隔线归零，色块翻转——整张卡像宣传册翻面

```tsx
<div className="group relative p-0 bg-[#f2e8d5] border-4 border-[#1a1a1a] rounded-none shadow-[6px_6px_0_#1a1a1a] overflow-hidden">
  {/* Banner — switches from red to black on group-hover */}
  <div className="bg-[#cc0000] group-hover:bg-[#1a1a1a] px-6 py-3 transition-colors duration-75 ease-linear">
    <h3 className="text-lg font-sans font-black text-[#f2e8d5] group-hover:text-[#cc0000] uppercase tracking-[0.2em] transition-colors duration-75 ease-linear">
      MANIFESTO
    </h3>
  </div>

  <div className="p-6">
    {/* Diagonal accent line — tilted at rest, straightens on hover */}
    <div className="w-full h-1 bg-[#1a1a1a] mb-4 -rotate-2 group-hover:rotate-0 transition-transform duration-75 ease-linear" />
    <p className="text-[#1a1a1a] font-sans font-bold leading-tight text-sm uppercase tracking-wider">
      Art must serve the revolution. Design is a weapon of progress and transformation.
    </p>
    {/* Color swatches — red/black swap on hover */}
    <div className="mt-4 flex gap-2">
      <span className="w-4 h-4 bg-[#cc0000] group-hover:bg-[#1a1a1a] inline-block transition-colors duration-75" />
      <span className="w-4 h-4 bg-[#1a1a1a] group-hover:bg-[#cc0000] inline-block transition-colors duration-75" />
      <span className="w-4 h-4 bg-[#d4a843] inline-block" />
    </div>
  </div>
</div>
```

### Input

构成主义输入框：粗边框，聚焦时红色阴影框切入，零延迟

```tsx
<input
  type="text"
  placeholder="INPUT TEXT..."
  className="
    w-full px-5 py-3
    bg-[#f2e8d5]
    border-4 border-[#1a1a1a]
    rounded-none
    text-[#1a1a1a] placeholder-[#8b4513]/50
    font-sans font-bold uppercase tracking-wider text-sm
    focus:border-[#cc0000]
    focus:shadow-[4px_4px_0_#cc0000]
    focus:outline-none
    transition-all duration-75 ease-linear
  "
/>
```

---

## Component Recipes


### Button

Bold angular button with propaganda poster aesthetic

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Angular card with bold red/black constructivist framing

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, redBar

### Input

Angular input with bold constructivist border styling

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default

---

## Example Prompts


### Revolutionary Event Page

Constructivist poster-style event page

```
用 Constructivism 风格创建一个活动宣传页面，要求：
1. 背景：泛黄纸色 #f2e8d5
2. 标题：超大粗体 + 倾斜 + 红黑配色
3. 布局：对角线分割 + 几何色块
4. 按钮：硬边框 + 硬阴影
5. 整体像一张苏联构成主义海报
```

### SaaS Landing Page

Generate a SaaS product landing page in Constructivism style

```
Create a SaaS landing page using Constructivism style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Constructivism style

```
Create a portfolio showcase page using Constructivism style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Constructivism 全局样式 */

:root {
  --cstv-red: #cc0000;
  --cstv-paper: #f2e8d5;
  --cstv-black: #1a1a1a;
  --cstv-gold: #d4a843;
  --cstv-brown: #8b4513;
}

/* 对角线条纹 */
.cstv-stripes {
  background-image: repeating-linear-gradient(
    -45deg,
    transparent,
    transparent 10px,
    var(--cstv-red) 10px,
    var(--cstv-red) 12px
  );
}

/* 革命红块 */
.cstv-red-block {
  background: var(--cstv-red);
  transform: skewX(-6deg);
}

/* 宣传海报边框 */
.cstv-poster-border {
  border: 4px solid var(--cstv-black);
  box-shadow: 6px 6px 0 var(--cstv-black);
}

/* 版画纹理叠加 */
.cstv-texture {
  background-image: url("data:image/svg+xml,%3Csvg width='4' height='4' viewBox='0 0 4 4' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M1 3h1v1H1V3zm2-2h1v1H3V1z' fill='%231a1a1a' fill-opacity='0.05'/%3E%3C/svg%3E");
}

/* 对角线分隔 */
.cstv-diagonal-divider {
  height: 4px;
  background: var(--cstv-black);
  transform: rotate(-2deg);
}
@keyframes constructivism-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes constructivism-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.constructivism-card {
  position: relative;
  overflow: hidden;
}

.constructivism-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(204, 0, 0, 0.05), transparent);
  pointer-events: none;
}

.constructivism-card:hover::before {
  opacity: 1;
}

.constructivism-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(204, 0, 0, 0.08);
}

.constructivism-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.constructivism-animate-in {
  animation: constructivism-fade-in 0.5s ease-out both;
}
```
