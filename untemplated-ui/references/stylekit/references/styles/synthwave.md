<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/synthwave
Markdown : https://www.stylekit.top/api/styles/synthwave/md
Registry : https://www.stylekit.top/r/synthwave.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Synthwave (合成波)

> 80s retro-futuristic music aesthetic with neon pink-purple palette, grid horizon, sunset gradients, and vintage tech feel -- brimming with nostalgic visions of the future.

**Slug**: `synthwave`
**Type**: visual
**Keywords**: synthwave, retrowave, outrun, 80s retro, neon grid, grid horizon, sunset gradient, retro futurism, neon pink purple, vaporwave

---

## Design Philosophy

Synthwave is an electronic music genre and visual aesthetic originating in the mid-2000s, paying homage to 80s sci-fi films, video games, and synthesizer music.

Core principles:
- Retro-futurism: Nostalgia for the 80s vision of the future
- Neon aesthetics: Pink, purple, and cyan neon light effects
- Grid horizon: Perspective grid extending to the horizon
- Sunset gradient: Orange-pink-purple sunset sky

---

## Do's

- Use pink-purple-cyan neon palette
- Add perspective grid background
- Use sunset gradient (orange to pink to purple)
- Add neon glow effects
- Use retro-style fonts
- Add sun/mountain silhouette elements
- Arcade Pulse: neon border and glow elements use `hover:animate-pulse` or flicker on hover -- the arcade machine's CRT screen energizes when touched
- Multidimensional Neon: button uses simultaneous inset cyan + outer pink shadows `shadow-[0_0_15px_rgba(255,0,255,0.4),inset_0_0_10px_rgba(0,255,255,0.2)]` -- two neon tubes glow from opposite directions, intensify together on hover
- Virtual Grid Shift: background pixel grid uses `group-hover:opacity-30 group-hover:scale-110 transition-all duration-500` -- the virtual space expands as the player approaches
- Overvoltage Press: active state causes power surge `active:scale-90 active:bg-white active:text-black active:shadow-[0_0_50px_#ffffff]` -- all neon goes white as the circuit overloads at the moment of contact

## Don'ts

- Do not use bright white backgrounds
- Do not use modern minimalist design
- Do not omit neon glow effects
- Do not use overly formal fonts
- Do not use single-direction neon (Multidimensional Neon requires inset + outer dual-direction simultaneous glow)
- Do not change only one shadow value on hover (must intensify both inset cyan and outer pink tracks simultaneously)
- Do not retain color in active state (Overvoltage Press requires `active:bg-white active:text-black` -- overload resets everything)
- Do not animate Virtual Grid outside of group-hover (grid only activates when the player approaches)

---

## AI Rules

