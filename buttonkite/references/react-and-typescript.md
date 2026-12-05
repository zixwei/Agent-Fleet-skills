# React and TypeScript

Read installed versions and project conventions before choosing an API. Start with the framework’s existing route, data, form, and component primitives. The state and UI references remain applicable across Vue, Svelte, and other stacks with their own reactive APIs.

## React state and rendering

- Compute derived values during rendering. Put actions that arise from a particular event in that event’s handler. Reach for an Effect to synchronize with an external system and clean up the same work it started. Trace an Effect-driven state loop through its owner before changing dependency arrays.
- Use stable, semantic keys for repeated entities. Key an intentional reset at the narrowest entity or workflow boundary. Decide separately whether a draft should be persisted. Keep live typing in its immediate owner and subscribe to only the data each consumer needs. Treat React memoization as a performance choice supported by a trace.
- Defer expensive result rendering when the UI needs urgent keystrokes and non-urgent results. Keep the controlled field urgent. Treat deferred rendering, debouncing requests, and ignoring obsolete responses as independent decisions. Preserve the latest visible intent during transitions.
- Use the project’s external-store binding when available. For direct `useSyncExternalStore` integration, expose stable snapshots while the store is unchanged, unsubscribe correctly, and ensure the initial server snapshot matches hydration. [React Effects](https://react.dev/learn/you-might-not-need-an-effect) · [External stores](https://react.dev/reference/react/useSyncExternalStore)

## Boundaries, types, and styling

- In server-rendered or Next.js apps, keep server data access and secrets on the server. Put interactive needs at a narrow client boundary and pass supported serializable data across it. Match the initial rendering of date, locale, theme, and generated IDs. Block accidental request-scoped cache sharing across users. Start independent data requests together where data dependencies permit it.
- Derive clear types from actual component and domain contracts. Use a discriminated union for mutually exclusive statuses. Validate external values at the relevant boundary. Keep IDs, state transitions, and callback payloads specific enough to prevent mixing categories. Handle supported older states through explicit migration or defaults.
- Follow the installed Tailwind theme setup and existing CSS variable conventions. Use discoverable static class variants for dynamic choices. Route continuous values through an existing token or a CSS variable. Use the project’s class merging pattern when consumers can supply overrides.
