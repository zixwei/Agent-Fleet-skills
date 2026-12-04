<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/neon-tokyo
Markdown : https://www.stylekit.top/api/styles/neon-tokyo/md
Registry : https://www.stylekit.top/r/neon-tokyo.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Neon Tokyo (霓虹东京)

> Tokyo Kabukicho neon nightscape style with rain-slicked street reflections, layered neon signage, and cyberpunk urban night vibes. Unlike cyberpunk-neon's sci-fi feel, this leans toward authentic urban nightscapes.

**Slug**: `neon-tokyo`
**Type**: visual
**Keywords**: neon Tokyo, Tokyo nightscape, Kabukicho, Shinjuku, neon signs, city night, rain reflections, urban neon, cyberpunk city, dark theme, japanese nightlife

---

## Design Philosophy

Neon Tokyo draws inspiration from the neon nightscapes of Tokyo's Kabukicho, Shinjuku, and Shibuya. Unlike Cyberpunk Neon's sci-fi futurism, this style is closer to authentic urban nightscapes -- rain-soaked streets reflecting layered neon signs, warm and cool colors intertwining on wet asphalt.

Core concepts:
- Urban nightscape: A near-black deep blue-gray base simulating Tokyo's late-night city skyline
- Neon signage: Multi-color neon lights layered together, with pink, cyan, orange, and purple flickering in alternation
- Wet reflections: Elements carry a subtle reflective quality, like neon reflections on rain-slicked streets
- Layered depth: Bright foreground and dark background, simulating the visual depth of city alleyways

The key difference from Cyberpunk Neon: Neon Tokyo is warmer, more organic, and closer to real photography aesthetics. It does not pursue cold technological vibes but instead captures the lonely romance of a late-night wanderer in a neon jungle.

Suitable for: nightlife apps, music streaming, streetwear brands, urban photography portfolios, Japanese izakaya menus.

---

## Do's