```
You are a Synthwave design style frontend development expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden

- Bright white backgrounds
- Modern minimalist design
- Omitting neon glow effects
- Formal fonts

## Must Follow

- Pink-purple-cyan palette from-pink-500, from-purple-500, from-cyan-500
- Dark backgrounds bg-purple-900, bg-black
- Neon glow shadow-[0_0_20px_rgba(255,0,255,0.5)]
- Grid background decorations
- Sunset gradient from-orange-500 via-pink-500 to-purple-500

## Color Palette

Primary:
- Pink: #ff00ff, from-pink-500
- Cyan: #00ffff, from-cyan-500
- Purple: #7b68ee, from-purple-500
- Orange: #ff6ec7

## Special Elements

- Perspective grid floor
- Sunset sun
- Mountain silhouettes
- Scanline effects

## Animation & Interaction Rules

- Arcade Pulse: Neon border elements use `hover:animate-pulse` -- the arcade machine's CRT screen flickers to life when touched. Only trigger on hover, never on load.
- Multidimensional Neon: Button uses simultaneous inset cyan + outer pink: `shadow-[0_0_15px_rgba(255,0,255,0.4),inset_0_0_10px_rgba(0,255,255,0.2)]` at rest. On hover BOTH intensify together: `hover:shadow-[0_0_30px_rgba(0,255,255,0.8),inset_0_0_20px_rgba(255,0,255,0.6)]`. Never single-direction neon -- two tubes always glow from opposite directions.
- Virtual Grid Shift: Background pixel grid uses `group-hover:opacity-30 group-hover:scale-110 transition-all duration-500` -- the virtual space expands as the player approaches, creating depth through the monitor glass.
- Overvoltage Press: Active state causes a power surge: `active:scale-90 active:bg-white active:text-black active:shadow-[0_0_50px_#ffffff]` -- all neon color drains to white as the circuit overloads at the moment of contact. The entire color system collapses to pure electricity.
```

---

## Colors

- **Primary**: `#ff00ff`
- **Secondary**: `#00ffff`
- **Accent**: `#ff6ec7`, `#7b68ee`, `#ff1493`, `#f67d50`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#ff00ff]/50`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-[0_0_8px_rgba(255,0,255,0.4)] md:shadow-[0_0_12px_rgba(255,0,255,0.4)]`
- Medium: `shadow-[0_0_16px_rgba(255,0,255,0.5)] md:shadow-[0_0_24px_rgba(255,0,255,0.5)]`
- Large: `shadow-[0_0_24px_rgba(255,0,255,0.6)] md:shadow-[0_0_40px_rgba(255,0,255,0.6)]`
- Hover: `hover:shadow-[0_0_32px_rgba(0,255,255,0.7)]`

### Interaction
- Transition: `transition-all duration-300 ease-in-out`

- Hover Scale: `hover:scale-105`

- Active: `active:scale-95`
- Focus: `focus:shadow-[0_0_20px_rgba(0,255,255,0.6)]`

### Typography
- Heading: `font-bold tracking-widest uppercase`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-4xl md:text-6xl lg:text-8xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-4xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-12 md:py-20 lg:py-28`
- Container: `px-4 md:px-8 lg:px-12`
- Card: `p-5 md:p-8`
- Gap: `gap-3 md:gap-4` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `rounded-none`
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `bg-[#f5f0e8]`
- `text-black`
- `text-gray-900`
- `text-[#3a3226]`
- `border-black`
- `shadow-[2px_2px_0px`
- `shadow-[4px_4px_0px`
- `bg-amber-`
- `bg-stone-`
- `bg-yellow-`
- `text-amber-`
- `text-stone-`

---

## Components

### Button

合成波风格按钮，Multidimensional Neon 双向霓虹 + Overvoltage Press `active:scale-90 active:bg-white` 过载归零 + `duration-200 ease-out`

```tsx
<button className="
  px-8 py-4
  bg-transparent
  border-2 border-[#ff00ff]
  text-[#00ffff] font-bold uppercase tracking-wider
  shadow-[0_0_15px_rgba(255,0,255,0.4),inset_0_0_10px_rgba(0,255,255,0.2)]
  hover:border-[#00ffff]
  hover:shadow-[0_0_30px_rgba(0,255,255,0.8),inset_0_0_20px_rgba(255,0,255,0.6)]
  active:scale-90
  active:bg-white active:text-black
  active:shadow-[0_0_50px_#ffffff]
  transition-all duration-200 ease-out
">
  Start
</button>
```

### Card

合成波风格卡片，Virtual Grid Shift `group-hover:scale-110 duration-500` + 强调条 `group-hover:bg-[#00ffff] group-hover:shadow-[0_0_10px_#00ffff]` + 标题渐变变色

```tsx
<div className="group relative p-8 bg-gradient-to-b from-purple-900/80 to-black/80 border border-[#ff00ff]/50 shadow-[0_0_20px_rgba(255,0,255,0.2)] overflow-hidden cursor-pointer hover:shadow-[0_0_40px_rgba(255,0,255,0.4)] transition-shadow duration-300">
  {/* Virtual grid — shifts on hover (Virtual Grid Shift) */}
  <div className="absolute inset-0 opacity-10 group-hover:opacity-30 group-hover:scale-110 transition-all duration-500" style={{backgroundImage: 'linear-gradient(rgba(255,0,255,0.4) 1px, transparent 1px), linear-gradient(90deg, rgba(255,0,255,0.4) 1px, transparent 1px)', backgroundSize: '20px 20px'}} />
  <div className="relative z-10">
    {/* Neon accent bar */}
    <div className="h-[2px] w-8 bg-[#ff00ff] shadow-[0_0_6px_#ff00ff] group-hover:bg-[#00ffff] group-hover:shadow-[0_0_10px_#00ffff] transition-colors duration-300 mb-4" />
    <h3 className="text-2xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-[#ff00ff] to-[#7b68ee] group-hover:from-white group-hover:to-[#00ffff] transition-all duration-500 mb-3">
      RETRO FUTURE
    </h3>
    <p className="text-pink-200/70">
      Back to the 80s
    </p>
  </div>
</div>
```

### Input

合成波风格输入框

```tsx
<input
  type="text"
  placeholder="Enter text..."
  className="
    w-full px-6 py-4
    bg-black/50
    border-2 border-cyan-500/50
    text-cyan-100 placeholder-cyan-500/50
    shadow-[0_0_10px_rgba(0,255,255,0.1)]
    focus:border-pink-500
    focus:shadow-[0_0_20px_rgba(255,0,255,0.3)]
    focus:outline-none
    transition-all
  "
/>
```

---

## Component Recipes


### Button

Retro-futuristic button with neon glow, gradient and dark background aesthetic

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Dark retro-futuristic card with neon border glow and synthwave palette

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, cyan, sunset

### Input

Neon-glow input on dark surface with synthwave color scheme

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, neon

---

## Example Prompts


### Retro Game Interface

80s style game UI

```
用 Synthwave 风格创建一个复古游戏界面，要求：
1. 背景：日落渐变 + 网格地板
2. 标题：霓虹发光效果
3. 按钮：霓虹边框
4. 添加太阳和山脉剪影
5. 整体复古未来感
```

### SaaS Landing Page

Generate a SaaS product landing page in Synthwave style

```
Create a SaaS landing page using Synthwave style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Synthwave style

```
Create a portfolio showcase page using Synthwave style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
/* Synthwave 全局样式 */

:root {
  --synth-pink: #ff00ff;
  --synth-cyan: #00ffff;
  --synth-purple: #7b68ee;
  --synth-orange: #ff6ec7;
}

/* 霓虹发光 */
.synth-glow {
  text-shadow:
    0 0 10px var(--synth-pink),
    0 0 20px var(--synth-pink),
    0 0 40px var(--synth-pink);
}

/* 网格地板 */
.synth-grid {
  background-image:
    linear-gradient(90deg, rgba(255, 0, 255, 0.3) 1px, transparent 1px),
    linear-gradient(rgba(255, 0, 255, 0.3) 1px, transparent 1px);
  background-size: 60px 30px;
  transform: perspective(500px) rotateX(60deg);
  transform-origin: bottom;
}

/* 日落渐变 */
.synth-sunset {
  background: linear-gradient(
    to bottom,
    #1a0533 0%,
    #4a1942 30%,
    #ff6b6b 60%,
    #feca57 100%
  );
}

/* 扫描线 */
.synth-scanlines::after {
  content: "";
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    0deg,
    rgba(0, 0, 0, 0.15) 0px,
    rgba(0, 0, 0, 0.15) 1px,
    transparent 1px,
    transparent 2px
  );
  pointer-events: none;
}
@keyframes synthwave-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes synthwave-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.synthwave-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 0, 255, 0.08);
}

.synthwave-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.synthwave-animate-in {
  animation: synthwave-fade-in 0.5s ease-out both;
}
```
