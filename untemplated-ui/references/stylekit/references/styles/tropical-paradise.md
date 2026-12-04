<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/tropical-paradise
Markdown : https://www.stylekit.top/api/styles/tropical-paradise/md
Registry : https://www.stylekit.top/r/tropical-paradise.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Tropical Paradise (热带天堂)

> Tropical resort-inspired design with palm leaves, vivid floral colors, and a bright sun-and-sand tone. Ideal for travel, resorts, lifestyle, and food-and-beverage brands.

**Slug**: `tropical-paradise`
**Type**: visual
**Keywords**: tropical design, tropical paradise, palm leaves, resort website, travel website design, vibrant colors, summer vibes, beach theme, exotic floral, vacation landing page

---

## Design Philosophy

Tropical Paradise draws from the natural colors and resort atmosphere of tropical islands, infusing the vibrant energy of sunshine, ocean, palm leaves, and tropical flowers into digital interfaces.

Core concepts:
- Bright colors: Bold combinations of coral red, mango yellow, palm green, and teal convey tropical vitality and passion
- Sunny tone: A warm pale-yellow base color like sunlight on a sandy beach, evoking relaxation and joy
- Natural inspiration: The organic forms of palm leaves and the colorful blooms of tropical flowers are woven into design elements
- Resort experience: The overall atmosphere conveys a relaxed, carefree, and anticipation-filled vacation feeling

This style is ideal for travel resorts, tropical dining, surf brands, tropical fruit beverages, island wedding planning, and outdoor lifestyle brands.

When designing, use vivid colors boldly while maintaining harmony. Rounded shapes and generous whitespace keep the composition airy and transparent. Tropical style is not a chaotic pile of colors but rather like a tropical garden -- colorful yet orderly, passionate yet elegant.

---

## Do's

