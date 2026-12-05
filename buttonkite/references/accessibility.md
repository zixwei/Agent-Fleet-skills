# Accessibility

## Semantics and feedback

- Start with native links, buttons, form controls, headings, landmarks, and lists. Use a tested accessible primitive for composite controls. Use ARIA for semantics native HTML cannot express. Keep role, state, and keyboard behavior aligned.
- Give controls stable accessible names. Associate labels, hints, and errors programmatically. Give meaningful images contextual alternatives and decorative images an empty alternative. Test icon-only actions with assistive technology when available.
- Communicate loading, validation errors, and success where they matter. Use an appropriate live region for non-focus updates that users need to hear. Avoid announcing every change in high-frequency streams. Use text or another perceivable cue alongside color for meaningful states.

## Focus and input

- Verify the tab sequence and visible focus. Keep focused controls visible around sticky regions, the mobile keyboard, or overlays. Ensure hover-revealed actions are available through keyboard and touch. Provide a usable alternative to drag-only actions when the feature supports drag.
- For a modal, choose a useful initial focus target, contain focus while open, and return focus to its trigger or a logical successor on close. For menu and tab patterns, use the keyboard behavior provided by their primitives. Handle Escape and dismissal according to the interaction’s role and avoid losing unsaved work.
- Test contrast for text, indicators, and meaningful control boundaries in supported themes. Check reflow at zoom, larger text, and sufficiently usable hit targets in dense controls. Preserve keyboard operation and information with reduced motion or forced colors when relevant.

Automated accessibility checks can catch missing attributes and contrast failures. Pair them with manual keyboard operation and, when available, a focused screen-reader check of the changed workflow. Consult the [W3C ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) for unfamiliar widget patterns.

## Use concrete checks

- For WCAG 2.2 AA checks, typical minimum ratios are 4.5:1 for normal text, 3:1 for qualifying large text, and 3:1 for the visual information needed to identify active controls and their states. Check applicable exceptions and the appearance against the actual neighboring color. Inspect focus and selected states separately from default text. [Text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [Non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- Check reflow at a width equivalent to 320 CSS pixels for vertical reading, with the standard's exceptions for content that needs two-dimensional layout. Check that a focused target remains visible above sticky and fixed layers. For WCAG AA target size, check the 24 CSS pixel minimum and its spacing and other exceptions. Prefer comfortable touch sizes when the task and density permit. [Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) · [Focus](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) · [Target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- For a toggle or disclosure, verify the UI's label, state, and focus lifecycle. An opacity fade and pointer-event guard alone still leaves focusable descendants in the tab order. Coordinate their operability with the logical state and animation.
- Compute the ratio for two resolved opaque hex colors with the bundled Node script. Run it from the skill directory or pass the absolute script path. Use a measured representative background for gradients, imagery, translucency, and changing themes.

```sh
node scripts/contrast.mjs '#172033' '#ffffff' 4.5
```

The script prints the ratio and compares the unrounded value to the threshold. A failed comparison exits with code 1 and invalid input exits with code 2. Use the ratio as evidence for the specific color pair.