- Use deep night blue-black background bg-[#0a0a1a] or bg-gradient-to-b from-[#0a0a1a] to-[#12041e]
- Neon pink text text-[#ff1493] with glow [text-shadow:0_0_10px_rgba(255,20,147,0.6)]
- Alternate multi-color neon borders border-[#ff1493], border-[#00f0ff], border-[#ff6b00]
- Enhance neon glow on hover hover:shadow-[0_0_30px_rgba(255,20,147,0.5)]
- Use sans-serif bold fonts paired with Japanese kana decorative elements
- Add semi-transparent card backgrounds bg-[#0a0a1a]/80 backdrop-blur-md to simulate glass reflections
- Gradient text effect bg-gradient-to-r from-[#ff1493] to-[#00f0ff] bg-clip-text text-transparent
- Use multi-layered box-shadow to simulate neon tube glow diffusion

## Don'ts

- Do not use white or light backgrounds
- Do not use low-saturation, dull colors
- Do not use regular shadows shadow-md (must be colored glow shadows)
- Do not use soft gradients (such as soft pink, pale blue)
- Do not use serif fonts (except as Japanese decorative elements)
- Do not use overly neat, corporate layouts
- Do not use single-color neon (must be multi-color interweaving)

---

## AI Rules

```
STYLE: Neon Tokyo
TYPE: Urban nightscape interface

MUST USE:
- Dark night sky background: bg-[#0a0a1a]
- Multi-color neon glows (not single-color)
- Primary pink: text-[#ff1493], border-[#ff1493]
- Cyan accent: text-[#00f0ff]
- Warm neon: text-[#ff6b00]
- Purple neon: text-[#bc13fe]
- Glow shadows with color: shadow-[0_0_20px_rgba(255,20,147,0.5)]
- backdrop-blur for glass/reflection effect
- font-bold uppercase tracking-wider for labels
- rounded-sm for subtle edge softness

MUST AVOID:
- Light/white backgrounds
- Low saturation or muted colors
- Regular shadows (shadow-md)
- Serif fonts (except for Japanese decorative text)
- Single-color neon palettes
- Corporate or overly clean layouts

COLOR RULES:
- Neon Pink: #ff1493 (primary)
- Night Sky: #0a0a1a (background)
- Cyan Neon: #00f0ff
- Warm Neon: #ff6b00
- Purple Neon: #bc13fe

DIFFERENCE FROM CYBERPUNK-NEON:
- Warmer, more organic feel
- Multi-color neon mixing (not cyan-dominant)
- Street photography aesthetic, not sci-fi
- Wet reflections, not scan lines

## Animation & Interaction Rules

- Rain-Slicked Reflections: Bottom reflection gradients should intensify on hover with higher opacity and mixed-color refraction.
- Signboard Flicker: Primary neon headings can use subtle irregular flicker to mimic aging street signage.
- Bleeding Glows: Hover state should expand pink/cyan/orange glow layers simultaneously so light bleeds at the edges.
- Damp Atmosphere: Transitions stay smooth (duration-300 to 500) to preserve wet-night ambience rather than sharp arcade motion.
```

---

## Colors

- **Primary**: `#ff1493`
- **Secondary**: `#0a0a1a`
- **Accent**: `#00f0ff`, `#ff6b00`, `#bc13fe`, `#97b6ff`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#ff1493]/30`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-[0_0_10px_rgba(255,20,147,0.2)]`
- Medium: `shadow-[0_0_15px_rgba(255,20,147,0.3)]`
- Large: `shadow-[0_0_25px_rgba(255,20,147,0.4)]`
- Hover: `hover:shadow-[0_0_30px_rgba(255,20,147,0.5)]`

### Interaction
- Transition: `transition-all duration-300`

- Hover Scale: `hover:shadow-[0_0_30px_rgba(255,20,147,0.5)]`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_20px_rgba(255,20,147,0.4)]`

### Typography
- Heading: `font-bold`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-4 md:px-8`
- Card: `p-6`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `text-gray-900`
- `rounded-2xl`
- `rounded-3xl`

---

## Components

### Button

霓虹东京风格的发光按钮

```tsx
<button className="
  group relative
  px-6 py-3
  bg-[#0a0a1a]/80 backdrop-blur-md
  border-2 border-[#ff1493]
  text-[#ff1493] font-bold uppercase tracking-wider
  shadow-[0_0_15px_rgba(255,20,147,0.4),0_0_20px_rgba(0,240,255,0.15),inset_0_0_12px_rgba(255,20,147,0.08)]
  hover:text-white hover:border-[#00f0ff] hover:bg-[#ff1493]/10
  hover:shadow-[0_0_28px_rgba(255,20,147,0.7),0_0_36px_rgba(0,240,255,0.45),0_0_44px_rgba(255,107,0,0.3)]
  active:bg-[#ff1493]/20
  transition-all duration-500
  rounded-sm
">
  Enter
</button>
```

### Card

霓虹东京风格的街景卡片

```tsx
<div className="group relative overflow-hidden bg-[#0a0a1a]/80 backdrop-blur-md border border-[#ff1493]/30 rounded-sm p-6 shadow-[0_0_15px_rgba(255,20,147,0.15)] hover:border-[#ff1493]/60 hover:shadow-[0_0_28px_rgba(255,20,147,0.35),0_0_44px_rgba(0,240,255,0.18)] transition-all duration-500">
  <div className="absolute inset-x-0 bottom-0 h-1/2 bg-gradient-to-t from-[#ff1493]/10 via-[#00f0ff]/0 to-transparent pointer-events-none transition-all duration-500 group-hover:from-[#ff1493]/30 group-hover:via-[#00f0ff]/15" />
  <div className="absolute inset-x-0 bottom-0 h-1/3 bg-gradient-to-t from-[#ff6b00]/10 to-transparent pointer-events-none opacity-60 transition-opacity duration-500 group-hover:opacity-100" />

  <div className="relative">
    <div className="flex items-center justify-between mb-4">
      <span className="text-[#00f0ff] text-xs font-bold uppercase tracking-widest transition-colors duration-300 group-hover:text-white">Kabukicho</span>
      <div className="flex gap-1">
        <div className="w-1.5 h-1.5 bg-[#ff1493] shadow-[0_0_6px_rgba(255,20,147,0.8)] transition-all duration-300 group-hover:scale-150 group-hover:shadow-[0_0_14px_rgba(255,20,147,1)]" />
        <div className="w-1.5 h-1.5 bg-[#00f0ff] shadow-[0_0_6px_rgba(0,240,255,0.8)] transition-all duration-300 delay-75 group-hover:scale-150 group-hover:shadow-[0_0_14px_rgba(0,240,255,1)]" />
        <div className="w-1.5 h-1.5 bg-[#ff6b00] shadow-[0_0_6px_rgba(255,107,0,0.8)] transition-all duration-300 delay-150 group-hover:scale-150 group-hover:shadow-[0_0_14px_rgba(255,107,0,1)]" />
      </div>
    </div>
    <h3 className="text-white text-xl font-bold mb-3 animate-[neon-flicker_3s_linear_infinite] transition-all duration-300 group-hover:[text-shadow:0_0_16px_rgba(255,20,147,0.8),0_0_28px_rgba(0,240,255,0.35)]">
      Midnight Alley
    </h3>
    <p className="text-gray-400 leading-relaxed text-sm transition-colors duration-300 group-hover:text-gray-200">
      Neon signs flicker above rain-slicked streets, casting liquid color across the pavement.
    </p>
  </div>
</div>
```

### Input

霓虹东京风格的输入框

```tsx
<div className="space-y-2">
  <label className="block text-[#00f0ff] text-xs font-bold uppercase tracking-widest">Location</label>
  <div className="relative">
    <input
      type="text"
      className="w-full px-4 py-3 bg-[#0a0a1a]/80 backdrop-blur-sm border border-[#ff1493]/30 rounded-sm text-white placeholder-gray-600 focus:outline-none focus:border-[#ff1493] focus:shadow-[0_0_15px_rgba(255,20,147,0.3)] transition-all duration-300"
      placeholder="Search the neon streets..."
    />
    <div className="absolute right-3 top-1/2 -translate-y-1/2 w-2 h-2 bg-[#ff1493] shadow-[0_0_8px_rgba(255,20,147,0.8)] animate-pulse" />
  </div>
</div>
```

---

## Component Recipes


### Button

Cyberpunk neon button with hot pink glow and sharp edges

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, orange

### Card

Dark cyberpunk panel with neon border accents and sharp corners

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, cyan

### Input

Dark neon input with glowing cyan focus and monospace font

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default, orange

---

## Example Prompts


### Night Restaurant Menu

Neon Tokyo late-night dining interface

```
Create a late-night restaurant menu using Neon Tokyo style:
- Dark background with neon sign decorations
- Menu items with warm orange and pink neon accents
- Category tabs with multi-color neon borders
- Hero section with flickering neon sign effect
- Wet street reflection aesthetic at the bottom
- Japanese text decorations for atmosphere
```

### SaaS Landing Page

Generate a SaaS product landing page in Neon Tokyo style

```
Create a SaaS landing page using Neon Tokyo style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Neon Tokyo style

```
Create a portfolio showcase page using Neon Tokyo style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Neon Tokyo Global Styles */
@layer base {
  body {
    @apply bg-[#0a0a1a] text-white antialiased;
  }

  h1, h2, h3 {
    text-shadow: 0 0 15px rgba(255, 20, 147, 0.4);
  }

  ::selection {
    @apply bg-[#ff1493] text-white;
  }
}

/* Wet street reflection */
.neon-tokyo-reflect {
  position: relative;
}
.neon-tokyo-reflect::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(
    to bottom,
    transparent 60%,
    rgba(255, 20, 147, 0.03) 80%,
    rgba(0, 240, 255, 0.03) 100%
  );
  pointer-events: none;
}

@keyframes neon-flicker {
  0%, 95%, 100% { opacity: 1; }
  96% { opacity: 0.6; }
  97% { opacity: 1; }
  98% { opacity: 0.8; }
}
/* Neon Tokyo Design Tokens */
:root {
  --neon-tokyo-primary: #ff1493;
  --neon-tokyo-secondary: #0a0a1a;
  --neon-tokyo-accent: #00f0ff;
  --neon-tokyo-glow: rgba(255, 20, 147, 0.3);
}

.neon-tokyo-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 20, 147, 0.08);
}

.neon-tokyo-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.neon-tokyo-animate-in {
  animation: neon-tokyo-fade-in 0.5s ease-out both;
}

.neon-tokyo-hover-lift { transition: transform 0.3s ease; }

.neon-tokyo-hover-lift:hover { transform: translateY(-2px); }

.neon-tokyo-focus { outline: 2px solid var(--neon-tokyo-primary, currentColor); outline-offset: 2px; }
```
