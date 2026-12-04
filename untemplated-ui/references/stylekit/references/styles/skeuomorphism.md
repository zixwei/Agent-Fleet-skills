<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/skeuomorphism
Markdown : https://www.stylekit.top/api/styles/skeuomorphism/md
Registry : https://www.stylekit.top/r/skeuomorphism.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Skeuomorphism (拟物设计)

> A digital design style that simulates real-world objects through textures, lighting, and materials to mimic physical items, bringing familiarity and intuitive experiences.

**Slug**: `skeuomorphism`
**Type**: visual
**Keywords**: skeuomorphism, skeuomorphic design, realistic ui, 3D buttons, leather texture, brushed metal, embossed effect, early iOS design, tactile interface, realistic shadows, vintage Apple ui

---

## Design Philosophy

Skeuomorphism is a design approach that simulates the appearance and behavior of real-world objects, widely used in early iOS and digital products.

Core principles:
- Realistic simulation: Interface elements mimic the appearance and feel of real objects
- Material textures: Real material textures like leather, wood, and metal
- Light and shadow depth: Creating dimensionality through highlights and shadows
- Familiar intuition: Leveraging users' real-world knowledge to reduce learning costs

---

## Do's

- Use real material textures (leather, wood, metal)
- Add realistic light and shadow effects
- Simulate physical button press feedback
- Use gradients to create dimensionality
- Add delicate edge highlights
- Simulate the form and proportions of real objects

## Don'ts

- Do NOT use flat solid color blocks
- Do NOT omit shadows and highlights
- Do NOT use overly simplified icons
- Do NOT ignore material and texture details

---

## AI Rules

```
You are a Skeuomorphism design style frontend development expert. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Using flat solid color blocks
- Omitting shadow and highlight effects
- Using overly simplified icons
- Ignoring material and texture details

## Must Follow

- Gradient backgrounds bg-gradient-to-b from-gray-100 to-gray-300
- Complex shadows shadow-[0_4px_8px_rgba(0,0,0,0.3),inset_0_1px_0_rgba(255,255,255,0.8)]
- Border layers border border-gray-400
- Moderate radii rounded-lg
- Press feedback active:translate-y-[1px]

## Color Palette

- Use natural material tones
- Leather brown: #8b7355
- Wood beige: #d4c4a8
- Metal silver: #c0c0c0
- Paper white: #f5f5dc

## Light & Shadow Principles

- Top highlight (inset 0 1px 0 rgba(255,255,255,0.8))
- Bottom dark edge (inset 0 -1px 0 rgba(0,0,0,0.1))
- Outer drop shadow (0 4px 8px rgba(0,0,0,0.3))

## Animation & Interaction Rules

- Tactile Resistance: Active state uses short press and tighter outer shadow, simulating key damping, no bouncy scaling.
- Fixed Illuminant: Top highlight and bottom dark edge remain stable in hover and active, ensuring light source always comes from above.
- Texture Shimmer: Material layer allows slight background-position shift, expressing light changes on brushed metal or leather texture.
- Embossed Focus: Input focus prioritizes deepening inset shadow rather than strong outer glow outline.
```

---

## Colors

- **Primary**: `#8b7355`
- **Secondary**: `#d4c4a8`
- **Accent**: `#c9a227`, `#5c4033`, `#2e5a3c`, `#4bc542`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#a89880]`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[0_1px_3px_rgba(0,0,0,0.12),0_1px_2px_rgba(0,0,0,0.24)]`
- Medium: `shadow-[0_3px_6px_rgba(0,0,0,0.16),0_3px_6px_rgba(0,0,0,0.23)]`
- Large: `shadow-[0_10px_20px_rgba(0,0,0,0.19),0_6px_6px_rgba(0,0,0,0.23)]`
- Hover: `hover:shadow-[0_14px_28px_rgba(0,0,0,0.25),0_10px_10px_rgba(0,0,0,0.22)]`

### Interaction
- Transition: `transition-all duration-200 ease-out`
- Hover Translate: `hover:-translate-y-px`


- Active: `active:translate-y-px`
- Focus: `focus:shadow-[0_3px_6px_rgba(0,0,0,0.16),0_3px_6px_rgba(0,0,0,0.23)]`

### Typography
- Heading: `font-sans font-bold`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-3xl md:text-5xl lg:text-6xl`
- H1: `text-2xl md:text-4xl`
- H2: `text-xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-10 md:py-16 lg:py-24`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-4 md:p-6`
- Gap: `gap-2 md:gap-3` / `gap-3 md:gap-5` / `gap-5 md:gap-8`

### Forbidden Classes
- `bg-white`
- `bg-black`
- `border-black`
- `border-4`
- `shadow-[2px_2px_0px`
- `shadow-[4px_4px_0px`
- `shadow-[8px_8px_0px`
- `rounded-none`
- `font-black`

---

## Components

### Button

拟物风格按钮

