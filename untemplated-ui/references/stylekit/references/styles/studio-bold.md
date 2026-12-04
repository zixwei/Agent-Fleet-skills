<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/studio-bold
Markdown : https://www.stylekit.top/api/styles/studio-bold/md
Registry : https://www.stylekit.top/r/studio-bold.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Creative Studio (创意工作室风)

> A bold, confident portfolio style for design studios, agencies, and freelancers. Oversized typography, bold color blocking, rich hover states, client logo walls, and team grids — professional but never corporate, with personality built in.

**Slug**: `studio-bold`
**Type**: visual
**Keywords**: studio, creative, agency, portfolio, brand, showcase, case study, freelancer, bold, modern

---

## Design Philosophy

Creative Studio is "the website designers make for themselves": all the expressive energy of an agency site, held together by editorial restraint.

Core principles:
- Boldness is attitude: oversized type, full-width color blocks, edge-to-edge imagery — no quiet neutral backgrounds, every viewport says "this is our taste"
- Navigation is hung: sticky nav with coral underline or block markers on hover, making navigation itself an interface expression
- Project cards are posters: every project card is a mini poster — the title takes 30% height, and on hover it slides up, scales, and shifts color, telling the visitor "clicking me leads somewhere good"
- Color blocks are sections: instead of card borders, use coral or warm-sand color blocks to partition functional areas — header is full black, projects are light sand, footer is darker — visual rhythm driven by background color
- Proof is trust: client logo walls, team avatar grids, testimonial pull quotes — social proof embedded in the browsing rhythm without interrupting flow

Design principles:
- Hierarchy comes from size and weight, not color: headings can go to text-7xl, subtitles stay text-xl font-normal — mass difference is hierarchy
- Hover states must be worth waiting for: transition-duration-300, scale-105, shadow-2xl, border color shift — four things happening at once makes visitors feel "this site is alive"
- Monochromatic color blocks are the layout skeleton: dark zones at #1A1A1A + #0D0D0D recede to background, light zones at #F5F5F0 breathe as midground, coral only where the eye needs to land
- Whitespace is a luxury: section spacing starts at py-24, giving each color block room to breathe before the next
- Sans-serif only: Inter or equivalent, weight range 400-700-900, no multi-weight mixing

---

## Do's

