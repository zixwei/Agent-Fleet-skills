# Visual direction

## Compose for this product

Start from data, not memory: `node scripts/search.mjs "<product and mood>" --design-system` returns one matched style, palette, font pair, layout, must-haves, and anti-patterns. Add `--css` for ready color tokens. Search one domain with `--domain style|palette|font|reasoning -n 3`, or list ids with `--list`. Treat the result as a starting point; the product's own content and existing tokens win.

For a new visual identity or substantial redesign, define a compact direction before implementation. Choose a source specific to the product and translate it into two or three visible decisions about type, composition, surfaces, or imagery. Describe the primary task, what draws the eye in the first view, and what content earns that prominence. For a bounded change, use the existing visual language and the smallest variation that fits.

| Surface | Shape the first view around |
| --- | --- |
| Landing page | A legible proposition and the strongest available proof, such as a use case, product view, or supplied image |
| Storefront | The thing people buy, the attributes they compare, and the conditions that affect a purchase |
| Workspace or dashboard | The first decision and its evidence, quick scanning, and a stable location for repeated actions |
| Settings or form | Clear grouping, current values, consequences, and indication of where changes apply |
| Mobile transaction | The next decision and its cost, short deliberate steps, and a reliable return to the draft |

Use realistic content in the first pass. For a queue, include a long name, a meaningful urgent item and its reason, and the full expected density. For a product landing page, put a recognizable artifact or specific evidence alongside the proposition. Use reference material for visual principles; translate those principles into the requested product and its assets.

## Establish hierarchy and character

- Connect typography to role. Start with one legible text family, give the primary title and the main working text distinct treatments, and add a second family when it serves the brief. Use type size, weight, width, alignment, and whitespace as a hierarchy. Use tabular numerals when comparing times or amounts.
- Pick a recognizable composition at the section level. Use rows for repeated data, panels for separate work surfaces, and whitespace or a single boundary for grouping. Inspect the amount of contrast spent on decoration, labels, and status against the content the user must act on.
- Choose imagery only where it proves something, communicates a subject, or carries the intended identity. Establish its crop and placement at wide and narrow widths and preserve text legibility. Use provided and appropriately licensed assets according to the brief. Plan fallback geometry before fetching an asset.
- Put UI copy at the decision it changes. Keep action labels specific. Use status copy that distinguishes cached, saving, saved, rejected, and unavailable. Keep placeholders out of essential labels and remove repeated ornamental copy during the visual pass.

## Refine a real screen

Where rendering tools are available, capture the first view and the main task state at a wide and a narrow width after implementation. Read the screen in three passes. Check what the user is likely to notice first, what can be found without hunting, and what operation is possible right now. Inspect long content, dense groups, contrast, and how the transition lands. Make a targeted correction and compare the same states again. For a design-only task, describe the responsive layout, token roles, states, and copy concretely enough to implement.

When proposing a new visual direction for handoff, specify actual values for the core surface, ink, and emphasis colors, and a type family or stack with a distinct role for each treatment. Give at least one concrete layout dimension that affects the main task. Reuse the corresponding existing tokens in an established product. Include the decision behind each major choice so a later implementation can adapt it without losing its purpose.
