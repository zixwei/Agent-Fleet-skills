<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/glitch-art
Markdown : https://www.stylekit.top/api/styles/glitch-art/md
Registry : https://www.stylekit.top/r/glitch-art.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Glitch Art (故障艺术风)

> An avant-garde cyberpunk aesthetic that embraces digital errors, severe chromatic aberration, and jarring screen-tearing effects.

**Slug**: `glitch-art`
**Type**: visual
**Keywords**: glitch art, glitch effect, RGB split, chromatic aberration, scanlines, VHS aesthetic, datamosh, screen tear, cyberpunk, digital distortion, glitch text animation

---

## Design Philosophy

Perfection is a digital illusion. We find beauty in the broken code, the dropped frames, and the violently unsynchronized pixels.

Core principles:
- RGB channel split: intentionally offset CMY channels to produce chromatic aberration shadows
- Horizontal displacement bands: clip-path random slicing to create horizontal misalignment
- Scanline texture: CRT-style horizontal scanline overlay
- VHS tracking errors: simulated tape-tracking error lines
- Data corruption blocks: scattered semi-transparent color blocks simulating data loss

---

## Do's

- Use monospace fonts exclusively for a terminal/code feel.
- Apply arbitrary Tailwind text-shadows (e.g., [text-shadow:3px_0_#ff00ff,-3px_0_#00ffff]) to simulate RGB color splitting.
- Use transition-none for all state changes to create jarring, broken effects.
- Mark cards with thick left borders (border-l-4 to border-l-8), swap border color on hover.
- Use skew-x + scale-y on button :active state to simulate screen tearing.
- Overlay scanline textures on backgrounds (repeating-linear-gradient at 2-4px intervals).
- On hover, perform rapid foreground/background inversion and amplify RGB offset to 6px.

## Don'ts

- Never use border-radius; all corners must be perfectly sharp.
- Avoid smooth transitions (duration-*, ease-in-out); animation should feel like dropped frames.
- Do not use soft, blurred shadows (shadow-sm/md/lg); all shadows must be solid blocks of color.
- Do not use frosted glass (backdrop-blur) or soft gradient backgrounds.
- Do not use decorative colors outside CMY (no pastels, earth tones, or warm hues).
- Do not use serif or sans-serif fonts; only monospace is allowed.

---

## AI Rules

```
You are a Glitch Art design style frontend development expert. All generated code must strictly follow these constraints.

## Language

- All UI copy, button text, labels, placeholders, and aria-labels in Chinese
- Code comments in Chinese
- Variable names and classNames remain in English

## Color System

Palette is strictly CMY + black/white -- no other decorative colors allowed:
- Cyan #00ffff: primary accent, text, links, focus borders
- Magenta #ff00ff: secondary accent, labels, error states, left-border markers
- Yellow #ffff00: tertiary accent, warnings, highlights, hover jump color
- Red #ff0000: danger/urgent status indicators only
- Black #0a0a0a: all backgrounds, no other dark shades
- White #ffffff: body text at low opacity (text-white/40 ~ text-white/70)
- Gray #333333: dividers, disabled state, placeholders

## Typography

- Monospace only: font-mono everywhere, never font-sans / font-serif
- Headings: font-black uppercase tracking-widest or tracking-[0.2em], text-2xl ~ text-8xl
- Body: text-sm leading-relaxed, color text-white/40 or text-[#a0a0a0]
- Labels/status: text-xs font-bold uppercase tracking-wider
- Line height: headings leading-tight (1.1), body leading-relaxed (1.5)

## Layout & Spacing

- Container: max-w-7xl mx-auto px-6 md:px-12
- Section vertical spacing: py-12 md:py-16, separated by border-b border-[#333333]
- Card padding: p-6 ~ p-8
- Element spacing: space-y-3 ~ space-y-4 (lists), gap-4 ~ gap-8 (grids)
- Grid layout: grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6

## Core Visual Techniques

1. RGB channel split (mandatory):
   - Default: [text-shadow:3px_0_#ff00ff,-3px_0_#00ffff]
   - Hover amplified: [text-shadow:6px_0_#ff00ff,-6px_0_#00ffff]
   - Apply to all headings and interactive elements

2. Scanline texture overlay:
   - bg-[repeating-linear-gradient(0deg,transparent,transparent_2px,rgba(0,255,255,0.03)_2px,rgba(0,255,255,0.03)_4px)]
   - As absolute inset-0 pseudo-layer, pointer-events-none

3. Solid-block offset shadows (replace all standard shadows):
   - Buttons: shadow-[4px_4px_0_#ff00ff], hover invert shadow-[-4px_-4px_0_#ffff00]
   - Focus: shadow-[4px_4px_0_#ff00ff,-4px_-4px_0_#00ffff]
   - Never use shadow-sm / shadow-md / shadow-lg

4. Left-border markers (cards):
   - border-l-4 ~ border-l-8 border-[#ff00ff]
   - Hover swap: hover:border-[#00ffff]

5. Horizontal displacement bands: full-width color bars crossing elements
6. Data corruption blocks: scattered semi-transparent color rectangles

## Interaction Rules

- All state changes use transition-none to simulate frame drops, no smooth transitions
- Hover trio:
  1. Rapid foreground/background inversion (e.g., hover:bg-[#00ffff] hover:text-[#0a0a0a])
  2. RGB offset amplified to 6px
  3. Micro-shift hover:translate-x-1 or hover:-translate-x-1
- Active tear: active:skew-x-[-15deg] active:scale-y-90 active:shadow-none
- Focus: focus:border-[#00ffff] + solid-block offset shadow, focus:outline-none

## Responsive Design

- Heading size progression: text-2xl md:text-4xl lg:text-6xl
- Layout breakpoint switch: flex-col md:flex-row
- Spacing progression: px-6 md:px-12, py-8 md:py-16
- Hero minimum height: min-h-[60vh]

## Component Pattern Quick Reference

- Button: bg-[#0a0a0a] border-2 border-[#00ffff] + solid-block shadow + transition-none + active tear
- Card: bg-[#0a0a0a] border-l-8 + scanline pseudo-layer + group hover linkage
- Input: bg-[#0a0a0a] border-2 border-[#333333] + focus cyan border + offset shadow
- Nav: border-b-4 border-[#ff00ff] + hover skew-distorted links
- Status indicator: w-3 h-3 solid color block + hover color swap + animate-ping

## Absolutely Forbidden

- Any rounded corners (rounded-lg/xl/full) -- rounded-none only
- Standard soft shadows (shadow-sm/md/lg) -- solid-block offset shadows only
- Serif or sans-serif fonts -- font-mono exclusively
- Frosted glass (backdrop-blur)
- Smooth transition curves (ease-in-out, spring, duration-300+)
- Any color outside CMY + red + black/white/gray
- Gradient backgrounds (linear-gradient only for scanline textures)
```

---

## Colors

- **Primary**: `#00ffff`
- **Secondary**: `#0a0a0a`
- **Accent**: `#ff00ff`, `#ffff00`, `#ffffff`, `#ff0506`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#00ffff]/20`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[2px_0_#ff00ff,-2px_0_#ffff00]`
- Medium: `shadow-[3px_0_#ff00ff,-3px_0_#ffff00]`
- Large: `shadow-[6px_0_#ff00ff,-6px_0_#ffff00]`
- Hover: `hover:shadow-[6px_0_#ff00ff,-6px_0_#ffff00]`

### Interaction
- Transition: `transition-all duration-100 ease-in-out`
- Hover Translate: `hover:translate-x-[1px] hover:translate-y-[1px]`


- Active: `active:translate-x-[1px] active:translate-y-[1px]`
- Focus: `focus:shadow-[0_0_10px_#00ffff30,3px_0_#ff00ff20,-3px_0_#ffff0020]`

### Typography
- Heading: `font-mono font-bold uppercase tracking-widest`
- Body: `font-mono`
- Mono: `font-mono`
- Hero size: `text-6xl md:text-8xl lg:text-9xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-1 md:gap-2` / `gap-2 md:gap-4` / `gap-4 md:gap-6`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `font-serif`
- `font-sans`
- `bg-pink-50`
- `bg-pink-100`
- `bg-rose-50`
- `text-pink-400`
- `text-rose-400`
- `backdrop-blur-md`
- `backdrop-blur-sm`

---

## Components

### Button

故障风格按钮，带RGB通道分离阴影和撕裂 active 效果

```tsx
<button className="group relative px-8 py-3 bg-[#0a0a0a] text-white font-mono font-black uppercase tracking-[0.2em] border-2 border-[#00ffff] shadow-[4px_4px_0_#ff00ff] hover:bg-[#00ffff] hover:text-[#0a0a0a] hover:shadow-[-4px_-4px_0_#ffff00] active:skew-x-[-15deg] active:scale-y-90 active:shadow-none transition-none overflow-hidden">
  <span className="absolute inset-0 w-full h-[2px] bg-white opacity-0 group-hover:opacity-100 group-hover:animate-pulse top-1/2 -translate-y-1/2" />
  <span className="relative z-10 group-hover:[text-shadow:2px_0_#ff00ff,-2px_0_#000000] transition-none">
    EXECUTE.EXE
  </span>
</button>
```

### Card

数据损坏面板，带扫描线纹理和信号监控状态

```tsx
<div className="group p-8 bg-[#0a0a0a] border-l-8 border-[#ff00ff] hover:border-[#00ffff] transition-none relative overflow-hidden flex flex-col">
  <div className="absolute inset-0 bg-[repeating-linear-gradient(0deg,transparent,transparent_2px,rgba(0,255,255,0.08)_2px,rgba(0,255,255,0.08)_4px)] opacity-0 group-hover:opacity-100 pointer-events-none transition-none" />
  <h3 className="text-2xl font-mono font-black text-white uppercase mb-3 transition-none group-hover:[text-shadow:3px_0_#ff00ff,-3px_0_#00ffff] group-hover:translate-x-1">
    SYS_FAILURE
  </h3>
  <p className="text-[#a0a0a0] font-mono text-sm leading-relaxed transition-none group-hover:text-white group-hover:-translate-x-1">
    ERR: MEMORY_CORRUPTION at 0x00A4. Visual matrices desynchronized. Proceed with extreme caution.
  </p>
  <div className="mt-6 pt-4 border-t-2 border-[#333333] group-hover:border-[#ff00ff] transition-none flex items-center justify-between z-10">
    <span className="text-[#ff00ff] text-xs font-black uppercase group-hover:text-[#ffff00] transition-none">
      Status: Offline
    </span>
    <span className="w-3 h-3 bg-[#00ffff] group-hover:bg-[#ff0000] group-hover:animate-ping transition-none" />
  </div>
</div>
```

### Input

终端风格输入框，带RGB分离焦点偏移阴影

```tsx
<div className="w-full flex flex-col gap-2">
  <label className="text-[#ff00ff] font-mono font-bold uppercase tracking-widest text-xs">
    Inject_Payload
  </label>
  <input type="text" placeholder="ENTER OVERRIDE CODE..." className="w-full px-4 py-3 bg-[#0a0a0a] border-2 border-[#333333] text-[#ffffff] font-mono focus:border-[#00ffff] focus:shadow-[4px_4px_0_#ff00ff,-4px_-4px_0_#00ffff] focus:-translate-x-1 focus:translate-y-1 focus:outline-none transition-none placeholder:text-[#333333]" />
</div>
```

---

## Component Recipes


### Button

Glitch-style button with RGB channel split shadow and scan line texture

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, magenta, outline

### Card

Corrupted data panel with displacement band border and scan line texture

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, cyan, magenta, yellow

### Input

Terminal-style input with RGB split focus glow and scan line texture

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, magenta

### Corrupted Image

Image frame with RGB shift and corruption effect classes

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, heavy, subtle

### Static Noise

Panel with static noise texture overlay

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, dense, sparse

### Glitch Text

Text container with glitch animation classes and RGB channel split

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: cyan, magenta, yellow

### Broken Grid

Container with intentionally misaligned grid aesthetic

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, shifted, fragmented

### Signal Meter

Signal strength meter with segmented bars

**Parameters**:
- `level` (select): Level [default: 3]

**Variants**: default, weak, strong

---

## Example Prompts


### Glitch Art Landing Page

Digital glitch landing page with RGB split title and data corruption panels

```
Use Glitch Art style to create a cyberpunk terminal landing page:
1. Background: pure black with scan line overlay and VHS tracking error lines
2. Title: large mono font with 3-layer RGB channel split (cyan/magenta/yellow offsets)
3. Cards: dark panels with left border accent and displacement band top borders
4. Only use cyan, magenta, yellow on black -- no other colors
5. Include signal monitor panel with hex readouts and progress bars
6. All elements use sharp corners (rounded-none) and RGB split shadows
```

### SaaS Landing Page

Generate a SaaS product landing page in Glitch Art style

```
Create a SaaS landing page using Glitch Art style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Glitch Art style

```
Create a portfolio showcase page using Glitch Art style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Glitch Art Global Styles */

:root {
  --glitch-cyan: #00ffff;
  --glitch-magenta: #ff00ff;
  --glitch-yellow: #ffff00;
  --glitch-black: #0a0a0a;
  --glitch-white: #ffffff;
}

/* Scan line overlay */
.glitch-scanlines::after {
  content: "";
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0, 255, 255, 0.03) 2px,
    rgba(0, 255, 255, 0.03) 4px
  );
  pointer-events: none;
}

