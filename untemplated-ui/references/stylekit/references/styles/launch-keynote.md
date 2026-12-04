<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/launch-keynote
Markdown : https://www.stylekit.top/api/styles/launch-keynote/md
Registry : https://www.stylekit.top/r/launch-keynote.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Launch Keynote (发布会主题)

> An Apple-keynote product-reveal aesthetic: a pitch-black stage, luminous product imagery, huge tight-tracking headlines and one electric-blue accent. The signature is a scroll-scrubbed frame sequence - a sticky canvas plays a pre-rendered product animation as you scroll, one product and one message per viewport, like a trillion-dollar product page.

**Slug**: `launch-keynote`
**Type**: visual
**Keywords**: apple keynote, product launch page, scroll scrub, frame sequence scroll, sticky canvas animation, product reveal, black product page, electric blue accent, spec grid, premium landing page

---

## Design Philosophy

The launch-keynote creed: the page is a product unveiling, not a flyer. The whole screen is a pitch-black stage where light falls only on the product, and the audience is pulled forward one viewport at a time - one message per screen, one reveal per screen.

Core principles:
- Pitch-black stage (#000000): no card borders, no decorative texture. Black is an infinitely deep backdrop and the product lights itself. Whitespace is dramatic tension
- One product, one message per viewport: each screen carries a single claim. Scroll is the narrative beat, never a pile of information
- Frame-by-frame reveal (scroll-scrub): the signature. A sticky full-screen canvas plays a 96-frame pre-rendered animation as you scroll - the product spins, disassembles, lights up, and the scrollbar is the playhead
- Huge, tight tracking: hero headlines use a system SF-grade sans, clamp up to ~7rem, tracking pulled tight (-0.03em), weight contrast of 600 against 400 for tension
- One electric blue (#2997FF): the entire site has a single accent, on links, CTAs and key spec numbers. Everything else is black, near-white (#F5F5F7) and mid gray (#86868B)
- Spec grids: technical numbers land in a calm, restrained, monospaced-aligned grid of large figures that reads as credible

Design principles:
- Performance line: the frame sequence uses webp frames + IntersectionObserver lazy-loading, preloading 96 Image objects only when the section nears view; a poster paints first to prevent a blank frame; rAF throttling reads scroll position once per frame, never layout-thrashing
- No CLS: every image and the canvas carry an explicit aspect-ratio; canvas is devicePixelRatio-aware but capped at 2x to avoid a memory blowup
- Fallback: under prefers-reduced-motion, skip the scroll wiring and statically render the final frame with all callouts visible
- Accessibility: give the decorative canvas aria-hidden; critical information always lives in the text layer, never baked into the frames

---

## Do's

- Pitch-black #000000 stage, no borders or texture, the product self-lights, whitespace is tension
- One product and one message per viewport; scroll is a narrative beat, not stacked info
- Frame-by-frame reveal: a sticky full-screen canvas plays a webp frame sequence on scroll, scrollbar as playhead
- Lazy-load the frame sequence only in view (IntersectionObserver); paint the poster first to avoid a blank frame
- Huge, tight hero type: a system SF-grade sans, clamp up to ~7rem, tracking -0.03em
- One electric-blue #2997FF accent for links/CTAs/key numbers; everything else black, near-white #F5F5F7, mid gray #86868B
- Present specs as a calm grid of large numbers; explicit aspect-ratio to prevent CLS
- Under prefers-reduced-motion, statically render the final frame with all callouts visible

## Don'ts

- Never use rainbow gradients or a second accent (beyond the one electric blue it is all black/white/gray)
- Never read offsetTop / getBoundingClientRect per frame inside a scroll handler (layout thrash)
- Never preload all 96 frames on page load (IO lazy-load or it is a data disaster)
- Never bake critical information into the frame images (frames may not load; reduced-motion shows one frame)
- Never pile on card borders and rounded decoration that break the infinite depth of the black stage
- Never ignore prefers-reduced-motion or a devicePixelRatio cap

---

## AI Rules

```
# Launch Keynote Design System

You are an expert frontend developer specializing in Apple-keynote product-reveal interfaces. Generate all code strictly following these specifications.

## Style Identity
- **Name**: Launch Keynote
- **Essence**: The page is a product unveiling; a pitch-black stage, a scroll-scrubbed frame sequence, one product and one message per viewport
- **Mood**: Premium, cinematic, restrained, trillion-dollar product page
- **Inspiration**: apple.com product pages, keynote reveals, flagship hardware launches

---

## Forbidden

| Pattern | Reason |
|---------|--------|
| Rainbow gradients or a second accent color | Beyond one electric blue it is all black/white/gray |
| Reading offsetTop / getBoundingClientRect per frame in a scroll handler | Layout thrash |
| Preloading all frames on page load | Data disaster; lazy-load via IntersectionObserver |
| Baking critical info into the frame images | Frames may not load; reduced-motion shows one frame |
| Piling on card borders and rounded decoration | Breaks the infinite depth of the black stage |
| Ignoring prefers-reduced-motion or a devicePixelRatio cap | Accessibility + memory blowup |

## Required

### Pitch-black stage + one electric blue
- Background is always #000000, raised surface #1D1D1F, text near-white #F5F5F7, secondary mid-gray #86868B
- The whole site has one accent #2997FF (pressed #0071E3): links, CTAs, key spec numbers
- No decorative texture; whitespace is dramatic tension; one product and one message per viewport

### Signature: scroll-scrubbed frame sequence
Structure = a section ~350vh tall containing a sticky top-0 h-screen canvas:
```html
<section class="relative h-[350vh]">
  <div class="sticky top-0 h-screen flex items-center justify-center">
    <canvas aria-hidden="true"></canvas>
  </div>
</section>
```

Lazy-load (preload the 96 webp frames only in view):
```js
const io = new IntersectionObserver(([e]) => {
  if (!e.isIntersecting) return; io.disconnect();
  for (let i = 0; i < 96; i++) {
    const img = new Image();
    img.src = "/frames/frame-" + String(i).padStart(4, "0") + ".webp";
    frames[i] = img;
  }
}, { rootMargin: "50% 0px" });
io.observe(sectionEl);
```

rAF scrub (read scroll position once per frame):
```js
let raf = 0;
function draw() {
  raf = 0;
  const rect = sectionEl.getBoundingClientRect();
  const total = rect.height - innerHeight;
  const p = Math.min(1, Math.max(0, -rect.top / total));
  const idx = Math.min(95, Math.floor(p * 95));
  const img = frames[idx];
  if (img && img.complete) paint(canvas, img); // keep last frame if not loaded
}
addEventListener("scroll", () => { if (!raf) raf = requestAnimationFrame(draw); }, { passive: true });
```

Canvas sizing (devicePixelRatio-aware, capped at 2):
```js
const dpr = Math.min(2, devicePixelRatio || 1);
canvas.width = w * dpr; canvas.height = h * dpr;
ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
// object-fit: contain by hand: compute a uniform scale, letterbox with black
```

Frame count/size: a webp sequence (e.g. 1280x720), around 96 frames; always pair a poster.webp painted first to avoid a blank frame.

### Callout milestones
3-4 text blocks fade in + translateY at specific progress (e.g. p>0.2, p>0.5, p>0.8), animating opacity/transform only.

### Fallbacks (critical)
- prefers-reduced-motion: skip the scroll wiring, statically render the final frame frame-0095 with all callouts visible
- Frame not loaded: keep the last drawn frame (a drawn cache), never clear to a white flash

### Typography
System SF stack: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto...; hero clamps up to ~7rem with -0.03em tracking; weight contrast 600/400; specs in a grid of large numbers.

## Self-Verification Checklist

- [ ] Background is pitch-black with one electric blue and no second accent
- [ ] Scrub = sticky canvas + rAF, reading scroll once per frame
- [ ] 96 frames lazy-loaded via IO, poster painted first, last frame kept if not loaded
- [ ] devicePixelRatio capped at 2, explicit aspect-ratio to prevent CLS
- [ ] prefers-reduced-motion statically renders the final frame with all callouts visible
- [ ] Critical information is in the text layer, not the frames
```

---

## Colors

- **Primary**: `#000000`
- **Secondary**: `#F5F5F7`
- **Accent**: `#2997FF`, `#1D1D1F`, `#86868B`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-white/10`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-[0_2px_12px_rgba(0,0,0,0.6)]`
- Medium: `shadow-[0_12px_40px_rgba(0,0,0,0.7)]`
- Large: `shadow-[0_30px_80px_rgba(0,0,0,0.8)]`
- Hover: `hover:shadow-[0_18px_50px_rgba(41,151,255,0.25)]`

### Interaction
- Transition: `transition-all duration-300 ease-out`


- Hover Opacity: `hover:bg-[#0071E3]`
- Active: `active:scale-[0.98]`
- Focus: `focus-visible:ring-2 focus-visible:ring-[#2997FF]/60`

### Typography
- Heading: `font-semibold text-[#F5F5F7] tracking-tight`
- Body: `text-[#86868B] leading-relaxed`
- Mono: `font-mono text-[#2997FF] uppercase tracking-[0.2em]`
- Hero size: `text-6xl md:text-8xl`
- H1: `text-5xl md:text-7xl`
- H2: `text-3xl md:text-5xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base md:text-lg`
- Small: `text-sm`

### Spacing
- Section: `py-24 md:py-32`
- Container: `px-6 md:px-8`
- Card: `p-8`
- Gap: `gap-4` / `gap-8` / `gap-12`

### Forbidden Classes
- `bg-gradient-to-r`
- `from-indigo-600`
- `via-purple-600`
- `to-pink-500`
- `bg-white`
- `duration-100`

---

## Components

### Button

Electric-blue pill CTA and a hairline secondary

```tsx
<button className="inline-flex items-center gap-1.5
  px-6 py-3 rounded-full
  bg-[#2997FF] text-white font-medium tracking-tight
  hover:bg-[#0071E3] active:scale-[0.98]
  transition-all duration-300">
  Buy
</button>

<a href="#learn" className="inline-flex items-center gap-1
  text-[#2997FF] font-medium tracking-tight
  hover:underline underline-offset-4">
  Learn more
  <span aria-hidden>&rsaquo;</span>
</a>
```

### Card

Elevated dark panel that floats on the black stage

```tsx
<article className="rounded-3xl bg-[#1D1D1F] p-8">
  <p className="text-xs uppercase tracking-[0.2em] text-[#2997FF] mb-3">Chip</p>
  <h3 className="text-white text-2xl font-semibold tracking-tight mb-2">
    A17 performance
  </h3>
  <p className="text-[#86868B] leading-relaxed">
    The fastest ever, and it is only getting started.
  </p>
</article>
```

### Input

Minimal field that reads clearly on the dark stage

```tsx
<input type="email" placeholder="Email for launch updates"
  className="w-full px-5 py-3 rounded-xl
    bg-[#1D1D1F] border border-white/10
    text-[#F5F5F7] placeholder-[#86868B]
    focus:outline-none focus:border-[#2997FF]
    transition-colors duration-300" />
```

---

## Component Recipes


### Button

Electric-blue pill CTA and a hairline secondary

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: blue, surface, link

### Card

Elevated dark panel that floats on the black stage

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: spec, framed, hero

### Input

Minimal field that reads clearly on the dark stage

**Parameters**:
- `fullWidth` (boolean): Full Width

**Variants**: panel, bare

---

## Example Prompts


### Flagship Hardware Launch Page

A product launch page with a scroll-scrubbed reveal

```
Create an Apple-keynote style flagship hardware launch page with:
1. A pitch-black #000000 stage, near-white #F5F5F7 text, one electric-blue #2997FF accent for links, CTAs and key spec numbers - no second color
2. A frosted keynote nav bar (black/70 backdrop-blur) with an Overview/Specs/Buy set, Buy in blue
3. A huge tight-tracking hero headline (system SF stack, clamp up to ~7rem, -0.03em)
4. THE SIGNATURE: a section ~350vh tall with a sticky top-0 h-screen canvas that plays a 96-frame webp sequence as the scrollbar becomes the playhead; lazy-load the frames only in view via IntersectionObserver, paint a poster first, throttle the scroll with requestAnimationFrame reading position once per frame, and keep the last drawn frame if one has not loaded
5. 3-4 feature callouts that fade + translate in at progress milestones (opacity/transform only)
6. A spec grid of large numbers, dark #1D1D1F cards for chip/camera/battery
7. prefers-reduced-motion: skip the scroll wiring and statically render the final frame with all callouts visible; devicePixelRatio capped at 2; explicit aspect-ratios to prevent CLS
```

### Minimal SaaS Reveal

A keynote-framed software product launch

```
Create a keynote-style SaaS product reveal with:
1. A black stage, one electric-blue #2997FF accent, near-white text, mid-gray #86868B captions
2. A hero with a huge tight headline and a single blue pill CTA plus a hairline "Learn more" text link
3. A sticky-canvas scroll section that scrubs a webp frame sequence of the app UI assembling itself, lazy-loaded via IntersectionObserver with a poster painted first
4. Feature callouts fading in at scroll milestones; all real text, never baked into the frames
5. Below the fold, quiet black sections with a spec/plan grid of large numbers on #1D1D1F cards
6. A frosted top nav and a calm footer in gray; the only accent anywhere is the one blue
7. Honor prefers-reduced-motion by rendering the final frame statically with callouts visible; cap devicePixelRatio at 2
```

---

## Global CSS

```css
/* Launch Keynote Global Styles */

:root {
  --lk-stage: #000000;
  --lk-panel: #1D1D1F;
  --lk-paper: #F5F5F7;
  --lk-blue: #2997FF;
  --lk-blue-press: #0071E3;
  --lk-gray: #86868B;
}

/* Stage base */
.lk-stage {
  background: var(--lk-stage);
  color: var(--lk-paper);
}

/* Sticky scrub frame */
.lk-scrub {
  position: relative;
  min-height: 350vh;
  background: var(--lk-stage);
}
.lk-scrub__sticky {
  position: sticky;
  top: 0;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
}
.lk-scrub__canvas {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

/* Huge, tight keynote headline */
.lk-headline {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  font-size: clamp(2.5rem, 8vw, 7rem);
  font-weight: 600;
  letter-spacing: -0.03em;
  line-height: 1.05;
}

@media (prefers-reduced-motion: reduce) {
  /* Scrub wiring is skipped in JS; the final frame renders statically. */
  .lk-scrub { min-height: 100vh; }
}
```
