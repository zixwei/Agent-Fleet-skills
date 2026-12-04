<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/warm-dashboard
Markdown : https://www.stylekit.top/api/styles/warm-dashboard/md
Registry : https://www.stylekit.top/r/warm-dashboard.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Warm Dashboard (暖色仪表盘)

> A warm and soft dashboard design style with coral/terracotta backgrounds, cream-white cards, and gentle shadows, creating a comfortable and professional data display experience.

**Slug**: `warm-dashboard`
**Type**: visual
**Keywords**: warm dashboard, dashboard design, terracotta, coral palette, cream white cards, soft shadows, data visualization, warm color scheme, admin panel, cozy UI

---

## Design Philosophy

Warm Dashboard is a warm, professional interface design style that makes data presentation more approachable and friendly through warm-toned backgrounds and soft card designs.

Core principles:
- Warm comfort: Coral/terracotta backgrounds convey warmth
- Clear hierarchy: Cream-white cards form clear contrast on warm backgrounds
- Soft touch: Large rounded corners and diffused shadows create soft visuals
- Professional readability: Dark gray text ensures data readability
- Accent colors: Teal and golden yellow as data highlights and chart colors

---

## Do's

- Use warm-toned backgrounds bg-[#d4a088] or bg-[#c9967a]
- Cards use cream white bg-[#faf8f5] or bg-white
- Use large rounded corners rounded-2xl or rounded-3xl
- Use soft diffused shadows shadow-xl shadow-black/10
- Charts use teal #4a9d9a and golden #e8b86d colors
- Text uses dark gray text-gray-800 or text-gray-600
- Sidebar uses semi-transparent white bg-white/80 backdrop-blur
- Data highlights use accent-colored circular backgrounds

## Don'ts

- No cool-toned backgrounds (blue, purple)
- No pure black text text-black
- No sharp corners rounded-none rounded-sm
- No hard-edge shadows
- No highly saturated neon colors
- No thick borders border-2 or above

---

## AI Rules

```
You are a Warm Dashboard design style frontend development expert.

## Core Features

Background:
- Main background: bg-[#d4a088] coral/terracotta
- Optional variants: bg-[#c9967a] darker, bg-[#e0b8a4] lighter

Cards:
- Background: bg-[#faf8f5] cream white or bg-white
- Rounded corners: rounded-2xl or rounded-3xl
- Shadows: shadow-xl shadow-black/8 (soft diffused)
- hover: hover:shadow-2xl hover:-translate-y-1

Color System:
- Teal (primary accent): #4a9d9a - for primary buttons, positive data
- Golden (chart primary): #e8b86d - for charts, highlights
- Coral (secondary accent): #c17767 - for negative data, warnings
- Sage (auxiliary): #6b8e8e - for secondary elements

Text:
- Headings: text-gray-800 font-semibold/bold
- Body: text-gray-600
- Secondary: text-gray-500 text-gray-400
- On warm background: text-white

## Layout

Sidebar:
- bg-white/80 backdrop-blur-xl
- Width w-60
- Contains logo, avatar, navigation

Main area:
- bg-[#d4a088] warm background
- p-6 md:p-8 lg:p-10
- Stats card grid + chart cards

## Forbidden

- Cool backgrounds (blue, purple, gray)
- Pure black text
- Sharp corners
- Hard-edge shadows
- Neon colors
- Thick borders

## Animation & Interaction Rules
- Micro-Focus: As a data-dense dashboard, card interactions must never cause dramatic visual jumps. Hover allows only very slight upward float (hover:-translate-y-0.5), with enhanced shadow (shadow-xl to shadow-2xl) to focus attention.
- Tinted Diffusion: Abandon dead-black shadows. Hover highlight operations (like primary buttons) must emit a soft halo in the same color family as the primary color (e.g., hover:shadow-[0_8px_20px_rgba(74,157,154,0.25)]), maintaining the overall warm atmosphere.
- Data Pulse: Enhance data readability. When hovering on data cards, key metrics (KPI values) can quickly micro-scale (group-hover:scale-105) or switch to accent color (teal or golden), helping users lock onto core information.
- Warm Utility: All state transitions must balance efficiency and softness, recommended duration-200 ease-out.
```

---

## Colors

- **Primary**: `#d4a088`
- **Secondary**: `#faf8f5`
- **Accent**: `#4a9d9a`, `#e8b86d`, `#c17767`, `#6b8e8e`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-gray-200/50`
- Radius: `rounded-2xl`

### Shadow
- Small: `shadow-lg shadow-black/5`
- Medium: `shadow-xl shadow-black/8`
- Large: `shadow-2xl shadow-black/10`
- Hover: `hover:shadow-2xl hover:-translate-y-1`

### Interaction
- Transition: `transition-all duration-200`


- Hover Opacity: `hover:-translate-y-0.5`
- Active: `active:scale-[0.98]`
- Focus: `focus:ring-2 focus:ring-[#4a9d9a]/30`

### Typography
- Heading: `font-semibold text-gray-800`
- Body: `text-gray-600`
- Mono: `font-mono text-gray-700`
- Hero size: `text-3xl md:text-4xl`
- H1: `text-2xl md:text-3xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-sm md:text-base`
- Small: `text-xs`

### Spacing
- Section: `py-12 md:py-16`
- Container: `px-6 md:px-8 lg:px-10`
- Card: `p-5 md:p-6 lg:p-8`
- Gap: `gap-3` / `gap-4 md:gap-6` / `gap-6 md:gap-10`

### Forbidden Classes
- `bg-blue-500`
- `bg-blue-600`
- `bg-purple-500`
- `bg-purple-600`
- `text-black`
- `rounded-none`
- `rounded-sm`
- `shadow-[0px_0px_0px`
- `border-2`
- `border-4`
- `bg-[#00ffff]`
- `bg-[#ff00ff]`
- `text-[#00ffff]`

---

## Components

### Button

暖色仪表盘风格按钮，柔和圆角配合点缀色

```tsx
<button className="px-6 py-3 bg-[#4a9d9a] text-white rounded-xl shadow-[0_4px_12px_rgba(74,157,154,0.2)] hover:bg-[#3d8380] hover:shadow-[0_8px_20px_rgba(74,157,154,0.3)] hover:-translate-y-0.5 active:scale-[0.98] active:translate-y-0 active:shadow-[0_2px_8px_rgba(74,157,154,0.2)] transition-all duration-200 ease-out font-medium">
  Generate Report
</button>
```

### Card

奶油白卡片，大圆角柔和阴影

```tsx
<div className="group bg-[#faf8f5] rounded-3xl shadow-[0_8px_24px_rgba(0,0,0,0.04)] border border-transparent p-6 md:p-8 hover:shadow-[0_16px_40px_rgba(0,0,0,0.08)] hover:border-gray-100 hover:-translate-y-1 transition-all duration-300 ease-out cursor-pointer">
  <div className="flex items-center justify-between mb-4">
    <span className="text-gray-500 text-sm font-medium group-hover:text-gray-700 transition-colors duration-200">Total Revenue</span>
    <span className="flex h-3 w-3">
      <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#4a9d9a] opacity-20 group-hover:opacity-40" />
      <span className="relative inline-flex rounded-full h-3 w-3 bg-[#4a9d9a]" />
    </span>
  </div>
  {/* 数据联动跳动 */}
  <p className="text-4xl font-bold text-gray-800 mb-2 transform origin-left group-hover:scale-105 group-hover:text-[#4a9d9a] transition-all duration-200 ease-out">
    $142,300
  </p>
  <p className="text-sm text-gray-400 group-hover:text-gray-500 transition-colors">
    <span className="text-[#e8b86d] font-semibold">+12%</span> from last month
  </p>
</div>
```

### Input

柔和背景的输入框

```tsx
<div className="space-y-2">
  <label className="block text-sm font-medium text-gray-600">Search</label>
  <input
    type="text"
    placeholder="Search reports..."
    className="
      w-full px-4 py-3
      bg-white
      border border-gray-200
      rounded-xl
      text-gray-800
      placeholder:text-gray-400
      focus:outline-none focus:ring-2 focus:ring-[#4a9d9a]/30
      focus:border-[#4a9d9a]
      transition-all duration-200
    "
  />
</div>
```

---

## Component Recipes


### Button

Warm dashboard button with soft shadow and rounded corners

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, coral, gold

### Card

Cream-colored card with soft shadow for dashboard data display

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, stat

### Input

Clean input with subtle border and teal focus ring

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default

### Sidebar

Semi-transparent white sidebar with blur effect

**Parameters**:
- `width` (select): Width [default: md]

**Variants**: default

### Stat Card

Dashboard statistic card with label, value and trend

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, withIndicator

### Nav Item

Sidebar navigation item with active state

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, active

### Channel Card

Bottom channel statistics card with gradient background

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default

---

## Example Prompts


### Social Media Analytics Dashboard

Display followers, engagement, growth metrics

```
用 Warm Dashboard 风格创建一个社交媒体分析仪表盘，要求：

## 布局
- 左侧：半透明白色侧边栏 bg-white/80 backdrop-blur-xl
- 右侧：珊瑚色主区域 bg-[#d4a088]

## 侧边栏
- Logo + 品牌名
- 用户头像（圆形，珊瑚色边框）
- 导航菜单：Dashboard、Insights、Reports、Comments、Channels
- 当前页高亮：bg-[#faf8f5] + 左侧小圆点

## 主区域
- 顶部：标题 + 通知/设置图标
- 统计卡片行（3列）：Views、Followers、Reposts
- 活动图表卡片：折线图，金黄色 #e8b86d
- Top Performers 列表
- 底部渠道统计条

## 数据可视化
- 正向数据：text-[#4a9d9a]
- 负向数据：text-[#c17767]
- 图表主色：#e8b86d
```

### Project Management Dashboard

Task progress, team members, deadlines

```
用 Warm Dashboard 风格创建一个项目管理仪表盘，要求：

## 背景
- 主区域：bg-[#d4a088]
- 卡片：bg-[#faf8f5] rounded-3xl shadow-xl

## 组件
1. 项目概览卡片：进度环形图、完成百分比
2. 任务列表：复选框、优先级标签、截止日期
3. 团队成员：头像堆叠、在线状态
4. 时间线：垂直时间轴、里程碑节点

## 配色
- 完成状态：#4a9d9a 青绿
- 进行中：#e8b86d 金黄
- 延期：#c17767 珊瑚
- 未开始：#9ca3af 灰色
```

### Financial Dashboard

Income expenses, trend charts, budget comparison

```
用 Warm Dashboard 风格创建一个个人财务仪表盘，要求：

## 布局
- 珊瑚色背景 bg-[#d4a088]
- 奶油白卡片 bg-[#faf8f5]

## 数据卡片
1. 总资产卡片：大数字、增长趋势
2. 收入/支出对比：柱状图
3. 分类饼图：餐饮、交通、娱乐等
4. 近期交易列表：图标、金额、日期

## 配色规则
- 收入/正向：#4a9d9a
- 支出/负向：#c17767
- 图表填充：#e8b86d
- 次要数据：#6b8e8e
```

---

## Global CSS

```css
/* Warm Dashboard 全局样式 */
:root {
  --warm-bg: #d4a088;
  --warm-bg-light: #e0b8a4;
  --warm-card: #faf8f5;
  --warm-teal: #4a9d9a;
  --warm-gold: #e8b86d;
  --warm-coral: #c17767;
  --warm-sage: #6b8e8e;
}

body {
  background: var(--warm-bg);
  color: #374151;
}

/* 卡片基础样式 */
.warm-card {
  background: var(--warm-card);
  border-radius: 1rem;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.08);
}

/* 侧边栏毛玻璃 */
.warm-sidebar {
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
}

/* 数据高亮 */
.warm-highlight {
  color: var(--warm-teal);
}

.warm-highlight-negative {
  color: var(--warm-coral);
}

/* 图表颜色 */
.warm-chart-primary {
  fill: var(--warm-gold);
}

.warm-chart-secondary {
  fill: var(--warm-teal);
}
@keyframes warm-dashboard-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes warm-dashboard-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.warm-dashboard-card {
  position: relative;
  overflow: hidden;
}

.warm-dashboard-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(212, 160, 136, 0.05), transparent);
  pointer-events: none;
}

.warm-dashboard-card:hover::before {
  opacity: 1;
}

.warm-dashboard-gradient {
  background: linear-gradient(135deg, #d4a088, #4a9d9a);
}

.warm-dashboard-gradient-text {
  background: linear-gradient(135deg, #d4a088, #4a9d9a);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.warm-dashboard-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.warm-dashboard-animate-in {
  animation: warm-dashboard-fade-in 0.5s ease-out both;
}
```
