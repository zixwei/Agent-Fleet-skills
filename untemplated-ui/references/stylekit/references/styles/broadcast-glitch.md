<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/broadcast-glitch
Markdown : https://www.stylekit.top/api/styles/broadcast-glitch/md
Registry : https://www.stylekit.top/r/broadcast-glitch.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Broadcast Glitch (故障广播)

> The motion packaging of a dying broadcast signal. On CRT black, scanlines crawl, RGB channels split into red-cyan jitter, SMPTE color bars sweep, and the picture occasionally jumps like bad tracking. This is the revival of 90s TV idents and VHS glitch art — not a synthwave sunset, but a broken signal itself glowing.

**Slug**: `broadcast-glitch`
**Type**: visual
**Keywords**: broadcast glitch, glitch art, CRT, scanlines, VHS, test card, chromatic aberration, channel splitting, tv ident, retro broadcast, motion graphics, landing page

---

## Design Philosophy

The glitch creed: treat "signal failure" as an aesthetic. When an old CRT's signal breaks, it leaks scanlines, splits color into red-cyan ghosting, and makes the picture twitch and jump — and those "defects" are the most alive motion language there is. It revives 90s TV idents, test cards and VHS tape texture, not the romantic neon sunset of synthwave.

Core principles:
- The signal is the stage: CRT near-black #0B0B0E, always overlaid with slowly crawling scanlines, as if the picture is emitted from a cathode-ray tube
- Three primary signal colors: glitch red #FF2E4C, CRT cyan #00E5D8, test-card yellow #F5E000 — drawn from TV primaries and the test card, never synthwave's purple-pink gradients
- Channel splitting is the signature: important type and shapes get RGB red-cyan offset (chromatic aberration) with a slight random jitter, as if the signal is misaligned
- Glitch is the motion: frame jumps (clip + translate with stepped hard cuts), VHS horizontal tearing, signal-bar sweeps, power-on white flash — all the moves of a bad signal
- Hard edges, no radius: this is an electronic signal, not soft-light UI — square corners, flat color, thick rules, monospace type, everything hard
- No sunset: never the purple-pink-orange gradient and horizon grid of outrun/synthwave — that is a different style; this one is a broken broadcast signal

Design principles:
- Performance line: scanlines via CSS gradient overlay + transform scroll, glitch via transform/clip-path, never reflow
- Accessibility line: under prefers-reduced-motion disable jitter, jumps and flicker (anti-vertigo), settling on a clear test-card end-state
- Restraint line: glitch is a highlight, not a screen-wide seizure — small amplitude, low frequency, tearing only at key moments
- Legibility line: body text never gets channel splitting (only titles/decor do), keeping prose crisp

---

## Do's

- CRT near-black #0B0B0E background always overlaid with slowly crawling scanlines (repeating-linear-gradient + transform scroll)
- Only three signal colors: glitch red #FF2E4C, CRT cyan #00E5D8, test-card yellow #F5E000, from TV/test-card
- Titles get RGB channel splitting: red-cyan double-shadow text-shadow + slight random jitter for signal misalignment
- Glitch motion uses steps() hard cuts: frame jumps, VHS horizontal tearing, signal-bar sweeps — never a smooth transition
- Hard square corners, flat fills, thick borders, monospace / condensed bold type — everything hard
- Use SMPTE color bars as the signature decoration (white yellow cyan green magenta red blue)
- Open with a CRT power-on white flash + collapse (scaleY 0->1)
- Every glitch/flicker/jitter ships a prefers-reduced-motion off-switch, settling on a clear test-card end-state (anti-vertigo)

## Don'ts

- Never the purple-pink-orange sunset gradient and horizon grid of synthwave/outrun — that is a different style
- Never rounded corners, soft light or gentle shadows — this is a hard electronic signal, not soft UI
- Never a fourth hue, never muddy or desaturate the three signal colors
- Never a screen-wide continuous seizure-like jitter — glitch is a highlight, small amplitude, low frequency
- Never channel-split the body text (titles/decor only) or prose becomes unreadable
- Never animate top/left/width/height — scanlines/glitch use transform/clip-path
- Never skip prefers-reduced-motion (jitter and flicker carry a vertigo risk)

