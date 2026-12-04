<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/immersive-photo
Markdown : https://www.stylekit.top/api/styles/immersive-photo/md
Registry : https://www.stylekit.top/r/immersive-photo.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Immersive Photo (沉浸摄影)

> Photography is the interface. Full-bleed images fill the viewport with text floating over readability scrims; a slow Ken Burns drift lets stills breathe, a blur-up placeholder loads first and the real frame fades in. The image is the content, not the backdrop.

**Slug**: `immersive-photo`
**Type**: visual
**Keywords**: immersive photography, full-bleed images, fullscreen hero, Ken Burns effect, text over image, scrim overlay, photo essay, photography website, blur-up placeholder, visual storytelling

---

## Design Philosophy

The immersive-photo creed: the photograph is the protagonist, not the garnish. When a full-bleed image fills the viewport, the interface recedes behind it — text is just a caption pressed onto light, and the UI exists to stay out of the picture's way.

Core principles:
- The image is content: one self-sufficient photograph per screen, filling the viewport (full-bleed). It carries the mood, palette and information; type steps aside for it
- Readability scrims: text over an image must sit on a gradient darkening or local blur that guarantees 4.5:1 contrast. The scrim is discipline, not an option
- Ken Burns: stills get a very slow scale + translate drift (8-20s) so the photo breathes — never fast enough to induce motion sickness
- Progressive loading: an LQIP blur placeholder (20px inline base64) loads first, the real frame cross-fades in once decoded. The first paint is never blank
- Color from the image: the single accent is sampled from the photo's warm light (e.g. amber #E8B04B), not a forced brand color
- Whitespace is breath: alternate full-bleed passages with quiet solid/text-only sections or the eye overloads

Design principles:
- Performance line: AVIF + WebP dual formats, responsive srcset, everything below the hero lazy-loaded; explicit aspect-ratio to prevent CLS; Ken Burns uses transform only (compositor layer)
- Accessibility line: meaningful alt on every image; under prefers-reduced-motion the Ken Burns stops and cross-fades become instant; scrims keep text contrast compliant
- LCP discipline: preload the hero image with fetchpriority=high, everything else loading=lazy + decoding=async
- Mobile: portrait uses object-fit: cover with focal alignment, never distort by stretching

---

## Do's

- One full-bleed photo per screen, object-cover filling the viewport; the image leads and UI steps aside
- Text over image always sits on a readability scrim: a linear-gradient darkening or local backdrop-blur guaranteeing 4.5:1
- Slow Ken Burns: transform scale(1.08) + translate, 8-20s ease-in-out, transform only
- Progressive loading: an inline 20px LQIP blur placeholder shows first, the real frame cross-fades in on decode
- AVIF + WebP dual formats + srcset; preload the hero with fetchpriority=high, everything else loading=lazy decoding=async
- Explicit aspect-ratio or fixed container height to prevent CLS
- One accent sampled from the photo's warm light (e.g. amber #E8B04B), only for key CTAs and highlights
- Alternate full-bleed passages with quiet solid/text-only sections for visual breath
- Under prefers-reduced-motion stop Ken Burns and make fades instant; give every image meaningful alt text

## Don'ts

- Never treat the photo as mere backdrop buried under a pile of cards (the image leads)
- Never put text directly on an image with no scrim (unreadable + fails contrast)
- Never ship unoptimized large images (AVIF/WebP + srcset required; never load several full-size JPGs above the fold)
- Never make Ken Burns fast or animate layout props (transform only, 8s minimum)
- Never place an image without an aspect-ratio (causes CLS)
- Never use multiple accents or force a brand color that fights the photo
- Never omit the LQIP placeholder (blank/janky first paint) or the prefers-reduced-motion fallback

---

## AI Rules

