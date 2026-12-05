# Semantic HTML

Use this for a standalone page, server-rendered markup, or a task whose behavior can be represented by browser primitives. Jump to the section that matches the change.

## Page and navigation

- Start from the way the page will be opened. For a file handoff, make the document usable at its local path. For a hosted site, use the actual routes and asset base. Confirm whether offline use or a single file is expected before introducing network resources or modules that require serving.
- Give the document a doctype, language, charset, descriptive title, and a viewport that permits zoom. Use a page heading and an outline that reflects sections. Name distinct navigation regions. Put unique primary content in `main` and provide a skip link when repeated navigation is substantial. Keep focus order and comprehension aligned with the source order.
- Use anchors with real destinations for navigation, including actionable fragment links. Use buttons for actions. Give form buttons explicit types. Keep interactive elements separate and use a concrete accessible name for each icon-only action. Use `aria-current` for the current navigation item when appropriate.
- If navigation collapses, choose a native disclosure when click-to-expand is enough. For custom controls, model expanded state and ensure collapsed links cannot receive focus. Keep nav links usable with keyboard and touch. Reserve menubar semantics for app-style menus whose keyboard contract actually matches.

## Compose content and controls

| Need | Start with | Check |
| --- | --- | --- |
| Standalone section with a heading | Section or plain grouping | Reserve landmarks for regions that help orientation |
| A short independent item | Article or list item, as the content warrants | Headings describe the item and repeated options have clear names |
| Comparable rows and columns | Table with headers and a useful caption | Preserve header associations. Scope any horizontal scroll to the table |
| A readable definition or label-value pair | Definition list when the meaning fits | Keep long values wrapping or individually scrollable |
| Inline expandable content | `details` and a meaningful `summary` | Check collapsed keyboard order and text selection |
| A task requiring modal attention | Native `dialog` through `showModal()` where supported | Label, focus entry and restoration, Escape, visible close, internal scroll |
| A choice within a form | Native select, radio group, or checkboxes | Match single or multiple choice and expose current value |

Use meaningful markup even when no stylesheet is available. Expose text for status, counts, units, and actions that a visual icon or color conveys. Scope pointer and focus behavior to the element that performs the action. For a custom widget, verify the corresponding interaction pattern before reproducing its keyboard contract. [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) · [HTML dialog](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog)

## Forms, validation, and outcomes

1. Use a real `form` and a meaningful submission path. Choose `GET` for read-only queries that belong in the URL and a server-supported mutation method for writes. In purely local demos, label an action with its local effect. Use real destinations, download files, or working in-browser behavior for presented actions.
2. Give each control a visible label or appropriate grouped legend. Include a `name` when the value must be submitted. Choose `type`, `inputmode`, and `autocomplete` for the field's actual semantics. Use `required`, limits, and patterns only when they match accepted values. Keep helper copy and errors associated with the field. Use native validation for routine constraints and custom validation when the flow requires it.
3. Handle Submit, including Enter and an explicit submit button. Preserve typed values on validation or request failure. Place any error summary where focus can reach it, associate inline errors with controls, and announce meaningful asynchronous outcomes. Move focus when an error prevents progress and the focus move helps resolve it. Confirm a durable save after it completes.
4. Keep secondary actions out of the submission path. A Cancel or Add Row button inside a form needs `type="button"` unless it intentionally submits. Understand which disabled or unnamed controls FormData omits. Keep submitting state and form ownership consistent when there are multiple submitters.

Example of a search form whose query is shareable and restorable through browser history. Use the actual page endpoint and a query name the server understands.

```html
<form action="/catalog" method="get" role="search" aria-label="Workshop catalog">
  <label for="catalog-query">Search workshops</label>
  <input id="catalog-query" name="q" type="search" autocomplete="off">
  <button type="submit">Search</button>
</form>
```

For in-page filtering on a static site, keep the HTML list readable first and then reveal enhanced controls when their script is ready. Publish the filtered result count using a small status region rather than making the entire list live.

## Images, text, and localization

- Write meaningful alternative text for information conveyed by an image. Use empty alternative text for purely decorative imagery. Put captions next to their figures. Give the image its expected aspect ratio and account for missing assets.
- Use `time` for meaningful machine-readable dates and real currency and units in display content. Preserve headings and labels when text is translated. Set `dir` correctly when direction matters and consider `bdi` for unknown-direction inline user input in mixed-direction content.
- In standalone deliverables, verify local fragment IDs, relative paths, and controls as part of the actual page. Use realistic content at the intended length and structure, including long names, missing details, zero results, and populated states.
