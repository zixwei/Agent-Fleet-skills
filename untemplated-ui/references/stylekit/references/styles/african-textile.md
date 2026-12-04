<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/african-textile
Markdown : https://www.stylekit.top/api/styles/african-textile/md
Registry : https://www.stylekit.top/r/african-textile.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# African Textile (非洲纺织)

> Design style inspired by West African Kente cloth and Adire tie-dye, featuring bold geometric weave patterns, earth tones clashing with vivid colors, and handcrafted textures.

**Slug**: `african-textile`
**Type**: visual
**Keywords**: African textile design, African pattern, Kente cloth, Adire tie-dye, tribal pattern, geometric weave, woven texture, earth tones, terracotta, ethnic design, Afrocentric design

---

## Design Philosophy

African Textile draws inspiration from West African Kente weaving and Adire indigo tie-dye, transforming centuries of textile craft traditions into a vibrant digital design language.

Core concepts:
- Bold geometry: The warp-and-weft weaving of Kente cloth produces strong geometric stripes and color blocks, with each pattern carrying specific cultural meaning and social status symbolism
- Earth tones: Dark wood, terracotta orange, and sand gold form a warm and substantial color foundation, echoing the red soil and grasslands of the African continent
- Handcrafted texture: Rough fabric textures and imperfect handmade edges give the interface a unique human warmth
- Color collision: The vivid contrast between warm earth tones and forest green mimics the visual impact of bright stripes interspersed against dark backgrounds in Kente cloth

Kente cloth is called "the cloth of kings" (nwentoma) in Akan culture, and its weaving techniques have been listed as UNESCO Intangible Cultural Heritage. Each color and pattern combination represents different proverbs, historical events, or philosophical concepts.

Suitable for cultural brands, artisan e-commerce, educational platforms, and any project seeking to convey strength, tradition, and a connection to the earth.

---

## Do's

