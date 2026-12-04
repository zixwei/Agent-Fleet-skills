<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/distill-style
Markdown : https://www.stylekit.top/api/styles/distill-style/md
Registry : https://www.stylekit.top/r/distill-style.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Distill Style (学术科普风)

> An academic explainer aesthetic modeled on Distill.pub: a narrow serif column carries the argument, sidenotes carry the asides, and figures break the measure to carry the evidence. Built for science blogs, researcher homepages, and scholarly portfolios.

**Slug**: `distill-style`
**Type**: visual
**Keywords**: academic, scholarly, explainer, scientific publishing, sidenote, citation, figure, serif typography, researcher homepage, Distill.pub, journal, paper

---

## Design Philosophy

Distill Style is "paper typography, translated to the web": three centuries of journal rigor rebuilt with web-native breathing room.

Core principles:
- Argument first: every visual decision serves legibility and credibility; decoration is noise
- The narrow measure is respect: body column locks at ~42rem (65-75 characters), the comfortable limit of one eye-sweep per line
- Three bandwidths of information: body text carries the argument, sidenotes carry asides and provenance, full-bleed figures carry the evidence
- Citations are links: the numbered superscript is the ancestor of the hyperlink; on the web they become one
- Color is semantic: ink gray states, academic blue points only to the clickable and the cited, chart orange highlights only data

---

## Do's

