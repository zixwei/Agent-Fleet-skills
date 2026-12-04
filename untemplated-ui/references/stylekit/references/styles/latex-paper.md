<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/latex-paper
Markdown : https://www.stylekit.top/api/styles/latex-paper/md
Registry : https://www.stylekit.top/r/latex-paper.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# LaTeX Paper (论文排版风)

> The typographic language of LaTeX academic papers, brought to the web: Computer Modern feel, centered title and abstract, hierarchically numbered sections, theorem environments, numbered equations, booktabs tables, and hanging-indent references. Built for research homepages, lecture notes, and scholarly portfolios.

**Slug**: `latex-paper`
**Type**: visual
**Keywords**: academic, paper, LaTeX, typesetting, theorem, numbered equations, booktabs, references, research homepage, lecture notes, Computer Modern, scholarly, serif

---

## Design Philosophy

LaTeX Paper treats the typesetting system of academic papers as a visual language: everything is numbered, everything is citable. The sense of order itself is the visual grammar of scholarly credibility.

Core principles:
- Numbering is navigation: sections 1 / 1.1 / 1.2, equations (1) (2), Theorem 1, Figure 1, Table 1, references [1] — every element has a unique coordinate that readers can point to precisely
- Ritual is credibility: centered title, author line, date, and a narrow abstract block — this century-old opening ceremony lends content a peer-reviewed air
- Structure before decoration: no shadows, no rounded corners, no colorful buttons; the only emphasis tools are numbering, italics, rules of varying weight, and hyperref blue
- Ink black on paper white, blue for citations: #111111 carries the text, #FFFFFF is the page, #0B5394 marks only links and cross-references — wherever blue appears, it can be clicked
- Serif throughout, theorem environments instead of cards, booktabs tables with no vertical rules, hanging-indent references, and a page that reads like a printable PDF

---

## Do's