---

## AI Rules

```
# Broadcast Glitch Design System

You are an expert frontend developer specializing in the broadcast glitch style. Generate all code strictly following these specifications.

## Style Identity
- **Name**: Broadcast Glitch (Retro TV)
- **Essence**: treat an old CRT's "signal failure" as motion aesthetic — scanlines, channel splitting, frame jumps, test cards
- **Mood**: nostalgic, gritty, electronic; 90s TV idents and VHS glitch art
- **Inspiration**: SMPTE color bars, MTV/channel idents, VHS tape glitch, datamosh

> Important distinction: this is NOT synthwave / outrun. Never use the purple-pink-orange sunset gradient or horizon grid. This style is a "broken broadcast signal" — black ground, flat color, hard edges, scanlines.

---

## Forbidden

| Pattern | Reason |
|---------|--------|
| Purple-pink-orange sunset gradient / horizon grid | That is synthwave/outrun, a different style; this one is a bad signal |
| Rounded corners / soft light / gentle shadows | Hard electronic signal, not soft UI; square corners, flat color |
| A fourth hue / muddying the three signal colors | Only glitch red / CRT cyan / test-card yellow, from TV primaries |
| Screen-wide continuous seizure jitter | Glitch is a highlight — small amplitude, low frequency, tear only at key moments |
| Channel-splitting the body text | Prose must stay readable; split titles/decor only |
| Animating top/left/width/height | Layout thrash; scanlines/glitch use transform/clip-path |
| Missing prefers-reduced-motion fallback | Jitter and flicker carry a vertigo risk; non-negotiable |

## Required

### Signal Stage
- CRT near-black #0B0B0E background, panel #101014, always overlaid with crawling scanlines
- Phosphor-white #EDEDED text, monospace / condensed bold
- Three signal colors: glitch red #FF2E4C, CRT cyan #00E5D8, test-card yellow #F5E000

### Scanlines (always present)
```css
.bg-scanlines { background-image: repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.7) 3px); }
@keyframes bg-scan { to { transform: translateY(6px); } }
.bg-scan { animation: bg-scan 0.4s steps(3) infinite; }
```
Use a pointer-events-none absolutely-positioned overlay over the whole screen.

### Channel Splitting (signature)
```css
h1 { text-shadow: 3px 0 #00E5D8, -3px 0 #FF2E4C; }
@keyframes bg-split { 0%,100% { text-shadow: 2px 0 #00E5D8, -2px 0 #FF2E4C; } 50% { text-shadow: 3px 0 #00E5D8, -3px 0 #FF2E4C; } }
```
Titles and decor only; body stays single-color and crisp.

### Glitch Frame Jump (stepped hard cut)
```css
@keyframes bg-jitter { 0%,92%,100% { transform: translate(0,0); } 93% { transform: translate(-3px,1px); } 95% { transform: translate(2px,-1px); } }
.bg-jitter { animation: bg-jitter 4s steps(1) infinite; }
```
Still most of the time, an occasional jump — not a continuous shake.

### SMPTE Color Bars
Seven equal bars: white #EDEDED / yellow #F5E000 / cyan #00E5D8 / green #3DFF6E / magenta #FF2E9A / red #FF2E4C / blue #2E6BFF. Use as corner decoration or divider strip.

### CRT Power-On
```css
@keyframes bg-poweron { from { transform: scaleY(0.02); opacity: 0.2; } to { transform: scaleY(1); opacity: 1; } }
```

### Typography
Titles/body in monospace or condensed bold (ui-monospace / "Azeret Mono" / "Unbounded" family), uppercase, wide tracking, hard electronic feel.

### Rhythm
- Scanline crawl 0.4s steps(3) always on; frame jump once per ~4s; split pulse 2s; flicker 1.2s
- Everything uses steps() — hard cut, never smooth

### Reduced Motion
```css
@media (prefers-reduced-motion: reduce) {
  .bg-scan, .bg-jitter, .bg-split, .bg-flicker, .bg-poweron { animation: none !important; }
}
```
Disable all jitter and flicker, settle on a clear test-card end-state.

## Self-Verification Checklist

- [ ] CRT black ground + always-on crawling scanlines
- [ ] Only glitch red / CRT cyan / test-card yellow, no sunset gradient
- [ ] Titles have RGB channel splitting, body single-color and readable
- [ ] Glitch is an occasional frame jump (stepped hard cut), not a screen-wide shake
- [ ] A SMPTE color-bars element is present
- [ ] Only transform/opacity/clip-path animate
- [ ] prefers-reduced-motion fallback present (anti-vertigo)
```

---

## Colors

- **Primary**: `#0B0B0E`
- **Secondary**: `#EDEDED`
- **Accent**: `#FF2E4C`, `#00E5D8`, `#F5E000`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#EDEDED]/30`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-transform duration-100`


- Hover Opacity: `hover:[text-shadow:2px_0_#00E5D8,-2px_0_#FF2E4C]`
- Active: `active:translate-y-0.5`
- Focus: `focus:shadow-none`

### Typography
- Heading: `font-mono font-bold uppercase text-[#EDEDED] tracking-tight`
- Body: `font-mono text-[#EDEDED]/70`
- Mono: `font-mono uppercase tracking-[0.2em] text-[#00E5D8]`
- Hero size: `text-[clamp(3rem,12vw,9rem)]`
- H1: `text-5xl md:text-7xl`
- H2: `text-3xl md:text-5xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-[11px]`

### Spacing
- Section: `py-20 md:py-28`
- Container: `px-6 md:px-10`
- Card: `p-6`
- Gap: `gap-3` / `gap-6` / `gap-10`

### Forbidden Classes
- `rounded-md`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `bg-gradient-to-b`
- `bg-gradient-to-t`
- `from-purple-500`
- `via-pink-500`
- `to-orange-400`
- `from-fuchsia-500`
- `to-amber-400`
- `blur-sm`
- `blur-md`
- `blur-lg`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `drop-shadow-lg`

---

## Components

### Button

Hard signal button that glitch-shifts its channels on hover

```tsx
<button className="group relative
  px-7 py-3 rounded-none
  bg-[#FF2E4C] text-[#0B0B0E]
  font-mono font-bold uppercase tracking-[0.15em] text-sm
  border-2 border-[#EDEDED]
  transition-transform duration-100
  hover:[text-shadow:2px_0_#00E5D8,-2px_0_#F5E000]
  active:translate-y-0.5
">
  <span className="relative z-10">&#9654; Transmit</span>
</button>
```

### Card

CRT panel with a scanline overlay and a test-bar header

```tsx
<article className="relative bg-[#101014] border-2 border-[#EDEDED]/30 rounded-none overflow-hidden">
  {/* test-bar header */}
  <div className="flex h-2">
    <span className="flex-1 bg-[#EDEDED]" /><span className="flex-1 bg-[#F5E000]" />
    <span className="flex-1 bg-[#00E5D8]" /><span className="flex-1 bg-[#FF2E4C]" />
  </div>
  {/* scanline overlay */}
  <span className="pointer-events-none absolute inset-0 opacity-30"
    style={{ background: "repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.6) 3px)" }} />
  <div className="relative p-6">
    <span className="block font-mono text-xs text-[#00E5D8] mb-3">CH-01 / LIVE</span>
    <h3 className="font-mono font-bold uppercase text-xl text-[#EDEDED] tracking-tight mb-2">Signal Lost</h3>
    <p className="font-mono text-sm text-[#EDEDED]/60">Please stand by. Normal service will not resume.</p>
  </div>
</article>
```

### Input

Terminal-style field with a blinking cyan caret underline

```tsx
<label className="block font-mono">
  <span className="block text-xs uppercase tracking-[0.2em] text-[#EDEDED]/60 mb-2">&gt; Input Signal</span>
  <input type="text" placeholder="type to transmit_"
    className="w-full bg-[#101014] px-3 py-3 rounded-none
      text-[#00E5D8] placeholder-[#EDEDED]/25
      border-2 border-[#EDEDED]/30 focus:outline-none focus:border-[#00E5D8]" />
</label>
```

---

## Component Recipes


### Button

Hard signal button that channel-splits on hover

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: red, cyan, yellow, signal

### Card

CRT panel card with a scanline feel and a hard signal border

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: red, cyan, yellow

### Input

Terminal field with cyan phosphor text

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: default

---

## Example Prompts


### Broadcast Glitch Landing Page

A CRT glitch landing page with scanlines, channel splitting and test cards

```
Create a broadcast glitch landing page with:
1. Stage: #0B0B0E CRT black, #EDEDED phosphor text, three signals #FF2E4C / #00E5D8 / #F5E000 only — NO synthwave sunset gradient
2. A full-screen pointer-events-none scanline overlay (repeating-linear-gradient 2px) crawling with transform translateY steps(3)
3. Hero title in monospace uppercase with RGB channel split (text-shadow 3px 0 #00E5D8, -3px 0 #FF2E4C), wrapped in a bg-jitter element that jumps once every ~4s (steps)
4. A SMPTE color-bars strip (white/yellow/cyan/green/magenta/red/blue) in a corner
5. A "REC" dot flickering with steps(2); a power-on scaleY collapse on load
6. Hard square corners, flat fills, thick borders throughout
7. All motion transform/opacity/clip-path only; everything steps() hard-cut; prefers-reduced-motion disables jitter/flicker and settles on a clean test-card
```

### Test-Card Standby Screen

A TV-ident style standby / 404 screen

```
Create a broadcast glitch standby screen with:
1. CRT black #0B0B0E with always-on crawling scanlines
2. Centered monospace "PLEASE STAND BY" with channel-split shadow and a slow split pulse
3. Full SMPTE color bars across the bottom third
4. A small "CH 01 / NO SIGNAL" mono label in cyan, flickering occasionally
5. Occasional VHS horizontal tear (a thin clipped band translateX jump, steps)
6. transform/opacity/clip-path only; full prefers-reduced-motion fallback that stops jitter and shows a static test card
```

---

## Global CSS

```css
/* Broadcast Glitch - a broken CRT signal, glowing */

:root {
  --bg-crt: #0B0B0E;
  --bg-panel: #101014;
  --bg-phosphor: #EDEDED;
  --bg-red: #FF2E4C;
  --bg-cyan: #00E5D8;
  --bg-yellow: #F5E000;
}

/* Scanline crawl */
@keyframes bg-scan { to { transform: translateY(6px); } }

/* Signal jitter: mostly still, occasional glitch jump (steps, hard cut) */
@keyframes bg-jitter {
  0%, 92%, 100% { transform: translate(0, 0); }
  93% { transform: translate(-3px, 1px); }
  95% { transform: translate(2px, -1px); }
  97% { transform: translate(-1px, 0); }
}

/* Chromatic split pulse: nudge the red/cyan shadows */
@keyframes bg-split {
  0%, 100% { text-shadow: 2px 0 var(--bg-cyan), -2px 0 var(--bg-red); }
  50% { text-shadow: 3px 0 var(--bg-cyan), -3px 0 var(--bg-red); }
}

/* Flicker: phosphor instability */
@keyframes bg-flicker { 0%, 100% { opacity: 1; } 50% { opacity: 0.45; } }

/* Power-on: CRT collapse open */
@keyframes bg-poweron { from { transform: scaleY(0.02); opacity: 0.2; } to { transform: scaleY(1); opacity: 1; } }

.bg-scanlines {
  background-image: repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.7) 3px);
}
.bg-scan { animation: bg-scan 0.4s steps(3) infinite; }
.bg-jitter { animation: bg-jitter 4s steps(1) infinite; }
.bg-split { animation: bg-split 2s steps(2) infinite; }
.bg-flicker { animation: bg-flicker 1.2s steps(2) infinite; }
.bg-poweron { animation: bg-poweron 0.5s steps(4) both; }

@media (prefers-reduced-motion: reduce) {
  .bg-scan, .bg-jitter, .bg-split, .bg-flicker, .bg-poweron { animation: none !important; transform: none; opacity: 1; }
}
```