```
# Immersive Photo Design System

You are an expert frontend developer specializing in immersive full-bleed photography interfaces. Generate all code strictly following these specifications.

## Style Identity
- **Name**: Immersive Photo
- **Essence**: Photography is the interface; the image is the content, the UI stays out of the way
- **Mood**: Cinematic, editorial, atmospheric, gallery-grade
- **Inspiration**: Travel and photo-essay features, Apple product photography, full-bleed editorial spreads

---

## Forbidden

| Pattern | Reason |
|---------|--------|
| Photo as backdrop buried under cards | The image is the protagonist |
| Text directly on an image with no scrim | Unreadable, fails contrast |
| Unoptimized large images | AVIF/WebP + srcset required; never several full-size JPGs above the fold |
| Ken Burns faster than 8s or animating layout props | transform only, no motion sickness |
| Image without aspect-ratio / fixed height | Causes CLS |
| Multiple accents / a brand color fighting the photo | One sampled accent only |
| Missing LQIP placeholder or reduced-motion fallback | Blank/janky paint, accessibility fail |

## Required

### The Image Is Content
One self-sufficient full-bleed photo per screen, object-fit: cover filling the viewport. UI recedes; text is a caption pressed onto light.

### Readability Scrim (discipline)
Before any text-over-image, lay a scrim guaranteeing 4.5:1:
- Bottom caption: linear-gradient(to top, rgba(0,0,0,0.72), transparent 70%)
- Full overlay: linear-gradient(to top, rgba(0,0,0,0.7), rgba(0,0,0,0.25) 50%, rgba(0,0,0,0.35))
- Or a local backdrop-blur-md + bg-black/30 panel

### Ken Burns (signature)
```css
@keyframes ip-kenburns { from { transform: scale(1) translate3d(0,0,0); } to { transform: scale(1.12) translate3d(-2%,-1.5%,0); } }
.ip-kenburns { animation: ip-kenburns 18s ease-in-out infinite alternate; will-change: transform; }
```
transform only (compositor), 8-20s, never dizzying.

### Progressive Loading (LQIP blur-up)
1. Render a 20px blur placeholder first (inline base64 or CSS blur), scale(1.06) to hide edges
2. On the real <img> onLoad, set data-loaded=true and cross-fade opacity 0->1
```jsx
const [loaded, setLoaded] = useState(false);
<img onLoad={() => setLoaded(true)} data-loaded={loaded} className="ip-frame" ... />
```

### Performance
- Dual format: `<picture><source srcset="x.avif" type="image/avif"><source srcset="x.webp" type="image/webp"><img src="x.webp"></picture>`
- Hero: fetchpriority="high" + preload; others: loading="lazy" decoding="async"
- Explicit aspect-ratio (e.g. aspect-[4/5]) or fixed container height to prevent CLS
- Responsive srcset + sizes

### Palette (color from the image)
- Ink #0C0D10 / paper #F4F1EA for solid sections
- Text on image: text-white + white/80 + white/60
- One accent amber #E8B04B: key CTAs, chapter kickers, highlights only
- Sample the accent from the current photo's warm light; never force a clashing brand color

### Accessibility
- Meaningful alt on every image (alt="" for decorative)
- prefers-reduced-motion: stop Ken Burns, make fades instant
- Text over scrim contrast >= 4.5:1

## Self-Verification Checklist

- [ ] One full-bleed photo per screen; the image leads
- [ ] Every text-over-image sits on a scrim and passes contrast
- [ ] Ken Burns is transform-only, >=8s, with a reduced-motion fallback
- [ ] LQIP placeholder + cross-fade; no blank first paint
- [ ] Images are AVIF/WebP dual format + srcset + lazy (except hero)
- [ ] aspect-ratio set to prevent CLS
- [ ] Single amber accent, sampled from the image
```

---

## Colors

- **Primary**: `#0C0D10`
- **Secondary**: `#F4F1EA`
- **Accent**: `#E8B04B`, `#1A1C22`, `#B8BCC4`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-white/25`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-[0_2px_8px_rgba(0,0,0,0.3)]`
- Medium: `shadow-[0_8px_28px_rgba(0,0,0,0.4)]`
- Large: `shadow-[0_24px_60px_rgba(0,0,0,0.5)]`
- Hover: `hover:shadow-[0_16px_44px_rgba(0,0,0,0.5)]`

### Interaction
- Transition: `transition-all duration-300 ease-out`


- Hover Opacity: `hover:bg-white/20`
- Active: `active:scale-[0.98]`
- Focus: `focus-visible:ring-2 focus-visible:ring-white/60`

### Typography
- Heading: `font-semibold text-white tracking-tight`
- Body: `text-white/80 leading-relaxed`
- Mono: `font-mono text-[#E8B04B] uppercase tracking-widest`
- Hero size: `text-5xl md:text-7xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base md:text-lg`
- Small: `text-sm`

### Spacing
- Section: `py-24 md:py-32`
- Container: `px-6 md:px-8`
- Card: `p-6`
- Gap: `gap-4` / `gap-8` / `gap-12`

### Forbidden Classes
- `bg-gradient-to-r`
- `from-indigo-600`
- `via-purple-600`
- `to-pink-500`
- `rounded-none`
- `duration-100`

---

## Components

### Button

Frosted button that stays legible over any photo

```tsx
<button className="inline-flex items-center gap-2
  px-6 py-3 rounded-full
  bg-white/12 backdrop-blur-md
  border border-white/30
  text-white font-medium
  hover:bg-white/20 hover:border-white/50
  transition-all duration-300
">
  View the series
  <span aria-hidden>&rarr;</span>
</button>
```

### Card

