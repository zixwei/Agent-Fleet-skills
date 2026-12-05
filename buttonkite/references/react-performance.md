# React performance

Open the section that matches the observed bottleneck. Read the project's React and framework versions and compiler setup before choosing APIs. In recommendations, show the performance consequence, the behavior that must survive, and the observation that would establish the change. A review based on source can identify a dependency chain or render cause and propose a measurement.

## Slow route or initial paint

Trace the request dependency graph before editing. Mark authentication, authorization, identity resolution, critical content, and optional panels. Start independent reads as soon as their prerequisites are known. A real dependency or access check remains upstream of the work it authorizes. A blanket `Promise.all` can introduce a dependency error or delay the earliest useful view if optional data shares its await.

For an App Router page, render the shell once it has its required data. Put an async component under a Suspense boundary when its unresolved data can be revealed later. Initiate downstream requests early where their authorized inputs are known. If the parent awaits optional results before returning the boundary, the boundary cannot reveal that shell during the wait. Design fallbacks that fit the eventual layout and isolate failures only where the UI can usefully continue. [Next.js data fetching](https://nextjs.org/docs/app/getting-started/fetching-data)

For example, a workspace page can resolve the session, start the authorized workspace lookup alongside a session-scoped locale read, then begin independent panel reads after the workspace check. Keep a slow optional activity panel under its own boundary. Measure whether this starts the reads earlier and releases the header sooner under the same input, access permissions, cache state, and throttling.

## Too much client code or serialized data

- Trace from the affected route into actual initial chunks. Follow client boundaries and common imports before changing individual imports. Keep non-interactive views and data transformations server-side where the framework supports it. Send the smallest useful view model across the serialization boundary. Account for bytes in HTML, framework payloads, and client bundles separately.
- For an infrequent chart, editor, or inspector, tie lazy loading to its entry point, for example a conditional client subtree with a supported dynamic import. A static import can carry the dependency onto the critical path even when rendering is conditional. Verify that the library leaves the initial graph and the entry interaction handles loading and recovery. Preserve server-rendered content where it benefits the page. [Next.js lazy loading](https://nextjs.org/docs/app/guides/lazy-loading)
- Keep deduplication scoped. Check identity dimensions such as workspace, viewer visibility, permissions, and data revision before sharing cached results. Use the framework's request-local approach for viewer-sensitive reads when suitable. A module-global map can share results across requests and retain data indefinitely. If retaining a shared cache is part of the design, scope its keys and specify invalidation, expiry, and failure behavior. [React cache](https://react.dev/reference/react/cache)

## Slow typing, selection, or scrolling

1. Reproduce an actual interaction with realistic data. Use a browser trace to separate queue delay, JS work, React commits, layout and paint. Use React profiling to find where expensive renders originate. Compare production behavior or a profiling build as appropriate. Development timings can include work absent from production. [React Profiler](https://react.dev/reference/react/Profiler)
2. Find what each keystroke invalidates. Keep the input update urgent and local. Derive view data from its inputs and remove effect-driven mirrored state that adds a commit. Give the expensive subtree stable inputs or a narrow store subscription so unrelated updates can skip it. Verify whether compiler or project conventions already handle memoization.
3. Choose an approach that fits the cost. If the expensive part is repeated rendering, isolate it and test a deferred results value or an appropriate transition. If a single search consumes a long synchronous task, profile indexing, paginated search, or moving that computation off the main thread. Scheduling by itself does not shrink a synchronous task. If rows dominate DOM and paint, consider pagination or virtualization and preserve keyboard navigation, selection, row identity, and scroll restoration. [React useDeferredValue](https://react.dev/reference/react/useDeferredValue)
4. Keep network frequency distinct from render scheduling. Debounce or deduplicate remote suggestions only where appropriate. Invalidate older requests on query change, clear, unmount, and identity changes. Test a slow earlier response arriving after a newer result, including when the last query is empty. Mark stale results when showing them while waiting for current results.

When the brief identifies a long synchronous search, give a specific first change and why it frees the urgent path. For example, keep the controlled field local and immediate, put the search of an immutable dataset in a worker, and have the list consume matching IDs from the latest request. Transfer or initialize the dataset once per revision, reject stale query and dataset results, preserve selection by entity ID, and verify matching and order. Compare that with a reusable index if it can shorten the work enough without a worker. When render and paint are the actual bottleneck, isolate the expensive result subtree and defer its inputs first. Treat the chosen change as a testable proposal if the application cannot run.

## Verify the improvement

| Claim | Comparable observation |
| --- | --- |
| Less critical waiting | Server trace or request waterfall plus time until the first useful view and optional panel completion |
| Lighter initial load | Built route/chunk and framework payload sizes, actual initial requests, and first activation of the deferred feature |
| Smoother input | Repeat the same input with the same data and CPU settings. Compare input-to-paint, long tasks, and the implicated React work |
| Safe identity and ordering | Exercise different viewers with different permissions, failure/retry and out-of-order results, stable row keys, and retained focus and selection |

Separate cache hit and cold runs. Record enough information to reproduce the comparison. If a live build or profiler is unavailable, label expected wins as hypotheses and explain how to test them.
