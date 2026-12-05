# UI and design systems

## Define the visual hierarchy

- Start with what the user came to do. Give the main content and action clear prominence through type, spacing, position, and contrast. Place related information and controls together. Use headings, labels, and help text when they guide comprehension or action.
- Match the product’s usage. A frequent workflow benefits from predictable navigation, useful density, and fast repetition. A discovery or marketing page can dedicate more space to imagery and storytelling. Choose a visual direction from the product, brand, and supplied references. Carry it through type, surfaces, layout, and imagery.
- Use representative data and content lengths. Validate the shortest and longest expected labels, translated text where applicable, and realistic missing content. Write empty states that distinguish first use, no results, and unavailable data, with a relevant next action.

## Use tokens by role

- Follow the project’s token and styling conventions. For a new system, define primitive scales for color, spacing, type, radius, elevation, and motion. Expose recurring UI decisions with semantic names such as `surface`, `text-muted`, `border`, `focus-ring`, `space-panel`, `radius-control`, and `radius-overlay`. Scope component tokens to repeated customization needs.
- Choose radius by shape and purpose. Define control, surface, and overlay radii once they represent consistent roles. Use a pill or circle for chips, toggles, and avatars when the content and geometry call for it. Preserve consistent spacing around nested corners and inspect the result at actual rendered sizes.
- For supported themes, override semantic tokens at the theme boundary and verify foreground/background pairs, dividers, focus, and interaction states in each theme. Pair color cues with text, an icon, or a shape when they carry meaning.
- Reuse established scales and variants before adding values. Keep local exceptions for deliberate composition or optical alignment. Add a token when a design decision needs consistent reuse or theme control.
- For a new system, prove the token roles in a representative control, dense content row, and feedback state before propagating them. Check the foreground against each actual surface it can occupy. Theme-specific values may need separate roles when the same semantic color cannot serve both text and backgrounds.

For a new settings screen, map a button and text field to `radius-control`, a grouped preference panel to `radius-surface`, and a modal to `radius-overlay`. Assign `space-field` to the gap between a label and input, `space-group` to related rows, and `space-section` between separate tasks. Use the rendered hierarchy to tune the values, then compare other surfaces using the same roles before changing a shared token.

Choose visual tokens alongside component states. A destructive button needs a readable foreground, coherent hover and pressed states, and a focus ring that remains distinct on nearby surfaces. For optical nesting, compare the inner curve with the outer curve and inset. Establish spacing before adding elevation to solve grouping. Use the app’s CSS variables or its theme layer for semantic values, and make dark or high-contrast overrides at the theme boundary.

## Make the layout adapt to content

- Let the content determine where a layout needs to reflow. At smaller widths, keep the primary action clear and convert secondary columns or navigation into an appropriate interaction with a clear way back. Preserve reading order and keyboard order through reflow.
- Choose what changes at a breakpoint: wrap, stack, collapse to a disclosure, or move to a dedicated view. For split list/detail flows, keep the selected item addressable and restore queue scroll and focus on back navigation. Use a container-based adaptation when a shared component can appear in different-width regions at the same viewport size.
- Use the containing layout to size reusable components. Allow flex and grid children to shrink and wrap. Use `min-inline-size: 0` where intrinsic content pushes tracks wider than intended. Wrap names and prose. Constrain table, code, or timeline overflow to the region that needs it and make that region operable.
- Account for scroll ownership, sticky controls, zoom, and the viewport keyboard. Apply safe-area insets to edge-aligned surfaces when the target viewport requires them, including bottom bars and drawers. Check inset values with actual device or emulator support when available.
- Reserve space for media, async content, and overlays. Inspect realistic short and tall viewports. Confirm that fixed elements leave the focused field and primary action reachable.
- Keep sticky controls from consuming the usable viewport at high zoom or short heights. Let temporary footers return to document flow or become part of the interaction’s main scroll region when the screen needs that space.
