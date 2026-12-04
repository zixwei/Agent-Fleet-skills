<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/pixel-anime
Markdown : https://www.stylekit.top/api/styles/pixel-anime/md
Registry : https://www.stylekit.top/r/pixel-anime.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Pixel Anime (像素动漫风)

> Merging classic JRPG game UI with pixel anime aesthetics, featuring RPG dialogue boxes, status bars, pixel borders, and NES color palette for a nostalgic 8-bit game interface style.

**Slug**: `pixel-anime`
**Type**: visual
**Keywords**: pixel anime, JRPG ui, retro game ui, rpg dialogue box, 8-bit interface, 16-bit menu, NES color palette, pixel borders, game hud design, retro rpg aesthetic

---

## Design Philosophy

Pixel Anime merges classic JRPG game UI with pixel-art anime aesthetics. Every element feels like it belongs in a 16-bit RPG menu screen.

Core principles:
- RPG Dialogue Boxes: Window frames with chunky borders and corner block decorations, referencing Final Fantasy and Dragon Quest menu systems
- Health/Status Bars: HP, MP, and EXP progress bars with pixel-precise flat fills and bordered containers
- Pixel Borders: All borders are 2px+ solid with hard edges, using image-rendering: pixelated where applicable
- NES/SNES Palette: Limited color palette of bold primary colors (blue, red, gold, green) on deep purple backgrounds
- Step-based Interactions: Hover states use translate-x/y in pixel-aligned steps, not smooth transforms
- Blinking Cursor: Selection arrows and continue prompts use blinking pixel arrows

---

## Do's

