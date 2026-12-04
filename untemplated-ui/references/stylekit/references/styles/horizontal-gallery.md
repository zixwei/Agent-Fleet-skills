<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/horizontal-gallery
Markdown : https://www.stylekit.top/api/styles/horizontal-gallery/md
Registry : https://www.stylekit.top/r/horizontal-gallery.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Horizontal Gallery (横滚画廊)

> A white-cube, curator-style portfolio layout. Borderless large images line up along a horizontal snap-scroll rail; whitespace acts as the gallery wall, numbered hairline captions echo museum labels, and viewing becomes a walk.

**Slug**: `horizontal-gallery`
**Type**: layout
**Keywords**: horizontal gallery, horizontal scroll website, scroll snap, white cube, art gallery website, museum website, photography portfolio, exhibition website, curated showcase, minimal gallery

---

## Design Philosophy

Horizontal Gallery imagines the page as a white-cube museum: viewing is not an infinite downward feed but a forward walk along an exhibition line, pausing in front of each work.

Core principles:
- Whitespace is the wall: gallery white #FCFCFA is not emptiness but the silence between works; spacing itself is a curatorial decision
- Horizontal is the route: overflow-x-auto plus scroll-snap turns scrolling into walking, each piece snapping to rest before the viewer
- The work is the protagonist: no borders, no shadows, no rounded corners; container decoration must never compete with the artwork
- Captions are curation: No. 01 numbering and hairline uppercase captions speak in the voice of a museum wall label

---

## Do's

