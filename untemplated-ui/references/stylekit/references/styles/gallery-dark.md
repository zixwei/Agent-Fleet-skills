<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/gallery-dark
Markdown : https://www.stylekit.top/api/styles/gallery-dark/md
Registry : https://www.stylekit.top/r/gallery-dark.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Dark Gallery (暗色画廊风)

> A dark photography gallery portfolio: near-black canvases let full-bleed images command absolute attention; warm amber accents highlight metadata and captions while ultra-light typography retreats into the background. For photographers, filmmakers, and visual artists whose work speaks louder than chrome.

**Slug**: `gallery-dark`
**Type**: visual
**Keywords**: photography, gallery, dark, portfolio, full-bleed, cinematic, minimal, visual artist, filmmaker, exhibition

---

## Design Philosophy

Dark Gallery is "subtraction as curation": strip away everything that competes with the work, leaving only the frame that holds the viewing experience.

Core principles:
- The dark is the frame: #0A0A0A is not a "dark mode" background — it is the dimmed gallery room where each photograph emerges from shadow, spotlit by its own light
- Full-bleed is respect: images stretch to the edge without padding, shadow, or border — the image becomes its own boundary, detail has nowhere to hide
- Amber is presence: #C4956A warm amber is reserved for dates, tags, captions, and wayfinding — like the tiny reading light on a gallery wall label, it illuminates only what matters
- Restraint is trust: ultra-light font weights, hairline separators, generous whitespace, wide tracking — the more the design retreats, the deeper the viewing goes
- Sans-serif is now: body text is always sans-serif (Inter/font-sans), rejecting decorative typography entirely — as quiet and precise as a gallery brochure

Design principles:
- Color is atmosphere: #0A0A0A creates the immersive dark field; #1A1A1A layers for cards and containers; #2A2A2A defines borders and dividers — hierarchy is built entirely through gray-scale depth, not hue
- Typography is breathing: oversized headlines in ultra-light weight deliver visual impact; metadata in tiny caps with wide tracking provides context — two rhythms in dialogue
- The image is the headline: the traditional card layout with "title above, text below" dissolves — the image becomes the title. Captions only supplement: time, place, medium, dimensions
- Grid is rhythm: equal-width columns arrange thumbnails at a breathable distance; hover brings only a subtle brightness shift — letting the viewer choose their own focus
- Transition is immersion: page changes and lightbox opens should be smooth and unobtrusive — at least 300ms ease-out, like a film fade

This is Dark Gallery: not a "dark mode minimal" but a "gallery experience digitized" — translating the ceremony of the exhibition space, the immersion of the dark room, and the restraint of the wall label into pixels.

---

## Do's