- Use RPG dialogue box frames with 4px borders and corner block decorations
- Include HP/MP/EXP status bar UI elements with flat fills
- Apply hard offset shadows (4px_4px_0px) for pixel depth
- Use monospace font exclusively for all text
- Keep interactions step-based (translate-x/y in 2px increments)
- Use NES-palette colors: blue #4a90d9, red #ff6b6b, gold #ffd93d, green #50c878
- Add pixel corner block decorations on major containers
- Framerate Drop: use duration-75 ease-linear for all transitions to simulate 15fps GBA/NDS-era animation cadence
- Blocky Aura: hover glow must be hard-edge multi-directional colored shadows with zero blur: hover:shadow-[4px_4px_0_#ffd93d,-2px_-2px_0_#ffd93d]
- Anime Action: button active state applies squash-and-stretch active:scale-x-110 active:scale-y-90 -- classic Japanese animation physics on press
- Corner Blink: card corner pixel squares use group-hover:animate-pulse to simulate game UI idle standby animation; never animate in non-hover state

## Don'ts

- Never use smooth gradients (linear-gradient, radial-gradient)
- Never use rounded corners (rounded-lg/xl/full)
- Never use blur effects (blur, backdrop-blur)
- Never use serif fonts
- Never use soft shadows (shadow-sm/md/lg/xl)
- Never use ease-in-out or ease curves -- only ease-linear or transition-none (pixel animations are abrupt, not organic)
- Never use blurred glow shadows for the Blocky Aura effect -- zero blur is mandatory for 8-bit authenticity
- Never trigger Corner Blink animation outside of group-hover state -- idle blinking on load creates visual noise

---

## AI Rules

```
You are a Pixel Anime design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Smooth gradients (linear-gradient, radial-gradient for decoration)
- Rounded corners (rounded-lg, rounded-xl, rounded-full)
- Blur effects (blur, backdrop-blur)
- Serif fonts
- Soft shadows (shadow-sm, shadow-md, shadow-lg, shadow-xl)

## Must Follow

- Dark purple background: bg-[#2d1b69] as primary, bg-[#1a1040] as secondary
- RPG dialogue box frames with 2-4px borders and corner block decorations
- HP/MP/EXP status bar UI elements with flat color fills
- Hard offset pixel shadows: shadow-[4px_4px_0px_#1a1040]
- Monospace font: font-mono for ALL text
- Bold 2px borders: border-2 border-[#1a1040]
- Flat colors only, no gradients
- Step-based hover: hover:translate-x-[2px] hover:translate-y-[2px]
- Linear easing: ease-linear, duration-75

## Color Palette (NES-inspired)

Primary:
- Pixel Blue: #4a90d9
- Dark Purple: #2d1b69
- Deep Dark: #1a1040
- Pixel Red: #ff6b6b
- Pixel Gold: #ffd93d
- Pixel Green: #50c878
- Light Text: #e0e0ff

## Unique Elements

- RPG dialogue box frame with corner block decorations
- HP/MP/EXP status bar progress indicators
- Pixel-grid background pattern (8px grid)
- Blinking pixel arrow cursor/continue indicators
- Step-based pixel-aligned hover translations

## Animation & Interaction Rules

- Framerate Drop: All transitions must use duration-75 ease-linear to simulate 15fps GBA/NDS-era animation. Never use ease-in-out or smooth bezier curves -- pixel animations are abrupt state changes.
- Blocky Aura: Hover glow must use multi-directional hard-edge colored shadows with zero blur: hover:shadow-[4px_4px_0_#ffd93d,-2px_-2px_0_#ffd93d]. No blur() or drop-shadow() ever.
- Anime Action: Button active state applies squash-and-stretch: active:scale-x-110 active:scale-y-90 -- Japanese animation physics on press, not a translate drop.
- Corner Blink: Card corner pixel squares must use group-hover:animate-pulse to simulate idle game UI animation. Never animate in non-hover state -- blink only when the player's cursor is over the card.
```

---

## Colors

- **Primary**: `#4a90d9`
- **Secondary**: `#2d1b69`
- **Accent**: `#ff6b6b`, `#ffd93d`, `#50c878`, `#a98d16`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-[#1a1040]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-[2px_2px_0px_#1a1040]`
- Medium: `shadow-[4px_4px_0px_#1a1040]`
- Large: `shadow-[6px_6px_0px_#1a1040]`
- Hover: `hover:shadow-[6px_6px_0px_#1a1040]`

### Interaction
- Transition: `transition-all duration-150 ease-linear`
- Hover Translate: `hover:translate-x-[2px] hover:translate-y-[2px]`


- Active: `active:translate-x-[4px] active:translate-y-[4px] active:shadow-none`
- Focus: `focus:shadow-[2px_2px_0px_#4a90d9]`

### Typography
- Heading: `font-mono font-bold uppercase tracking-wider`
- Body: `font-mono text-[#e0e0ff]/80`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-xs md:text-sm`
- Small: `text-[10px] md:text-xs`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-4 md:p-6`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `bg-gradient-to-r`
- `bg-gradient-to-b`
- `bg-gradient-to-br`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `backdrop-blur`
- `backdrop-blur-sm`
- `backdrop-blur-md`
- `font-serif`

---

## Components

### Button

Pixel anime button with Blocky Aura multi-shadow hover + Anime Action squash-and-stretch on press

```tsx
<button className="
  px-6 py-3
  bg-[#4a90d9] text-white
  font-mono font-bold uppercase tracking-widest
  border-2 border-[#1a1040]
  shadow-[4px_4px_0_#1a1040]
  hover:bg-[#5aa0e9]
  hover:shadow-[4px_4px_0_#ffd93d,-2px_-2px_0_#ffd93d]
  hover:-translate-y-1
  active:scale-x-110 active:scale-y-90
  active:translate-x-[4px] active:translate-y-[4px]
  active:shadow-none
  transition-all duration-75 ease-linear
">
  ATTACK
</button>
```

### Card

Card with Corner Blink pixel squares on group-hover + Blocky Aura shadow shift

```tsx
<div className="group relative p-6 bg-[#1a1040] border-2 border-[#4a90d9] shadow-[6px_6px_0_#1a1040] hover:shadow-[8px_8px_0_#4a90d9] hover:-translate-y-1 hover:-translate-x-1 transition-all duration-75 ease-linear cursor-pointer">
  {/* Corner pixels — blink on hover (Corner Blink) */}
  <div className="absolute -top-[6px] -left-[6px] w-[12px] h-[12px] bg-[#4a90d9] border-2 border-[#1a1040] group-hover:bg-[#ffd93d] group-hover:animate-pulse transition-colors duration-75" />
  <div className="absolute -top-[6px] -right-[6px] w-[12px] h-[12px] bg-[#4a90d9] border-2 border-[#1a1040] group-hover:bg-[#ffd93d] group-hover:animate-pulse transition-colors duration-75" />
  <div className="absolute -bottom-[6px] -left-[6px] w-[12px] h-[12px] bg-[#4a90d9] border-2 border-[#1a1040] group-hover:bg-[#ffd93d] group-hover:animate-pulse transition-colors duration-75" />
  <div className="absolute -bottom-[6px] -right-[6px] w-[12px] h-[12px] bg-[#4a90d9] border-2 border-[#1a1040] group-hover:bg-[#ffd93d] group-hover:animate-pulse transition-colors duration-75" />
  <div className="relative">
    <h3 className="text-2xl font-mono font-bold text-[#ffd93d] uppercase mb-2 group-hover:text-white transition-colors duration-75">
      QUEST LOG
    </h3>
    <p className="text-[#e0e0ff]/70 font-mono text-sm group-hover:text-[#ffd93d] transition-colors duration-75">
      &gt; A new adventure awaits! Press A to continue...
    </p>
  </div>
</div>
```

### Input

Input with pixel border, blinking cursor effect, and monospace text

```tsx
<input
  type="text"
  placeholder="ENTER NAME..."
  className="
    w-full px-4 py-3
    bg-[#1a1040]
    border-2 border-[#4a90d9]
    text-[#e0e0ff] placeholder-[#e0e0ff]/40
    font-mono
    focus:border-[#ffd93d]
    focus:shadow-[2px_2px_0px_#4a90d9]
    focus:outline-none
    transition-all duration-150 ease-linear
    caret-[#ffd93d]
  "
/>
```

---

## Component Recipes


### RPG Menu Button

Classic JRPG menu button with corner block decorations, pixel-perfect 2px borders, hard offset shadow, and step-based hover translation

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width
- `cornerBlocks` (boolean): Corner Blocks

**Variants**: primary, secondary, gold, green

### RPG Dialogue Box

Classic JRPG dialogue window with pixel frame border, inner double-border effect, and four corner block decorations at 8x8px. Referencing Final Fantasy and Dragon Quest menu systems

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]
- `cornerBlocks` (boolean): Corner Blocks [default: true]

**Variants**: default, gold, red, green

### Pixel Input

Pixel-art game input with 2px stepped border, monospace font, pixel-aligned focus shadow, and blinking gold caret

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, gold, red

### Sprite Frame

Card with pixel-art border, stepped corners, no border-radius

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, golden, dark

### Dialogue Box

RPG-style dialogue box with pixel border

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, npc, system

### Pixel Badge

Small pixel-art badge/tag with hard borders

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: blue, red, yellow, green

### HP Bar

HP/health bar with stepped pixel segments

**Parameters**:
- `value` (select): Value [default: 75]

**Variants**: hp, mp, exp

### Menu Panel

RPG menu panel with pixel-art frame

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, dark, golden

---

## Example Prompts


### JRPG Character Panel

Classic RPG-style character status panel with HP/MP bars

```
Use Pixel Anime style to create a JRPG character panel:
1. Background: dark purple with visible pixel grid overlay
2. RPG dialogue box frames with corner block decorations
3. HP/MP/EXP status bars with flat color fills
4. Character stats in monospace font, NES color palette
5. Pixel shadows and step-based button interactions
```

### SaaS Landing Page

Generate a SaaS product landing page in Pixel Anime style

```
Create a SaaS landing page using Pixel Anime style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Pixel Anime style

```
Create a portfolio showcase page using Pixel Anime style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Pixel Anime Global Styles */

:root {
  --pa-blue: #4a90d9;
  --pa-dark: #2d1b69;
  --pa-deep: #1a1040;
  --pa-red: #ff6b6b;
  --pa-gold: #ffd93d;
  --pa-green: #50c878;
  --pa-text: #e0e0ff;
}

/* RPG dialogue box frame with corner blocks */
.pa-dialog-frame {
  position: relative;
  border: 2px solid var(--pa-blue);
  background: var(--pa-deep);
}
.pa-dialog-frame::before,
.pa-dialog-frame::after {
  content: "";
  position: absolute;
  width: 8px;
  height: 8px;
  background: var(--pa-blue);
}
.pa-dialog-frame::before { top: -4px; left: -4px; }
.pa-dialog-frame::after { top: -4px; right: -4px; }

/* Pixel grid overlay */
.pa-pixel-grid::after {
  content: "";
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(26, 16, 64, 0.12) 1px, transparent 1px),
    linear-gradient(90deg, rgba(26, 16, 64, 0.12) 1px, transparent 1px);
  background-size: 8px 8px;
  pointer-events: none;
  image-rendering: pixelated;
}

/* HP/MP/EXP status bar */
.pa-status-bar {
  height: 8px;
  border: 2px solid var(--pa-deep);
  background: var(--pa-deep);
}
.pa-status-bar-fill {
  height: 100%;
  image-rendering: pixelated;
}

/* Pixel hard shadow */
.pa-shadow {
  box-shadow: 4px 4px 0px var(--pa-deep);
}

/* Blinking cursor animation */
@keyframes pa-blink {
  0%, 50% { opacity: 1; }
  51%, 100% { opacity: 0; }
}
.pa-blink {
  animation: pa-blink 1s infinite;
}
```