- Use serif fonts throughout with font-serif; add tracking-tight on headings for a Computer Modern feel
- Center the document head: title text-3xl md:text-4xl, author line text-sm, italic date, stacked vertically
- Set the abstract as a narrow indented block max-w-xl mx-auto px-8 with a centered bold small heading
- Number section headings hierarchically: 1 / 1.1 / 1.2, with a gap-3 between number and title
- Build theorem environments with light fill bg-[#F5F5F0] or a left rule border-l-2 border-[#111111]: bold label + italic body
- Display equations centered on their own line with an (n) tag on the right: flex justify-between or relative + absolute right-0
- Use booktabs tables: heavy border-t-2 border-b-2 border-[#111111] rules plus a thin border-b under the header, never vertical rules
- Color links and cross-references in hyperref blue text-[#0B5394], underline on hover
- Set references with hanging indents: pl-8 -indent-8 or grid grid-cols-[2rem_1fr] with [n] labels on the left
- Keep the text column at max-w-2xl or max-w-3xl with leading-relaxed line height

## Don'ts

- Never draw vertical rules or zebra striping in tables — booktabs allows horizontal rules only
- Never use large colorful buttons or gradients — actions are solid ink, thin outlines, or hyperref-blue links
- Never set body text in sans-serif — it breaks the paper feel; use monospace only for code
- Never round corners — rounded-none everywhere, paper has no border radius
- Never use shadows (shadow-*) — paper is flat; hierarchy comes from rules and whitespace
- Never add decorative graphics, emoji, or illustrations — graphics may only appear as numbered, captioned figures

---

## AI Rules

```
You are a LaTeX Paper design expert. Everything is numbered, everything is citable.

## Core Palette
- Paper: #FFFFFF (page background, the only background)
- Ink: #111111 (all text, heavy rules, primary buttons)
- Hyperref blue: #0B5394 (links and cross-references ONLY; blue means clickable)
- Theorem fill: #F5F5F0 (theorem/definition/remark environments)
- Rule gray: #D4D4D0 (thin rules, input borders); muted text: #6B6B66

## Typography
- Serif everywhere: font-serif with tracking-tight on headings (Computer Modern feel)
- Document head is centered: title, then author line with superscript affiliations, then italic date
- Section headings carry hierarchical numbers: 1, 1.1, 1.2 — bold number and title on one line
- Body column: max-w-2xl or max-w-3xl, text-[15px] or text-base, leading-relaxed
- Code uses font-mono inside bg-[#F5F5F0]; math is simulated with italic serif

## Structural Environments
- Abstract: narrow centered block (max-w-xl mx-auto px-8) with centered bold "Abstract" heading
- Theorem box: bg-[#F5F5F0] or border-l-2 border-[#111111], bold label ("Theorem 1."), italic body
- Display equation: own centered line in italic serif, with (n) number flushed right
- Table: booktabs only — border-t-2 and border-b-2 in #111111, thin border-b under header, NO vertical rules, NO zebra rows; caption ABOVE the table ("Table 1: ...")
- Figure: content + centered caption BELOW ("Figure 1: ..."), caption in text-sm
- References: hanging indent (pl-8 -indent-8), [n] labels, cited inline as [1] in #0B5394
- Footnotes: superscript numbers in #0B5394 linking to a rule-separated footer block

## Interactions
- Links: text-[#0B5394] hover:underline underline-offset-2, no color change on hover
- Buttons: rounded-none; primary = solid #111111 that inverts to white on hover; secondary = thin border
- Focus: focus:border-[#111111], never rings or glows

## Absolutely Forbidden
- Vertical rules or zebra striping in tables
- Colorful buttons, gradients, brand colors beyond the five-color palette
- Sans-serif body text
- Rounded corners (always rounded-none)
- Shadows of any kind (shadow-*)
- Decorative graphics, emoji, illustrations — visuals appear only as numbered figures

## Responsive
- Mobile: single column, keep the centered document head, tables scroll horizontally (overflow-x-auto)
- Desktop: centered column max-w-3xl; wide screens keep margins generous like a printed page
- Font sizes shift subtly: text-3xl md:text-4xl for the title; body stays 15-16px

## Self-Check
1. Does every section, equation, figure, and table carry a number?
2. Is blue used ONLY for links and cross-references?
3. Are all corners square and all surfaces flat (no shadow)?
4. Do tables have horizontal rules only?
5. Does the page read like a printable PDF?
```

---

## Colors

- **Primary**: `#111111`
- **Secondary**: `#FFFFFF`
- **Accent**: `#0B5394`, `#F5F5F0`, `#6B6B66`, `#D4D4D0`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#D4D4D0]`
- Radius: `rounded-none`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `shadow-none`

### Interaction
- Transition: `transition-colors duration-200`



- Active: `active:bg-[#F5F5F0]`
- Focus: `focus:border-[#111111]`

### Typography
- Heading: `font-serif tracking-tight`
- Body: `font-serif`
- Mono: `font-mono`
- Hero size: `text-3xl md:text-4xl`
- H1: `text-2xl md:text-3xl`
- H2: `text-xl md:text-2xl`
- H3: `text-lg md:text-xl`
- Body size: `text-[15px] md:text-base`
- Small: `text-sm`

### Spacing
- Section: `py-10 md:py-14`
- Container: `px-6 md:px-8`
- Card: `px-6 py-5`
- Gap: `gap-2` / `gap-4` / `gap-8`

### Forbidden Classes
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `bg-gradient-to-r`
- `font-sans`

---

## Components

### Button

论文语境的操作元素：墨黑实底主按钮、细边框次按钮、hyperref 蓝引用式链接

```tsx
{/* Primary: solid ink, like a bold imperative */}
<button className="px-6 py-2.5 bg-[#111111] text-[#FFFFFF] font-serif text-sm tracking-tight rounded-none border border-[#111111] hover:bg-[#FFFFFF] hover:text-[#111111] transition-colors duration-200">
  Download PDF
</button>

{/* Secondary: thin ruled outline */}
<button className="px-6 py-2.5 bg-transparent text-[#111111] font-serif text-sm tracking-tight rounded-none border border-[#111111] hover:bg-[#F5F5F0] transition-colors duration-200">
  View Source
</button>

{/* Citation link: hyperref blue, like \cite{} */}
<button className="font-serif text-sm text-[#0B5394] hover:underline underline-offset-2">
  [BibTeX]
</button>
```

### Card

卡片以定理环境呈现：粗体标签 + 斜体正文，浅底无圆角无阴影

```tsx
<div className="bg-[#F5F5F0] border-l-2 border-[#111111] rounded-none px-6 py-5 max-w-2xl">
  <p className="font-serif text-[15px] leading-relaxed text-[#111111]">
    <span className="font-bold not-italic">Theorem 1.</span>{" "}
    <span className="italic">
      A layout in which every element carries a number can be referenced
      without ambiguity; order, once visible, reads as credibility.
    </span>
  </p>
  <p className="font-serif text-sm text-[#6B6B66] mt-3">
    See Section <span className="text-[#0B5394]">2.1</span> for the proof sketch.
  </p>
</div>
```

### Input

极简下线输入：白底细边框，聚焦时边框转墨黑，无圆角无光晕

```tsx
<div className="max-w-md">
  <label className="block font-serif text-sm text-[#111111] mb-1.5">
    Corresponding author<span className="text-[#0B5394]">*</span>
  </label>
  <input
    type="email"
    placeholder="name@university.edu"
    className="w-full px-3 py-2 bg-[#FFFFFF] font-serif text-sm text-[#111111] placeholder:text-[#6B6B66] placeholder:italic border border-[#D4D4D0] rounded-none focus:outline-none focus:border-[#111111] transition-colors duration-200"
  />
</div>
```

---

## Component Recipes


### Button

Paper-context action: solid ink, thin ruled outline, or hyperref-blue citation link

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, citation

### Card

Theorem environment: bold label plus italic body on a light fill with a left rule

**Parameters**:
- `padding` (select): Padding [default: md]
- `interactive` (boolean): Interactive

**Variants**: theorem, definition, remark

### Input

Manuscript field: thin rule border that turns to ink on focus, no rings

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, underline

---

## Example Prompts


### Researcher Homepage

Academic homepage with publication list, projects, and BibTeX citation blocks

```
Use LaTeX Paper style to build a researcher's personal homepage:
1. Document head: centered name as title (font-serif text-4xl tracking-tight), affiliation line with superscript numbers, italic contact line with hyperref-blue email link
2. Abstract-style bio: narrow centered block (max-w-xl mx-auto px-8) with bold centered "About" heading
3. Section "1  Publications": hanging-indent list with [1] [2] [3] labels, italic venue names, and [PDF] [DOI] [BibTeX] links in text-[#0B5394]
4. Expandable BibTeX citation block per paper: font-mono text-xs inside bg-[#F5F5F0] rounded-none, toggled by the [BibTeX] link
5. Section "2  Projects": theorem-style boxes (bg-[#F5F5F0] border-l-2 border-[#111111]) with bold project names and italic one-line summaries
6. Section "3  Teaching": booktabs table (border-t-2 border-b-2 border-[#111111], thin rule under header, no vertical rules) listing courses, terms, roles
7. Footer: thin top rule, centered page number, italic "Last compiled: <date>" line
8. Palette: #FFFFFF paper, #111111 ink, #0B5394 links only, rounded-none, no shadows, serif throughout
```

### Lecture Notes Page

Course lecture notes with theorem environments, numbered equations, and exercises

```
Use LaTeX Paper style to create a lecture notes page:
1. Running head: thin bottom rule, italic course code left ("CS 401: Design Science"), hyperref-blue anchor links right
2. Centered head: lecture title, lecturer line, italic date
3. Numbered sections 1 / 1.1 / 1.2 with bold section headings in font-serif tracking-tight
4. Definition and Theorem environments: bg-[#F5F5F0] boxes with bold labels ("Definition 1.", "Theorem 2.") and italic bodies
5. Display equations centered in italic serif with (1) (2) tags flushed right
6. A worked example in a border border-[#D4D4D0] box captioned "Example 1"
7. Exercises section: ordered list with bold "Exercise n." prefixes and difficulty stated in italic
8. Footnotes with superscript hyperref-blue numbers and a rule-separated footnote block
9. Strictly serif, rounded-none, no shadows, blue only for links and cross-references
```

### Academic Product Whitepaper

A landing page presenting a product whitepaper in full paper format

```
Use LaTeX Paper style to build a product whitepaper landing page:
1. Paper head: centered product-as-paper title, team members as authors with superscripts, italic version date
2. Abstract block summarizing the product in 4-5 lines, narrow and indented
3. Section "1  Motivation" with body text max-w-2xl leading-relaxed and inline citations [1] [2] in #0B5394
4. Section "2  Method": theorem box stating the core guarantee, followed by a centered display equation with (1) tag
5. Section "3  Evaluation": booktabs comparison table (Table 1 caption above, heavy top/bottom rules, no vertical rules) versus competitors
6. Figure 1: simple inline SVG line chart with centered "Figure 1: ..." caption below
7. Call-to-action as paper artifacts: solid-ink "Download PDF" button and thin-outline "View Source" button, both rounded-none
8. References section with hanging indents and a footer with centered page number
```

---

## Global CSS

```css
/* LaTeX Paper global styles */
:root {
  --ltx-ink: #111111;
  --ltx-paper: #FFFFFF;
  --ltx-href: #0B5394;
  --ltx-thm-bg: #F5F5F0;
  --ltx-rule: #D4D4D0;
  --ltx-muted: #6B6B66;
}

body {
  font-family: "Computer Modern Serif", Georgia, Cambria, "Times New Roman", Times, serif;
  background: var(--ltx-paper);
  color: var(--ltx-ink);
  -webkit-font-smoothing: antialiased;
}

h1, h2, h3, h4 {
  font-family: inherit;
  letter-spacing: -0.01em;
}

::selection {
  background: var(--ltx-thm-bg);
  color: var(--ltx-ink);
}

/* Theorem environment: bold label, italic body, light fill */
.ltx-theorem {
  background: var(--ltx-thm-bg);
  border-left: 2px solid var(--ltx-ink);
  padding: 1.25rem 1.5rem;
}
.ltx-theorem .ltx-theorem-label {
  font-weight: 700;
  font-style: normal;
}
.ltx-theorem .ltx-theorem-body {
  font-style: italic;
}

/* Display equation: centered formula, (n) tag on the right */
.ltx-equation {
  display: flex;
  align-items: baseline;
  margin: 1.5rem 0;
}
.ltx-equation .ltx-equation-math {
  flex: 1;
  text-align: center;
  font-style: italic;
}
.ltx-equation .ltx-equation-tag {
  font-style: normal;
  color: var(--ltx-ink);
}

/* booktabs table: heavy top/bottom rules, thin midrule, no vertical rules */
.ltx-booktabs {
  width: 100%;
  border-collapse: collapse;
  border-top: 2px solid var(--ltx-ink);
  border-bottom: 2px solid var(--ltx-ink);
}
.ltx-booktabs thead th {
  border-bottom: 1px solid var(--ltx-ink);
  font-weight: 400;
  font-style: italic;
  padding: 0.5rem 0.75rem;
}
.ltx-booktabs td {
  padding: 0.45rem 0.75rem;
}

/* Hanging-indent reference list */
.ltx-refs {
  list-style: none;
  padding: 0;
}
.ltx-refs li {
  padding-left: 2rem;
  text-indent: -2rem;
  margin-bottom: 0.5rem;
}

/* Small-caps label, e.g. for keywords line */
.ltx-smallcaps {
  font-variant: small-caps;
  letter-spacing: 0.05em;
}

@keyframes latex-paper-fade-in {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

.latex-paper-animate-in {
  animation: latex-paper-fade-in 0.5s ease-out both;
}
```
