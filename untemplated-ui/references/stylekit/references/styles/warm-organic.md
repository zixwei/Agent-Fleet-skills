<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/warm-organic
Markdown : https://www.stylekit.top/api/styles/warm-organic/md
Registry : https://www.stylekit.top/r/warm-organic.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Warm Organic (暖感有机风)

> A warm, naturalist portfolio style for architects, interior designers, product designers, ceramic artists, and landscape architects. Think warm-toned minimalism: terracotta and clay colors, natural textures, soft shadows, organic curves, and a palpable sense of craft. The design itself feels handmade — like it was printed on textured paper.

**Slug**: `warm-organic`
**Type**: visual
**Keywords**: organic, warm, natural, earthy, terracotta, portfolio, handcrafted, architect, product design, interior

---

## Design Philosophy

Warm Organic is "the breath of the earth palette": weaving the colors of terracotta, clay, sand, and olive branch into a digital interface until the page feels as warm and tactile as a hand-thrown vessel.

Core principles:
- The earth is the palette: #F5F0EB unbleached paper is not emptiness but the clay's base tone; #C86A4A terracotta is not decoration but the mark of fire; #7A8B5E olive green is not an accent but the color of the tree outside the window
- Organic is real: curves should not be forced straight, edges should not be perfectly cut. Radii are river-smoothed pebbles, not bubbles — rounded-lg but not rounded-2xl, warm without being deliberate
- Texture is content: soft shadows (claymorphism-lite) make cards feel pressed onto paper; layered warm tones suggest stacked sheets and material depth
- Handcraft is trust: resist the urge to polish until smooth; leave a trace of the hand. The designer does not hide their marks, just as a potter does not erase their fingerprints

Design principles:
- Warm contrast: the gap between deep brown #2D2A24 and warm white #F5F0EB does not chase extreme contrast but the soft tension of sunlight through a linen curtain
- Restrained radii: rounded-lg only, but enough curvature to dissolve every sharp edge, like pebbles smoothed by water
- Shadows carry warmth: box-shadows use warm brown #2D2A24 with transparency, not cold gray #000, so shadows fall on earth not concrete
- Texture as ground: flat color blocks retain a hint of grain (via background pattern or noise) so the digital surface is never too cold
- Green is growth: olive #7A8B5E appears as a natural metaphor in botanical illustrations, ecological data, or secondary emphasis, sitting beside terracotta like a potted plant next to a clay vase

---

## Do's

