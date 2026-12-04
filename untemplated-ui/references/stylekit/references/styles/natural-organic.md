<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/natural-organic
Markdown : https://www.stylekit.top/api/styles/natural-organic/md
Registry : https://www.stylekit.top/r/natural-organic.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Natural Organic (自然有机风)

> Warm and natural organic style with earth tones, natural textures, and handcrafted elements. Ideal for health brands, organic food, eco-friendly products, and artisan crafts.

**Slug**: `natural-organic`
**Type**: visual
**Keywords**: organic design, natural design, earth tones, organic shapes, natural textures, eco-friendly design, handcrafted feel, warm neutrals, wellness brand, organic food website, sustainable branding

---

## Design Philosophy

Natural Organic style draws inspiration from the natural world, creating warm and inviting experiences through earth tones, organic shapes, and natural textures.

Core principles:
- Natural harmony: Colors and shapes come from nature
- Warm and inviting: Make users feel comfortable and trusting
- Handcrafted texture: Avoid overly industrial coldness
- Sustainable aesthetics: Simple but not cold

---

## Do's

- Use earth tone colors amber, stone, olive, sage
- Backgrounds use warm cream bg-[#faf6f1], bg-amber-50
- Use irregular rounded corners rounded-[2rem] or blob shapes
- Add paper/fabric textures (via CSS or SVG)
- Use handwritten-style or serif fonts
- Buttons use soft transitions hover:bg-stone-200
- Images use natural/organic/handcrafted content

## Don'ts

- Do not use cool tones (blue, purple unless as auxiliary)
- Do not use pure black #000000
- Do not use sharp geometric shapes
- Do not use high-tech design elements
- Do not use neon/high-saturation colors
- Do not use perfect circles/rectangles

---

## AI Rules

```
STYLE: Natural Organic
TYPE: Warm, earthy, nature-inspired design

MUST USE:
- Earth tones: stone, amber, olive, sage colors
- Warm background: bg-[#faf6f1], bg-amber-50
- Organic shapes: rounded-[2rem] and blob-style irregular radii
- Serif fonts for headings: font-serif
- Soft transitions: duration-300 to duration-700 with ease-in-out
- Natural imagery and icons (leaves, plants, earth)

MUST AVOID:
- Cold colors (blue, purple as primary)
- Pure black (#000000)
- Sharp geometric shapes
- High-tech design elements
- Neon/high saturation colors
- Perfect circles/rectangles

COLOR PALETTE:
- Primary: Stone/Brown (#5c4033)
- Background: Warm cream (#faf6f1)
- Accent: Sage green (#8b9d77)
- Secondary: Warm tan (#d4a373)

TYPOGRAPHY:
- Headings: font-serif, tracking-tight
- Body: font-sans, stone-600
- Comfortable line-height

## Animation & Interaction Rules

- Organic Morphing: Use irregular rounded corners (blob) that slowly change during interaction, avoiding industrial standard rounded corners.
- Soft Earth Press: Hover can slightly sink (translate-y-0.5) and deepen earth tone layers, no floating or bouncing.
- Botanical Slowness: Animation rhythm recommends duration-500 and above + ease-in-out, simulating natural growth speed.
- Verdant Tint: During interaction, text/icons slowly transition toward deep green, expressing the life force of plants awakened by light.
```

---

## Colors

- **Primary**: `#5c4033`
- **Secondary**: `#faf6f1`
- **Accent**: `#8b9d77`, `#d4a373`, `#e9e0d4`, `#75a191`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-stone-200`
- Radius: `rounded-full`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-sm`
- Large: `shadow-md`
- Hover: `shadow-md`

### Interaction
- Transition: `transition-colors duration-300`


- Hover Opacity: `hover:bg-stone-100`
- Active: `active:scale-95`
- Focus: `ring-2 ring-stone-300`

### Typography
- Heading: `font-serif`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-12`
- Card: `p-6 md:p-8`
- Gap: `gap-4` / `gap-6 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `bg-blue-500`
- `bg-purple-500`
- `bg-cyan-500`
- `text-black`
- `rounded-none`
- `rounded-sm`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-gradient-to-r`

---

## Components

### Button

Natural Organic 风格的按钮

```tsx
// Primary Button
<button
  className="px-10 py-4 bg-stone-800 text-stone-50 hover:bg-[#8b9d77] hover:text-white active:scale-95 transition-all duration-500 ease-in-out font-serif tracking-wide"
  style={{ borderRadius: "30px 40px 40px 30px / 40px 30px 40px 40px" }}
>
  Shop Nature
</button>

// Secondary Button
<button className="px-6 py-3 bg-transparent text-stone-800 border border-stone-300 rounded-[28px] hover:bg-stone-100 hover:border-stone-400 transition-all duration-500 ease-in-out font-medium">
  Learn More
</button>

// Earthy Accent
<button className="px-6 py-3 bg-[#8b9d77] text-white rounded-[26px] hover:bg-[#7a8c66] transition-colors duration-500 ease-in-out font-medium">
  Subscribe
</button>
```

### Card

Natural Organic 风格的卡片

```tsx
<div
  className="group bg-[#faf6f1] p-10 border border-stone-200 hover:bg-[#f2ece4] hover:border-stone-300 hover:translate-y-0.5 transition-all duration-700 ease-in-out"
  style={{ borderRadius: "40% 60% 70% 30% / 40% 50% 60% 50%" }}
>
  <div
    className="w-16 h-16 bg-[#8b9d77]/20 flex items-center justify-center mb-6 group-hover:bg-[#8b9d77]/30 group-hover:scale-105 transition-all duration-700 ease-in-out"
    style={{ borderRadius: "60% 40% 30% 70% / 60% 30% 70% 40%" }}
  >
    <Leaf className="w-8 h-8 text-[#8b9d77]" />
  </div>
  <h3 className="text-2xl font-serif text-stone-800 mb-4 group-hover:text-[#6a7a58] transition-colors duration-500">Organic Roots</h3>
  <p className="text-stone-600 leading-relaxed">
    Sourced from sustainable earth and shaped by slow natural rhythms.
  </p>
</div>
```

### Input

Natural Organic 风格的输入框

```tsx
<div className="space-y-2">
  <label className="block text-sm font-medium text-stone-700">Your Email</label>
  <input
    type="email"
    className="w-full px-5 py-3 bg-white border border-stone-200 rounded-full text-stone-800 placeholder:text-stone-400 focus:outline-none focus:border-stone-400 focus:ring-2 focus:ring-stone-200 transition-all duration-300"
    placeholder="hello@example.com"
  />
</div>
```

---

## Component Recipes


### Button

Earthy button with warm tones, rounded-full shape, and gentle transitions

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Warm organic card with cream background and natural rounded corners

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, sage, warm

### Input

Organic input with rounded-full shape and warm focus colors

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, cream

---

## Example Prompts


### Organic Brand Site

Generate organic food brand website

```
Create an organic brand website using Natural Organic style:
- Hero with large product image on cream background
- Feature cards with organic shapes and sage green accents
- Testimonials with hand-drawn style elements
- Newsletter signup with rounded-full input
- Footer with earth-tone color blocks
- Font-serif for headings, warm color palette
```

### SaaS Landing Page

Generate a SaaS product landing page in Natural Organic style

```
Create a SaaS landing page using Natural Organic style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Natural Organic style

```
Create a portfolio showcase page using Natural Organic style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Natural Organic Global Styles */
@layer base {
  body {
    @apply bg-[#faf6f1] text-stone-800 antialiased;
  }

  h1, h2, h3, h4 {
    @apply font-serif;
  }
}

/* Optional paper texture overlay */
.organic-texture {
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 400 400' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)' opacity='0.04'/%3E%3C/svg%3E");
}
/* Natural Organic Design Tokens */
:root {
  --natural-organic-primary: #5c4033;
  --natural-organic-secondary: #faf6f1;
  --natural-organic-accent: #8b9d77;
  --natural-organic-glow: rgba(92, 64, 51, 0.3);
}

@keyframes natural-organic-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes natural-organic-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.natural-organic-card {
  position: relative;
  overflow: hidden;
}

.natural-organic-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(92, 64, 51, 0.05), transparent);
  pointer-events: none;
}

.natural-organic-card:hover::before {
  opacity: 1;
}

.natural-organic-gradient {
  background: linear-gradient(135deg, #5c4033, #8b9d77);
}

.natural-organic-gradient-text {
  background: linear-gradient(135deg, #5c4033, #8b9d77);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.natural-organic-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(92, 64, 51, 0.08);
}

.natural-organic-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.natural-organic-animate-in {
  animation: natural-organic-fade-in 0.5s ease-out both;
}
```
