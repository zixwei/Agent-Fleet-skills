<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/visual-novel
Markdown : https://www.stylekit.top/api/styles/visual-novel/md
Registry : https://www.stylekit.top/r/visual-novel.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Visual Novel (视觉小说风)

> A design style inspired by ADV visual novel game UI, featuring semi-transparent dialogue panels, character nameplate badges, ornate corner decorations, branching choice buttons, and save screen interfaces for an immersive interactive storytelling experience.

**Slug**: `visual-novel`
**Type**: visual
**Keywords**: visual novel, visual novel UI, dialogue box, ADV game, character sprite, dating sim interface, choice buttons, interactive fiction, game UI design, anime game UI, nameplate badge

---

## Design Philosophy

Visual Novel style originates from the UI design of Japanese ADV (Adventure) visual novel games, emphasizing narrative immersion and character interaction.

Core principles:
- ADV dialogue system: Bottom-fixed semi-transparent dark panels carrying character dialogue text
- Character nameplate badges: Colored small labels above the dialogue box identifying the speaking character
- Ornate corner decorations: L-shaped decorative lines at the four corners of dialogue panels, creating an elegant frame feel
- Branching choice buttons: Center-aligned frosted glass buttons representing story branches
- Scene atmosphere rendering: Sky gradients, silhouettes, and soft light create time and emotional atmosphere
- Save screen design: Dark panels with ornate corners, containing input fields and action buttons

---

## Do's

