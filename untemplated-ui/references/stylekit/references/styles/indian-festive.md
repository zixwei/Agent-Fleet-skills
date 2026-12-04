<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/indian-festive
Markdown : https://www.stylekit.top/api/styles/indian-festive/md
Registry : https://www.stylekit.top/r/indian-festive.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Indian Festive (印度节庆)

> The dazzling aesthetics of Indian Diwali and Holi festivals, with rich gold ornamentation, jewel-tone palettes, and mandala motifs. Ideal for celebrations, events, and lifestyle brands.

**Slug**: `indian-festive`
**Type**: visual
**Keywords**: Indian festive design, Diwali, Holi, mandala pattern, jewel tones, gold ornamentation, South Asian design, rangoli, festival website, wedding website, vibrant colors

---

## Design Philosophy

Indian Festive draws from the dazzling visual language of Diwali (Festival of Lights) and Holi (Festival of Colors), transforming thousands of years of South Asian color traditions into modern digital interfaces.

Core concepts:
- Dazzling exuberance: Bold use of high-saturation jewel tones -- vermillion, saffron orange, royal purple, peacock teal -- expressing the fervor and vitality of festivals
- Gold ornamentation: Gold lines, borders, and glows are the soul of Indian decorative arts, representing the sacred and prosperity
- Mandala motifs: Symmetrical geometric floral patterns serve as both meditative vehicles and visual hierarchy builders
- Light and hope: Diwali is the "festival of lights," with warm radiance permeating every interactive detail

In design expression, Indian Festive style does not hold back on layering and clashing colors. Unlike Western minimalism's restraint, it embraces richness, layering, and decorativeness, treating every interface element as a visual celebration.

Suitable for celebration event pages, lifestyle brands, cultural education platforms, and any digital product needing to convey passion, diversity, and abundance.

---

## Do's