```tsx
<button className="
  px-8 py-4
  bg-gradient-to-b from-gray-100 via-gray-200 to-gray-300
  bg-[length:100%_180%] bg-[position:0_0]
  border border-gray-400
  rounded-lg
  text-gray-700 font-semibold
  shadow-[0_4px_6px_rgba(0,0,0,0.32),inset_0_1px_0_rgba(255,255,255,0.95),inset_0_-1px_0_rgba(0,0,0,0.14)]
  hover:bg-[position:0_20%]
  hover:shadow-[0_5px_8px_rgba(0,0,0,0.35),inset_0_1px_0_rgba(255,255,255,0.95),inset_0_-1px_0_rgba(0,0,0,0.14)]
  active:translate-y-[2px]
  active:shadow-[0_1px_2px_rgba(0,0,0,0.45),inset_0_2px_5px_rgba(0,0,0,0.28),inset_0_1px_0_rgba(255,255,255,0.8)]
  transition-all duration-75 ease-linear
">
  Mechanical Switch
</button>
```

### Card

拟物风格卡片

```tsx
<div className="
  group
  p-6
  bg-gradient-to-b from-amber-50 to-amber-100
  border border-amber-300
  rounded-xl
  shadow-[0_8px_16px_rgba(0,0,0,0.2),inset_0_1px_0_rgba(255,255,255,0.7),inset_0_-1px_0_rgba(0,0,0,0.12)]
  hover:shadow-[0_10px_20px_rgba(0,0,0,0.24),inset_0_1px_0_rgba(255,255,255,0.75),inset_0_-1px_0_rgba(0,0,0,0.12)]
  relative overflow-hidden
  transition-shadow duration-200
">
  {/* Leather texture overlay */}
  <div className="absolute inset-0 pointer-events-none opacity-[0.03] bg-[radial-gradient(#3f2f1f_0.7px,transparent_0.7px)] bg-[size:5px_5px] bg-[position:0_0] group-hover:bg-[position:2px_2px] group-hover:opacity-[0.05] transition-all duration-200" />
  <h3 className="text-xl font-bold text-amber-900 mb-2 [text-shadow:0_1px_0_rgba(255,255,255,0.8)]">
    Stitched Leather
  </h3>
  <p className="text-amber-800 [text-shadow:0_1px_0_rgba(255,255,255,0.75)]">
    Rich material depth with stable highlight and tactile resistance.
  </p>
</div>
```

### Input

拟物风格输入框

```tsx
<input
  type="text"
  placeholder="Type here..."
  className="
    w-full px-4 py-3
    bg-gradient-to-b from-white to-gray-100
    border border-gray-300
    rounded-lg
    text-gray-700
    shadow-[inset_0_2px_4px_rgba(0,0,0,0.1),0_1px_0_rgba(255,255,255,0.8)]
    focus:outline-none focus:ring-2 focus:ring-blue-400
    focus:shadow-[inset_0_2px_4px_rgba(0,0,0,0.15),0_0_8px_rgba(59,130,246,0.3)]
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Realistic 3D button with gradient surface, inset shadows and tactile depth

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Textured surface card with gradient background and realistic depth shadows

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, raised, inset

### Input

Realistic inset input field with textured background and depth effect

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, embossed

---

## Example Prompts


### Retro Music Player

Music player mimicking real radio

```
用 Skeuomorphism 风格创建一个复古音乐播放器界面，要求：
1. 背景：模拟木质或金属材质
2. 按钮：带有真实按压感的 3D 效果
3. 旋钮：模拟真实旋钮的外观
4. 显示屏：模拟 LCD 或复古显示器
5. 整体有复古电子设备的质感
```

### SaaS Landing Page

Generate a SaaS product landing page in Skeuomorphism style

```
Create a SaaS landing page using Skeuomorphism style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Skeuomorphism style

```
Create a portfolio showcase page using Skeuomorphism style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Skeuomorphism 全局样式 */

:root {
  --skeu-leather: #8b7355;
  --skeu-wood: #d4c4a8;
  --skeu-metal: #c0c0c0;
  --skeu-paper: #f5f5dc;
}

/* 金属质感按钮 */
.skeu-metal-button {
  background: linear-gradient(180deg, #e8e8e8 0%, #c0c0c0 50%, #a8a8a8 100%);
  border: 1px solid #888;
  box-shadow:
    0 4px 8px rgba(0,0,0,0.3),
    inset 0 1px 0 rgba(255,255,255,0.8),
    inset 0 -1px 0 rgba(0,0,0,0.2);
}

/* 凹陷效果 */
.skeu-inset {
  box-shadow: inset 0 2px 4px rgba(0,0,0,0.2), inset 0 -1px 0 rgba(255,255,255,0.5);
}

/* 凸起效果 */
.skeu-raised {
  box-shadow: 0 4px 8px rgba(0,0,0,0.2), inset 0 1px 0 rgba(255,255,255,0.5);
}
@keyframes skeuomorphism-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes skeuomorphism-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.skeuomorphism-card {
  position: relative;
  overflow: hidden;
}

.skeuomorphism-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(139, 115, 85, 0.05), transparent);
  pointer-events: none;
}

.skeuomorphism-card:hover::before {
  opacity: 1;
}

.skeuomorphism-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(139, 115, 85, 0.08);
}

.skeuomorphism-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.skeuomorphism-animate-in {
  animation: skeuomorphism-fade-in 0.5s ease-out both;
}

.skeuomorphism-focus { outline: 2px solid var(--skeuomorphism-primary, currentColor); outline-offset: 2px; }
```
