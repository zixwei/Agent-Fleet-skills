<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/vhs-aesthetic
Markdown : https://www.stylekit.top/api/styles/vhs-aesthetic/md
Registry : https://www.stylekit.top/r/vhs-aesthetic.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# VHS Aesthetic (VHS美学)

> 80-90s VHS tape visual aesthetics with color distortion, scanline noise, and signal glitch effects. Ideal for nostalgia, retro tech, and creative video projects.

**Slug**: `vhs-aesthetic`
**Type**: visual
**Keywords**: VHS aesthetic, VHS effect, analog horror, scanlines, chromatic aberration, tracking error, CRT screen, 90s nostalgia, retro video, camcorder overlay, analog glitch

---

## Design Philosophy

VHS Aesthetic recreates the analog warmth and beautiful imperfections of 80-90s VHS tapes.

Core principles:
- Scanline overlay: all content areas use repeating-linear-gradient horizontal scanlines
- RGB chromatic aberration: text uses magenta and cyan offset text-shadow to simulate color separation
- Noise texture: low-opacity noise/grain overlay layer
- Signal glitch: horizontal offset tracking distortion effects on hover
- VHS markers: REC indicator, timestamps, counters, and other tape UI elements
- Monospace fonts: all text uses monospace fonts, uppercase preferred
- Ultra-dark backgrounds: black or deep purple backgrounds maximize neon contrast

---

## Do's

