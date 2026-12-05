# State and data

## Pick the owner

| Value | Starting point |
| --- | --- |
| A menu, transient interaction, or editable input | Local state or the feature’s existing form abstraction |
| A value needed by nearby parts of a screen | Closest common owner or feature-scoped state |
| A shareable or back-button-sensitive filter, sort, or tab | Route or URL state with validation and defaults |
| API records, pagination, background refresh, or mutations | Existing server-data cache or framework data layer |
| A cross-route client concern with independent consumers | Existing app-level context or store with narrow subscriptions |
| A value computable from other inputs | Computed value or selector |
| A preference that must survive restarts | App persistence layer with defaults and migration where relevant |

Promote state only when its ownership or lifetime demands it. Reuse the project’s existing primitives before considering another library. Keep one durable authority and define how any editable snapshot is initialized, updated, and discarded. Updating remote cache and form drafts can serve different purposes when their lifecycles are explicit.

## Model transitions explicitly

- For workflows with mutually exclusive states, represent valid states and transitions with a reducer, discriminated union, or existing state machine. Represent independent axes independently. For example, a list can have usable data and a background refresh failure at the same time.
- Trigger a user action from its handler. Use effects or subscriptions for external synchronization such as a timer, observer, or transport. Clean up on changes and unmount. Keep render and derivation free of mutations, subscriptions, and network calls.
- Scope request and cache identity to everything that changes the result, including search parameters, pagination, and tenant or account when relevant. Cancel obsolete work where supported. Ignore obsolete completion events when cancellation cannot guarantee that a result will never arrive. Clear or isolate data on identity change.
- Make retries safe for the operation. For optimistic edits, update the cache that serves the visible screen, track which operation owns the prediction, and reconcile with the server on success or failure. Resolve overlapping changes per entity so an older rollback cannot overwrite a newer edit. Prefer a pending state when failure cannot be undone cleanly.
- Treat cancellation and stale-result protection as separate parts of the transition. Retire the logical owner before calling an abort or notifying an observer that can synchronously trigger another transition. Gate chunks, completion, errors, cleanup, and returned handles against the same owner. Give each retry a fresh operation identity even for the same entity and query.
- Treat persisted input as untrusted and potentially outdated. Validate on read, apply safe defaults, and migrate prior versions when necessary. Keep secrets out of browser persistence. In server-rendered applications, ensure the initial client render agrees with server markup and apply client-only preferences through the existing hydration strategy.

## Example decisions

- **Search and filters.** Keep an uncommitted search input local if needed. Store the committed query in the URL when it should be shareable. Derive the cache key from the committed query and current filters. Decide how filter changes reset pagination. Cancel or ignore obsolete responses and check that back/forward navigation restores the intended view.
- **Editing a record.** Initialize a draft for the record and retain edits when a save fails. Define what happens if the server record refreshes while the draft is dirty. Reconcile with the saved data after success. Apply form feedback or close the editor only if the initiating edit session is still active. Decide whether edits made during a pending save remain in the draft or whether the inputs are briefly locked. Make pending status visible.