- Body text uses font-serif in a narrow column max-w-[42rem] mx-auto with leading-[1.75]
- Sidenotes float into the right margin on large screens (xl:absolute, text-xs text-[#6B7280]) and collapse inline as light-gray blocks bg-[#F3F4F6] on small screens
- Numbered citations use superscript <sup>[1]</sup> in academic blue text-[#2A7AE2], resolved in a references list
- Figures break the measure: max-w-4xl mx-auto centered, with figcaption in text-[13px] text-[#6B7280] starting with Fig. N:
- All separation uses hairlines: border-t border-[#E5E7EB], never thicker than 1px
- Academic blue #2A7AE2 only for links, citations, and key emphasis; data emphasis only in chart orange #E4572E
- Byline block: author/affiliation/date/DOI as a hairline-divided meta grid with small uppercase tracked labels
- Tables follow booktabs: border-t-2 border-b-2 border-[#1F2933] with a thin header rule, no vertical rules
- Headings are font-serif font-semibold text-[#1F2933]; hierarchy comes from size and whitespace, not color

## Don'ts

- Never use gradients bg-gradient-* (papers have no gradients; evidence needs no filter)
- Never use heavy shadows: shadow-sm at most, no shadow-lg/shadow-2xl or colored shadows
- Never use large radii: rounded-md at most; prefer square corners for prose and figure containers
- Never let body text run full width: the measure never exceeds 42rem; full bleed belongs to figures only
- Never add colorful decoration or large color fields: color serves information, not mood
- Never set body text in sans-serif: prose must be serif; sans is reserved for UI labels and metadata
- Never add vertical rules or zebra striping to tables (the two booktabs rules are enough)

---

## AI Rules

```
You are a Distill Style (academic explainer) design expert. This style translates journal-grade paper typography into web-native layouts, modeled on Distill.pub.

## Absolute Rules
- Background: pure white #FFFFFF; secondary surfaces only #F3F4F6
- Body text: font-serif, color #1F2933, column locked at max-w-[42rem] mx-auto, leading-[1.75]
- Academic blue #2A7AE2 is reserved for links, numbered citations, and key emphasis only
- Chart orange #E4572E is reserved for data emphasis inside figures only
- Sidenotes: xl:absolute floating in the right margin as small gray sans text; inline light-gray blocks below xl
- Citations: superscript [1] in academic blue, resolved in a numbered references list at the page end
- Figures break the measure: max-w-4xl mx-auto, always followed by a hairline-topped figcaption starting with "Fig. N:"
- Byline block: authors / affiliations / date / DOI as a hairline-divided meta grid with uppercase tracked labels
- Tables: booktabs only - 2px top and bottom rules, 1px header rule, no vertical rules, no zebra striping
- Radius: rounded-md maximum; shadows: shadow-sm maximum

## Forbidden
- Gradients of any kind (bg-gradient-*)
- Heavy or colored shadows (shadow-lg, shadow-2xl)
- Radii beyond rounded-md
- Full-width body text (prose wider than 42rem)
- Sans-serif body copy (sans is only for UI labels and metadata)
- Decorative color fields, zebra tables, vertical table rules

## Layout & Spacing
- Section rhythm: py-12 md:py-16 between article blocks
- Prose column: max-w-[42rem]; figure column: max-w-4xl; page shell: max-w-5xl
- Hairlines (border-[#E5E7EB]) separate every metadata region

## Responsive
- Mobile: sidenotes collapse inline as bordered light-gray asides; figures go full-width with horizontal scroll for wide tables
- Desktop (xl+): sidenotes float into the right margin; the prose column stays centered

## Self-Check Verification
After generating code, verify:
1. Body text is serif, no wider than 42rem, with leading-[1.75]
2. Blue appears only on links/citations/emphasis; orange appears only on data
3. Every figure has a numbered figcaption; every citation number resolves in the references
4. No gradients, no shadows above shadow-sm, no radius above rounded-md
5. Tables have horizontal rules only
6. All interactive elements have visible hover and focus states
```

---

## Colors

- **Primary**: `#1F2933`
- **Secondary**: `#FFFFFF`
- **Accent**: `#2A7AE2`, `#E4572E`, `#6B7280`, `#F3F4F6`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#E5E7EB]`
- Radius: `rounded-md`

### Shadow
- Small: `shadow-sm`
- Medium: `shadow-sm`
- Large: `shadow-sm`
- Hover: `hover:shadow-sm`

### Interaction
- Transition: `transition-colors duration-150`


- Hover Opacity: `hover:bg-[#F3F4F6]`
- Active: `active:bg-[#E5E7EB]`
- Focus: `focus:shadow-none`

### Typography
- Heading: `font-serif font-semibold text-[#1F2933] tracking-tight`
- Body: `font-serif text-[#1F2933] leading-[1.75]`
- Mono: `font-mono text-[#6B7280] text-sm`
- Hero size: `text-3xl md:text-4xl lg:text-5xl`
- H1: `text-3xl md:text-4xl`
- H2: `text-2xl md:text-3xl`
- H3: `text-lg md:text-xl`
- Body size: `text-base md:text-[1.0625rem]`
- Small: `text-sm`

### Spacing
- Section: `py-12 md:py-16`
- Container: `px-4 md:px-6`
- Card: `p-5 md:p-6`
- Gap: `gap-2` / `gap-4` / `gap-8`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-3xl`
- `rounded-full`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `shadow-2xl`
- `bg-gradient-to-r`
- `bg-gradient-to-br`
- `bg-gradient-to-b`

---

## Components

### Button

克制的主操作按钮，墨灰底、rounded-md、小字号，像期刊页上的下载入口

```tsx
<button className="px-5 py-2.5 bg-[#1F2933] text-white text-sm font-medium rounded-md hover:bg-[#111827] transition-colors duration-150">Download PDF</button>
```

### Card

论文摘要卡：hairline 边框、编号引用上标与底部元信息行，自带边注式旁白

```tsx
<div className="relative bg-white border border-[#E5E7EB] rounded-md p-6">
  <p className="text-[11px] uppercase tracking-[0.14em] text-[#6B7280] mb-2">Abstract</p>
  <h3 className="font-serif text-lg font-semibold text-[#1F2933] mb-2">Why Momentum Really Works</h3>
  <p className="font-serif text-sm leading-[1.75] text-[#1F2933]">We derive a closed-form view of momentum<sup className="text-[#2A7AE2] font-sans text-[10px]">[1]</sup> and visualize its damping behavior across the eigenspace of the loss surface.</p>
  <p className="mt-3 pt-3 border-t border-[#E5E7EB] text-xs text-[#6B7280] font-sans">Gabriel Goh - Distill, 2017 - DOI 10.23915/distill.00006</p>
  <p className="mt-2 text-xs leading-relaxed text-[#6B7280] font-sans border-l-2 border-[#2A7AE2]/40 bg-[#F3F4F6] px-3 py-2 rounded-sm"><span className="text-[#2A7AE2] font-medium">SN.</span> 边注：小屏内联折叠，大屏悬浮右缘。</p>
</div>
```

### Input

hairline 边框输入框，聚焦时学术蓝细环，无粗边无重投影

```tsx
<input type="text" placeholder="Search the archive, e.g. attention" className="w-full px-4 py-2.5 bg-white border border-[#E5E7EB] rounded-md font-serif text-sm text-[#1F2933] placeholder:text-[#9CA3AF] focus:outline-none focus:border-[#2A7AE2] focus:ring-1 focus:ring-[#2A7AE2]/30 transition-colors duration-150" />
```

---

## Component Recipes


### Button

Restrained academic action button with ink background, small radius, and quiet hover

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, link

### Card

Paper abstract card with hairline border, serif title, and a metadata footer rule

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: default, abstract, annotated

### Input

Hairline-bordered archive search input with a thin academic-blue focus ring

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, underline

---

## Example Prompts


### Academic Explainer Article

A full explainer article with a Kano model figure, sidenotes, and references

```
Build an academic explainer article page in Distill Style: journal masthead, serif title with an author byline block (authors, affiliations, date, DOI), an abstract, a narrow 42rem serif body with numbered superscript citations and margin sidenotes, one SVG figure of the Kano model (Must-be concave curve, One-dimensional straight line, Attractive convex curve with labeled axes) breaking the measure at max-w-4xl with a 'Fig. 1:' caption, a booktabs results table, and a numbered references footer.
```

### Researcher Homepage

A scholarly homepage with publications, research interests, and CV download

```
Create a researcher homepage in Distill Style: white background, serif name and one-line research statement, a hairline-divided meta row (affiliation, email, ORCID), a publications list where each entry shows serif title, gray sans venue metadata, and small [PDF] [BibTeX] [Code] links in academic blue, plus a selected-projects section with abstract cards and a references-style footer.
```

### Academic Portfolio

A portfolio that presents projects like papers: abstracts, figures, and citation-style credits

```
Design an academic portfolio in Distill Style: each project is presented like a paper with a serif title, an abstract paragraph in a narrow column, one wide figure with a numbered caption, tag badges styled like arXiv subject classes, and a credits line formatted as a citation. Keep hairline separators, blue reserved for links, and a booktabs skills table.
```

---

## Global CSS

```css
.distill-style-article {
  max-width: 42rem;
  margin-left: auto;
  margin-right: auto;
  font-family: ui-serif, Georgia, Cambria, "Times New Roman", Times, serif;
  font-size: 1.0625rem;
  line-height: 1.75;
  color: #1F2933;
}
.distill-style-article p + p {
  margin-top: 1.25rem;
}
.distill-style-cite {
  font-family: ui-sans-serif, system-ui, sans-serif;
  font-size: 0.68em;
  font-weight: 600;
  vertical-align: super;
  line-height: 0;
  color: #2A7AE2;
  text-decoration: none;
  cursor: pointer;
}
.distill-style-cite:hover {
  text-decoration: underline;
}
.distill-style-sidenote {
  display: block;
  margin: 1rem 0;
  padding: 0.625rem 0.875rem;
  border-left: 2px solid rgba(42, 122, 226, 0.4);
  border-radius: 0.125rem;
  background: #F3F4F6;
  font-family: ui-sans-serif, system-ui, sans-serif;
  font-size: 0.8125rem;
  line-height: 1.6;
  color: #6B7280;
}
@media (min-width: 1280px) {
  .distill-style-sidenote {
    position: absolute;
    top: 0;
    right: -14rem;
    width: 12rem;
    margin: 0;
    padding: 0.5rem 0 0 0;
    border-left: none;
    border-top: 1px solid #E5E7EB;
    background: transparent;
    font-size: 0.75rem;
  }
}
.distill-style-figure {
  max-width: 56rem;
  margin: 2.5rem auto;
}
.distill-style-figcaption {
  margin-top: 0.75rem;
  padding-top: 0.5rem;
  border-top: 1px solid #E5E7EB;
  font-family: ui-sans-serif, system-ui, sans-serif;
  font-size: 0.8125rem;
  line-height: 1.6;
  color: #6B7280;
}
.distill-style-table {
  width: 100%;
  border-collapse: collapse;
  border-top: 2px solid #1F2933;
  border-bottom: 2px solid #1F2933;
  font-family: ui-sans-serif, system-ui, sans-serif;
  font-size: 0.875rem;
}
.distill-style-table thead th {
  border-bottom: 1px solid #1F2933;
  padding: 0.5rem 0.75rem;
  text-align: left;
  font-weight: 600;
  color: #1F2933;
}
.distill-style-table tbody td {
  padding: 0.5rem 0.75rem;
  color: #1F2933;
}
.distill-style-hairline {
  border: none;
  border-top: 1px solid #E5E7EB;
}
.distill-style-smallcaps {
  font-family: ui-sans-serif, system-ui, sans-serif;
  font-size: 0.6875rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6B7280;
}
```