- Apply horizontal scanline overlay on all content areas
- Use RGB color separation on text (magenta + cyan offset shadows)
- Add noise/grain texture overlay with low opacity
- Include VHS-style timestamps and REC indicators
- Use monospace fonts throughout
- Keep backgrounds dark (black or deep purple #1a0a2e)
- Add tracking distortion effects on hover
- Use uppercase text with wide letter-spacing for labels

## Don'ts

- Don't use clean, crisp typography
- Don't use light backgrounds
- Don't use modern sans-serif fonts
- Don't use smooth gradients
- Don't use rounded corners larger than 2px
- Don't use subtle, refined effects

---

## AI Rules

```
STYLE: VHS Aesthetic
TYPE: 80-90s VHS tape visual aesthetic

MUST USE:
- Background: Black (#000000) or deep purple (#1a0a2e)
- Primary accent: Magenta (#ff00ff) for borders, glows, highlights
- Secondary accent: Cyan (#00ffff) for text, secondary elements
- Tertiary: Yellow (#ffff00) for warnings/timestamps, Green (#00ff00) for status
- All text: Monospace font, uppercase preferred
- Scanlines: Apply repeating-linear-gradient overlay
- Color separation: Use text-shadow with offset magenta and cyan
- Timestamps: Show "REC" indicator, date/time in corner
- Noise: Add grain/noise texture overlay with low opacity
- Tracking distortion: Slight horizontal offset on hover/animation

MUST AVOID:
- Light/white backgrounds
- Pastel or muted colors
- Serif or sans-serif body fonts
- Large border-radius (max 2px)
- Smooth gradients
- Subtle/standard shadows (use neon glow only)

Animation & Interaction Rules:
- Tape Tracking Jitter: Completely abandon smooth animations. On hover, use extremely short duration-75 for crisp, even slightly harsh visual feedback (e.g., instant skew-x-2 or translate-x-1), simulating VHS tape tracking errors.
- Chroma Split Glow: Neon shadows must not just glow -- they must be "misaligned." On hover, magenta and cyan text-shadow or box-shadow must pull apart in opposite directions, simulating tape color dispersion.
- Scanline Distortion: Scanline overlays on cards should speed up vertical scrolling or instantly change opacity (e.g., from opacity-10 to opacity-30) when the container is hovered.
- Playback Snap: Active (:active) state should simulate pressing a heavy VCR physical button. Eliminate all glow and produce a harsh sink (active:scale-95 active:shadow-none).
```

---

## Colors

- **Primary**: `#ff00ff`
- **Secondary**: `#000000`
- **Accent**: `#00ffff`, `#ffff00`, `#00ff00`, `#1a0a2e`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#ff00ff]/20`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[0_0_10px_rgba(255,0,255,0.2)]`
- Medium: `shadow-[0_0_20px_rgba(255,0,255,0.4)]`
- Large: `shadow-[0_0_40px_rgba(255,0,255,0.6)]`
- Hover: `shadow-[0_0_20px_rgba(255,0,255,0.3)]`

### Interaction
- Transition: `transition-all duration-200`

- Hover Scale: `hover:shadow-[0_0_20px_rgba(255,0,255,0.3)] hover:border-[#ff00ff]/40`

- Active: `active:scale-[0.98]`
- Focus: `shadow-[0_0_15px_rgba(0,255,255,0.4)]`

### Typography
- Heading: `font-mono font-bold uppercase tracking-wider`
- Body: `font-mono text-sm`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-6 md:px-8`
- Card: `p-6`
- Gap: `gap-4` / `gap-6` / `gap-8`

### Forbidden Classes
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `font-sans`
- `font-serif`
- `text-gray-900`
- `text-gray-800`

---

## Components

### Button

VHS 霓虹按钮，带发光效果和单色字体

```tsx
<button className="group relative px-8 py-3 bg-[#ff00ff]/20 text-[#ff00ff] font-mono font-bold uppercase tracking-widest border-2 border-[#ff00ff] shadow-[2px_0_#00ffff,-2px_0_#ff00ff] hover:bg-[#ff00ff]/40 hover:text-white hover:shadow-[4px_0_#00ffff,-4px_0_#ff00ff] hover:skew-x-2 active:skew-x-0 active:scale-95 active:shadow-none transition-all duration-75 ease-linear overflow-hidden">
  <div className="absolute inset-0 bg-[repeating-linear-gradient(0deg,transparent,transparent_2px,rgba(255,255,255,0.1)_2px,rgba(255,255,255,0.1)_4px)] opacity-50 group-hover:opacity-100 transition-opacity duration-75" />
  <span className="relative z-10">PLAY_TAPE</span>
</button>
```

### Card

VHS 风格的深紫色卡片，带品红边框和扫描线叠加

```tsx
<div className="group relative bg-[#1a0a2e]/90 border-2 border-[#ff00ff]/40 p-8 shadow-[0_0_15px_rgba(255,0,255,0.2)] hover:border-[#00ffff] hover:shadow-[0_0_25px_rgba(0,255,255,0.4)] transition-all duration-100 ease-linear cursor-crosshair">
  {/* 扫描线与录像带杂音 */}
  <div className="absolute inset-0 bg-[repeating-linear-gradient(0deg,transparent,transparent_2px,rgba(0,255,255,0.05)_2px,rgba(0,255,255,0.05)_4px)] pointer-events-none group-hover:opacity-100 opacity-60 transition-opacity duration-100" />
  <div className="absolute top-1/4 left-0 w-full h-2 bg-white/10 opacity-0 group-hover:opacity-100 group-hover:animate-pulse" />

  <div className="relative z-10">
    <div className="flex items-center gap-2 mb-4">
      <div className="w-3 h-3 bg-red-500 rounded-full group-hover:animate-pulse shadow-[0_0_8px_#ef4444]" />
      <span className="text-red-500 font-mono text-xs uppercase tracking-widest">REC</span>
    </div>
    <h3 className="text-white text-3xl font-mono font-bold uppercase mb-2 group-hover:-skew-x-3 transition-transform duration-75" style={{ textShadow: '-2px 0 #ff00ff, 2px 0 #00ffff' }}>
      NIGHT_DRIVE.AVI
    </h3>
    <p className="text-[#00ffff]/70 font-mono text-sm group-hover:text-white transition-colors duration-100">
      &gt; Playback tracking adjusted. Signal acquired.
    </p>
  </div>
</div>
```

### Input

VHS 终端风格输入框

```tsx
<div className="space-y-2">
  <label className="block text-[#00ffff] font-mono text-xs uppercase tracking-[0.2em]">Search Tape</label>
  <input
    type="text"
    className="w-full px-4 py-3 bg-black/60 border border-[#00ffff]/30 text-[#00ffff] font-mono text-sm placeholder:text-[#00ffff]/30 focus:outline-none focus:border-[#00ffff] focus:shadow-[0_0_10px_rgba(0,255,255,0.3)] transition-all duration-200"
    placeholder="ENTER TITLE..."
  />
</div>
```

---

## Component Recipes


### Button

Retro VHS tape button with scan line feel, monospace font and glitch accents

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, ghost

### Card

Dark card with VHS tape aesthetic, scan line overlay and retro glow

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, magenta, cyan

### Input

VHS-style input with monospace font, retro glow and scan line feel

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, magenta, cyan

---

## Example Prompts


### VHS Tape Archive Page

VHS-style video archive with tracking distortion and timestamps

```
Create a VHS-style video archive page:
- Dark background with scanline and noise overlays
- Tape collection cards with magenta glow borders
- REC indicator and VHS timestamps
- RGB color separation on titles
- Tracking distortion on hover
```

### Retro TV Channel Guide

Retro channel guide with scanlines and color bleeding

```
Build a retro TV channel guide using VHS Aesthetic:
- Black background with scanline effect
- Channel listings with cyan text
- Time slots in yellow monospace
- Signal strength indicators in green
- Static/noise effect between channels
```

### 90s Nostalgia Landing Page

Nostalgia-themed page with VHS tape aesthetic

```
Design a 90s nostalgia landing page with VHS aesthetic:
- Full-screen hero with RGB chromatic aberration title
- VHS playback controls interface
- Tape collection showcase grid
- Retro timestamp and counter overlays
- Magenta and cyan neon accents throughout
```

---

## Global CSS

```css
/* VHS Aesthetic Global Styles */
@layer base {
  body {
    @apply bg-black text-white antialiased;
    background-image:
      repeating-linear-gradient(
        0deg,
        transparent,
        transparent 2px,
        rgba(255, 0, 255, 0.02) 2px,
        rgba(255, 0, 255, 0.02) 4px
      );
  }

  h1, h2, h3 {
    text-shadow: -2px 0 #ff00ff, 2px 0 #00ffff;
  }

  ::selection {
    @apply bg-[#ff00ff] text-black;
  }
}

@keyframes vhs-tracking {
  0% { transform: translateX(0); }
  10% { transform: translateX(-2px); }
  20% { transform: translateX(3px); }
  30% { transform: translateX(0); }
  100% { transform: translateX(0); }
}
@keyframes vhs-noise {
  0%, 100% { opacity: 0.03; }
  50% { opacity: 0.08; }
}
@keyframes vhs-blink {
  0%, 49% { opacity: 1; }
  50%, 100% { opacity: 0; }
}
@keyframes vhs-color-shift {
  0%, 100% { text-shadow: -2px 0 #ff00ff, 2px 0 #00ffff; }
  33% { text-shadow: -3px 0 #ff00ff, 1px 0 #00ffff; }
  66% { text-shadow: -1px 0 #ff00ff, 3px 0 #00ffff; }
}
/* VHS Aesthetic Design Tokens */
:root {
  --vhs-aesthetic-primary: #ff00ff;
  --vhs-aesthetic-secondary: #000000;
  --vhs-aesthetic-accent: #00ffff;
  --vhs-aesthetic-glow: rgba(255, 0, 255, 0.3);
}

.vhs-aesthetic-card {
  position: relative;
  overflow: hidden;
}

.vhs-aesthetic-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(255, 0, 255, 0.05), transparent);
  pointer-events: none;
}

.vhs-aesthetic-card:hover::before {
  opacity: 1;
}

.vhs-aesthetic-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 0, 255, 0.08);
}

.vhs-aesthetic-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.vhs-aesthetic-animate-in {
  animation: vhs-aesthetic-fade-in 0.5s ease-out both;
}

.vhs-aesthetic-focus { outline: 2px solid var(--vhs-aesthetic-primary, currentColor); outline-offset: 2px; }
```
