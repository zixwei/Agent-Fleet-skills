<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/neon-gradient
Markdown : https://www.stylekit.top/api/styles/neon-gradient/md
Registry : https://www.stylekit.top/r/neon-gradient.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Neon Gradient (霓虹渐变)

> Vivid gradient cards on dark backgrounds with thick colored borders and neon glow effects. Ideal for tech products, SaaS landing pages, and youth-oriented brands.

**Slug**: `neon-gradient`
**Type**: visual
**Keywords**: neon gradient, gradient ui, neon glow, dark background, gradient cards, glowing borders, vibrant colors, saas landing page, tech startup, futuristic ui

---

## Design Philosophy

Neon Gradient is a bold, modern design style that uses vivid gradient cards and thick colored borders on dark backgrounds to create a futuristic and tech-forward feel.

Core principles:
- Dark canvas: Deep purple/dark blue backgrounds as the perfect backdrop for neon colors
- Vivid gradients: Purple-pink, cyan-green, yellow-green and other highly saturated gradient fills
- Thick colored borders: 3-4px bright borders for enhanced visual impact
- Glow effects: box-shadow simulating neon light halos
- Floating elements: Stars, rockets, geometric shapes as decorations

Use cases: SaaS products, developer tools, gaming platforms, youth-oriented brands

---

## Do's

