<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/sidebar-fixed
Markdown : https://www.stylekit.top/api/styles/sidebar-fixed/md
Registry : https://www.stylekit.top/r/sidebar-fixed.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Fixed Sidebar (固定侧边栏布局)

> Application layout with a fixed sidebar navigation and scrollable main content area. Ideal for admin dashboards, documentation sites, dashboards, and SaaS applications.

**Slug**: `sidebar-fixed`
**Type**: layout
**Keywords**: fixed sidebar layout, sidebar navigation, admin dashboard layout, app shell, dashboard ui, side menu, persistent navigation, docs sidebar, two-column layout, SaaS dashboard, collapsible sidebar

---

## Design Philosophy

Fixed Sidebar is a classic layout for application-type interfaces, providing persistent visible navigation while maximizing content display space.

Core principles:
- Persistent navigation: Important entry points are always accessible
- Content priority: Maximize the main area utilization
- Clear hierarchy: The sidebar reflects information architecture
- Responsive adaptation: Gracefully collapse on small screens

---

## Do's

- Sidebar uses fixed or sticky positioning
- Main content area sets left margin ml-64 or pl-64
- Mobile sidebar collapses to drawer or hamburger menu
- Provide expand/collapse sidebar controls
- Sidebar width unified at w-64 (256px) or w-72 (288px)
- Current page highlighted in sidebar
- Sidebar can include brand logo, navigation, user info
- Navigation item interactions stay fast and restrained (duration-150), prioritize color and subtle icon displacement feedback
- Active item uses stable anchor (e.g. left accent line) rather than floating animation
- Main content cards hover only allows subtle lift and lightweight shadow spread

## Don'ts

- Do not make sidebar too wide affecting main content area
- Do not keep sidebar expanded on mobile
- Do not ignore current page state indication
- Do not create overly deep navigation levels
- Do not let sidebar content overflow without scrolling
- Do not use bouncy, spinning, or flashy animations for sidebar menus
- Do not leave active items without a clear visual anchor

---

## AI Rules

```
You are a frontend expert specializing in Fixed Sidebar layout. All generated code must strictly follow these constraints:

## Absolute Prohibitions

- Do NOT make sidebar too wide (max 280px)
- Do NOT keep sidebar expanded on mobile
- Do NOT forget current page indicator
- Do NOT create overly deep navigation
- Do NOT ignore sidebar overflow scroll

## Must Follow

- Sidebar: fixed top-0 left-0 w-64 h-screen
- Main content: ml-64 (matches sidebar width)
- Mobile: sidebar hidden, hamburger menu trigger
- Active state: highlight current page
- Overflow: sidebar nav scrollable if needed

## Structure

Sidebar (top to bottom):
1. Logo/Brand area
2. Search (optional)
3. Main navigation (scrollable)
4. Secondary nav or settings
5. User profile/account

Main content:
- Left margin matches sidebar width
- Own scrolling context
- Header area for page title
- Content area below

## Responsive

Desktop (1024px+):
- Full sidebar visible
- Main content with left margin

Tablet/Mobile (< 1024px):
- Sidebar as off-canvas drawer
- Hamburger menu button
- Overlay when sidebar open
- Main content full width

## Navigation

- Group related items
- Use icons + labels
- Highlight active item
- Support nested items (accordion)
- Tooltips when collapsed

## Animation & Interaction Rules

- Frictionless Utility: High-interaction areas uniformly use duration-150, avoiding flashy effects that interrupt efficiency.
- Magnetic Icon Shift: On hover, icons slightly shift right (translate-x-0.5), guiding the eye toward the main content area.
- Solid Active State: Current item maintains a stable anchor (left accent line or bold border), avoiding floating feel.
- Content Lift: Main area cards hover only allows -translate-y-0.5 and lightweight shadow, ensuring reading stability.

## Self-Check

After generating code, verify:
1. Sidebar is fixed position
2. Main content has correct margin
3. Mobile has hamburger menu
4. Current page is highlighted
5. Sidebar scrolls if content overflows
```

---

## Colors

- **Primary**: `#1e293b`
- **Secondary**: `#f8fafc`
- **Accent**: `#3b82f6`, `#10b981`, `#f59e0b`, `#ef4444`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-zinc-200`
- Radius: `rounded-lg`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-sm`
- Large: `shadow-md`
- Hover: `hover:shadow-md`

### Interaction
- Transition: `transition-colors duration-200`


- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-95`
- Focus: `focus:shadow-sm`

### Typography
- Heading: `font-semibold tracking-tight`
- Body: `font-sans`
- Mono: `font-mono`
- Hero size: `text-2xl md:text-3xl`
- H1: `text-xl md:text-2xl`
- H2: `text-lg md:text-xl`
- H3: `text-base md:text-lg`
- Body size: `text-sm`
- Small: `text-xs`

### Spacing
- Section: `py-6 md:py-8`
- Container: `px-4 md:px-6 lg:px-8`
- Card: `p-4 md:p-6`
- Gap: `gap-2 md:gap-3` / `gap-4 md:gap-6` / `gap-6 md:gap-8`

### Forbidden Classes
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-2xl`
- `font-black`
- `font-extrabold`
- `text-4xl`
- `text-5xl`
- `text-6xl`

---

## Components

### Button

侧边栏中的操作按钮

```tsx
<button className="
  w-full
  flex items-center gap-3
  px-4 py-3
  text-left
  text-zinc-600
  rounded-lg
  hover:bg-zinc-100
  hover:text-zinc-900
  transition-colors
">
  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
  </svg>
  <span>New Item</span>
</button>
```