- Use semi-transparent dark panels bg-[#1a202c]/85 as dialogue boxes
- Use semi-transparent light panels bg-white/70 as info cards
- Add frosted glass effect backdrop-blur-md to all panels
- Use serif font font-serif for narrative/dialogue text
- Use sans-serif font font-sans for UI labels and buttons
- Add character nameplate badges (colored small labels inline-block px-3 py-0.5 bg-[color] rounded-sm)
- Add L-shaped ornate corners to dialogue panels (border-l/t/r/b combinations)
- Use rounded-lg corners to maintain soft interface feel

## Don'ts

- No heavy brutalist borders (border-4+)
- No neon RGB split shadow effects
- No pixel art style or monospace fonts for main content
- No pure black background bg-black
- No all-caps wide-tracking terminal-style text
- No sharp corners rounded-none (except nameplate rounded-sm)

---

## AI Rules

```
You are a Visual Novel design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Heavy brutalist borders (border-4+)
- Neon glow or RGB split shadow effects
- Pixel art style elements
- Harsh, highly saturated neon colors
- Monospace fonts for main content
- Pure black backgrounds
- Sharp edges without rounding (rounded-none)
- Terminal-style uppercase with tracking-widest

## Must Follow

- Dark dialog panels: bg-[#1a202c]/85 with backdrop-blur-md
- Light info panels: bg-white/70 with backdrop-blur-md
- Serif font for all narrative/dialog text (font-serif)
- Sans-serif font for UI elements (font-sans font-medium)
- Rounded corners: rounded-lg on all panels and buttons
- Soft shadows: shadow-sm, shadow-md
- Ornate L-shaped corner decorations on dialog panels
- Character nameplate badges: colored inline-block with rounded-sm

## Color Palette

Primary:
- Slate: #4a5568 (text, borders)
- Light BG: #f7fafc (page background)
- Dark Panel: #1a202c (dialog backgrounds at /85 or /90 opacity)
- Indigo: #6366f1 (primary accent, nameplates, borders)
- Pink: #ec4899 (secondary accent, alternate nameplates)
- Emerald: #10b981 (tertiary accent, alternate nameplates)

## Unique Elements

- ADV-format dialogue panel: dark semi-transparent panel fixed to bottom with ornate corner decorations and character nameplate
- Character nameplate badges: small colored rectangle positioned overlapping the card border (absolute -top-3 left-6)
- Ornate corner decorations: L-shaped border patterns (border-l + border-t) at panel corners
- Choice button grid: full-width frosted glass buttons with ChevronRight icon and left-aligned text
- Scene background: sky gradient with character silhouettes (rounded-t-full ellipse shapes)
- Save screen panel: dark panel with ornate corners, form inputs, and dual action buttons

## Animation & Interaction Rules
- Dialogue Focus: Simulates in-game "choice branches." On hover over choice buttons, deepen background blur (backdrop-blur) and overlay a very subtle white or theme-color gradient (e.g., hover:bg-white/10), creating an immersive spotlight effect on the selected option.
- Cursor Prompt: On hover, reveal a small indicator (e.g., triangle or diamond) to the left of text with a slight displacement animation (opacity-0 -translate-x-2 group-hover:opacity-100 group-hover:translate-x-0), faithfully recreating visual novel UI characteristics.
- Sprite Breathing: Transition animations must be extremely smooth (duration-300 ease-in-out). On card hover, allow very subtle and slow upward float (hover:-translate-y-0.5), simulating the breathing motion of game character sprites.
- Story Text: On click (:active), choice boxes can shift slightly horizontally (active:translate-x-2) to indicate confirmation, rather than traditional press-down.
```

---

## Colors

- **Primary**: `#4a5568`
- **Secondary**: `#f7fafc`
- **Accent**: `#6366f1`, `#ec4899`, `#10b981`, `#d948bb`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#4a5568]/10`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-lg`
- Hover: `hover:shadow-lg`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`
- Hover Translate: `hover:-translate-y-1`

- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_0_12px_#6366f120]`

### Typography
- Heading: `font-serif font-medium`
- Body: `font-sans leading-relaxed`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `border-4`
- `border-8`
- `rounded-none`
- `font-mono`
- `shadow-[3px_0_`
- `shadow-[0_0_30px`
- `bg-[#0a0a0a]`
- `bg-black`
- `text-[#00ffff]`
- `text-[#ff00ff]`
- `uppercase tracking-widest`

---

## Components

### Button

视觉小说选项按钮，毛玻璃分支选择

```tsx
<button className="group relative w-full px-8 py-4 bg-[#1a202c]/60 backdrop-blur-md text-[#e2e8f0] font-sans text-lg text-left rounded-lg border border-[#6366f1]/30 hover:bg-[#6366f1]/20 hover:border-[#6366f1]/60 hover:text-white hover:-translate-y-0.5 active:translate-x-2 transition-all duration-300 ease-out overflow-hidden">
  {/* 选中高光扫过 */}
  <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/5 to-transparent -translate-x-full group-hover:translate-x-full transition-transform duration-700 ease-out" />
  <div className="flex items-center gap-3 relative z-10">
    <span className="opacity-0 -translate-x-2 group-hover:opacity-100 group-hover:translate-x-0 text-[#6366f1] transition-all duration-300">
      ▶
    </span>
    <span>"I should go to the rooftop and watch the sunset."</span>
  </div>
</button>
```

### Card

ADV对话面板，带铭牌和装饰边角

```tsx
<div className="relative mt-6">
  {/* 角色名牌 */}
  <div className="absolute -top-4 left-6 px-6 py-1.5 bg-gradient-to-r from-[#6366f1] to-[#4f46e5] rounded-t-md rounded-br-md shadow-[0_4px_10px_rgba(99,102,241,0.3)] z-10">
    <span className="text-white font-sans font-bold tracking-wide">Sakura</span>
  </div>

  {/* 对话主面板 */}
  <div className="group bg-[#1a202c]/85 backdrop-blur-xl rounded-xl p-8 pt-10 border border-[#6366f1]/20 shadow-[0_8px_32px_rgba(0,0,0,0.5)] hover:border-[#6366f1]/40 hover:bg-[#1a202c]/90 hover:-translate-y-0.5 transition-all duration-500 ease-out cursor-text">
    {/* L形装饰边角 */}
    <div className="absolute top-3 left-3 w-4 h-4 border-l border-t border-[#6366f1]/30" />
    <div className="absolute top-3 right-3 w-4 h-4 border-r border-t border-[#6366f1]/30" />
    <div className="absolute bottom-3 left-3 w-4 h-4 border-l border-b border-[#6366f1]/30" />
    <div className="absolute bottom-3 right-3 w-4 h-4 border-r border-b border-[#6366f1]/30" />
    <div className="absolute bottom-4 right-6 opacity-0 group-hover:opacity-100 group-hover:animate-bounce text-[#6366f1] transition-opacity duration-300">
      ▼
    </div>
    <p className="text-white/90 font-serif text-xl leading-relaxed tracking-wide">
      "The cherry blossoms are beautiful this time of year... Do you think we'll be able to see them together again next spring?"
    </p>
  </div>
</div>
```

### Input

存档界面输入框，暗色毛玻璃风格

```tsx
<input
  type="text"
  placeholder="Enter your name..."
  className="
    w-full px-4 py-3
    bg-white/[0.06]
    border border-[#6366f1]/20
    rounded-lg
    text-white placeholder-white/25
    font-sans
    backdrop-blur-sm
    focus:border-[#6366f1]/50
    focus:shadow-[0_0_12px_#6366f120]
    focus:outline-none
    transition-all duration-300
  "
/>
```

---

## Component Recipes


### Button

Visual novel choice button with frosted glass effect and subtle hover glow

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, choice, pink

### Card

Semi-transparent dialog panel with frosted glass and optional character nameplate

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]
- `ornateCorners` (boolean): Ornate Corners