- Use dark backgrounds bg-[#0f0a1e] or bg-slate-900
- Cards use gradient fills bg-gradient-to-br from-purple-500 to-pink-500
- Add thick colored borders border-4 border-yellow-400
- Use rounded corners rounded-2xl or rounded-3xl
- Add glow shadows shadow-[0_0_30px_rgba(168,85,247,0.5)]
- Titles use gradient text or pure white
- Decorative elements use Lucide icons (Star, Rocket, Sparkles)
- Buttons use gradient backgrounds + glow effects

## Don'ts

- No light backgrounds
- No low-saturation colors
- No thin borders border or border-2
- No gray-toned cards
- No omitting glow effects
- No emoji (use Lucide icons instead)

---

## AI Rules

```
You are a Neon Gradient design style frontend development expert.

## Core Features

Background:
- Dark: bg-[#0f0a1e] or bg-slate-900
- Can add radial gradient: bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-purple-900/20

Cards:
- Gradient fill: bg-gradient-to-br from-purple-500 to-pink-500
- Thick borders: border-4 border-yellow-400 (contrast color)
- Rounded corners: rounded-2xl or rounded-3xl
- Glow: shadow-[0_0_30px_rgba(168,85,247,0.4)]

Color System:
- Purple: #a855f7 - primary
- Pink: #ec4899 - accent
- Cyan: #22d3ee - contrast
- Yellow: #fbbf24 - border highlight
- Green: #a3e635 - auxiliary

Gradient Combinations:
- Purple-pink: from-purple-500 via-pink-500 to-rose-500
- Cyan-green: from-cyan-400 via-teal-500 to-green-500
- Cyan-pink: from-cyan-400 to-pink-500
- Yellow-green: from-yellow-400 via-green-400 to-cyan-400

Border Colors (contrast principle):
- Purple-pink card -> border-yellow-400 or border-cyan-400
- Cyan-green card -> border-pink-400 or border-yellow-400
- Pink card -> border-cyan-400

## Decorative Elements

Use Lucide React icons:
- Star - with fill-current
- Rocket
- Sparkles
- Zap
- Shield

Position: absolute, scattered across the page
Effects: animate-pulse, animate-bounce

## Interactions

- hover:shadow-[0_0_40px_...] glow enhancement
- hover:scale-105 enlarge
- hover:-translate-y-2 float up
- transition-all duration-300

## Animation & Interaction Rules

- Fluid Luminescence: Gradient backgrounds need bg-[length:200%_auto] and switch bg-position on hover, creating a color flow sliding effect inside the tube.
- Chromatic Glow: Hover halo uses at least dual-layer shadows (near layer high-saturation + far layer diffused) to simulate neon chromatic dispersion, not single-color enlargement.
- Electric Activation: :active uses strong inner glow or instant highlight, no obvious compression, presenting an "electrified" feedback.
- Smooth High-Tech: Animations primarily use duration-300 to 500 + ease-out, maintaining silky tech feel.

## Forbidden

- Light backgrounds
- Low-saturation colors
- Thin borders (border, border-2)
- Gray tones
- Emoji characters (use icons instead)
```

---

## Colors

- **Primary**: `#a855f7`
- **Secondary**: `#0f0a1e`
- **Accent**: `#f472b6`, `#22d3ee`, `#a3e635`, `#fbbf24`, `#fb7185`

---

## Design Tokens

### Border
- Width: `border-4`
- Color: `border-yellow-400`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-[0_0_15px_rgba(168,85,247,0.3)]`
- Medium: `shadow-[0_0_30px_rgba(168,85,247,0.4)]`
- Large: `shadow-[0_0_40px_rgba(168,85,247,0.6)]`
- Hover: `hover:shadow-[0_0_40px_rgba(168,85,247,0.6)]`

### Interaction
- Transition: `transition-all duration-300`


- Hover Opacity: `hover:scale-105`
- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-[0_0_20px_rgba(34,211,238,0.3)]`

### Typography
- Heading: `font-bold text-white`
- Body: `text-white/80`
- Mono: `font-mono text-white/90`
- Hero size: `text-4xl md:text-6xl lg:text-7xl`
- H1: `text-3xl md:text-5xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-xl md:text-2xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-16 md:py-24`
- Container: `px-4 md:px-8`
- Card: `p-6 md:p-8`
- Gap: `gap-3` / `gap-4 md:gap-6` / `gap-8 md:gap-12`

### Forbidden Classes
- `bg-white`
- `bg-gray-50`
- `bg-gray-100`
- `bg-slate-50`
- `bg-gray-500`
- `text-gray-500`
- `rounded-none`
- `rounded-sm`
- `rounded`
- `shadow-sm`
- `shadow`

---

## Components

### Button

霓虹渐变按钮，带发光效果

```tsx
{/* 主按钮 - 流体霓虹 */}
<button className="
  px-6 py-3 md:px-8 md:py-4
  bg-gradient-to-r from-cyan-400 via-pink-500 to-cyan-400
  bg-[length:200%_auto] bg-left
  text-white font-bold
  rounded-xl
  border-4 border-white/20
  shadow-[0_0_18px_rgba(236,72,153,0.45)]
  hover:bg-right
  hover:shadow-[0_0_24px_#ec4899,0_0_42px_rgba(34,211,238,0.45)]
  hover:-translate-y-1
  active:scale-[0.98]
  active:shadow-[inset_0_0_20px_rgba(255,255,255,0.8)]
  transition-all duration-500 ease-out
  text-sm md:text-base
">
  开始免费试用
</button>

{/* 次按钮 - 电流描边 */}
<button className="
  px-6 py-3 md:px-8 md:py-4
  bg-transparent
  text-white font-bold
  rounded-xl
  border-4 border-cyan-400
  shadow-[0_0_12px_rgba(34,211,238,0.25)]
  hover:bg-cyan-400/10
  hover:shadow-[0_0_20px_rgba(34,211,238,0.5),0_0_36px_rgba(168,85,247,0.35)]
  transition-all duration-500 ease-out
  text-sm md:text-base
">
  观看演示
</button>
```

### Card

渐变填充卡片，粗彩色边框

```tsx
<div className="
  group relative overflow-hidden
  bg-gradient-to-br from-purple-500 via-pink-500 to-cyan-400
  bg-[length:200%_200%] bg-left
  rounded-2xl md:rounded-3xl
  border-4 border-yellow-400
  p-6 md:p-8
  shadow-[0_0_28px_rgba(168,85,247,0.4)]
  hover:bg-right
  hover:shadow-[0_0_24px_#ec4899,0_0_44px_rgba(34,211,238,0.45)]
  hover:-translate-y-2
  transition-all duration-500 ease-out
">
  <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center mb-4 shadow-[0_0_15px_rgba(255,255,255,0.25)] group-hover:scale-110 group-hover:animate-pulse transition-all duration-500">
    <Zap className="w-6 h-6 text-white" />
  </div>
  <h3 className="text-xl md:text-2xl font-bold text-white mb-2">极速响应</h3>
  <p className="text-white/85 text-sm md:text-base">
    渐变流动、双层色散发光与通电图标共同构成高能霓虹反馈。
  </p>
</div>
```

### Input

深色背景输入框，发光边框

```tsx
<div className="relative">
  <input
    type="text"
    placeholder="输入你的邮箱..."
    className="
      w-full
      px-5 py-4
      bg-white/5
      border-2 border-purple-500/50
      rounded-xl
      text-white
      placeholder:text-white/40
      focus:outline-none
      focus:border-cyan-400
      focus:shadow-[0_0_20px_rgba(34,211,238,0.3)]
      transition-all duration-300
    "
  />
  <button className="
    absolute right-2 top-1/2 -translate-y-1/2
    px-4 py-2
    bg-gradient-to-r from-cyan-400 to-purple-500
    rounded-lg
    text-white font-medium text-sm
    hover:shadow-[0_0_15px_rgba(168,85,247,0.5)]
    transition-all duration-300
  ">
    订阅
  </button>
</div>
```

---

## Component Recipes


### Button

Neon gradient button with glow effect and thick border

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, gradient, icon

### Card

Gradient-filled card with thick colored border and glow

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: purplePink, cyanGreen, pinkRose, yellowGreen

### Input

Dark background input with glowing border on focus

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, withButton

### Navigation

Dark transparent navigation with blur and gradient CTA

**Parameters**:
- `sticky` (boolean): Sticky

**Variants**: default

### Badge

Dashed border badge with star decorations

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: yellow, cyan, pink

### Floating Card

Rotated floating card for hero sections

**Parameters**:
- `rotation` (select): Rotation [default: left]

**Variants**: purplePink, cyanGreen, pinkRose

### Decorator

Animated decorative icons for backgrounds

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: star, rocket, sparkles

---

## Example Prompts


### SaaS Product Landing Page

Team collaboration tool promotion page

```
用 Neon Gradient 风格创建一个 SaaS 产品着陆页，要求：

## 背景
- bg-[#0f0a1e] 深紫黑色
- 顶部添加紫色径向渐变光晕

## 导航栏
- 半透明深色 bg-[#0f0a1e]/80 backdrop-blur-xl
- Logo 带黄色渐变背景
- 链接：粉色高亮当前页，白色其他
- CTA 按钮：青紫渐变

## Hero 区块
- 左侧：虚线边框标签、渐变色标题、描述文字、双按钮
- 右侧：三张漂浮渐变卡片，不同旋转角度
- 装饰：星星、火箭、闪光图标散落

## 卡片设计
- 紫粉渐变 + 黄色边框 border-4
- 青绿渐变 + 粉色边框
- 粉红渐变 + 青色边框
- 每张带发光阴影 shadow-[0_0_30px_...]

## 按钮
- 主按钮：青黄渐变，粉色边框，发光效果
- 次按钮：透明，白色边框
```

### Developer Tools Page

API or SDK product introduction

```
用 Neon Gradient 风格创建一个开发者工具介绍页，要求：

## 配色
- 背景：深色 bg-slate-900
- 主色：青色系 #22d3ee
- 强调：紫色系 #a855f7

## Hero
- 代码风格标题，带语法高亮色
- 终端样式代码块展示
- 安装命令一键复制按钮

## 功能卡片
- 图标 + 标题 + 描述
- 渐变背景：青紫、紫粉、粉黄
- 粗边框：对比色
- hover 发光增强

## 代码示例区
- 深色代码块 bg-black/50
- 语法高亮：关键字紫色、字符串绿色、函数青色
- 行号 + 复制按钮

## 定价卡片
- 免费版：透明边框
- 专业版：紫粉渐变填充，黄色边框
- 企业版：青绿渐变填充，粉色边框
```

### Gaming Platform Homepage

Esports or gaming community

```
用 Neon Gradient 风格创建一个游戏平台首页，要求：

## 背景
- 深色 bg-[#0a0a0f]
- 网格线装饰
- 多个发光光斑

## 导航
- 霓虹风格 logo
- 游戏分类下拉
- 用户头像 + 金币数量

## Hero
- 大型游戏封面轮播
- 渐变遮罩
- 立即游戏按钮：亮色渐变

## 游戏卡片网格
- 封面图 + 渐变遮罩
- 游戏名称
- 在线人数标签（发光绿点）
- hover 边框发光

## 排行榜
- 深色半透明背景
- 排名数字：金/银/铜渐变
- 用户头像 + 积分

## 装饰
- 闪电、星星、火焰图标
- 粒子效果背景
```

---

## Global CSS

```css
/* Neon Gradient 全局样式 */
:root {
  --neon-bg: #0f0a1e;
  --neon-purple: #a855f7;
  --neon-pink: #ec4899;
  --neon-cyan: #22d3ee;
  --neon-green: #a3e635;
  --neon-yellow: #fbbf24;
}

body {
  background: var(--neon-bg);
  color: white;
}

/* 发光文字 */
.neon-text-purple {
  color: var(--neon-purple);
  text-shadow: 0 0 20px rgba(168, 85, 247, 0.5);
}

.neon-text-cyan {
  color: var(--neon-cyan);
  text-shadow: 0 0 20px rgba(34, 211, 238, 0.5);
}

.neon-text-pink {
  color: var(--neon-pink);
  text-shadow: 0 0 20px rgba(236, 72, 153, 0.5);
}

/* 渐变边框 */
.neon-border-gradient {
  border: 4px solid transparent;
  background: linear-gradient(var(--neon-bg), var(--neon-bg)) padding-box,
              linear-gradient(135deg, var(--neon-cyan), var(--neon-pink)) border-box;
}

/* 卡片发光 */
.neon-glow-purple {
  box-shadow: 0 0 30px rgba(168, 85, 247, 0.4);
}

.neon-glow-cyan {
  box-shadow: 0 0 30px rgba(34, 211, 238, 0.4);
}

.neon-glow-pink {
  box-shadow: 0 0 30px rgba(236, 72, 153, 0.4);
}

/* 动画 */
@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

.neon-float {
  animation: float 3s ease-in-out infinite;
}

@keyframes glow-pulse {
  0%, 100% { box-shadow: 0 0 20px currentColor; }
  50% { box-shadow: 0 0 40px currentColor; }
}

.neon-pulse {
  animation: glow-pulse 2s ease-in-out infinite;
}
.neon-gradient-card {
  position: relative;
  overflow: hidden;
}

.neon-gradient-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(168, 85, 247, 0.05), transparent);
  pointer-events: none;
}

.neon-gradient-card:hover::before {
  opacity: 1;
}

.neon-gradient-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(168, 85, 247, 0.08);
}

.neon-gradient-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.neon-gradient-animate-in {
  animation: neon-gradient-fade-in 0.5s ease-out both;
}
```
