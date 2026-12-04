<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/sci-fi-hud
Markdown : https://www.stylekit.top/api/styles/sci-fi-hud/md
Registry : https://www.stylekit.top/r/sci-fi-hud.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Sci-Fi HUD (科幻HUD)

> A holographic display interface inspired by starship cockpits and tactical command centers. Deep space backgrounds, cyan glowing borders, translucent glass panels, and radar sweep animations create an immersive experience of operating high-tech equipment.

**Slug**: `sci-fi-hud`
**Type**: visual
**Keywords**: sci-fi HUD, HUD interface, heads-up display, futuristic ui, FUI, holographic ui, glowing borders, radar screen, space command center, scanline effect, sci-fi dashboard, game hud

---

## Design Philosophy

Sci-Fi HUD style draws from futuristic tech interfaces in movies and games, where "information IS the interface."

Design principles:
- Deep space background: extremely deep blue-gray backgrounds simulate a space command room
- Glowing geometry: all elements use cyan/teal glowing borders to create a holographic projection feel
- Information density: layering and modularization maintain readability of large amounts of real-time data
- Real-time dynamics: radar sweeps, data stream scrolling, and status pulses convey a "system running" feeling
- Translucent materials: panels use glassmorphism effects with backdrop blur

---

## Do's

- Use deep space backgrounds bg-[#020617] or bg-slate-950
- Panels use translucent bg-slate-900/85 backdrop-blur-xl
- Borders use glow effects border-cyan-500/30 shadow-[0_0_20px_rgba(6,182,212,0.5)]
- Text uses cool tones text-[#E5F2FF] or text-slate-300
- Use font-mono uppercase tracking-wider for a tech feel
- Corner decorations use L-shaped borders border-t-2 border-l-2
- Status indicators use glowing pulse animations
- Progress bars use gradient fills with glow sweep effects
- On interaction, corner brackets perform lock displacement (contract/expand) for Tactical Lock feel
- Scanlines on hover increase contrast or shift, simulating data overload
- Active state uses bright inner glow feedback for holographic click rather than gravity sink

## Don'ts

- Do not use light/white backgrounds
- Do not use warm tones (orange, pink, etc. -- warm colors only for warning states)
- Do not use regular shadows shadow-md (must use glow shadows)
- Do not use serif fonts
- Do not use cute/rounded design language
- Do not use large border-radius rounded-2xl+
- Do not let panel interactions only deepen regular shadows (lacks system activation feel)
- Do not let status lights remain static (HUD requires continuous pulse or flicker)

---

## AI Rules

```
STYLE: Sci-Fi HUD
TYPE: Futuristic command center interface

MUST USE:
- Deep space background: bg-[#020617] or bg-slate-950
- Semi-transparent panels: bg-slate-900/85 backdrop-blur-xl
- Cyan glow borders: border-cyan-500/30 shadow-[0_0_20px_rgba(6,182,212,0.5)]
- L-shaped corner decorations on important panels
- font-mono uppercase tracking-wider for labels
- Status indicators with pulse animation
- Scanline overlays for tech atmosphere
- Progress bars with gradient fill and glow

MUST AVOID:
- Light/white backgrounds
- Warm color schemes (except for warning/danger status)
- Regular shadows (shadow-md, shadow-lg)
- Serif fonts
- Cute/rounded design language
- Large border-radius (rounded-2xl+)

Animation & Interaction Rules:
- Tactical Lock: On hover, L-shaped corner brackets perform short lock displacement (duration-150).
- Data Overload: On hover, increase scanline visibility and glow intensity to simulate data overload.
- Holographic Pierce: Active state prioritizes bright inner glow feedback over gravity-style sinking.
- Terminal Blinking: Status lights and key indicators maintain pulse or flicker to sustain system-online feel.
```

---

## Colors

- **Primary**: `#06B6D4`
- **Secondary**: `#020617`
- **Accent**: `#0EA5E9`, `#22D3EE`, `#22C55E`, `#9e74ff`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-cyan-500/30`
- Radius: `rounded`

### Shadow
- Small: `shadow-[0_0_10px_rgba(6,182,212,0.2)]`
- Medium: `shadow-[0_0_15px_rgba(6,182,212,0.3)]`
- Large: `shadow-[0_0_25px_rgba(6,182,212,0.5)]`
- Hover: `shadow-[0_0_25px_rgba(6,182,212,0.5)]`

### Interaction
- Transition: `transition-all duration-300`

- Hover Scale: `hover:shadow-[0_0_25px_rgba(6,182,212,0.5)] hover:-translate-y-0.5`

- Active: `active:scale-95`
- Focus: `shadow-[0_0_20px_rgba(6,182,212,0.4)]`

### Typography
- Heading: `font-bold font-mono`
- Body: `font-mono`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-20`
- Container: `px-6 md:px-8`
- Card: `p-6`
- Gap: `gap-3` / `gap-6` / `gap-8`

### Forbidden Classes
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `font-serif`
- `text-pink-`
- `text-rose-`
- `bg-pink-`
- `bg-rose-`

---

## Components

### Button

半透明发光边框按钮，悬停增强辉光

```tsx
// Primary HUD Button
<button className="group relative px-8 py-3 bg-slate-900/80 border border-cyan-500/50 text-cyan-400 rounded-sm shadow-[0_0_10px_rgba(6,182,212,0.3)] hover:bg-cyan-500/10 hover:border-cyan-300 hover:text-cyan-300 hover:shadow-[0_0_20px_rgba(6,182,212,0.6),inset_0_0_10px_rgba(6,182,212,0.2)] active:scale-95 active:shadow-[inset_0_0_20px_rgba(255,255,255,0.6)] transition-all duration-150 ease-out overflow-hidden font-mono text-sm uppercase tracking-widest">
  <div className="absolute inset-0 bg-[repeating-linear-gradient(45deg,transparent,transparent_2px,rgba(6,182,212,0.1)_2px,rgba(6,182,212,0.1)_4px)] opacity-0 group-hover:opacity-100 transition-opacity duration-150" />
  <span className="relative z-10">Initialize</span>
</button>

// Active HUD Button
<button className="px-6 py-3 bg-cyan-500/20 border border-cyan-300 text-cyan-300 rounded-sm shadow-[0_0_20px_rgba(6,182,212,0.5)] font-mono text-sm uppercase tracking-widest">
  System Active
</button>

// Danger HUD Button
<button className="px-6 py-3 bg-slate-900/80 border border-red-500/40 text-red-400 rounded-sm shadow-[0_0_15px_rgba(239,68,68,0.3)] hover:border-red-400 hover:shadow-[0_0_25px_rgba(239,68,68,0.5)] transition-all duration-150 font-mono text-sm uppercase tracking-widest">
  Override
</button>
```

### Card

半透明玻璃面板，带角标锁定和扫描线过载效果

```tsx
<div className="group relative bg-slate-900/80 backdrop-blur-xl border border-cyan-500/20 rounded-sm p-8 shadow-[0_4px_24px_rgba(0,0,0,0.6)] hover:border-cyan-400/60 hover:shadow-[0_0_30px_rgba(6,182,212,0.25)] transition-all duration-200 cursor-crosshair">
  {/* L-shaped corner lock animation */}
  <div className="absolute top-0 left-0 w-4 h-4 border-t-2 border-l-2 border-cyan-500 group-hover:-translate-x-1 group-hover:-translate-y-1 group-hover:border-cyan-300 transition-all duration-150" />
  <div className="absolute top-0 right-0 w-4 h-4 border-t-2 border-r-2 border-cyan-500 group-hover:translate-x-1 group-hover:-translate-y-1 group-hover:border-cyan-300 transition-all duration-150" />
  <div className="absolute bottom-0 left-0 w-4 h-4 border-b-2 border-l-2 border-cyan-500 group-hover:-translate-x-1 group-hover:translate-y-1 group-hover:border-cyan-300 transition-all duration-150" />
  <div className="absolute bottom-0 right-0 w-4 h-4 border-b-2 border-r-2 border-cyan-500 group-hover:translate-x-1 group-hover:translate-y-1 group-hover:border-cyan-300 transition-all duration-150" />

  {/* Scanline overload */}
  <div className="absolute inset-0 bg-[repeating-linear-gradient(0deg,transparent,transparent_2px,rgba(148,163,184,0.03)_2px,rgba(148,163,184,0.03)_4px)] group-hover:opacity-80 pointer-events-none rounded-sm transition-opacity duration-150" />

  <div className="relative z-10">
    <div className="flex items-center gap-3 mb-5">
      <div className="w-2 h-2 bg-cyan-500 shadow-[0_0_8px_rgba(6,182,212,1)] group-hover:bg-cyan-300 group-hover:animate-pulse" />
      <h3 className="text-cyan-500 font-mono text-xs uppercase tracking-[0.2em] group-hover:text-cyan-300 transition-colors">
        System Module
      </h3>
    </div>
    <h4 className="text-white text-xl font-mono font-bold mb-3 group-hover:drop-shadow-[0_0_8px_rgba(255,255,255,0.5)] transition-all duration-200">
      Subsystem Status
    </h4>
    <p className="text-slate-400 text-sm font-mono leading-relaxed group-hover:text-slate-300 transition-colors duration-200">
      &gt; Quantum core operating at optimal efficiency.
      <br/>&gt; Awaiting command input...
    </p>
  </div>
</div>
```

### Input

深色背景输入框，发光聚焦效果

```tsx
<div className="space-y-2">
  <label className="block text-cyan-400 font-mono text-xs uppercase tracking-widest">Access Code</label>
  <div className="relative">
    <input
      type="text"
      className="w-full px-4 py-3 bg-slate-950 border border-cyan-500/30 rounded text-[#E5F2FF] font-mono text-sm placeholder:text-slate-600 focus:outline-none focus:border-cyan-400 focus:shadow-[0_0_15px_rgba(6,182,212,0.3)] transition-all duration-300"
      placeholder="Enter command..."
    />
    <div className="absolute right-3 top-1/2 -translate-y-1/2 w-2 h-2 rounded-full bg-cyan-400 shadow-[0_0_10px_rgba(6,182,212,0.8)] animate-pulse" />
  </div>
</div>
```

---

## Component Recipes


### Button

Tech HUD button with cyan glow and monospace text

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, ghost

### Card

Dark HUD panel with cyan border glow

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default

### Input

Dark terminal input with cyan focus glow

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

---

## Example Prompts


### Command Center Dashboard

System status, radar scan, data stream, and resource metrics

```
Create a command center dashboard using Sci-Fi HUD style:
- Deep space dark background with scanline overlay
- Top status bar with system name, time, and connection indicator
- Left panel: System status with glowing progress bars
- Right panel: Real-time data stream log with color-coded entries
- Bottom: Control buttons with hover glow effects
- L-shaped corner decorations on all major panels
- Cyan/teal color scheme with status colors
```

### SaaS Landing Page

Generate a SaaS product landing page in Sci-Fi HUD style

```
Create a SaaS landing page using Sci-Fi HUD style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Sci-Fi HUD style

```
Create a portfolio showcase page using Sci-Fi HUD style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Sci-Fi HUD Global Styles */
@layer base {
  body {
    background-color: #020617;
    color: #E5F2FF;
  }

  ::selection {
    background-color: rgba(6, 182, 212, 0.4);
    color: #E5F2FF;
  }
}

@keyframes hud-radar-sweep {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@keyframes hud-pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.6; transform: scale(1.2); }
}

@keyframes hud-data-slide {
  from { opacity: 0; transform: translateX(-10px); }
  to { opacity: 1; transform: translateX(0); }
}

@keyframes hud-bar-shine {
  from { left: -100%; }
  to { left: 100%; }
}
/* Sci-Fi HUD Design Tokens */
:root {
  --sci-fi-hud-primary: #06B6D4;
  --sci-fi-hud-secondary: #020617;
  --sci-fi-hud-accent: #0EA5E9;
  --sci-fi-hud-glow: rgba(6, 182, 212, 0.3);
}

.sci-fi-hud-card {
  position: relative;
  overflow: hidden;
}

.sci-fi-hud-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(6, 182, 212, 0.05), transparent);
  pointer-events: none;
}

.sci-fi-hud-card:hover::before {
  opacity: 1;
}

.sci-fi-hud-gradient {
  background: linear-gradient(135deg, #06B6D4, #0EA5E9);
}

.sci-fi-hud-gradient-text {
  background: linear-gradient(135deg, #06B6D4, #0EA5E9);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.sci-fi-hud-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(6, 182, 212, 0.08);
}

.sci-fi-hud-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.sci-fi-hud-animate-in {
  animation: sci-fi-hud-fade-in 0.5s ease-out both;
}
```