- Use teal primary #00897b paired with warm yellow base #fffde7
- Use coral red #ff6f61 and mango yellow #ffc107 as accent colors
- Use rounded-2xl or rounded-full for rounded corners conveying a soft resort feel
- Use warm colored shadows like shadow-[0_4px_20px_rgba(0,137,123,0.2)]
- Use large rounded fonts; headings can pair font-bold with tracking-tight
- Interactive states should be bright and lively: use vivid color changes on hover
- Backgrounds can use subtle warm gradients from-[#fffde7] to-[#fff8e1]
- Maintain generous whitespace and transparency
- Hover uses wave-drift feel (gentle rotation + float up + slight scale), avoid mechanical displacement
- Shadows emphasize tropical sun colors (teal/coral) rather than gray-black shadows
- Card decoration dots can do subtle bouncing on hover, simulating a sea breeze

## Don'ts

- Do not use dark/black background themes
- Do not use gray-dominant color schemes
- Do not use sharp right angles and hard edges rounded-none
- Do not use dull dark tones
- Do not use overly dense layouts
- Do not use cool-toned shadows
- Do not use overly formal serif fonts
- Do not use stiff, short linear animations that break the resort relaxation feel
- Do not use dark gray heavy shadows instead of tropical colored glows

---

## AI Rules

```
You are a Tropical Paradise design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Dark/black backgrounds
- Gray-dominant color schemes
- rounded-none sharp corners
- Dull dark tones
- Cool-toned shadows
- Serif fonts

## Must Follow

- Teal primary #00897b, warm yellow base #fffde7
- Accent colors: coral red #ff6f61, mango yellow #ffc107, palm green #4caf50
- Use rounded-2xl or rounded-full for soft rounded corners
- Warm colored shadows shadow-[0_4px_20px_rgba(0,137,123,0.15)]
- Generous whitespace and transparency
- Hover effects use -translate-y float up

## Color Palette

Primary:
- Teal: #00897b
- Sunshine white: #fffde7
- Coral red: #ff6f61
- Mango yellow: #ffc107
- Palm green: #4caf50

## Special Elements

- Circular decorative blur orbs (blur-3xl)
- Colorful small dot decorations
- Gradient backgrounds from-[#fffde7] to-[#fff8e1]
- Bright hover float-up animations

## Animation & Interaction Rules

- Wave Drift: Hover uses gentle rotation + float up + micro scale (e.g., -translate-y-2 rotate-1 scale-[1.02]), paired with duration-500 ease-in-out.
- Tropical Sun Glow: Hover shadow spread should use tropical colors like teal/coral, not dark gray shadows.
- Breeze Response: Colored decoration dots produce brief micro-bounces on hover, simulating a sea breeze.
- Fluid Clicks: Active uses soft scale-95 with shadow convergence, creating a sand-stepping press-down feel.
```

---

## Colors

- **Primary**: `#00897b`
- **Secondary**: `#fffde7`
- **Accent**: `#ff6f61`, `#ffc107`, `#4caf50`, `#a09314`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#00897b]/20`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-[0_2px_8px_rgba(0,137,123,0.08)]`
- Medium: `shadow-[0_4px_20px_rgba(0,137,123,0.12)]`
- Large: `shadow-[0_8px_30px_rgba(0,137,123,0.18)]`
- Hover: `hover:shadow-[0_8px_30px_rgba(0,137,123,0.15)]`

### Interaction
- Transition: `transition-all duration-300`

- Hover Scale: `hover:-translate-y-1`
- Hover Opacity: `hover:bg-[#00796b]`
- Active: `active:translate-y-0`
- Focus: `focus:shadow-[0_0_0_3px_rgba(0,137,123,0.15)]`

### Typography
- Heading: `font-bold tracking-tight`
- Body: `font-sans text-gray-600`
- Mono: `font-mono text-sm`
- Hero size: `text-5xl md:text-6xl lg:text-7xl`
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
- `bg-black`
- `bg-gray-900`
- `bg-gray-800`
- `rounded-none`
- `text-gray-900`
- `shadow-[0_0_16px_rgba(0,0,0`
- `font-serif`

---

## Components

### Button

热带天堂风格按钮，圆润鲜艳

```tsx
<button className="
  px-10 py-4
  bg-[#00897b] text-white
  rounded-full font-bold tracking-wide
  shadow-[0_6px_20px_rgba(0,137,123,0.3)]
  hover:bg-[#00796b]
  hover:shadow-[0_10px_30px_rgba(0,137,123,0.4)]
  hover:-translate-y-1 hover:scale-105
  active:scale-95
  active:shadow-[0_2px_10px_rgba(0,137,123,0.3)]
  transition-all duration-300 ease-in-out
">
  Book Escape
</button>
```

### Card

热带天堂风格卡片，温暖明快

```tsx
<div className="
  group p-8
  bg-white
  border border-[#00897b]/10
  rounded-[2rem]
  shadow-[0_8px_30px_rgba(0,137,123,0.08)]
  hover:shadow-[0_20px_50px_rgba(0,137,123,0.15)]
  hover:-translate-y-2 hover:rotate-1 hover:scale-[1.02]
  transition-all duration-500 ease-in-out
  cursor-pointer
">
  <div className="flex items-center gap-3 mb-6">
    <span className="inline-block w-3 h-3 rounded-full bg-[#ff6f61] group-hover:scale-125 transition-transform duration-300" />
    <span className="inline-block w-3 h-3 rounded-full bg-[#ffc107] group-hover:scale-125 transition-transform duration-300 delay-75" />
    <span className="inline-block w-3 h-3 rounded-full bg-[#4caf50] group-hover:scale-125 transition-transform duration-300 delay-150" />
  </div>
  <h3 className="text-2xl font-bold text-[#00897b] mb-3 group-hover:text-[#ff6f61] transition-colors duration-300">
    Bali Retreat
  </h3>
  <p className="text-gray-600 font-medium leading-relaxed mb-5">
    Escape to paradise with crystal waters and swaying palms. Let the warm breeze carry your worries away.
  </p>
  <div className="pt-4 border-t border-[#00897b]/10">
    <span className="text-[#ff6f61] font-black text-lg group-hover:tracking-wide transition-all duration-300">From $299/night</span>
  </div>
</div>
```

### Input

热带天堂风格输入框

```tsx
<input
  type="text"
  placeholder="Where to next?"
  className="
    w-full px-5 py-3
    bg-white
    border-2 border-[#00897b]/20
    rounded-full
    text-gray-800 placeholder-[#00897b]/40
    font-medium
    focus:border-[#00897b]
    focus:shadow-[0_0_0_3px_rgba(0,137,123,0.15)]
    focus:outline-none
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Bright tropical button with warm colors, rounded corners, and playful shadows

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, sunny

### Card

Warm tropical card with soft rounded corners, sunny background, and colorful accents

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, coral

### Input

Warm rounded input with tropical teal focus ring and sunny background

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, coral

---

## Example Prompts


### Resort Booking Page

Resort showcase in Tropical Paradise style

```
用 Tropical Paradise 风格创建一个度假村预订页面，要求：
1. 背景：阳光白渐变，添加彩色装饰模糊球
2. Hero：大标题 + 搜索框，蓝绿色调
3. 卡片：白色圆角，温暖阴影，悬停上浮
4. 价格标签：珊瑚红强调
5. 整体传达阳光明快的度假氛围
```

### SaaS Landing Page

Generate a SaaS product landing page in Tropical Paradise style

```
Create a SaaS landing page using Tropical Paradise style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Tropical Paradise style

```
Create a portfolio showcase page using Tropical Paradise style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Tropical Paradise 全局样式 */

:root {
  --tp-teal: #00897b;
  --tp-teal-dark: #00796b;
  --tp-sunshine: #fffde7;
  --tp-coral: #ff6f61;
  --tp-mango: #ffc107;
  --tp-palm: #4caf50;
}

/* 阳光渐变背景 */
.tp-sunshine-bg {
  background: linear-gradient(180deg, var(--tp-sunshine) 0%, #fff8e1 100%);
}

/* 热带色彩渐变 */
.tp-tropical-gradient {
  background: linear-gradient(135deg, var(--tp-teal) 0%, var(--tp-palm) 100%);
}

/* 珊瑚强调 */
.tp-coral-accent {
  background-color: rgba(255, 111, 97, 0.1);
  color: var(--tp-coral);
}

/* 棕榈叶装饰阴影 */
.tp-palm-shadow {
  box-shadow: 0 4px 20px rgba(0, 137, 123, 0.15);
}

/* 度假卡片悬停效果 */
.tp-card-hover {
  transition: all 0.3s ease;
}
.tp-card-hover:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 30px rgba(0, 137, 123, 0.2);
}
@keyframes tropical-paradise-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes tropical-paradise-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.tropical-paradise-card {
  position: relative;
  overflow: hidden;
}

.tropical-paradise-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(0, 137, 123, 0.05), transparent);
  pointer-events: none;
}

.tropical-paradise-card:hover::before {
  opacity: 1;
}

.tropical-paradise-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(0, 137, 123, 0.08);
}

.tropical-paradise-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.tropical-paradise-animate-in {
  animation: tropical-paradise-fade-in 0.5s ease-out both;
}
```
