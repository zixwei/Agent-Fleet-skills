# Component architecture

## Locate boundaries

- Keep general interaction primitives separate from feature-specific composition. A button or dialog primitive owns semantics and interaction details. A feature component owns the business action and its presentation. The route or feature boundary coordinates data and navigation when those responsibilities exceed a single component.
- Prefer the existing primitive or design-system component. Extend it through the established variant or composition mechanism when the requirement applies broadly. Keep feature-specific markup and logic in the feature. Extract after a stable responsibility emerges, such as repeated behavior, an independent lifecycle, or a testable interaction contract.
- Make public inputs describe caller intent. Prefer `variant="destructive"` or a discriminated mode to combinations of flags that can conflict. Expose domain events or native events consistently with the project. Expose slots or children for caller-controlled content. Keep data fetching, authorization, and feature-specific copy out of general primitives.

| When callers need | Use |
| --- | --- |
| A stable semantic choice such as primary, secondary, or destructive | A typed variant with meaningful defaults |
| A choice that changes content order or adds independently reusable regions | A slot or a named composition exported from the primitive |
| Coordination between independently placed parts of one interaction | State owned by their nearest feature or compound root with a narrow shared context |
| Different focus, hydration, or permissions | Separate feature compositions on shared primitives, with explicit ownership at each boundary |

## Define behavior at the boundary

- Pick one owner for each controllable value. Offer controlled and uncontrolled forms only when callers need both. Document the controlled value and change event, the initial default, and who owns resets. Avoid switching ownership during the lifetime of an instance. Preserve intentional state across rerenders and reset it when the entity or workflow identity changes.
- Give repeated items stable identity. Keep DOM order, focus, and refs stable during partial updates. Preserve public defaults and variants during refactors. Test representative existing callers when a shared primitive changes.
- For dialogs, menus, popovers, and tooltips, start with a primitive whose behavior matches the interaction. Check dismissal, focus, nested overlays, outside interactions, scroll boundaries, and message placement. Reserve tooltips for supplementary information and give icon-only controls a stable accessible name.
- For forms, preserve user input through validation and server failures. Associate errors with their fields, present form-level failures where the user can find them, and use the project’s form or validation conventions. Guard submissions during the request, provide visible progress where needed, and account for server-side idempotency when a retry could duplicate a durable action.

## Keep APIs proportional

For a provider settings page, compose existing inputs and buttons into a feature-specific form. Let that form own the edit session and let the data layer own persisted settings. Keep provider-specific capabilities out of the input primitive. If the same settings form is used in onboarding and settings, reuse the feature component and give each caller ownership of what happens after a successful save.

Before extracting a reusable component, identify its consumers, allowed variants, which node receives the ref and event handlers, who supplies the accessible name, and whether an element can change its semantics. Keep keyboard and pointer contracts consistent across variants. Preserve project conventions for emitting changes, event composition, and styling overrides. Cover one representative consumer per materially different use.