Full-bleed photo card with gradient scrim caption

```tsx
<article className="relative aspect-[4/5] overflow-hidden rounded-2xl group">
  <img src="/photo.avif" alt="A ridge at first light" loading="lazy" decoding="async"
    className="absolute inset-0 w-full h-full object-cover
      transition-transform duration-[1200ms] ease-out group-hover:scale-105" />
  <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/10 to-transparent" />
  <div className="absolute bottom-0 p-6">
    <p className="text-xs uppercase tracking-widest text-[#E8B04B] mb-1">Field notes</p>
    <h3 className="text-white text-xl font-semibold">First light on the ridge</h3>
  </div>
</article>
```

### Input

Frosted field readable over imagery

```tsx
<input type="email" placeholder="Your email"
  className="w-full px-5 py-3 rounded-full
    bg-white/10 backdrop-blur-md
    border border-white/25
    text-white placeholder-white/50
    focus:outline-none focus:border-white/60 focus:bg-white/15
    transition-all duration-300" />
```

---

## Component Recipes


### Button

Frosted button that stays legible over any photograph

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: frost, amber, ghost

### Card

Full-bleed photo card with a gradient scrim caption

**Parameters**:
- `padding` (select): Ratio [default: portrait]

**Variants**: photo, framed

### Input

Frosted field readable over imagery

**Parameters**:
- `fullWidth` (boolean): Full Width

**Variants**: frost, solid

---

## Example Prompts


### Photo Travelogue

A full-bleed photo-driven travel essay

```
Create an immersive photo travelogue with:
1. Full-screen hero photo with a slow Ken Burns drift (transform scale 1->1.12, 18s ease-in-out alternate), an LQIP blur-up placeholder that cross-fades to the real frame, and a bottom-to-top scrim
2. Ink #0C0D10 / paper #F4F1EA solid sections between the photo passages for breath
3. Chapter kickers and one CTA in amber #E8B04B sampled from the light; everything else white/white-80 over imagery
4. A gallery of full-bleed photo cards (aspect-[4/5]) that scale slightly on hover, each with a gradient scrim caption
5. Images as <picture> AVIF+WebP with srcset; hero fetchpriority=high, rest loading=lazy decoding=async; explicit aspect-ratio to avoid CLS
6. Frosted (backdrop-blur) nav and buttons that stay legible over any photo
7. prefers-reduced-motion: Ken Burns off, fades instant; meaningful alt on every image
```

### Product Photo Landing

A full-bleed product hero landing page

```
Create an immersive product landing page with:
1. A full-bleed product hero photo, Ken Burns on load, LQIP blur-up, and a left-anchored scrim so the headline stays readable
2. Alternating sections: full-bleed lifestyle photo, then a quiet ink/paper text section, repeating
3. Amber #E8B04B for the single buy CTA and price highlight only; all other text white over scrims
4. Photo detail cards with aspect-ratio locked and hover scale-105
5. <picture> AVIF+WebP srcset, hero preloaded fetchpriority=high, rest lazy
6. A frosted sticky buy-bar (backdrop-blur) that floats over the imagery
7. reduced-motion: no Ken Burns, instant cross-fades; every image has descriptive alt
```

---

## Global CSS

```css
/* Immersive Photo Global Styles */

:root {
  --ip-ink: #0C0D10;
  --ip-paper: #F4F1EA;
  --ip-amber: #E8B04B;
  --ip-mist: #B8BCC4;
}

/* Ken Burns — transform only, compositor-friendly */
@keyframes ip-kenburns {
  from { transform: scale(1) translate3d(0, 0, 0); }
  to { transform: scale(1.12) translate3d(-2%, -1.5%, 0); }
}
.ip-kenburns {
  animation: ip-kenburns 18s ease-in-out infinite alternate;
  will-change: transform;
}

/* Full-bleed image base — always cover, explicit ratio at call site to avoid CLS */
.ip-cover {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Readability scrim presets */
.ip-scrim-bottom { background: linear-gradient(to top, rgba(0,0,0,0.72), rgba(0,0,0,0.15) 45%, transparent 70%); }
.ip-scrim-full { background: linear-gradient(to top, rgba(0,0,0,0.7), rgba(0,0,0,0.25) 50%, rgba(0,0,0,0.35)); }

/* Blur-up: LQIP is a scaled-up tiny image; real frame fades in on load */
.ip-lqip { filter: blur(16px); transform: scale(1.06); }
.ip-frame { opacity: 0; transition: opacity 0.8s ease; }
.ip-frame[data-loaded="true"] { opacity: 1; }

@media (prefers-reduced-motion: reduce) {
  .ip-kenburns { animation: none; }
  .ip-frame { transition: none; }
}
```