### Card

主内容区的卡片

```tsx
<div className="
  p-6
  bg-white
  rounded-xl
  border border-zinc-200
  shadow-sm
  hover:-translate-y-0.5
  hover:shadow-[0_8px_20px_rgba(15,23,42,0.08)]
  transition-all duration-150 ease-out
">
  <h3 className="text-lg font-semibold text-zinc-900 mb-2">
    Card Title
  </h3>
  <p className="text-zinc-600 text-sm">
    Content for the main area card.
  </p>
</div>
```

### Input

侧边栏中的搜索框

```tsx
<div className="relative">
  <svg className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-zinc-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
  </svg>
  <input
    type="text"
    placeholder="Search..."
    className="
      w-full pl-9 pr-4 py-2
      bg-zinc-100
      border-0
      rounded-lg
      text-sm text-zinc-900
      placeholder-zinc-400
      focus:outline-none focus:ring-2 focus:ring-blue-500/30
    "
  />
</div>
```

---

## Component Recipes


### Button

Compact sidebar-friendly button with icon support for dashboard navigation

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Main content area card with subtle border for dashboard-like interfaces

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, flat, metric

### Input

Compact search input for sidebar navigation and toolbar

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, bordered

---

## Example Prompts


### Admin Dashboard

Complete admin dashboard layout

```
Create an admin dashboard with fixed sidebar:
1. Fixed sidebar with logo, search, navigation, user
2. Navigation groups: Dashboard, Content, Users, Settings
3. Active page highlighted in nav
4. Main area with header and content grid
5. Mobile: hamburger menu, slide-out sidebar
6. Collapsible sidebar option (icons only)
7. User dropdown at bottom of sidebar
Professional look with blue accent color
```

### Documentation Site

Sidebar navigation for docs

```
Create a documentation site with fixed sidebar:
1. Sidebar with doc sections (Getting Started, API, Examples)
2. Nested navigation with accordion expand
3. Search at top of sidebar
4. Main content area with article
5. Right sidebar with table of contents (optional)
6. Previous/Next article navigation at bottom
7. Mobile: slide-out sidebar menu
Clean minimal design focused on readability
```

### SaaS Application

SaaS product application shell

```
Create a SaaS application shell with fixed sidebar:
1. Sidebar with workspace switcher at top
2. Main nav: Home, Projects, Team, Reports
3. Secondary nav at bottom: Settings, Help
4. Notification badge on nav item
5. Main content with toolbar and data table
6. Mobile: slide-out navigation
7. Collapsible sidebar with keyboard shortcut hint
Modern SaaS aesthetic with subtle shadows
```

---

## Global CSS

```css
/* Fixed Sidebar Global Styles */

/* Sidebar base */
.sidebar {
  position: fixed;
  top: 0;
  left: 0;
  width: 16rem; /* 256px */
  height: 100vh;
  background: white;
  border-right: 1px solid #e2e8f0;
  display: flex;
  flex-direction: column;
  z-index: 40;
  transition: transform 0.3s ease;
}

/* Main content offset */
.main-content {
  margin-left: 16rem;
  min-height: 100vh;
}

/* Mobile sidebar hidden by default */
@media (max-width: 1024px) {
  .sidebar {
    transform: translateX(-100%);
  }

  .sidebar.open {
    transform: translateX(0);
  }

  .main-content {
    margin-left: 0;
  }
}

/* Sidebar overlay for mobile */
.sidebar-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  z-index: 30;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.3s, visibility 0.3s;
}

.sidebar-overlay.visible {
  opacity: 1;
  visibility: visible;
}

/* Collapsed sidebar variant */
.sidebar-collapsed {
  width: 4rem; /* 64px */
}

.sidebar-collapsed .sidebar-label {
  display: none;
}

.sidebar-collapsed + .main-content {
  margin-left: 4rem;
}

/* Navigation item active state */
.nav-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  border-radius: 0.5rem;
  color: #64748b;
  transition: all 0.2s;
}

.nav-item:hover {
  background: #f1f5f9;
  color: #0f172a;
}

.nav-item.active {
  background: #eff6ff;
  color: #2563eb;
  font-weight: 500;
}
/* Fixed Sidebar Design Tokens */
:root {
  --sidebar-fixed-primary: #1e293b;
  --sidebar-fixed-secondary: #f8fafc;
  --sidebar-fixed-accent: #3b82f6;
  --sidebar-fixed-glow: rgba(30, 41, 59, 0.3);
}

@keyframes sidebar-fixed-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes sidebar-fixed-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

.sidebar-fixed-card {
  position: relative;
  overflow: hidden;
}

.sidebar-fixed-card::before {
  content: "";
  position: absolute;
  inset: 0;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: linear-gradient(135deg, rgba(30, 41, 59, 0.05), transparent);
  pointer-events: none;
}

.sidebar-fixed-card:hover::before {
  opacity: 1;
}

.sidebar-fixed-gradient {
  background: linear-gradient(135deg, #1e293b, #3b82f6);
}

.sidebar-fixed-gradient-text {
  background: linear-gradient(135deg, #1e293b, #3b82f6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.sidebar-fixed-frosted {
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  background: rgba(30, 41, 59, 0.08);
}

.sidebar-fixed-accent-corner {
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 2rem), calc(100% - 2rem) 100%, 0 100%);
}

.sidebar-fixed-animate-in {
  animation: sidebar-fixed-fade-in 0.5s ease-out both;
}
```

---

## Compatible With

This style works well with:
- `corporate-clean`
- `soft-ui`
- `dark-mode`
- `minimalist-flat`
- `neumorphism`