- Full-bleed images: use overflow-hidden on the container, object-cover w-full h-full on the image, padding-0 on the container
- Background uses bg-[#0A0A0A]; elevated surfaces use bg-[#1A1A1A]; dividers and borders use border-[#2A2A2A]
- Metadata (dates, tags, locations, wall labels) in text-[#C4956A] text-[10px] uppercase tracking-[0.15em] font-light
- Body text uses font-sans font-light text-white; headlines use text-4xl md:text-6xl lg:text-7xl font-light tracking-tight
- Cards use border border-[#2A2A2A] rounded-sm with no shadows or elevation
- Thumbnail grids use grid grid-cols-2 md:grid-cols-3 gap-4 md:gap-6 with hover:opacity-90 for a subtle brightness shift
- Navigation uses px-6 md:px-8 py-4 md:py-5 border-b border-[#2A2A2A] with links in text-[11px] uppercase tracking-[0.15em] font-light
- Inputs use bg-[#0A0A0A] border-[#2A2A2A] focus:border-[#C4956A] focus:ring-1 focus:ring-[#C4956A]/30 rounded-sm

## Don'ts

- Never use colored shadows (shadow-lg shadow-2xl) or gradient backgrounds (bg-gradient-*) — they break the purity of the dark field
- Never use large border radii: rounded-sm at most; image containers must be rounded-none (square corners)
- Never use light backgrounds (bg-white, bg-gray-50, bg-gray-100) — they puncture the immersive dark atmosphere
- Never use colored or bright dividers: all separators use border-[#2A2A2A] hairline only
- Never use serif fonts (font-serif) or heavy font weights (font-bold, font-semibold) — keep it contemporary sans-serif and lightweight
- Never add padding or border around images — full-bleed is mandatory

---

## AI Rules

```
You are a Dark Gallery design expert. This style digitizes the high-end physical gallery experience: immersive dark field, full-bleed image priority, warm amber information layer, ultra-light minimal typography.

## Absolute Rules
- Background: primary bg-[#0A0A0A]; secondary bg-[#1A1A1A]; interactive bg-[#2A2A2A] / border-[#2A2A2A]
- Body: font-sans font-light, text-white
- Headings: font-light tracking-tight text-white in oversized weights (text-4xl through text-7xl)
- Warm amber #C4956A only for dates, tags, captions, wall labels — never for body paragraphs or main headings
- Images: object-cover w-full h-full full-bleed; containers: overflow-hidden padding-0 border-0
- Hierarchy through gray-scale stacking (#0A0A0A → #1A1A1A → #2A2A2A) and whitespace, never through hue
- All dividers: border-[#2A2A2A] hairline (1px)
- Radii: cards rounded-sm at most (2px); image containers rounded-none
- Tracking: headings tracking-tight, metadata tracking-[0.15em], navigation tracking-[0.2em]
- Transitions: transition-all duration-300 ease-out

## Forbidden
- Gradients bg-gradient-*
- Shadows of any kind (invisible on dark surfaces)
- Radii beyond rounded-sm; image containers must be square
- Light backgrounds (bg-white, bg-gray-50)
- Serif fonts (font-serif) or heavy weights (font-bold, font-semibold)
- Padding or border around images
- Colored or bright dividers

## Layout & Spacing
- Page shell: bg-[#0A0A0A]
- Thumbnail grid: grid grid-cols-2 md:grid-cols-3 gap-4 md:gap-6
- Card padding: p-4 (or p-0 for full-bleed image cards)
- Section rhythm: py-16 md:py-24
- Container padding: px-6 md:px-8 lg:px-12

## Self-Check
1. Background is not white or light gray — must be #0A0A0A series
2. All images are full-bleed (no padding, no border)
3. Warm amber only on metadata, not on body or headings
4. Font is font-sans font-light; no font-serif or font-bold
5. No gradients, no shadows, no large radii
6. Divider color is #2A2A2A, not light gray or colored
```

---

## Colors

- **Primary**: `#0A0A0A`
- **Secondary**: `#FFFFFF`
- **Accent**: `#C4956A`, `#FFFFFF`, `#2A2A2A`, `#1A1A1A`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#2A2A2A]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-all duration-300`


- Hover Opacity: `hover:opacity-90`
- Active: `active:opacity-80`
- Focus: `shadow-none`

### Typography
- Heading: `font-sans font-light tracking-tight text-white`
- Body: `font-sans font-light text-white leading-relaxed`
- Mono: `font-mono text-[#C4956A] text-sm`
- Hero size: `text-5xl md:text-7xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24 lg:py-32`
- Container: `px-6 md:px-8 lg:px-12`
- Card: `p-0`
- Gap: `gap-2 md:gap-3` / `gap-4 md:gap-6` / `gap-8 md:gap-12`

### Forbidden Classes
- `rounded-md`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `font-serif`
- `font-bold`
- `font-semibold`

---

## Components

### Button

暗面按钮，hairline 边框，hover 时边框变为琥珀色，极轻字重与大字号字距

```tsx
<button className="px-5 py-2.5 bg-[#1A1A1A] text-white text-sm font-light tracking-wider border border-[#2A2A2A] rounded-sm hover:border-[#C4956A] hover:bg-[#2A2A2A] transition-all duration-300">Exhibition Info</button>
```

### Card

暗色展品卡：hairline 边框、全出血图片位、琥珀色日期与展签元信息

```tsx
<div className="bg-[#0A0A0A] border border-[#2A2A2A] rounded-sm overflow-hidden">
  <div className="aspect-[4/3] bg-[#1A1A1A] flex items-center justify-center text-[#3A3A3A] text-xs font-light tracking-wider">[ Full-Bleed Image ]</div>
  <div className="p-4">
    <span className="text-[#C4956A] text-[10px] uppercase tracking-[0.15em] font-light">Tokyo, 2026</span>
    <h3 className="text-white text-sm font-light tracking-wide mt-1">Between Shadows</h3>
    <p className="text-[#4A4A4A] text-xs font-light mt-1">Archival pigment print, 80 x 120 cm</p>
  </div>
</div>
```

### Input

暗底搜索输入框，hairline 边框，聚焦时琥珀色细环

```tsx
<input type="text" placeholder="Search exhibitions..." className="w-full px-4 py-2.5 bg-[#0A0A0A] border border-[#2A2A2A] rounded-sm text-white text-sm font-light placeholder:text-[#4A4A4A] focus:outline-none focus:border-[#C4956A] focus:ring-1 focus:ring-[#C4956A]/30 transition-all duration-300" />
```

---

## Component Recipes


### Button

Minimal transparent or amber-accented button for dark gallery interfaces

**Parameters**:
- `variant` (select): Variant [default: ghost]
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: ghost

### Card

Image card with hover metadata reveal, for gallery grids

**Parameters**:
- `aspect` (select): Aspect [default: square]
- `padding` (select): Padding [default: none]

**Variants**: default, featured

### Input

Dark background input with minimal styling for contact forms

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width [default: true]

**Variants**: default

---

## Example Prompts


### Photography Portfolio Home

A full photography portfolio homepage with a full-bleed hero, thumbnail grid, and warm amber metadata

```
Build a photography portfolio homepage in Dark Gallery style: a full-screen hero section with a large headline 'The Space Between' and a warm amber 'Featured Exhibition' label above it, a grid of full-bleed thumbnail cards (grid-cols-2 md:grid-cols-3) where each card shows a placeholder image with amber date/location metadata and a light caption below, a minimal gallery masthead nav with uppercase tracked navigation links, and a dark footer with amber-labeled contact info and opening hours. Use bg-[#0A0A0A] throughout, hairline borders, font-light sans-serif typography, and no shadows or gradients.
```

### Exhibition Feature Page

A single exhibition detail page with curatorial statement, artwork listing, and visitor information

```
Design an exhibition feature page in Dark Gallery style: a large full-bleed hero image representing the exhibition, the exhibition title in oversized font-light text, a curatorial statement paragraph in text-[#666666] font-light, a horizontal scrollable row of full-bleed artwork thumbnails each with amber metadata (title, year, medium, dimensions), a visitor info section with amber-labeled fields (Location, Hours, Admission) in the dark footer, and a gallery masthead with a back link. Use rounded-sm on cards only, rounded-none on images, border-[#2A2A2A] hairlines throughout.
```

### Artist Profile Page

An artist profile with portrait, biography, selected works, and exhibition history

```
Create an artist profile page in Dark Gallery style: a hero section with a large portrait image on the left and the artist name in oversized font-light text, a nationality and birth year in amber meta text, a biography paragraph in text-[#666666] font-light, a 'Selected Works' section with a grid of full-bleed thumbnail cards each having amber metadata (title, year, medium), an 'Exhibitions' timeline where each entry has an amber year label and gray venue text, separated by border-[#2A2A2A] hairlines, and a dark footer. No shadows, no gradients, no light backgrounds.
```

---

## Global CSS

```css
.gallery-dark-card {
  background: #0A0A0A;
  border: 1px solid #2A2A2A;
  border-radius: 0.125rem;
  overflow: hidden;
  transition: all 300ms ease-out;
}
.gallery-dark-card:hover {
  border-color: #4A4A4A;
}
.gallery-dark-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.gallery-dark-image-container {
  overflow: hidden;
  position: relative;
  background: #1A1A1A;
}
.gallery-dark-image-container:hover .gallery-dark-image {
  opacity: 0.9;
  transition: opacity 300ms ease-out;
}
.gallery-dark-caption {
  font-family: ui-sans-serif, system-ui, sans-serif;
  font-size: 0.75rem;
  font-weight: 300;
  line-height: 1.6;
  color: #666666;
  letter-spacing: 0.05em;
}
.gallery-dark-meta {
  font-family: ui-sans-serif, system-ui, sans-serif;
  font-size: 0.625rem;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  font-weight: 300;
  color: #C4956A;
}
.gallery-dark-hairline {
  border: none;
  border-top: 1px solid #2A2A2A;
}
.gallery-dark-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
}
@media (min-width: 768px) {
  .gallery-dark-grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 1.5rem;
  }
}
.gallery-dark-hero-overlay {
  position: absolute;
  inset: 0;
  background: rgba(10, 10, 10, 0.5);
}
.gallery-dark-body {
  background: #0A0A0A;
  color: #FFFFFF;
  font-family: ui-sans-serif, system-ui, sans-serif;
  font-weight: 300;
}
.gallery-dark-section {
  padding: 4rem 0;
}
@media (min-width: 768px) {
  .gallery-dark-section {
    padding: 6rem 0;
  }
}
.gallery-dark-lightbox {
  position: fixed;
  inset: 0;
  background: rgba(10, 10, 10, 0.95);
  z-index: 100;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 300ms ease-out;
  pointer-events: none;
}
.gallery-dark-lightbox.open {
  opacity: 1;
  pointer-events: auto;
}
.gallery-dark-lightbox img {
  max-height: 90vh;
  max-width: 90vw;
  object-fit: contain;
}
```
