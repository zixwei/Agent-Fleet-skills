<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/pop-art
Markdown : https://www.stylekit.top/api/styles/pop-art/md
Registry : https://www.stylekit.top/r/pop-art.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Pop Art (波普艺术)

> Bold and vivid Pop Art style inspired by Andy Warhol and Roy Lichtenstein. Thick black outlines, halftone Ben-Day dots, comic-style speech bubbles, and highly saturated color blocks. Ideal for creative brands, pop culture, and art showcases.

**Slug**: `pop-art`
**Type**: visual
**Keywords**: pop art, Andy Warhol style, Roy Lichtenstein, halftone dots, Ben-Day dots, comic book style, speech bubbles, bold outlines, 1960s design, comic ui, saturated color blocks

---

## Design Philosophy

Pop Art style originates from the 1960s Pop Art movement, represented by Andy Warhol and Roy Lichtenstein, creating visual impact through bold color blocks, thick black outlines, and halftone Ben-Day dots.

Core principles:
- Thick black outlines: All elements use thick black borders to emphasize shapes
- Highly saturated color blocks: Yellow, pink, blue and other pure flat color fills
- Halftone Ben-Day dots: Ben-Day dots are the signature texture of Pop Art
- Comic style: Speech bubbles, action lines, and other comic elements integrated into the interface

---

## Do's