- Use vermillion bg-[#e63946] and saffron orange bg-[#ff9f1c] as primary accent colors
- Generously use gold text-[#d4af37] and border-[#d4af37] for decorative lines and glows
- Use warm ivory bg-[#fff8e7] as the base background
- Use royal purple text-[#7b2d8e] and peacock teal text-[#2a9d8f] as supporting colors
- Components use medium rounded corners rounded-xl for a soft festive atmosphere
- Add gold box-shadow glow effects shadow-[0_0_20px_rgba(212,175,55,0.3)]
- Use gradient backgrounds bg-gradient-to-r to enhance color expressiveness
- Headings use bold with wider tracking font-bold tracking-wide
- Button hover triggers gold glow burst: hover:shadow-[0_0_35px_rgba(212,175,55,0.8)]
- Button hover:-translate-y-1 hover:scale-[1.03] (festive upward jubilation)
- Button active:scale-95 active:translate-y-0 active:shadow-[0_0_16px_rgba(212,175,55,0.4)]
- Cards use group class; color strip expands from w-12 to group-hover:w-full (duration-500, ribbon unfurling)
- focus:ring-2 focus:ring-[#d4af37] focus:ring-offset-2 focus:ring-offset-[#fff8e7]

## Don'ts

- Do not use cold blue-gray tones bg-gray-100, bg-slate-50
- Do not use pure black backgrounds bg-black, bg-[#000]
- Do not use sharp corners without rounding rounded-none
- Do not use low-saturation or dull colors
- Do not use overly tech-feel neon blue-green text-[#00ffff]
- Do not omit gold decorative elements
- Do not use monochromatic schemes; colors should be layered
- Do not omit active:scale-95 on buttons (festive buttons must have a jubilant bounce feel)
- Do not omit focus:ring-offset-[#fff8e7] on focus:ring (focus ring must separate from ivory background)

---

## AI Rules

```
You are an Indian Festive design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Cold blue-gray tones (bg-gray-100, bg-slate-50)
- Pure black backgrounds (bg-black)
- Sharp corners (rounded-none)
- Low-saturation or muted colors
- Neon cyber colors (text-[#00ffff], text-[#ff00ff])
- Monochromatic schemes

## Must Follow

- Vermillion red #e63946 and saffron orange #ff9f1c as primary accents
- Warm ivory background bg-[#fff8e7]
- Gold decorations using border-[#d4af37] and shadow with gold rgba
- Royal purple #7b2d8e for text and headings
- Rounded corners rounded-xl
- Multi-color gradients for emphasis
- Bold typography with tracking-wide

## Color Palette

Primary:
- Vermillion: #e63946
- Warm White: #fff8e7
- Saffron: #ff9f1c
- Royal Purple: #7b2d8e
- Teal: #2a9d8f
- Gold: #d4af37

## Special Elements

- Mandala-inspired circular decorations
- Gold border and glow effects
- Multi-color gradient strips
- Warm layered backgrounds
- Festive light/lamp motifs

## Animation & Interaction Rules

### Grand Illumination (Button Glow)
- Resting: shadow-[0_0_16px_rgba(212,175,55,0.4)] -- always-on gold aura
- Hover: hover:shadow-[0_0_35px_rgba(212,175,55,0.8)] -- glow explodes to 35px (diya lamp igniting)
- NEVER use flat shadow on interactive elements

### Joyful Flourish (Button Motion)
- hover:-translate-y-1 hover:scale-[1.03] -- lift AND grow simultaneously (lamp rising + fireworks ascending)
- active:scale-95 active:translate-y-0 -- joyful bounce-back
- active:shadow-[0_0_16px_rgba(212,175,55,0.4)] -- glow settles back to resting

### Golden Touch (Focus)
- focus:ring-2 focus:ring-[#d4af37] focus:ring-offset-2 focus:ring-offset-[#fff8e7]
- ring-offset-[#fff8e7] mandatory -- gold ring must separate from ivory background

### Ceremonial Unfurling (Card Color Strip)
- Resting: w-12 h-1 bg-gradient-to-r from-[#e63946] via-[#ff9f1c] to-[#d4af37]
- On group-hover: group-hover:w-full -- ribbon unfurls across full card width (gift unwrapping)
- Transition: duration-500 ease-out
- Always use group class on card container

### Card Hover
- hover:-translate-y-2 hover:scale-[1.02] -- festive ascension
- hover:shadow-[0_15px_40px_rgba(230,57,70,0.2),0_0_30px_rgba(212,175,55,0.3)] -- dual jewel-tone glow
- Heading: group-hover:text-[#e63946] transition-colors duration-300 -- purple to vermillion shift
```

---

## Colors

- **Primary**: `#e63946`
- **Secondary**: `#fff8e7`
- **Accent**: `#ff9f1c`, `#7b2d8e`, `#2a9d8f`, `#d4af37`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#d4af37]/50`
- Radius: `rounded-xl`

### Shadow
- Small: `shadow-[0_2px_8px_rgba(212,175,55,0.15)]`
- Medium: `shadow-[0_4px_16px_rgba(212,175,55,0.2)]`
- Large: `shadow-[0_8px_28px_rgba(212,175,55,0.3)]`
- Hover: `hover:shadow-[0_0_28px_rgba(212,175,55,0.5)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_16px_rgba(212,175,55,0.4)]`

### Typography
- Heading: `font-bold tracking-wide text-[#7b2d8e]`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-6 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-none`
- `bg-black`
- `bg-[#000]`
- `bg-gray-100`
- `bg-gray-50`
- `bg-slate-50`
- `bg-slate-100`
- `text-[#00ffff]`
- `text-[#ff00ff]`
- `border-[#00ffff]`
- `shadow-[0_0_16px_rgba(0,255,255`

---

## Components

### Button

印度节庆按钮：hover 时金色光晕爆破（shadow 35px）+ hover:-translate-y-1 hover:scale-[1.03] 向上欢腾，active:scale-95 弹跳，focus:ring-[#d4af37] focus:ring-offset-[#fff8e7]

```tsx
<button className="
  px-8 py-4
  bg-[#e63946] text-white
  font-bold tracking-wide
  rounded-xl
  border-2 border-[#d4af37]
  shadow-[0_0_16px_rgba(212,175,55,0.4)]
  hover:shadow-[0_0_35px_rgba(212,175,55,0.8)]
  hover:-translate-y-1 hover:scale-[1.03]
  focus:outline-none focus:ring-2 focus:ring-[#d4af37] focus:ring-offset-2 focus:ring-offset-[#fff8e7]
  active:scale-95 active:translate-y-0
  active:shadow-[0_0_16px_rgba(212,175,55,0.4)]
  transition-all duration-300 ease-out
">
  Celebrate
</button>
```

### Card

印度节庆卡片：group 类触发礼带颜色横线从 w-12 展开至 group-hover:w-full（duration-500，Ceremonial Unfurling），标题 group-hover 朱红切换，悬浮时金色光晕爆破

```tsx
<div className="
  group
  p-8
  bg-[#fff8e7]
  rounded-xl
  border-2 border-[#d4af37]/50
  shadow-[0_4px_20px_rgba(212,175,55,0.2)]
  hover:-translate-y-2 hover:scale-[1.02]
  hover:shadow-[0_15px_40px_rgba(230,57,70,0.2),0_0_30px_rgba(212,175,55,0.3)]
  transition-all duration-300 ease-out
  cursor-pointer
">
  {/* Ceremonial Unfurling color strip */}
  <div className="w-12 h-1 bg-gradient-to-r from-[#e63946] via-[#ff9f1c] to-[#d4af37] rounded-full mb-4 group-hover:w-full transition-all duration-500 ease-out" />
  <h3 className="text-2xl font-bold text-[#7b2d8e] mb-3 group-hover:text-[#e63946] transition-colors duration-300">
    Festival of Lights
  </h3>
  <p className="text-[#7b2d8e]/70">
    Illuminating every corner with warmth and joy
  </p>
</div>
```

### Input

印度节庆风格输入框，金色聚焦光晕

```tsx
<input
  type="text"
  placeholder="Enter your name..."
  className="
    w-full px-6 py-4
    bg-[#fff8e7]
    border-2 border-[#d4af37]/30
    rounded-xl
    text-[#7b2d8e] placeholder-[#d4af37]/40
    font-medium
    focus:border-[#d4af37]
    focus:shadow-[0_0_16px_rgba(212,175,55,0.4)]
    focus:outline-none
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Vibrant festive button with decorative borders and warm celebratory colors

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, accent

### Card

Festive card with warm background, decorative gold-toned borders, and celebratory energy

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, royal, marigold

### Input

Festive input with warm borders and vibrant accent focus states

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, royal

---

## Example Prompts


### Indian Festival Event Page

Diwali-themed event landing page

```
Use Indian Festive style to create a celebration landing page:
1. Background: warm ivory with subtle gradient
2. Title: multi-color gradient text (vermillion to gold)
3. Cards: gold-bordered with jewel-tone accents
4. Buttons: red-orange gradient with gold glow
5. Decorations: mandala circles and gold divider lines
```

### SaaS Landing Page

Generate a SaaS product landing page in Indian Festive style

```
Create a SaaS landing page using Indian Festive style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Indian Festive style

```
Create a portfolio showcase page using Indian Festive style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Indian Festive Global Styles */

:root {
  --if-vermillion: #e63946;
  --if-warm-white: #fff8e7;
  --if-saffron: #ff9f1c;
  --if-royal-purple: #7b2d8e;
  --if-teal: #2a9d8f;
  --if-gold: #d4af37;
}

/* Gold glow effect */
.if-gold-glow {
  box-shadow:
    0 0 12px rgba(212, 175, 55, 0.3),
    0 0 24px rgba(212, 175, 55, 0.15);
}

/* Mandala border decoration */
.if-mandala-border {
  border: 2px solid var(--if-gold);
  border-radius: 1rem;
  position: relative;
}

/* Festive gradient text */
.if-gradient-text {
  background: linear-gradient(135deg, var(--if-vermillion), var(--if-saffron), var(--if-gold));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

/* Warm backdrop */
.if-warm-bg {
  background: linear-gradient(135deg, var(--if-warm-white), rgba(255, 159, 28, 0.05), rgba(230, 57, 70, 0.05));
}

/* Diya lamp glow */
.if-diya-glow {
  box-shadow:
    0 0 20px rgba(255, 159, 28, 0.4),
    0 0 40px rgba(212, 175, 55, 0.2);
}
@keyframes indian-festive-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes indian-festive-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.indian-festive-card {
  position: relative;
  overflow: hidden;
}

.indian-festive-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(230, 57, 70, 0.05), transparent);
  pointer-events: none;
}

.indian-festive-card:hover::before {
  opacity: 1;
}

.indian-festive-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(230, 57, 70, 0.08);
}

.indian-festive-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.indian-festive-animate-in {
  animation: indian-festive-fade-in 0.5s ease-out both;
}
```