- Use Kente orange bg-[#c4501f] and gold bg-[#f0c75e] for accent elements
- Use dark wood bg-[#2c1810] as main background to convey weight
- Use sand bg-[#e8d5b5] for secondary backgrounds and card base colors
- Use forest green text-[#1a5632] for text and decorative color
- Employ geometric stripes and color blocks as decorations to simulate weave patterns
- Use thick borders border-2 or border-4 to convey the structural feel of fabric
- Components use small rounded corners rounded-lg to keep handcrafted but not rough
- Headings use font-bold uppercase tracking-widest to convey solemnity
- Keep interaction rhythm steady, prefer duration-300
- Add press damping on click (active:scale-[0.98] + active:brightness-90)
- Allow localized weave blocks to shift slightly on hover, simulating fabric tension

## Don'ts

- Do not use neon or high-saturation fluorescent colors text-[#00ffff]
- Do not use soft pastel tones bg-pink-100, bg-purple-100
- Do not use very large rounded corners rounded-full or rounded-3xl
- Do not use pure white backgrounds bg-white
- Do not use glassmorphism or blur effects backdrop-blur
- Do not omit geometric decorative elements
- Do not use light, fast interactions (duration-75 + large displacement)

---

## AI Rules

```
You are an African Textile design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Neon or fluorescent colors (text-[#00ffff], text-[#ff00ff])
- Pastel or soft pink/purple tones (bg-pink-100, bg-purple-100)
- Very round shapes (rounded-full, rounded-3xl)
- Pure white backgrounds (bg-white)
- Glass morphism or blur effects (backdrop-blur)
- Thin hairline borders (border, border-[0.5px])

## Must Follow

- Kente orange #c4501f and gold #f0c75e as primary accents
- Dark wood #2c1810 for backgrounds and text
- Sand #e8d5b5 for card backgrounds
- Forest green #1a5632 for secondary accents
- Bold geometric decorations (stripes, blocks, squares)
- Thick borders border-2 or border-4
- Hard offset shadows shadow-[4px_4px_0px_#2c1810]
- Uppercase bold headings with wide tracking

## Animation & Interaction Rules

- Heavy tactility: Interactions should feel weighted and handcrafted, not floating
- Use deliberate timing around duration-300 for primary hover/active feedback
- Deep press on click: use active:scale-[0.98], active:brightness-90, and shadow collapse
- Woven shifts: Geometric accent blocks can move 1-2px on hover to mimic textile tension
- Avoid glitch or jitter motion; movement must stay grounded and physical

## Color Palette

Primary:
- Kente Orange: #c4501f
- Dark Wood: #2c1810
- Gold: #f0c75e
- Forest Green: #1a5632
- Sand: #e8d5b5

## Special Elements

- Kente stripe patterns (repeating color blocks)
- Geometric square and rectangular decorations
- Woven texture overlays
- Bold color block dividers
- Earth-tone gradients
```

---

## Colors

- **Primary**: `#c4501f`
- **Secondary**: `#2c1810`
- **Accent**: `#f0c75e`, `#1a5632`, `#e8d5b5`, `#80e671`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#2c1810]`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[2px_2px_0px_#2c1810]`
- Medium: `shadow-[4px_4px_0px_#2c1810]`
- Large: `shadow-[6px_6px_0px_#2c1810]`
- Hover: `hover:shadow-[6px_6px_0px_#2c1810]`

### Interaction
- Transition: `transition-all duration-200 ease-in-out`

- Hover Scale: `hover:translate-x-[-2px] hover:translate-y-[-2px]`

- Active: `active:translate-x-0 active:translate-y-0`
- Focus: `focus:shadow-[0_0_0_3px_rgba(196,80,31,0.2)]`

### Typography
- Heading: `font-bold uppercase tracking-widest text-[#2c1810]`
- Body: `font-sans tracking-wide`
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
- `rounded-full`
- `rounded-3xl`
- `bg-white`
- `bg-pink-100`
- `bg-purple-100`
- `text-[#00ffff]`
- `text-[#ff00ff]`
- `backdrop-blur`
- `backdrop-blur-md`
- `backdrop-blur-lg`
- `bg-white/50`
- `bg-white/80`

---

## Components

### Button

非洲纺织风格按钮，粗边框与大地色

```tsx
<button className="
  group relative px-8 py-4
  bg-[#c4501f] text-[#e8d5b5]
  font-bold uppercase tracking-widest
  rounded-lg
  border-4 border-[#2c1810]
  shadow-[4px_4px_0px_#2c1810]
  hover:shadow-[6px_6px_0px_#2c1810]
  hover:-translate-y-1
  active:shadow-none active:translate-y-[4px] active:translate-x-[4px]
  active:scale-[0.98] active:brightness-90
  transition-all duration-300
">
  <span className="inline-flex items-center gap-2">
    Explore
    <svg className="w-4 h-4 group-hover:translate-x-1 transition-transform duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path strokeLinecap="square" strokeLinejoin="miter" strokeWidth="3" d="M5 12h14M12 5l7 7-7 7"></path>
    </svg>
  </span>
</button>
```

### Card

非洲纺织风格卡片，几何装饰与手工质感

```tsx
<div className="
  group p-8
  bg-[#e8d5b5]
  rounded-lg
  border-4 border-[#2c1810]
  shadow-[6px_6px_0px_#2c1810]
  hover:shadow-[8px_8px_0px_#2c1810]
  hover:-translate-y-1
  transition-all duration-300
">
  <div className="flex gap-1 mb-4 group-hover:gap-2 transition-all duration-300">
    <div className="w-4 h-4 bg-[#c4501f]" />
    <div className="w-4 h-4 bg-[#f0c75e] group-hover:-translate-y-1 transition-transform duration-300" />
    <div className="w-4 h-4 bg-[#1a5632]" />
    <div className="w-4 h-4 bg-[#c4501f] group-hover:translate-y-1 transition-transform duration-300" />
    <div className="w-4 h-4 bg-[#f0c75e]" />
  </div>
  <h3 className="text-2xl font-bold text-[#2c1810] uppercase tracking-wider mb-3 group-hover:text-[#c4501f] transition-colors duration-300">
    Kente Weave
  </h3>
  <p className="text-[#2c1810]/80 font-medium">
    Woven threads carry the stories of generations
  </p>
</div>
```

### Input

非洲纺织风格输入框，厚实边框与大地色

```tsx
<input
  type="text"
  placeholder="Search patterns..."
  className="
    w-full px-6 py-4
    bg-[#e8d5b5]
    border-2 border-[#2c1810]/40
    rounded-lg
    text-[#2c1810] placeholder-[#2c1810]/40
    font-medium tracking-wide
    focus:border-[#c4501f]
    focus:shadow-[0_0_0_3px_rgba(196,80,31,0.2)]
    focus:outline-none
    transition-all duration-200
  "
/>
```

---

## Component Recipes


### Button

Bold button with warm earth tones, strong borders, and textile-inspired patterns

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, forest

### Card

Dark card with warm earth-toned borders evoking African textile patterns

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, kente, forest

### Input

Input with dark background, bold borders, and warm earth-toned accents

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, kente

---

## Example Prompts


### African Craft Showcase

Kente-inspired artisan showcase page

```
Use African Textile style to create a craft showcase page:
1. Background: dark wood with woven texture
2. Cards: sand-colored with thick borders and offset shadows
3. Decorations: Kente stripe headers and geometric blocks
4. Buttons: orange with gold borders
5. Overall bold, earthy, handcrafted aesthetic
```

### SaaS Landing Page

Generate a SaaS product landing page in African Textile style

```
Create a SaaS landing page using African Textile style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in African Textile style

```
Create a portfolio showcase page using African Textile style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* African Textile Global Styles */

:root {
  --at-kente-orange: #c4501f;
  --at-dark-wood: #2c1810;
  --at-gold: #f0c75e;
  --at-forest-green: #1a5632;
  --at-sand: #e8d5b5;
}

/* Kente stripe pattern */
.at-kente-stripe {
  background: repeating-linear-gradient(
    90deg,
    var(--at-kente-orange) 0px,
    var(--at-kente-orange) 20px,
    var(--at-gold) 20px,
    var(--at-gold) 40px,
    var(--at-forest-green) 40px,
    var(--at-forest-green) 60px
  );
}

/* Woven texture overlay */
.at-woven-texture {
  background-image:
    linear-gradient(0deg, rgba(44, 24, 16, 0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(44, 24, 16, 0.03) 1px, transparent 1px);
  background-size: 8px 8px;
}

/* Geometric block accent */
.at-geo-block {
  border: 2px solid var(--at-dark-wood);
  box-shadow: 4px 4px 0px var(--at-dark-wood);
}

/* Earth tone card */
.at-earth-card {
  background-color: var(--at-sand);
  border: 2px solid var(--at-dark-wood);
  border-radius: 0.5rem;
}

/* Gold accent line */
.at-gold-line {
  height: 3px;
  background: linear-gradient(90deg, var(--at-kente-orange), var(--at-gold), var(--at-forest-green));
}
@keyframes african-textile-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes african-textile-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.african-textile-card {
  position: relative;
  overflow: hidden;
}

.african-textile-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(196, 80, 31, 0.05), transparent);
  pointer-events: none;
}

.african-textile-card:hover::before {
  opacity: 1;
}

.african-textile-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(196, 80, 31, 0.08);
}

.african-textile-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.african-textile-animate-in {
  animation: african-textile-fade-in 0.5s ease-out both;
}
```