**Variants**: light, dialog, narrator, scene

### Input

Clean input with soft focus glow, designed for character name entry and save screen forms

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: light, dark, pink

### Dialogue Box

VN-style dialogue box with semi-transparent background

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, narrator, thought

### Choice Panel

Choice selection panel with hover highlight

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, highlighted, locked

### Character Slot

Character portrait frame/slot

**Parameters**:
- `position` (select): Position [default: center]

**Variants**: default, active, faded

### Save Slot Card

Save/load slot card with timestamp area

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: default, empty, current

### Scene Fade

Scene transition overlay panel

**Parameters**:
- `visible` (boolean): Visible [default: true]

**Variants**: fadeBlack, fadeWhite, dissolve

---

## Example Prompts


### Visual Novel Dialog Page

ADV-format interactive dialog page with nameplate badges and ornate corners

```
Use Visual Novel style to create an interactive story page:
1. Scene: full-screen sky gradient with character silhouettes at bottom
2. ADV dialog panel: semi-transparent dark panel at bottom with ornate L-shaped corner decorations
3. Character nameplate: colored badge above the dialog box text
4. Choice buttons: full-width frosted glass panels with hover glow and right arrow
5. Cards: scene chapter cards with header image area and nameplate badge overlapping the border
6. Form: save screen with ornate corner frame, dark backdrop, and dual-color labeled inputs
```

### SaaS Landing Page

Generate a SaaS product landing page in Visual Novel style

```
Create a SaaS landing page using Visual Novel style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Visual Novel style

```
Create a portfolio showcase page using Visual Novel style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Visual Novel Global Styles */

:root {
  --vn-slate: #4a5568;
  --vn-light: #f7fafc;
  --vn-indigo: #6366f1;
  --vn-pink: #ec4899;
  --vn-emerald: #10b981;
  --vn-dark: #1a202c;
}

/* Dialog box fade-in */
.vn-dialog {
  animation: vnFadeUp 0.5s ease-out;
}
@keyframes vnFadeUp {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Text typewriter effect */
.vn-typewriter {
  overflow: hidden;
  border-right: 2px solid var(--vn-indigo);
  white-space: nowrap;
  animation: vnType 3s steps(40, end), vnBlink 0.75s step-end infinite;
}
@keyframes vnType {
  from { width: 0; }
  to { width: 100%; }
}
@keyframes vnBlink {
  from, to { border-color: transparent; }
  50% { border-color: var(--vn-indigo); }
}

/* Ornate corner decoration frame */
.vn-ornate-frame {
  position: relative;
}
.vn-ornate-frame::before,
.vn-ornate-frame::after {
  content: "";
  position: absolute;
  width: 16px;
  height: 16px;
  pointer-events: none;
}
.vn-ornate-frame::before {
  top: 8px;
  left: 8px;
  border-left: 2px solid rgba(99, 102, 241, 0.4);
  border-top: 2px solid rgba(99, 102, 241, 0.4);
}
.vn-ornate-frame::after {
  top: 8px;
  right: 8px;
  border-right: 2px solid rgba(99, 102, 241, 0.4);
  border-top: 2px solid rgba(99, 102, 241, 0.4);
}

/* Character nameplate badge */
.vn-nameplate {
  display: inline-block;
  padding: 2px 12px;
  border-radius: 2px;
  font-size: 0.75rem;
  font-weight: 600;
  color: white;
}

/* Choice button hover glow */
.vn-choice:hover {
  box-shadow: 0 0 15px rgba(99, 102, 241, 0.15);
}

/* Scene gradient overlay */
.vn-scene-sunset {
  background: linear-gradient(180deg, #4a6fa5 0%, #7b9cc7 40%, #c4a882 70%, #e8c19a 100%);
}
```
