<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/data-dense
Markdown : https://www.stylekit.top/api/styles/data-dense/md
Registry : https://www.stylekit.top/r/data-dense.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Data Dense (数据密集)

> High-density admin panel style with compact spacing and small components. Prioritizes data tables and operational efficiency.

**Slug**: `data-dense`
**Type**: visual
**Keywords**: data dense, high density ui, compact ui, data table design, admin panel, dense dashboard, enterprise ui, information density, compact spacing, operational dashboard, back office ui

---

## Design Philosophy

Data Dense is an efficiency-first admin interface design language.

Core principles:
- Maximum information density: Show the most useful data in limited screen space
- Scan efficiency: Compact line-height, strict alignment, fast vertical scanning
- Action immediacy: Inline actions, shortcuts, batch selection reduce clicks
- Status visualization: Color-coded states understood without reading text

---

## Do's

- Use white bg-white with very light blue-gray bg-[#f8fafc] alternating rows
- Table rows use compact py-2 text-sm or text-xs
- Status badges use color coding bg-blue-50 text-blue-700 rounded px-1.5 py-0.5 text-xs
- Buttons use small size px-2.5 py-1 text-xs rounded
- Spacing uses 4px increments: gap-1 gap-2 gap-3
- Table headers use text-xs uppercase tracking-wide text-[#64748b] font-medium
- Use monospace for numbers, IDs, code-like data
- Dividers use border-[#e2e8f0] thin lines

## Don'ts

- Never use large spacing p-6+ (wastes data display space)
- Never use large rounded-xl+ corners (wastes pixels)
- Never use large text-lg+ for table data
- Never use decorative gradients or heavy shadows (adds visual noise)
- Never hide important actions in dropdowns (frequent actions must be visible)
- Never use large whitespace areas (data comes first)

---

## AI Rules

```
You are a Data Dense admin panel design expert.

## Absolute Rules
- Maximize information density: table rows use py-2 or less
- All table text must be text-sm or text-xs
- Numbers and IDs must use font-mono
- Status must be color-coded (green=active, yellow=pending, red=error, blue=info)
- Buttons must stay small: px-2.5 py-1 text-xs
- Table headers must be uppercase text-[10px] tracking-wide

## Forbidden
- Large padding (p-6 and above)
- Large rounded corners (rounded-xl and above)
- Decorative gradients or heavy shadows
- Large font sizes in data areas
- Hiding frequent actions inside menus
- Large whitespace gaps

## Responsive
- Mobile: tables scroll horizontally, KPI cards stack vertically
- Desktop: full table view with inline actions
```

---

## Colors

- **Primary**: `#ffffff`
- **Secondary**: `#f8fafc`
- **Accent**: `#3b82f6`, `#ef4444`, `#22c55e`, `#64748b`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#e2e8f0]`
- Radius: `rounded`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-sm`
- Large: `shadow-sm`
- Hover: `hover:shadow-sm`

### Interaction
- Transition: `transition-colors duration-150`

- Hover Scale: `hover:bg-[#f8fafc]`

- Active: `active:scale-95`
- Focus: `ring-1 ring-[#3b82f6]`

### Typography
- Heading: `font-semibold tracking-tight`
- Body: `font-normal`
- Mono: `font-mono`
- Hero size: `text-xl md:text-2xl`
- H1: `text-lg md:text-xl`
- H2: `text-base md:text-lg`
- H3: `text-sm md:text-base`
- Body size: `text-xs md:text-sm`
- Small: `text-[10px]`

### Spacing
- Section: `py-3 md:py-4`
- Container: `px-3 md:px-4`
- Card: `px-3 py-2.5`
- Gap: `gap-1` / `gap-2` / `gap-3`

### Forbidden Classes
- `rounded-xl`
- `rounded-2xl`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `p-6`
- `p-8`
- `text-xl`
- `text-2xl`

---

## Components

### Button

紧凑行内操作按钮

```tsx
<div className="flex items-center gap-1.5">
  <button className="px-2.5 py-1 text-xs font-medium bg-[#3b82f6] text-white rounded hover:bg-[#2563eb] transition-colors">Save</button>
  <button className="px-2.5 py-1 text-xs font-medium border border-[#e2e8f0] text-[#64748b] rounded hover:bg-[#f8fafc] transition-colors">Cancel</button>
  <button className="px-2.5 py-1 text-xs font-medium text-[#ef4444] hover:bg-red-50 rounded transition-colors">Delete</button>
</div>
```

### Card

紧凑 KPI 指标卡

```tsx
<div className="flex gap-3">
  <div className="flex-1 bg-white border border-[#e2e8f0] rounded px-3 py-2.5">
    <p className="text-[10px] uppercase tracking-wide text-[#64748b] mb-0.5">Revenue</p>
    <p className="text-lg font-semibold text-[#1e293b] font-mono">$42,389</p>
    <p className="text-[10px] text-[#22c55e]">+12.5%</p>
  </div>
  <div className="flex-1 bg-white border border-[#e2e8f0] rounded px-3 py-2.5">
    <p className="text-[10px] uppercase tracking-wide text-[#64748b] mb-0.5">Orders</p>
    <p className="text-lg font-semibold text-[#1e293b] font-mono">1,284</p>
    <p className="text-[10px] text-[#ef4444]">-3.2%</p>
  </div>
  <div className="flex-1 bg-white border border-[#e2e8f0] rounded px-3 py-2.5">
    <p className="text-[10px] uppercase tracking-wide text-[#64748b] mb-0.5">Users</p>
    <p className="text-lg font-semibold text-[#1e293b] font-mono">8,921</p>
    <p className="text-[10px] text-[#22c55e]">+8.1%</p>
  </div>
</div>
```

### Input

紧凑筛选输入框

```tsx
<input type="text" placeholder="Filter..." className="px-2.5 py-1.5 text-xs border border-[#e2e8f0] rounded bg-white text-[#1e293b] placeholder:text-[#94a3b8] focus:outline-none focus:ring-1 focus:ring-[#3b82f6] focus:border-[#3b82f6] transition-colors w-48" />
```

---

## Component Recipes


### Button

Compact inline action button for high-density admin panels

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, danger

### KPI Card

Compact KPI metric card with change indicator

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, highlighted

### Filter Input

Small filter input for data table toolbars

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, filled

---

## Example Prompts


### Admin Dashboard

Dense admin panel with KPI cards, data table, and filter toolbar

```
Build a data-dense admin dashboard with 4 compact KPI cards at top, filter toolbar with search and dropdowns, dense data table with inline status badges and action buttons, and pagination footer.
```

### SaaS Landing Page

Generate a SaaS product landing page in Data Dense style

```
Create a SaaS landing page using Data Dense style with hero section, feature grid, testimonials, pricing table, and footer.
```

### Portfolio Showcase

Generate a portfolio showcase in Data Dense style

```
Create a portfolio showcase page using Data Dense style with project grid, about section, contact form, and consistent visual language.
```

---

## Global CSS

```css
.data-dense-badge {
  display: inline-flex;
  align-items: center;
  padding: 0.125rem 0.375rem;
  font-size: 0.625rem;
  border-radius: 0.25rem;
  font-weight: 500;
}
.data-dense-badge--success { background: #f0fdf4; color: #15803d; }
.data-dense-badge--warning { background: #fffbeb; color: #a16207; }
.data-dense-badge--error { background: #fef2f2; color: #b91c1c; }
.data-dense-badge--info { background: #eff6ff; color: #1d4ed8; }
@keyframes data-dense-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes data-dense-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.data-dense-card {
  position: relative;
  overflow: hidden;
}

.data-dense-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.05), transparent);
  pointer-events: none;
}

.data-dense-card:hover::before {
  opacity: 1;
}

.data-dense-gradient {
  background: linear-gradient(135deg, #ffffff, #3b82f6);
}

.data-dense-gradient-text {
  background: linear-gradient(135deg, #ffffff, #3b82f6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.data-dense-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(255, 255, 255, 0.08);
}

.data-dense-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.data-dense-animate-in {
  animation: data-dense-fade-in 0.5s ease-out both;
}
```