/* RGB split text effect using data-text attribute */
.glitch-rgb {
  position: relative;
}
.glitch-rgb::before {
  content: attr(data-text);
  position: absolute;
  top: 3px;
  left: 5px;
  color: var(--glitch-magenta);
  opacity: 0.5;
  clip-path: inset(0 0 50% 0);
}
.glitch-rgb::after {
  content: attr(data-text);
  position: absolute;
  top: -3px;
  left: -5px;
  color: var(--glitch-yellow);
  opacity: 0.3;
  clip-path: inset(50% 0 0 0);
}

/* Horizontal displacement band */
.glitch-displace {
  position: relative;
}
.glitch-displace::after {
  content: "";
  position: absolute;
  left: -10px;
  right: -10px;
  top: 50%;
  height: 3px;
  background: var(--glitch-magenta);
  opacity: 0.2;
  transform: translateY(-50%);
  pointer-events: none;
}

/* VHS tracking error */
.glitch-vhs::before {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent 20%, rgba(0, 255, 255, 0.08) 40%, rgba(255, 0, 255, 0.06) 60%, transparent 80%);
  pointer-events: none;
}

/* Noise texture */
.glitch-noise::before {
  content: "";
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence baseFrequency='0.8' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.05'/%3E%3C/svg%3E");
  pointer-events: none;
}
```
