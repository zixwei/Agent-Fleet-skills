<!--
Source   : StyleKit - https://www.stylekit.top/llms-full.txt
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim section 5 extract from /llms-full.txt; this header is the only addition.
-->

## 5. Layout Archetypes Registry

Layout archetypes define pre-structured page patterns.


### Landing Pages


#### Centered Hero (`landing-hero-centered`)

Centered headline, subtitle, and CTA. Clean and focused.

**Sections**:
- `hero`: Hero (contained)
- `features`: Features (grid)
- `social-proof`: Social Proof (contained)
- `cta-section`: CTA Section (contained)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Single column stack. Hero min-height 60vh. Features in 1 column.
- Tablet: Features in 2-column grid. Increased padding.
- Desktop: Features in 3-column grid. Hero 80vh. Max-width containers.

**Recommended Styles**: Any


#### Split Hero (`landing-hero-split`)

Text on left, image/visual on right. Great for product showcases.

**Sections**:
- `hero`: Hero (split)
- `logos`: Logo Bar (contained)
- `features`: Features (grid)
- `cta-section`: CTA Section (contained)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Image stacks above text. Single column features.
- Tablet: Split layout maintained. Features 2 columns.
- Desktop: Full split 1:1 with max-width constraint. Features 3 columns.

**Recommended Styles**: Any


#### Fullscreen Hero (`landing-hero-fullscreen`)

Full viewport hero with background image or color. High impact.

**Sections**:
- `hero`: Hero (full-width)
- `about`: About (split)
- `features`: Features (grid)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Hero still full viewport. Features single column.
- Tablet: Features 2 columns. About section stacks.
- Desktop: Full 100vh hero. Features 4-column grid. Split about section.

**Recommended Styles**: Any


#### Video Background Hero (`landing-video-hero`)

Full-screen video background with overlay text. High impact for product demos.

**Sections**:
- `hero`: Video Hero (full-width)
- `features`: Features (grid)
- `demo`: Product Demo (contained)
- `cta-section`: CTA Section (contained)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Video replaced with static image on slow connections. Single column features.
- Tablet: Video plays. Features 2-column grid.
- Desktop: Full 100vh video hero. Features 3-column. Large demo section.

**Recommended Styles**: Any


#### SaaS Pricing Page (`landing-saas-pricing`)

Complete SaaS pricing page with hero, pricing tiers, FAQ, and CTA.

**Sections**:
- `hero`: Pricing Hero (contained)
- `toggle`: Billing Toggle (contained)
- `pricing-tiers`: Pricing Tiers (grid)
- `comparison`: Feature Comparison (contained)
- `faq`: FAQ (contained)
- `cta-section`: CTA Section (contained)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Single column pricing cards. FAQ stacks vertically.
- Tablet: 2-column pricing grid. Comparison table scrolls horizontally.
- Desktop: 3-column pricing tiers. Full comparison table visible.

**Recommended Styles**: Any


#### Waitlist Page (`landing-waitlist`)

Minimal pre-launch page with email collection and countdown.

**Sections**:
- `hero`: Waitlist Hero (contained)
- `teaser`: Feature Teaser (grid)
- `social-proof`: Early Signups (contained)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Single column. Compact form. Countdown smaller.
- Tablet: Slightly wider container. 3-column teaser.
- Desktop: Centered max-width container. Prominent countdown.

**Recommended Styles**: Any


### Dashboard Pages


#### Left Sidebar (`dashboard-sidebar-left`)

Classic dashboard with left sidebar navigation and main content area.

**Sections**:
- `sidebar`: Sidebar (stack)
- `header`: Header (full-width)
- `stats`: Stats (grid)
- `main-content`: Main Content (stack)

**Responsive Behavior**:
- Mobile: Sidebar collapses to hamburger menu. Stats 2-column.
- Tablet: Sidebar visible, narrower. Stats 2-column.
- Desktop: Full sidebar 280px. Stats 4-column. Spacious layout.

**Recommended Styles**: Any


#### Top Navigation (`dashboard-topnav`)

Dashboard with horizontal top navigation. More content space.

**Sections**:
- `topnav`: Top Navigation (full-width)
- `page-header`: Page Header (contained)
- `content`: Content (contained)