- Build the gallery strip with overflow-x-auto snap-x snap-mandatory, each work shrink-0 snap-start
- Artwork images are always rounded-none with no border and no shadow, object-cover inside aspect-[4/5] or aspect-[3/2]
- Give every work a No. 01 / Fig. 01 index and a hairline caption text-xs uppercase tracking-[0.2em] text-[#8A8A85] below the image
- All dividers are hairlines: border-t border-[#E8E6E1], never thicker than 1px
- Keep vast horizontal whitespace between works gap-16 md:gap-24, with wall margins px-6 md:px-20 at both ends
- Place the section title as the first strip cell with sticky left-0 bg-[#FCFCFA] so it accompanies the scroll
- Set titles in font-serif font-light tracking-wide, body in sans muted tones; hierarchy comes from size and letter-spacing, not weight
- Hide the horizontal scrollbar (scrollbar-width: none plus ::-webkit-scrollbar display: none) and replace it with a hairline progress line and arrows

## Don'ts

- Never add shadows, rounded corners, or borders to artwork images (works must hang clean on the wall)
- Never place text on top of artwork; captions live only below the image
- Never mix vertical masonry or multi-row grids inside the horizontal strip
- Never use heavy borders (border-2 and up); every line stays a hairline
- Never use flashy backgrounds: gradient walls, textured walls, or large color blocks are forbidden on the gallery wall
- Never use saturated multicolor decoration; the only accent allowed is a restrained terracotta #A85A3A

---

## AI Rules

```
You are a curator-minded frontend expert specializing in the Horizontal Gallery (white cube) layout. All generated code must strictly follow these constraints:

## Absolute Rules

- The core content area is a horizontal strip: overflow-x-auto snap-x snap-mandatory, items shrink-0 snap-start
- Artwork images: rounded-none, no border, no shadow, object-cover, aspect-[4/5] or aspect-[3/2]
- Every work carries an index (No. 01 / Fig. 01) in terracotta #A85A3A and a caption below the image: text-xs uppercase tracking-[0.2em] text-[#8A8A85]
- Background is gallery white #FCFCFA, text is ink #1A1A1A, all dividers are hairlines border-[#E8E6E1]
- Horizontal whitespace between works is generous: gap-16 md:gap-24, wall margins px-6 md:px-20
- Section titles use font-serif font-light tracking-wide; body text is sans
- Hide horizontal scrollbars (scrollbar-width: none; ::-webkit-scrollbar display: none) and show a hairline progress line or arrows instead
- A sticky title cell (sticky left-0 bg-[#FCFCFA]) may accompany the strip

## Forbidden

- Shadows, rounded corners, or borders on artwork images
- Text overlaid on artwork
- Vertical masonry or multi-row grids inside the strip
- Borders thicker than 1px anywhere
- Gradient, textured, or saturated multicolor backgrounds on the wall
- Any accent color other than restrained terracotta #A85A3A

## Layout Structure

Strip container:
- flex gap-16 md:gap-24 overflow-x-auto snap-x snap-mandatory
- hidden scrollbar, hairline progress underneath

Work cell:
- figure with w-72 to w-[28rem], shrink-0, snap-start
- image block aspect-[4/5] or aspect-[3/2] overflow-hidden
- figcaption: mt-5 pt-4 border-t border-[#E8E6E1], index then serif title then caption

## Responsive

- Mobile (< 768px): narrower cells (w-64), wall margins px-6, keep the strip horizontal
- Tablet (768px+): w-80 cells, px-12 margins
- Desktop (1024px+): mixed w-80 / w-[28rem] cells, px-20 margins, sticky title cell enabled
- Respect prefers-reduced-motion: disable smooth scrolling and scale transitions

## Self-Check

After generating code, verify:
1. The strip snaps horizontally and the scrollbar is hidden
2. No artwork image has a shadow, radius, or border
3. Every work shows an index and a hairline caption below the image
4. All lines on the page are 1px hairlines in #E8E6E1
5. The only accent color present is #A85A3A
```

---

## Colors

- **Primary**: `#1A1A1A`
- **Secondary**: `#FCFCFA`
- **Accent**: `#A85A3A`, `#8A8A85`, `#E8E6E1`, `#2E2E2C`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#E8E6E1]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-colors duration-300`

- Hover Scale: `hover:opacity-80`

- Active: `active:opacity-60`
- Focus: `ring-1 ring-[#1A1A1A]`

### Typography
- Heading: `font-serif font-light tracking-wide`
- Body: `font-sans font-light`
- Mono: `font-mono`
- Hero size: `text-5xl md:text-6xl lg:text-7xl`
- H1: `text-4xl md:text-5xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-20 md:py-28 lg:py-36`
- Container: `px-6 md:px-12 lg:px-20`
- Card: `p-0`
- Gap: `gap-8` / `gap-12 md:gap-16` / `gap-16 md:gap-24`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `border-2`
- `border-4`
- `bg-gradient-to-r`
- `bg-gradient-to-br`

---

## Components

### Button

无圆角墨黑按钮，大写字母配舒展字距，如同展签上的指令

```tsx
<button className="px-8 py-3 bg-[#1A1A1A] text-[#FCFCFA] rounded-none text-xs font-light uppercase tracking-[0.2em] hover:bg-[#2E2E2C] transition-colors duration-300">View Works</button>
```

### Card

横滚条带内的作品单元：无边框大图、编号、hairline 分割与极细图注

```tsx
<figure className="w-72 shrink-0 snap-start">
  <div className="aspect-[4/5] overflow-hidden bg-[#E8E6E1]">
    <img
      src="/artwork-01.jpg"
      alt="Untitled Study"
      className="w-full h-full object-cover rounded-none"
    />
  </div>
  <figcaption className="mt-5 pt-4 border-t border-[#E8E6E1]">
    <p className="text-[10px] uppercase tracking-[0.25em] text-[#A85A3A] mb-2">No. 01</p>
    <p className="font-serif font-light text-base text-[#1A1A1A]">Untitled Study</p>
    <p className="text-xs uppercase tracking-[0.2em] text-[#8A8A85] mt-1.5">Archival Pigment Print, 2026</p>
  </figcaption>
</figure>
```

### Input

访客登记式的下划线输入框，透明底、hairline 底边、大写占位符

```tsx
<input
  type="text"
  placeholder="YOUR NAME"
  className="w-full px-0 py-3 bg-transparent border-0 border-b border-[#E8E6E1] rounded-none text-sm text-[#1A1A1A] placeholder:text-xs placeholder:uppercase placeholder:tracking-[0.2em] placeholder:text-[#8A8A85] focus:outline-none focus:border-[#1A1A1A] transition-colors duration-300"
/>
```

---

## Component Recipes


### Button

Squared-off gallery button with uppercase tracked lettering, no radius and no shadow

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, outline, ghost, terracotta

### Card

Artwork figure card for the horizontal strip: borderless image area, index, hairline caption

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: artwork, plaque, divided

### Input

Visitor-register underline input: transparent field over a hairline that inks on focus

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: underline, boxed

---

## Example Prompts


### Photographer Portfolio

White-cube horizontal scrolling photography portfolio

```
Create a photographer portfolio in Horizontal Gallery style:
1. Gallery white #FCFCFA wall, ink #1A1A1A text, hairline dividers border-[#E8E6E1]
2. Hero with a font-serif font-light exhibition title and dates in uppercase tracked caption text
3. Core: a horizontal strip (flex gap-16 md:gap-24 overflow-x-auto snap-x snap-mandatory) of 8 photos
4. Each photo: shrink-0 snap-start, aspect-[4/5] or aspect-[3/2], rounded-none, no shadow, no border
5. Below each photo: No. 0X index in #A85A3A, serif title, then medium/year caption in text-xs uppercase tracking-[0.2em] text-[#8A8A85]
6. Sticky title cell (sticky left-0 bg-[#FCFCFA]) as the first strip item with a 01 / 08 counter
7. Hidden scrollbar plus a 1px progress line and prev/next arrows
8. Footer with gallery hours as wall-label typography
```

### Museum Exhibition Page

Current exhibition page with curatorial statement and catalogue

```
Build a museum exhibition page in Horizontal Gallery style:
1. Hairline nav with serif gallery wordmark and uppercase tracked links
2. Exhibition hero: large font-serif font-light title, dates, and an On View badge with hairline border
3. Horizontal snap strip of artworks with No. 0X indices and museum wall-label captions below each image
4. Curatorial statement section: two columns, serif pull quote plus sans body in #8A8A85
5. Catalogue table with hairline row dividers: No., Title, Medium, Year, Status
6. RSVP form with underline inputs (bg-transparent border-b border-[#E8E6E1] rounded-none)
7. Only accent color: terracotta #A85A3A for indices and small highlights
No shadows, no rounded corners, no text over images anywhere
```

### Minimal Product Lookbook

A horizontal lookbook that treats products as exhibits

```
Create a fashion lookbook in Horizontal Gallery style:
1. Treat each product photo as an exhibit: borderless, shadowless, rounded-none, aspect-[4/5]
2. Horizontal snap-mandatory strip with vast gap-16 md:gap-24 whitespace between looks
3. Under each look: Fig. 0X index in #A85A3A, serif product name, price in text-xs uppercase tracking-[0.2em] text-[#8A8A85]
4. Sticky season title (sticky left-0) accompanying the scroll
5. Hairline-only UI: 1px #E8E6E1 dividers, underline inputs, rounded-none uppercase tracked buttons
6. Gallery white #FCFCFA background throughout, no gradients or color blocks
7. Hidden scrollbars with a thin progress line and a 03 / 12 counter
```

---

## Global CSS

```css
/* Horizontal Gallery Global Styles */

/* Signature horizontal strip: snap scroll with hidden scrollbar */
.hgallery-strip {
  display: flex;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: none;
  -ms-overflow-style: none;
}

.hgallery-strip::-webkit-scrollbar {
  display: none;
}

.hgallery-item {
  flex-shrink: 0;
  scroll-snap-align: start;
}

.hgallery-item--center {
  scroll-snap-align: center;
}

/* Sticky title cell that walks along with the strip */
.hgallery-sticky-title {
  position: sticky;
  left: 0;
  z-index: 10;
  background: #FCFCFA;
}

/* Museum wall label caption */
.hgallery-caption {
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: #8A8A85;
}

.hgallery-index {
  font-size: 0.625rem;
  text-transform: uppercase;
  letter-spacing: 0.25em;
  color: #A85A3A;
}

/* Hairline rules */
.hgallery-hairline {
  border-color: #E8E6E1;
  border-width: 1px;
}

/* Hairline scroll progress track */
.hgallery-progress {
  position: relative;
  height: 1px;
  background: #E8E6E1;
}

.hgallery-progress-thumb {
  position: absolute;
  top: 0;
  left: 0;
  height: 1px;
  background: #1A1A1A;
  transition: width 0.2s ease-out;
}

/* Horizontal Gallery Design Tokens */
:root {
  --horizontal-gallery-wall: #FCFCFA;
  --horizontal-gallery-ink: #1A1A1A;
  --horizontal-gallery-ink-soft: #2E2E2C;
  --horizontal-gallery-muted: #8A8A85;
  --horizontal-gallery-hairline: #E8E6E1;
  --horizontal-gallery-terracotta: #A85A3A;
}

@keyframes horizontal-gallery-fade-in {
  from { opacity: 0; transform: translateX(16px); }
  to { opacity: 1; transform: translateX(0); }
}

.horizontal-gallery-animate-in {
  animation: horizontal-gallery-fade-in 0.6s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `editorial`
- `minimalist-flat`
- `swiss-style`
- `luxury-retail`
- `wabi-sabi`