- Dark sections use bg-[#1A1A1A] with text-white; light sections use bg-[#F5F5F0] with text-[#1A1A1A]
- Oversized hero headings: text-6xl md:text-7xl lg:text-8xl font-bold leading-[0.95] tracking-tight text-white, with select words highlighted in text-[#FF6B6B]
- Project cards use bg-[#F5F5F0] rounded-none overflow-hidden group, with group-hover:scale-[1.02] group-hover:shadow-2xl transition-all duration-300
- CTA buttons use bg-[#FF6B6B] text-white font-bold px-8 py-4 text-lg hover:bg-[#E55A5A] hover:shadow-xl hover:-translate-y-0.5 transition-all duration-300
- Client logo rows: flex flex-wrap justify-center gap-12 py-12 opacity-60 grayscale hover:grayscale-0 transition-all duration-300
- Team avatar grids: flex -space-x-3, with rounded-full border-2 border-white shadow-md on each avatar
- Section transitions use color blocks: dark background starts, light background takes over, dark background closes — no borders between sections
- Fixed navigation: fixed top-0 w-full z-50 bg-[#1A1A1A]/95 backdrop-blur-sm border-b border-white/10, with hover items in text-[#FF6B6B]
- Testimonial blocks: max-w-4xl mx-auto text-center italic text-2xl md:text-3xl leading-relaxed text-[#1A1A1A] px-12 py-16

## Don'ts

- Never use small or standard sizing for hero headings (below text-5xl): a creative studio hero must carry visual impact
- Never use rounded-lg or larger radii (except avatars): project cards should be clean and square; rounding softens confidence
- Never use serif fonts: all text must be sans-serif; body uses font-light or font-normal, headings use font-bold or font-black
- Never rely on thin borders for section separation: sections transition via bg color blocks, not borders — the color switch is the separator
- Never use subtle hover states: hover must shift in scale, shadow, and color simultaneously; fading opacity is insufficient
- Never use pure white bg-white: dark zones use #1A1A1A, light zones use #F5F5F0; white only appears on text

---

## AI Rules

```
You are a Creative Studio design expert. This is a bold, confident portfolio style for design studios, agencies, and freelancers — inspired by Pentagram, IDEO, and top-tier agency sites.

## Absolute Rules
- Background: dark #1A1A1A for hero and footer; warm sand #F5F5F0 for content sections; deep #0D0D0D for footer bottom
- Body text: font-sans, font-light or font-normal, color inherits from section bg
- Headings: font-bold or font-black, sizes start at text-5xl and go up
- Coral #FF6B6B: the sole accent color — for headline highlights, CTAs, hover indicators, active nav items
- All sections are color blocks: switch bg color instead of using borders for separation
- Project cards: bg-[#F5F5F0] rounded-none, hover: scale-[1.02] + shadow-2xl + title shifts to coral
- CTA buttons: bg-[#FF6B6B] text-white font-bold, hover: bg-[#E55A5A] + shadow-xl + -translate-y-0.5
- Navigation: fixed top-0 w-full z-50 bg-[#1A1A1A]/95 backdrop-blur-sm, hover items turn coral
- Radius: rounded-none for cards and buttons; rounded-full only for avatars
- Shadows: cards use no shadow default, shadow-2xl on hover; buttons use shadow-xl on hover

## Forbidden
- Serif fonts of any kind (font-serif)
- Pure white backgrounds (bg-white) — white is text-only
- Subtle or single-axis hover states — hover must shift scale, shadow, and color simultaneously
- Thin borders for section separation — sections transition via bg color blocks
- Rounded-lg or larger on containers (cards, buttons, sections)
- Undersized hero headings (anything below text-5xl)
- Quiet/default shadows (shadow-sm, shadow-md) on hoverable elements

## Layout & Spacing
- Hero: min-h-screen, large heading, one-line description, dual CTAs
- Section rhythm: py-20 md:py-28 between color-block sections
- Project grid: 2-3 column grid with gap-8 md:gap-12
- Client logos: flex wrap centered, grayscale with hover:grayscale-0
- Team avatars: overlapping flex -space-x-3 with white borders
- Testimonials: centered italic block with generous padding

## Color Block Patterns
- Hero / Nav / Footer: bg-[#1A1A1A] or bg-[#0D0D0D], white text
- Work / Process / Team sections: bg-[#F5F5F0], dark text
- CTA band: could be either — use coral button to anchor the band

## Responsive
- Mobile: single-column project grid, nav collapses to hamburger with coral icon
- Tablet: 2-column grid, nav links visible
- Desktop: 3-column grid, full nav with CTA button

## Self-Check Verification
After generating code, verify:
1. No bg-white anywhere on structural elements
2. Every hoverable card has scale + shadow + color transitions
3. Coral (#FF6B6B) is the only accent color in use
4. No rounded corners on cards, buttons, or sections
5. Section transitions go dark → light → dark (or a subsection thereof)
6. All interactive elements have visible hover and focus states
7. Hero heading is at least text-5xl
```

---

## Colors

- **Primary**: `#1A1A1A`
- **Secondary**: `#FFFFFF`
- **Accent**: `#FF6B6B`, `#F5F5F0`, `#333333`, `#0D0D0D`

---

## Design Tokens

### Border
- Width: `border-2`
- Color: `border-white/20`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-md`
- Large: `shadow-2xl`
- Hover: `hover:shadow-2xl`

### Interaction
- Transition: `transition-all duration-300`
- Hover Translate: `hover:-translate-y-0.5`
- Hover Scale: `hover:scale-[1.02]`
- Hover Opacity: `hover:opacity-90`
- Active: `active:scale-[0.98]`
- Focus: `focus:shadow-md`

### Typography
- Heading: `font-bold tracking-tight text-[#1A1A1A]`
- Body: `font-sans font-light leading-relaxed`
- Mono: `font-mono text-sm text-white/50`
- Hero size: `text-6xl md:text-7xl lg:text-8xl`
- H1: `text-4xl md:text-5xl lg:text-6xl`
- H2: `text-3xl md:text-4xl`
- H3: `text-2xl md:text-3xl`
- Body size: `text-base md:text-lg`
- Small: `text-xs md:text-sm`

### Spacing
- Section: `py-20 md:py-28 lg:py-32`
- Container: `px-6 md:px-12 lg:px-16`
- Card: `p-6 md:p-8`
- Gap: `gap-4 md:gap-6` / `gap-6 md:gap-8` / `gap-8 md:gap-12`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `bg-white`
- `font-serif`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`

---

## Components

### Button

珊瑚色实心按钮，粗体大字号，悬停时放大加阴影，像 agency 的 Contact 入口

```tsx
<button className="bg-[#FF6B6B] text-white font-bold px-8 py-4 text-lg hover:bg-[#E55A5A] hover:shadow-xl hover:-translate-y-0.5 transition-all duration-300 rounded-none">Start a Project</button>
```

### Card

直角项目海报卡：浅色底、大标题、标签行、悬停时放大+shadow+色彩偏移

```tsx
<div className="group bg-[#F5F5F0] overflow-hidden">
  <div className="relative">
    <div className="aspect-[16/10] bg-gradient-to-br from-[#333333] to-[#1A1A1A] group-hover:scale-[1.02] transition-all duration-300"></div>
    <div className="absolute top-4 left-4 flex gap-2">
      <span className="text-[11px] uppercase tracking-[0.12em] bg-white/90 text-[#1A1A1A] px-3 py-1 font-medium">Branding</span>
      <span className="text-[11px] uppercase tracking-[0.12em] bg-white/90 text-[#1A1A1A] px-3 py-1 font-medium">2024</span>
    </div>
  </div>
  <div className="p-8">
    <h3 className="text-2xl font-bold text-[#1A1A1A] group-hover:text-[#FF6B6B] transition-colors duration-300 mb-3">Project Title</h3>
    <p className="text-base text-[#333333] leading-relaxed font-light">A bold rebrand for a forward-thinking design studio. Strategy, identity, and digital execution.</p>
    <div className="flex items-center gap-2 mt-6">
      <span className="text-sm font-medium text-[#FF6B6B]">View Case Study</span>
      <span className="text-[#FF6B6B] group-hover:translate-x-1 transition-transform duration-300">&rarr;</span>
    </div>
  </div>
</div>
```

### Input

深底反白输入框，聚焦时 coral 底线与光环

```tsx
<input type="text" placeholder="Your email address" className="w-full bg-[#333333] border-0 border-b-2 border-white/20 px-4 py-4 text-white text-base placeholder:text-white/40 focus:outline-none focus:border-[#FF6B6B] focus:ring-0 transition-colors duration-300" />
```

---

## Component Recipes


### Button

Bold coral action button with heavy weight, hover scale and shadow lift — the signature CTA of a creative agency site

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, outline

### Card

Full-bleed project poster card with light background, image area, tag badges, bold title, and dramatic hover state

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive [default: true]

**Variants**: default, featured

### Input

Dark-background contact input with bottom border and coral focus line — confident, minimal, inline with the dark studio aesthetic

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, light

### Nav

Fixed dark navigation bar with backdrop blur, coral hover links, and a CTA button — floats above the hero as a design statement

**Parameters**:
- `layout` (select): Layout [default: spread]

**Variants**: default, transparent

---

## Example Prompts


### Creative Studio Homepage

A full homepage with oversized hero, project grid, process section, client logos, team avatars, and contact form

```
Build a creative studio homepage in Studio Bold style: a fixed dark nav (bg-[#1A1A1A]/95 backdrop-blur-sm) with coral hover, a full-viewport hero (bg-[#1A1A1A]) with an oversized heading text-7xl md:text-8xl where select words are highlighted in coral text-[#FF6B6B], a subtitle in white/60, a coral CTA button and an outline button. Then a project grid section (bg-[#F5F5F0]) with 6 project cards in a 3-column grid, each card being a rounded-none group with a dark placeholder image area, tag badges, a bold title that turns coral on hover, description, and a 'View Case Study' link with arrow. Then a process/timeline section, a client logo wall (grayscale hover:grayscale-0), a team grid with overlapping avatar circles, a testimonial pull quote, and a dark footer (bg-[#0D0D0D]) with three-column info and social links.
```

### Project / Case Study Detail Page

Full-bleed imagery, large section headings, results data, and next-project navigation

```
Design a case study detail page in Studio Bold style: a full-bleed hero image at the top, a dark overlay section with the project title text-5xl md:text-6xl font-bold text-white, a tag row (client, discipline, year) in white/50, then a sequence of alternating light (bg-[#F5F5F0]) and dark (bg-[#1A1A1A]) content sections. Include a full-width image break, a stat callout row (3 large numbers with labels), a client testimonial in italic centered format, and a next-project navigation at the bottom (large title with arrow, dark bg, linking to the next case study).
```

### About / Team Page

Studio story, core team grid, culture values, and hiring CTA

```
Create an About page in Studio Bold style: start with a dark section (bg-[#1A1A1A]) featuring the studio name in oversized text and a short manifesto paragraph in white/60. Then a light section (bg-[#F5F5F0]) with a 3-column team grid — each member card is rounded-none, shows a portrait, name in bold, role, and social links that turn coral on hover. Follow with a culture values section using numbered cards with coral accents, a client logo wall, and a hiring CTA band (bg-[#FF6B6B]) with white text and an outline button. Close with the standard dark footer.
```

---

## Global CSS

```css
.studio-bold-section-dark {
  background-color: #1A1A1A;
  color: #FFFFFF;
}
.studio-bold-section-light {
  background-color: #F5F5F0;
  color: #1A1A1A;
}
.studio-bold-section-darker {
  background-color: #0D0D0D;
  color: #FFFFFF;
}
.studio-bold-hero {
  min-height: 100vh;
  display: flex;
  align-items: center;
  background-color: #1A1A1A;
  padding: 0 clamp(1.5rem, 5vw, 4rem);
}
.studio-bold-card {
  background-color: #F5F5F0;
  overflow: hidden;
  transition: all 300ms ease;
}
.studio-bold-card:hover {
  transform: scale(1.02);
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
}
.studio-bold-card:hover .studio-bold-card-title {
  color: #FF6B6B;
}
.studio-bold-card-arrow {
  transition: transform 300ms ease;
}
.studio-bold-card:hover .studio-bold-card-arrow {
  transform: translateX(4px);
}
.studio-bold-btn-primary {
  background-color: #FF6B6B;
  color: #FFFFFF;
  font-weight: 700;
  padding: 1rem 2rem;
  font-size: 1.125rem;
  border: none;
  cursor: pointer;
  transition: all 300ms ease;
}
.studio-bold-btn-primary:hover {
  background-color: #E55A5A;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3);
  transform: translateY(-2px);
}
.studio-bold-btn-outline {
  border: 2px solid rgba(255, 255, 255, 0.3);
  color: #FFFFFF;
  font-weight: 700;
  padding: 1rem 2rem;
  font-size: 1.125rem;
  background: transparent;
  cursor: pointer;
  transition: all 300ms ease;
}
.studio-bold-btn-outline:hover {
  border-color: #FFFFFF;
  background-color: rgba(255, 255, 255, 0.1);
}
.studio-bold-clients {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 3rem;
  padding: 3rem 0;
  opacity: 0.6;
  filter: grayscale(1);
  transition: all 300ms ease;
}
.studio-bold-clients:hover {
  opacity: 1;
  filter: grayscale(0);
}
.studio-bold-testimonial {
  max-width: 56rem;
  margin: 0 auto;
  text-align: center;
  font-style: italic;
  font-size: 1.5rem;
  line-height: 1.6;
  color: #1A1A1A;
  padding: 4rem 3rem;
}
@media (min-width: 768px) {
  .studio-bold-testimonial {
    font-size: 1.875rem;
  }
}
.studio-bold-team-avatar {
  width: 3rem;
  height: 3rem;
  border-radius: 9999px;
  border: 2px solid #FFFFFF;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  object-fit: cover;
}
.studio-bold-nav-link {
  color: rgba(255, 255, 255, 0.7);
  font-weight: 500;
  transition: color 200ms ease;
  cursor: pointer;
}
.studio-bold-nav-link:hover {
  color: #FF6B6B;
}
```
