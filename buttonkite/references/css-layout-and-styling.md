# CSS layout and styling

Use this for plain CSS and for debugging computed layout under any framework. Start with the section that explains the symptom. Styles and design systems belong to the project, so reuse its tokens and conventions first.

## Explain the layout before changing it

Inspect the computed styles and the nearest layout or scroll ancestor. Find which box controls width, height, scrolling, or clipping. Compare a working width with the failing width. For an element that exceeds its column, inspect min-content sizing, child intrinsic width, nowrap text, and grid track definitions before hiding overflow.

| Symptom | Inspect first | Typical correction |
| --- | --- | --- |
| One long label expands a card or column | Flex item's automatic minimum and grid track min size | Set `min-inline-size: 0` on the shrinking item, use `minmax(0, 1fr)` when the track needs to shrink, and wrap text intentionally |
| A sticky header scrolls away or never sticks | Its scroll ancestor, inset, and available area of travel | Put stickiness in the correct scroll region, provide the inset, and account for focus and anchor clearance |
| An overlay paints below a neighbor | Ancestor stacking contexts, clipping, and top-layer behavior | Move the overlay to the relevant layer or correct its containing context before changing local z-index values |
| The page jumps as media or results arrive | Intrinsic dimensions, placeholder geometry, or font metrics | Reserve the media ratio and use a placeholder close to the resulting content footprint |
| A narrow panel breaks inside a wide page | The panel's own inline size rather than the viewport | Use intrinsic wrapping or a container query where the project supports it |

Use grid for rows and columns that coordinate and flex for one-axis distribution. Use normal flow for reading surfaces. Keep `overflow` local to content that actually needs a distinct scroll region. Use one clear scroll owner for modal content and leave enough room for the focus indicator. For layout changes, test the small and large sizes plus the width where the design changes behavior.

## Layout patterns

Start with an honest narrow layout and add columns once content has enough room. For a fluid card collection, cap the minimum track at the available width. Set the intended maximum width on the reading container.

```css
.page {
  inline-size: min(calc(100% - 2 * var(--page-gutter, 1rem)), 72rem);
  margin-inline: auto;
}

.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 16rem), 1fr));
  gap: var(--grid-gap, 1.25rem);
}

.card-grid > * { min-inline-size: 0; }
```

For an item that can appear in a main column or a sidebar, use an outer wrapper as the query container. Apply the detailed style to descendants and give them a workable default before any container rules. Media queries still fit changes in the overall page shell or user preferences. [CSS container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)

```css
.card-region { container-type: inline-size; }
.card { display: grid; gap: var(--space-control, 0.75rem); }

@container (min-width: 26rem) {
  .card { grid-template-columns: 7rem minmax(0, 1fr); }
}
```

- Let call-to-action rows wrap based on content. Check long translated text and long unbroken addresses separately. Use `overflow-wrap: anywhere` for values allowed to break. Give wrapped text room to grow vertically. If truncation serves a scanning task, give a predictable way to view the full value.
- Separate viewport height from content height. Prefer a minimum block size for surfaces that can grow. For a full-screen overlay, account for device chrome, keyboard, safe areas, and an internal scroll region when needed. Test short heights and zoom. Keep the focused input and primary action reachable.
- Use logical spacing and alignment where direction can vary. Preserve meaningful document order at every breakpoint. Reserve width-driven adaptations for details that need them and prioritize a simple single-column flow at narrow widths.

## Cascade, tokens, and component states

1. Identify which rule wins and why. Check origin, layer, selector specificity, source order, and inheritance. Fix the ownership of the property before escalating specificity. If introducing cascade layers, check how existing unlayered styles interact with them. Add a documented layer order to a new stylesheet only when the separate concerns justify it.
2. Use semantic custom properties for values reused by more than one surface or overridden by a theme. Define the smallest useful role map, such as canvas, surface, text, muted text, emphasis, focus, spacing, and component radius. Keep arithmetic values and local one-offs near their component. Give public variants stable names or data attributes.
3. Build a state matrix for interactive primitives. Specify rest, hover where supported, visible focus, pressed or selected, disabled, and busy when applicable. Keep the underlying semantic attribute and the rendered state in sync. Do not depend on hover to reveal an essential action. Confirm visual differences in every affected theme.
4. Use size, weight, width, leading, and grouping to express hierarchy. Prefer `rem` for scales that must respect text sizing, and unitless line heights where they fit. If interpolating display type with `clamp`, include a readable relative minimum and check zoom and long lines. Reserve large emphasis treatments for the primary signal.

Where light and dark themes are requested, choose who owns the preference, apply resolved colors to the right theme boundary, and choose a browser color scheme consistent with it. Keep browser defaults readable before any script runs. Check surfaces, native fields, icons, focus, and status colors in each mode. Use the Buttonkite contrast helper for resolved solid color pairs, then inspect rendered overlays and mixed backgrounds.

## Finish without inflating CSS

- Style repeated content through shared patterns and existing tokens. Extract at a genuine repeat or boundary. Keep state styling in the component that owns the behavior. Avoid copying near-identical breakpoints across variants.
- Keep low-risk effects optional. Use a readable solid background or static position first, then layer supported effects. Avoid transitions on every property. Measure long lists or animated paint-heavy effects when they touch a hot interaction.
- Verify at actual content widths, with keyboard focus, increased text size, changed copy, and text direction when relevant. Test a wide and narrow state side by side. For motion or color accessibility checks, open only the corresponding guidance.