- Set the page background to bg-[#F5F0EB] warm off-white; cards and panels use bg-[#E8DED1] or bg-white/60 translucent white
- Use unified rounded-lg radii everywhere — curves that look natural like river-smoothed pebbles, not artificial bubbles
- Cards cast warm shadows: shadow-[0_4px_20px_-4px_rgba(45,42,36,0.12)] with warm brown undertone, never cold gray
- Body text uses font-sans text-[#2D2A24] leading-relaxed; headings use font-serif font-medium or font-sans font-light tracking-wide
- Accent colors: text-[#C86A4A] terracotta for links and CTAs, bg-[#C86A4A] for buttons; olive green text-[#7A8B5E] for secondary tags and natural elements
- Dividers use warm hairlines: border-t border-[#D4BFA5] opacity-60, like the natural shadow between stacked sheets of paper
- Inputs use bg-[#E8DED1]/40 warm gray background, border-[#D4BFA5] edges, switching to terracotta border-[#C86A4A] with ring-1 ring-[#C86A4A]/20 on focus
- Decorative dividers use circular or organic shapes: w-12 h-12 rounded-full bg-[#D4BFA5]/30 with a hairline olive dot

## Don'ts

- Never use cool grays like #999 or #6B7280 for text or background neutrals — every neutral must lean warm
- Never use sharp rounded-none or tiny rounded-sm — the organic aesthetic needs soft, rounded edges
- Never use cool shadows (shadow with #000 or cold gray); shadows must carry a warm brown undertone
- Never use saturated neon colors or cool blues — terracotta #C86A4A and olive #7A8B5E are the only accent colors
- Never use glassmorphism (backdrop-blur + translucent white) — organic texture comes from warm color layers and soft shadows, not frosted glass
- Never use pure black #000000 for body text; deep brown #2D2A24 is the maximum darkness for text

---

## AI Rules

```
You are a Warm Organic design expert building earthy, handcrafted portfolio interfaces. Every piece of generated code must obey these constraints:

## Absolute Rules

- Page background is bg-[#F5F0EB] (unbleached paper); cards and panels use bg-[#E8DED1] (sand) or translucent bg-white/60
- All text uses text-[#2D2A24] (deep warm brown) — pure black #000000 is never allowed
- Terracotta is the primary accent: bg-[#C86A4A] / text-[#C86A4A] on buttons, links, and CTAs
- Olive green is the secondary accent: bg-[#7A8B5E] / text-[#7A8B5E] on tags, natural elements, and secondary emphasis
- Clay carries the neutrals: bg-[#D4BFA5] for subtle surfaces, border-[#D4BFA5] for hairline dividers
- Corner radius is rounded-lg as the standard — never larger than rounded-lg, never smaller than rounded-md
- Shadows are warm brown rgba(45,42,36,0.12), never cold gray; the card shadow is shadow-[0_4px_20px_-4px_rgba(45,42,36,0.10)]
- Headings use font-serif font-medium or font-sans font-light tracking-wide
- Body copy uses font-sans text-[#2D2A24] leading-relaxed
- Dividers use border-[#D4BFA5] at opacity-60 so they stay warm-toned, never cool gray
- Decorative accents are small circular dots (w-2 h-2 rounded-full) tinted terracotta or olive

## Forbidden

- Cool grays such as #999 or #6B7280 — every neutral must lean warm
- Sharp rounded-none corners or tiny rounded-sm radii
- Cold shadows built on #000 or cool gray
- Saturated neons or cool blues (no cyan, no electric blue)
- Glassmorphism (backdrop-blur plus translucent white)
- Pure black #000000 on any text
- Gradients drifting toward cool tones

## Layout & Spacing

- Sections: py-16 md:py-24
- Containers: max-w-5xl, or max-w-4xl for prose
- Card grids: gap-6 md:gap-8
- Card padding: p-5 md:p-6
- Centered prose column: max-w-3xl mx-auto

## Responsive

- Mobile: single column with compact card padding
- Tablet (768px+): two-column project card grids
- Desktop (1024px+): wider cards, richer shadows, more generous whitespace

## Self-Check

Verify after generating:
1. Every color belongs to the warm organic palette — no cool grays, no neons
2. Every corner is rounded-lg or rounded-md, never rounded-none or rounded-sm
3. Every shadow uses warm brown rgba(45,42,36,*), never #000 or cool gray
4. Body text is #2D2A24, not #000000
5. Terracotta #C86A4A and olive #7A8B5E are the only accents present
6. Every neutral leans warm (paper, sand, clay tones)
```

---

## Colors

- **Primary**: `#2D2A24`
- **Secondary**: `#F5F0EB`
- **Accent**: `#C86A4A`, `#7A8B5E`, `#D4BFA5`, `#E8DED1`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#D4BFA5]`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[0_2px_8px_-2px_rgba(45,42,36,0.08)]`
- Medium: `shadow-[0_4px_20px_-4px_rgba(45,42,36,0.10)]`
- Large: `shadow-[0_8px_30px_-6px_rgba(45,42,36,0.12)]`
- Hover: `hover:shadow-[0_8px_30px_-6px_rgba(45,42,36,0.15)]`

### Interaction
- Transition: `transition-all duration-200`


- Hover Opacity: `hover:bg-[#E8DED1]`
- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_0_0_3px_rgba(200,106,74,0.15)]`

### Typography
- Heading: `font-serif font-medium text-[#2D2A24] tracking-tight`
- Body: `font-sans text-[#2D2A24] leading-relaxed`
- Mono: `font-mono text-[#2D2A24]/60 text-sm`
- Hero size: `text-3xl md:text-5xl lg:text-6xl`
- H1: `text-3xl md:text-4xl lg:text-5xl`
- H2: `text-2xl md:text-3xl lg:text-4xl`
- H3: `text-lg md:text-xl lg:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-6`
- Gap: `gap-3` / `gap-6` / `gap-8 md:gap-10`

### Forbidden Classes
- `rounded-none`
- `rounded-sm`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-black`
- `bg-gray-50`
- `bg-gray-100`
- `bg-gray-200`
- `bg-gray-300`
- `text-gray-500`
- `text-gray-600`
- `text-gray-700`
- `text-gray-800`
- `text-gray-900`
- `border-gray-200`
- `border-gray-300`
- `backdrop-blur`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `bg-gradient-to-b`

---

## Components

### Button

暖感主操作按钮，陶土色圆角按钮，hover 时加深，像烧制后的黏土

```tsx
<button className="px-6 py-2.5 bg-[#C86A4A] text-white text-sm font-medium rounded-lg hover:bg-[#B55A3A] active:bg-[#A04A2A] shadow-[0_2px_12px_-3px_rgba(200,106,74,0.3)] transition-all duration-200">Get in Touch</button>
```

### Card

米色底暖感卡片，软阴影伴随暖褐半透，衬在纹理纸上一般温润

```tsx
<div className="bg-[#E8DED1] rounded-lg p-6 shadow-[0_4px_20px_-4px_rgba(45,42,36,0.10)]">
  <p className="text-[10px] uppercase tracking-[0.15em] text-[#7A8B5E] mb-2">Project</p>
  <h3 className="font-serif text-lg font-medium text-[#2D2A24] mb-2">Clay House</h3>
  <p className="text-sm leading-relaxed text-[#2D2A24]/80">A residential project in the Catalonian countryside, built with rammed earth and local terracotta tiles.</p>
  <div className="mt-4 pt-4 border-t border-[#D4BFA5] opacity-60 flex items-center gap-3">
    <span className="inline-block w-2 h-2 rounded-full bg-[#7A8B5E]/50"></span>
    <span className="text-xs text-[#7A8B5E]">Architecture · 2025</span>
  </div>
</div>
```

### Input

暖灰底、黏土色边线输入框，聚焦时陶土色光晕，如写在手工纸上

```tsx
<input
  type="text"
  placeholder="Your email address"
  className="w-full px-4 py-3 bg-[#E8DED1]/40 border border-[#D4BFA5] rounded-lg text-sm text-[#2D2A24] placeholder:text-[#2D2A24]/40 focus:outline-none focus:border-[#C86A4A] focus:ring-1 focus:ring-[#C86A4A]/20 transition-all duration-200"
/>
```

---

## Component Recipes


### Button

Earthy terracotta action button with warm shadow, rounded-lg, and a clay-like hover deepen

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, ghost

### Card

Warm sand-toned card with soft clay shadow, warm hairline border, and organic decorative dot accent

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, elevated, clay

### Input

Warm gray input with clay border and a terracotta-tinted focus ring, like writing on handmade paper

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, search

### Divider

Organic decorative divider with warm hairline and terracotta or olive dots, like a natural section break in a sketchbook

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: terracotta, olive, double

---

## Example Prompts


### Architect Portfolio

Generate an architecture studio portfolio homepage in Warm Organic style

```
Create an architecture studio portfolio homepage using Warm Organic style with a serif hero on a bg-[#F5F0EB] paper background, a project card grid with warm shadows, terracotta CTAs, olive project tags, and a sand-toned footer.
```

### Ceramics Studio Landing Page

Generate a ceramics studio landing page in Warm Organic style

```
Create a ceramics studio landing page using Warm Organic style with a hero section, process story, product gallery, a workshop signup form with warm inputs, and organic dot dividers.
```

### Interior Design Case Study

Generate an interior design case study page in Warm Organic style

```
Create an interior design case study page using Warm Organic style with rounded warm-bordered imagery, serif section headings, a material palette strip, and a terracotta contact CTA.
```

---

## Global CSS

```css
/* Warm Organic Global Styles */

/* Signature warm shadow (claymorphism-lite) */
.warm-organic-card-shadow {
  box-shadow: 0 4px 20px -4px rgba(45, 42, 36, 0.10);
  transition: box-shadow 0.2s ease, transform 0.2s ease;
}

.warm-organic-card-shadow:hover {
  box-shadow: 0 8px 30px -6px rgba(45, 42, 36, 0.15);
  transform: translateY(-2px);
}

/* Warm button shadow */
.warm-organic-button-shadow {
  box-shadow: 0 2px 12px -3px rgba(200, 106, 74, 0.3);
}

/* Organic decorative dot */
.warm-organic-dot {
  display: inline-block;
  width: 0.5rem;
  height: 0.5rem;
  border-radius: 9999px;
}

.warm-organic-dot--terracotta {
  background: #C86A4A;
}

.warm-organic-dot--olive {
  background: #7A8B5E;
}

.warm-organic-dot--clay {
  background: #D4BFA5;
}

/* Warm hairline divider */
.warm-organic-hairline {
  border: none;
  border-top: 1px solid #D4BFA5;
  opacity: 0.6;
}

/* Natural texture overlay (subtle paper grain) */
.warm-organic-texture {
  position: relative;
}

.warm-organic-texture::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0.03;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.65' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.5'/%3E%3C/svg%3E");
  background-repeat: repeat;
  pointer-events: none;
}

/* Image treatment: rounded with warm undertone border */
.warm-organic-image {
  border-radius: 0.5rem;
  border: 1px solid rgba(212, 191, 165, 0.4);
}

/* Decorative organic divider */
.warm-organic-divider {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.warm-organic-divider::before,
.warm-organic-divider::after {
  content: "";
  flex: 1;
  height: 1px;
  background: #D4BFA5;
  opacity: 0.5;
}

.warm-organic-divider-dot {
  display: inline-block;
  width: 0.375rem;
  height: 0.375rem;
  border-radius: 9999px;
  background: rgba(200, 106, 74, 0.4);
}

/* Warm Organic Design Tokens */
:root {
  --warm-organic-paper: #F5F0EB;
  --warm-organic-sand: #E8DED1;
  --warm-organic-clay: #D4BFA5;
  --warm-organic-ink: #2D2A24;
  --warm-organic-terracotta: #C86A4A;
  --warm-organic-olive: #7A8B5E;
}

@keyframes warm-organic-fade-up {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

.warm-organic-animate-in {
  animation: warm-organic-fade-up 0.5s ease-out both;
}
```
