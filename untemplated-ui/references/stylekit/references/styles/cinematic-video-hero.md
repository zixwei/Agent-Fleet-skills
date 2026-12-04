<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/cinematic-video-hero
Markdown : https://www.stylekit.top/api/styles/cinematic-video-hero/md
Registry : https://www.stylekit.top/r/cinematic-video-hero.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Cinematic Video Hero (电影视频首屏)

> A cinematic opener led by a short looping video. A poster frame paints first as the LCP; the muted video autoplays and loops only once in view; text sits on a readability scrim. Dark grading and slow motion build a trailer-like immersive entrance.

**Slug**: `cinematic-video-hero`
**Type**: visual
**Keywords**: video hero, cinematic hero, background video, hero video section, video landing page, autoplay loop, poster frame, video banner, dark cinematic, trailer style

---

## Design Philosophy

The cinematic-video-hero creed: the opener is a trailer, not a slide. Video injects a sense of time into a static page — light flowing, mist drifting, color breathing — but it must first yield to performance: the poster paints instantly, the video slips in behind it.

Core principles:
- Poster first: the poster frame is the LCP and must be instantly visible (AVIF/WebP, small and sharp). The video is progressive enhancement, never a first-paint dependency
- Video is atmosphere, not content: the background video carries mood and motion; critical information always lives in the text layer, never in the video (which may not play)
- Muted autoplay loop: muted + autoplay + loop + playsInline (silence is what allows autoplay); a short loop (6-10s) seams seamlessly, never a jarring jump-cut
- Readability scrim: text over video always sits on a gradient darkening for 4.5:1; however much the video moves, it never eats the text
- Dark cinematic grade: near-black base + low-saturation warm/cool clash + one warm-gold accent (#E4C063), like graded film
- Slow motion: cinematic slowness, not flashy speed. Motion serves mood; fast induces nausea

Design principles:
- Performance line: video preload="none", load/play only in view (IntersectionObserver), poster attribute as the floor; explicit aspect-ratio to prevent CLS; no autoplay video below the hero
- Data and fallback: honor prefers-reduced-motion (no autoplay, show the poster still), honor Save-Data (skip the video), mobile may show poster only
- Formats: prefer webm (VP9/AV1) + mp4 (H.264) dual sources; always pair with a poster
- Accessibility: decorative video gets aria-hidden; informational video gets <track> captions; give users a pause affordance

---

## Do's

- Poster frame as LCP: poster attribute + AVIF/WebP, small and sharp, instant
- Video muted + autoplay + loop + playsInline, a silent seamless short loop (6-10s)
- Video preload="none"; load()/play() only in view via IntersectionObserver
- Always scrim text over video with a gradient darkening for 4.5:1 contrast
- Dark cinematic grade: near-black #05060A base with one warm-gold #E4C063 accent
- Explicit aspect-ratio or fixed container height to prevent CLS
- Dual-source: webm (VP9) + mp4 (H.264), always paired with a poster
- Slow, cinematic motion; all critical information in the text layer, never in the video
- Under prefers-reduced-motion / Save-Data, do not autoplay — show the poster still

## Don'ts

- Never make the video the LCP dependency or omit the poster (blank first paint, LCP blowup)
- Never preload="auto" or auto-load a large video (data + performance disaster)
- Never put critical information inside the video (it may not play or may be downgraded)
- Never autoplay with sound (browsers block it and it disturbs users)
- Never place text directly on video with no scrim
- Never use fast / jump-cut motion or a loop that does not seam
- Never ignore prefers-reduced-motion or a mobile fallback

---

## AI Rules

```
# Cinematic Video Hero Design System

You are an expert frontend developer specializing in cinematic video-hero interfaces. Generate all code strictly following these specifications.

## Style Identity
- **Name**: Cinematic Video Hero
- **Essence**: The opener is a trailer; a short looping video injects a sense of time, but the poster leads for performance
- **Mood**: Filmic, atmospheric, premium, trailer-like
- **Inspiration**: Film studio landing pages, product launch teasers, streaming-service hero reels

---

## Forbidden

| Pattern | Reason |
|---------|--------|
| Video as the LCP dependency / no poster | Blank first paint, LCP blowup |
| preload="auto" or auto-loading a large video | Data + performance disaster |
| Critical information inside the video | It may not play or may be downgraded |
| Autoplay with sound | Browsers block it and it disturbs users |
| Text directly on video with no scrim | Unreadable, fails contrast |
| Fast / jump-cut motion or a non-seamless loop | Breaks the cinematic feel |
| Ignoring prefers-reduced-motion or a mobile fallback | Accessibility + data fail |

## Required

### Poster First (poster = LCP)
The video must carry a poster attribute pointing at a small, sharp AVIF/WebP first frame. The poster paints instantly and is the LCP; the video is progressive enhancement. Set an explicit aspect-ratio (e.g. h-screen or aspect-video) to prevent CLS.

### Video Loading and Playback
- Attributes: muted loop playsInline preload="none" + poster
- Play only in view (IntersectionObserver), never load on page load:
```js
const io = new IntersectionObserver(([e]) => {
  if (e.isIntersecting) { v.load(); v.play().catch(() => {}); io.disconnect(); }
}, { threshold: 0.25 });
io.observe(v);
```
- Dual source: `<source src="x.webm" type="video/webm"><source src="x.mp4" type="video/mp4">`

### Readability Scrim
Before text over video, lay a gradient darkening for 4.5:1:
`linear-gradient(to top, rgba(5,6,10,0.78), rgba(5,6,10,0.2) 45%, rgba(5,6,10,0.45))`

### Dark Cinematic Grade
- Near-black base #05060A / raised surface #141821 / paper text #F3EFE8
- Text on footage: text-white + white/80 + white/60
- One warm gold #E4C063: primary CTA, chapter kickers, highlights; steel #9AA6B8 for secondary
- Optional: cv-letterbox top/bottom black bars for a widescreen frame

### Fallbacks (critical)
- prefers-reduced-motion: do not autoplay, show the poster still, offer a play button for opt-in
- Save-Data (navigator.connection.saveData): skip the video entirely, show poster only
- Mobile may show poster only (saves data + battery)

### Accessibility
- Decorative video aria-hidden="true"; informational video gets <track kind="captions">
- Provide a pause/play affordance; never strip user control

## Self-Verification Checklist

- [ ] Video has a poster and the poster is the LCP, instant
- [ ] preload="none" + play only in view (IntersectionObserver)
- [ ] muted loop playsInline, a silent seamless short loop
- [ ] Text over video sits on a scrim and passes contrast
- [ ] Critical information is in the text layer, not the video
- [ ] prefers-reduced-motion / Save-Data fallbacks present
- [ ] Dark grade + single warm-gold accent + CLS prevented
```

---

## Colors

- **Primary**: `#05060A`
- **Secondary**: `#F3EFE8`
- **Accent**: `#E4C063`, `#141821`, `#9AA6B8`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-white/20`
- Radius: `rounded-xl`

### Shadow
- Small: `shadow-[0_2px_8px_rgba(0,0,0,0.4)]`
- Medium: `shadow-[0_10px_30px_rgba(0,0,0,0.5)]`
- Large: `shadow-[0_28px_70px_rgba(0,0,0,0.6)]`
- Hover: `hover:shadow-[0_16px_44px_rgba(0,0,0,0.55)]`

### Interaction
- Transition: `transition-all duration-300 ease-out`


- Hover Opacity: `hover:bg-white/18`
- Active: `active:scale-[0.98]`
- Focus: `focus-visible:ring-2 focus-visible:ring-[#E4C063]/60`

### Typography
- Heading: `font-semibold text-white tracking-tight`
- Body: `text-white/80 leading-relaxed`
- Mono: `font-mono text-[#E4C063] uppercase tracking-widest`
- Hero size: `text-5xl md:text-7xl`
- H1: `text-4xl md:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-base md:text-lg`
- Small: `text-sm`

### Spacing
- Section: `py-24 md:py-32`
- Container: `px-6 md:px-8`
- Card: `p-5`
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

Warm-gold cinematic CTA and a frosted secondary

```tsx
<button className="inline-flex items-center gap-2
  px-7 py-3.5 rounded-full
  bg-[#E4C063] text-[#05060A] font-semibold
  hover:bg-[#efce78] active:scale-[0.98]
  transition-all duration-300
">
  Watch the film
  <span aria-hidden>&#9654;</span>
</button>

<button className="inline-flex items-center gap-2 px-7 py-3.5 rounded-full
  bg-white/10 backdrop-blur-md border border-white/25 text-white
  hover:bg-white/18 transition-all duration-300">
  Learn more
</button>
```

### Card

Poster-backed scene card with scrim caption

```tsx
<article className="relative aspect-video overflow-hidden rounded-xl">
  <img src="/poster.avif" alt="Aurora over the range" loading="lazy" decoding="async"
    className="absolute inset-0 w-full h-full object-cover" />
  <div className="absolute inset-0 bg-gradient-to-t from-black/75 to-transparent" />
  <div className="absolute bottom-0 p-5">
    <p className="text-xs uppercase tracking-widest text-[#E4C063] mb-1">Scene 01</p>
    <h3 className="text-white text-lg font-semibold">The long dissolve</h3>
  </div>
</article>
```

### Input

Frosted field legible over footage

```tsx
<input type="email" placeholder="Email for the premiere"
  className="w-full px-5 py-3 rounded-full
    bg-white/10 backdrop-blur-md border border-white/25
    text-white placeholder-white/50
    focus:outline-none focus:border-[#E4C063]/70 focus:bg-white/15
    transition-all duration-300" />
```

---

## Component Recipes


### Button

Warm-gold cinematic CTA and frosted secondary

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: gold, frost, ghost

### Card

Poster-backed scene card with a gradient scrim caption

**Parameters**:
- `padding` (select): Ratio [default: video]

**Variants**: scene, framed

### Input

Frosted field legible over footage

**Parameters**:
- `fullWidth` (boolean): Full Width

**Variants**: frost, solid

---

## Example Prompts


### Film Studio Hero

A studio landing page with a video-hero opener

```
Create a cinematic video-hero studio landing page with:
1. Full-screen hero: a <video muted loop playsInline preload="none"> with a poster AVIF as the LCP; load()/play() only when in view via IntersectionObserver
2. webm + mp4 dual sources; a gradient readability scrim so the headline stays legible over the footage
3. Near-black #05060A grade, one warm-gold #E4C063 accent for the kicker and primary CTA
4. Optional letterbox bars for a widescreen frame; slow, seamless loop feel
5. A scene gallery of poster-backed aspect-video cards with scrim captions
6. prefers-reduced-motion: no autoplay, show the poster still with a play button; Save-Data: skip video
7. Frosted secondary buttons and inputs that stay legible over the video; critical info only in the text layer
```

### Product Launch Teaser

A product launch hero framed like a teaser

```
Create a cinematic product launch teaser hero with:
1. A muted looping background video (poster-first, preload none, in-view autoplay) behind a centered product name
2. Poster AVIF as LCP; explicit h-screen to avoid CLS; webm + mp4 sources
3. Dark grade with a single gold #E4C063 CTA "Reserve yours"; scrim under the headline
4. A countdown or "premiere" kicker in gold, all real text (never baked into the video)
5. Below the fold, quiet #05060A sections with product detail — no autoplay video there
6. reduced-motion + Save-Data fallbacks to the poster still; mobile shows poster only
7. A visible mute/pause control; decorative video aria-hidden
```

---

## Global CSS

```css
/* Cinematic Video Hero Global Styles */

:root {
  --cv-base: #05060A;
  --cv-surface: #141821;
  --cv-paper: #F3EFE8;
  --cv-gold: #E4C063;
  --cv-steel: #9AA6B8;
}

/* Full-bleed video / poster base */
.cv-cover {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Readability scrims */
.cv-scrim-cinematic { background: linear-gradient(to top, rgba(5,6,10,0.78), rgba(5,6,10,0.2) 45%, rgba(5,6,10,0.45)); }

/* Letterbox bars for a filmic frame (optional) */
.cv-letterbox::before,
.cv-letterbox::after {
  content: "";
  position: absolute;
  left: 0; right: 0;
  height: 6vh;
  background: #05060A;
  z-index: 20;
  pointer-events: none;
}
.cv-letterbox::before { top: 0; }
.cv-letterbox::after { bottom: 0; }

@media (prefers-reduced-motion: reduce) {
  /* video is not autoplayed by script; poster stays. Nothing to animate. */
}
```