**Responsive Behavior**:
- Mobile: Hamburger menu. Single column content.
- Tablet: Full top nav. 2-column content grid.
- Desktop: Full width top nav. Max-width content container.

**Recommended Styles**: Any


#### Dual Sidebar (`dashboard-dual-sidebar`)

Dashboard with left navigation and right properties/details panel.

**Sections**:
- `left-sidebar`: Left Sidebar (stack)
- `header`: Header (full-width)
- `main-content`: Main Content (stack)
- `right-sidebar`: Right Panel (stack)

**Responsive Behavior**:
- Mobile: Both sidebars collapse to slide-out drawers. Single column main.
- Tablet: Left sidebar visible. Right panel as modal/drawer.
- Desktop: Full dual sidebar layout with 280px panels on each side.

**Recommended Styles**: Any


#### Kanban Board (`dashboard-kanban`)

Horizontal scrolling kanban board layout like Trello.

**Sections**:
- `header`: Board Header (full-width)
- `board`: Kanban Board (full-width)
- `footer`: Board Footer (full-width)

**Responsive Behavior**:
- Mobile: Single column view with column selector dropdown.
- Tablet: 2-3 visible columns with horizontal scroll.
- Desktop: Full board with all columns visible. Drag and drop.

**Recommended Styles**: Any


### Blog Pages


#### Classic Blog (`blog-classic`)

Traditional blog layout with featured post and post grid.

**Sections**:
- `header`: Header (contained)
- `featured`: Featured Post (contained)
- `posts`: Post Grid (grid)
- `pagination`: Pagination (contained)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Single column posts. Featured post card simplified.
- Tablet: 2-column post grid.
- Desktop: 3-column post grid. Large featured post.

**Recommended Styles**: Any


#### Magazine Style (`blog-magazine`)

Magazine-style layout with varied card sizes and sidebar.

**Sections**:
- `header`: Header (contained)
- `main-with-sidebar`: Main Content (sidebar)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Sidebar moves below main content. Single column.
- Tablet: 2-column main grid. Sidebar below.
- Desktop: Main content + sidebar layout. Magazine grid.

**Recommended Styles**: Any


#### Minimal Blog (`blog-minimal`)

Clean, text-focused blog layout with no images. Perfect for writing.

**Sections**:
- `header`: Header (contained)
- `posts`: Post List (stack)
- `pagination`: Pagination (contained)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Narrow container. Generous line height for readability.
- Tablet: Wider container. Same minimal layout.
- Desktop: Max-width 2xl for optimal reading. Clean typography.

**Recommended Styles**: Any


#### Grid Blog (`blog-grid`)

Pinterest-style masonry grid layout for visual blogs.

**Sections**:
- `header`: Header (contained)
- `filters`: Category Filters (contained)
- `posts`: Post Grid (grid)
- `load-more`: Load More (contained)
- `footer`: Footer (contained)

**Responsive Behavior**:
- Mobile: Single column cards. Full-width images.
- Tablet: 2-column grid. Category filters scroll horizontally.
- Desktop: 4-column masonry grid. Hover effects on cards.

**Recommended Styles**: Any


### Form Pages


#### Multi-Step Form (`form-multi-step`)

Wizard-style form with progress indicator and step-by-step input.

**Sections**:
- `header`: Form Header (contained)
- `progress`: Progress Indicator (contained)
- `form-content`: Form Content (contained)
- `navigation`: Form Navigation (contained)
- `help`: Help Section (contained)

**Responsive Behavior**:
- Mobile: Full-width form. Progress as dots. Stacked buttons.
- Tablet: Wider container. Progress bar visible.
- Desktop: Centered max-width container. Inline navigation buttons.

**Recommended Styles**: Any


#### Settings Page (`form-settings`)

Settings page with sidebar navigation and form sections.

**Sections**:
- `header`: Page Header (contained)
- `settings-layout`: Settings Layout (sidebar)
- `section-profile`: Profile Section (stack)
- `section-security`: Security Section (stack)
- `section-notifications`: Notifications Section (stack)
- `danger-zone`: Danger Zone (contained)

**Responsive Behavior**:
- Mobile: Navigation as tabs at top. Single column forms.
- Tablet: Sidebar navigation visible. Forms full-width.
- Desktop: 240px sidebar. Form sections with max-width.

**Recommended Styles**: Any


---