- Use highly saturated solid backgrounds bg-[#ffdd00] or bg-white
- All elements use thick black borders border-4 border-black
- Use Ben-Day halftone dots as background texture
- Text uses bold font-black uppercase
- Buttons and cards use hard shadows shadow-[4px_4px_0_#000]
- Use high-contrast colors: yellow #ffdd00, pink #ff69b4, blue #00bfff
- Hover state increases shadow offset hover:shadow-[6px_6px_0_#000]
- Comic Pow!: hover:scale-110 hover:-rotate-3 -- exaggerated tilt + scale like a comic SFX panel bursting out of the frame
- Ben-Day Dynamics: use dual dot layers -- base black dots deepen opacity-10 to opacity-30, and a second red dot layer opacity-0 to opacity-20 appears offset by half a grid on hover
- Punchy Motion: duration-100 ease-out -- rubber-stamp speed, snappy but not instantaneous
- Active Snap: active:scale-95 active:rotate-2 active:translate-x-[4px] active:translate-y-[4px] active:shadow-[2px_2px_0_#000] -- inward press pushes shadow back toward zero

## Don'ts

- No gradient colors (must be flat solid fills)
- No low-saturation/gray-tone colors
- No thin borders (must be border-2 or above)
- No soft shadows shadow-md (must be hard shadows)
- No overly rounded corners rounded-full (keep rounded-none or rounded-lg)
- No minimalist/undecorated design language
- No duration-200 or longer hover/active transitions (Pop Art demands duration-100 ease-out impact speed)
- No single-layer Ben-Day texture (must use dual-layer overlay for color-shifting dot effect)
- No hover using only translate-y without scale and rotate (Comic Pow! requires all three)

---

## AI Rules

```
STYLE: Pop Art
TYPE: Bold comic-book inspired interface

MUST USE:
- Thick black borders: border-4 border-black
- Hard offset shadows: shadow-[4px_4px_0_#000]
- Bold flat colors: bg-[#ffdd00], bg-[#ff69b4], bg-[#00bfff]
- Heavy typography: font-black uppercase tracking-wider
- Ben-Day dot patterns as background texture
- White or bright color backgrounds
- Comic-style elements (speech bubbles, action words)

MUST AVOID:
- Gradients (use flat color fills only)
- Low saturation / muted colors
- Thin borders (border must be border-2+)
- Soft shadows (shadow-md, shadow-lg)
- Rounded-full shapes
- Minimal / clean design language

COLOR RULES:
- Primary: Yellow (#ffdd00)
- Secondary: Hot Pink (#ff69b4)
- Accent: Electric Blue (#00bfff)
- Borders: Black (#000000)
- Background: White (#ffffff) or bright colors
- Text: Black on light, White on dark colors

SPECIAL EFFECTS:
- Hard shadow offset increases on hover
- Translate shift on hover for depth effect
- Ben-Day dots overlay for pop art texture
- Active state presses shadow inward

## Animation & Interaction Rules

- Comic Pow!: Hover applies exaggerated scale + tilt: `hover:scale-110 hover:-rotate-3` — like a comic SFX panel bursting out of the frame. Never use `hover:translate-y` alone without `scale` and `rotate`.
- Ben-Day Dynamics: Use dual dot layers. Base black dots: `opacity-10 group-hover:opacity-30`. Secondary red dots offset by half a grid: `opacity-0 group-hover:opacity-20`. Together they simulate the Ben-Day color shift characteristic of Lichtenstein prints.
- Punchy Motion: All transitions `duration-100 ease-out` — rubber-stamp speed, not smooth. Never use `duration-200` or slower for hover/active states.
- Active Snap: `active:scale-95 active:rotate-2 active:translate-x-[4px] active:translate-y-[4px] active:shadow-[2px_2px_0_#000]` — the inward press pushes shadow back toward zero, creating a punchy click feel.
```

---

## Colors

- **Primary**: `#ffdd00`
- **Secondary**: `#ff69b4`
- **Accent**: `#00bfff`, `#000000`, `#ffffff`, `#a486ff`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-black`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[2px_2px_0_#000]`
- Medium: `shadow-[4px_4px_0_#000]`
- Large: `shadow-[6px_6px_0_#000]`
- Hover: `shadow-[6px_6px_0_#000]`

### Interaction
- Transition: `transition-all duration-150`

- Hover Scale: `hover:-translate-x-0.5 hover:-translate-y-0.5`

- Active: `active:scale-95`
- Focus: `shadow-[4px_4px_0_#ff69b4]`

### Typography
- Heading: `font-black uppercase`
- Body: `font-bold`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-7xl lg:text-9xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-4 md:px-8`
- Card: `p-6`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `bg-gradient-to-r`
- `bg-gradient-to-l`
- `bg-gradient-to-b`
- `bg-gradient-to-t`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `text-gray-300`
- `text-gray-200`
- `rounded-full`
- `border`

---

## Components

### Button

波普艺术风格按钮，Comic Pow! 夸张倾斜放大 + Punchy Motion 冲击速度 + Active Snap 回压感

```tsx
<button className="
  px-8 py-3
  bg-[#ffdd00] text-black
  border-[4px] border-black
  rounded-lg
  shadow-[6px_6px_0_#000]
  hover:bg-[#ff69b4]
  hover:shadow-[10px_10px_0_#000]
  hover:-translate-y-1
  hover:scale-110 hover:-rotate-3
  active:scale-95 active:rotate-2
  active:translate-x-[4px] active:translate-y-[4px]
  active:shadow-[2px_2px_0_#000]
  transition-all duration-100 ease-out
  font-black uppercase text-xl tracking-wider
">
  POW!
</button>
```

### Card

波普艺术风格卡片，Ben-Day Dynamics 双层网点变色 + Comic Pow! 卡片整体飞出感

```tsx
<div className="group bg-white border-[4px] border-black rounded-lg p-8 shadow-[8px_8px_0_#000] hover:shadow-[16px_16px_0_#000] hover:-translate-y-2 hover:-translate-x-2 transition-all duration-150 ease-out relative overflow-hidden cursor-pointer">
  {/* Ben-Day dots — base layer deepens on hover */}
  <div className="absolute inset-0 opacity-10 group-hover:opacity-30 transition-opacity duration-150" style={{backgroundImage: 'radial-gradient(circle, #000 2px, transparent 2px)', backgroundSize: '10px 10px'}} />
  {/* Ben-Day dots — red accent layer appears on hover (Ben-Day Dynamics) */}
  <div className="absolute inset-0 opacity-0 group-hover:opacity-20 transition-opacity duration-150" style={{backgroundImage: 'radial-gradient(circle, #ff0000 2px, transparent 2px)', backgroundSize: '10px 10px', backgroundPosition: '5px 5px'}} />
  <div className="relative z-10">
    <div className="inline-block bg-[#00bfff] border-[3px] border-black px-4 py-1 mb-4 font-black text-sm uppercase tracking-wider transform rotate-2 group-hover:-rotate-3 group-hover:scale-110 group-hover:bg-[#ffdd00] transition-all duration-150">
      NEW!
    </div>
    <h4 className="text-black text-4xl font-black uppercase mb-3 transform group-hover:skew-x-[-5deg] transition-transform duration-150">
      Comic Card
    </h4>
    <p className="text-gray-700 font-medium leading-relaxed">
      Bold, colorful pop culture aesthetic with comic book styling.
    </p>
  </div>
</div>
```

### Input

波普艺术风格的输入框

```tsx
<div className="space-y-2">
  <label className="block text-black font-black text-sm uppercase tracking-wider">Your Name</label>
  <div className="relative">
    <input
      type="text"
      className="w-full px-4 py-3 bg-white border-4 border-black rounded-lg text-black font-bold placeholder:text-gray-400 focus:outline-none focus:border-[#ff69b4] focus:shadow-[4px_4px_0_#ff69b4] transition-all duration-150"
      placeholder="Type here..."
    />
  </div>
</div>
```

---

## Component Recipes


### Button

Bold comic-book button with thick black border, flat color fill and hard offset shadow

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Comic-style card with thick border, hard shadow, and optional Ben-Day dot background

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, pink, blue

### Input

Bold input with thick black border and colored focus shadow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, pink

### Halftone Card

Card with halftone dot pattern background and bold pop-art borders

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, red, blue, yellow

### Bold Caption

Large bold caption text container with pop-art styling

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, outline, shadow

### Wow Badge

Comic-style explosion badge with starburst shape

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: wow, pow, bam

---

## Example Prompts


### Pop Art Gallery

Generate a pop art style gallery page

```
Create a gallery page using Pop Art style:
- White background with Ben-Day dot pattern overlay
- Bold cards with thick black borders and hard shadows
- Bright yellow, pink, and blue color blocks
- Comic-style headings with font-black uppercase
- Action word labels (POW, BANG, WOW)
- Hover effects that shift shadow offset
```

### SaaS Landing Page

Generate a SaaS product landing page in Pop Art style

```
Create a SaaS landing page using Pop Art style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Pop Art style

```
Create a portfolio showcase page using Pop Art style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Pop Art Global Styles */
@layer base {
  body {
    @apply bg-white text-black antialiased;
  }

  h1, h2, h3 {
    @apply font-black uppercase tracking-wider;
  }

  ::selection {
    @apply bg-[#ffdd00] text-black;
  }
}

/* Ben-Day dots pattern utility */
.pop-art-dots {
  background-image: radial-gradient(circle, #000 1px, transparent 1px);
  background-size: 8px 8px;
}
/* Pop Art Design Tokens */
:root {
  --pop-art-primary: #ffdd00;
  --pop-art-secondary: #ff69b4;
  --pop-art-accent: #00bfff;
  --pop-art-glow: rgba(255, 221, 0, 0.3);
}

@keyframes pop-art-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes pop-art-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.pop-art-card {
  position: relative;
  overflow: hidden;
}

.pop-art-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(255, 221, 0, 0.05), transparent);
  pointer-events: none;
}

.pop-art-card:hover::before {
  opacity: 1;
}

.pop-art-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 221, 0, 0.08);
}

.pop-art-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.pop-art-animate-in {
  animation: pop-art-fade-in 0.5s ease-out both;
}
```
