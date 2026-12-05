# Performance

## Measure the affected user path

Define the symptom and the interaction where it occurs. Record a baseline with a representative production build, realistic data, and relevant device or network conditions when possible. Use the same conditions after the change. Separate initial loading, interaction responsiveness, layout instability, and memory growth so the optimization addresses the observed bottleneck. Use field metrics for real-user experience when available and lab traces to reproduce and diagnose it.

For public web experiences, commonly used good field thresholds at the 75th percentile are LCP at most 2.5 seconds, INP at most 200 ms, and CLS at most 0.1. Use project budgets when they exist. For a feature or local app, measure task-specific outcomes such as keypress-to-paint, first visible response, scroll smoothness, or retained memory after repeated navigation. Run comparable samples and distinguish cold and warm loads. [Core Web Vitals thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds)

| Symptom | Inspect | Candidate fixes |
| --- | --- | --- |
| Critical content appears late | Request waterfall, discovery of critical media, server timing, route JavaScript | Discover critical resources earlier, eliminate avoidable waterfalls, and defer genuinely noncritical code and assets |
| Typing or clicking feels delayed | Input delay, long tasks, rerenders, expensive filtering, layout or paint | Narrow subscriptions, reduce synchronous work, avoid redundant layout, and move proven heavy work off the hot path |
| Layout jumps | Media dimensions, font swaps, async content, inserting content above the viewport | Reserve realistic space, align placeholders with final geometry, and keep scroll anchors stable |
| Large lists scroll poorly | Render and DOM cost, row paint, memory, item identity | Simplify rows, paginate or virtualize when measured, and verify keyboard focus, navigation, and scroll restoration |
| Repeat navigation becomes slower | Retained listeners, timers, observers, requests, and cache growth | Release resources on lifecycle boundaries and bound caches using the project’s data lifetime policies |

## Make targeted changes

- Optimize delivery according to context. Serve appropriately sized media. Preserve intrinsic dimensions. Defer offscreen assets and prioritize media that determines initial rendering. Split large, infrequently used features at meaningful boundaries and check for new waterfalls.
- Keep hot updates close to their consumers. Use profiling to justify memoization, virtualization, idle work, or workers. Weigh CPU, memory, and interaction costs against added complexity. Measure representative desktop webviews if the app explicitly supports them.
- For loading, start with the waterfall and costs on the route’s critical path. Overlap independent requests while preserving true data dependencies. Inspect route JavaScript and hydration boundaries before adding micro-optimizations. For interactions, isolate the input delay, handler time, and next paint. Virtualization, scheduling, and caching help different parts of that latency.
- Check which imports land in the initial route chunk and whether deferred work introduces another blocking request later. For optional editors, charts, and overlays, prefer splitting at the real interaction boundary when the trace justifies it. If you preload on user intent, compare the first-use latency with the bytes spent on users who never enter the feature.
- For streaming interfaces, coalesce rendering during bursts if profiling shows work per chunk is expensive. Bound retained data and flush the last pending update on completion. Keep Stop and input responsive while the stream is active. Respect the reader’s scroll position when they move away from the newest message.
- Record the metric, scenario, and before/after results when making a measured claim. Distinguish production evidence from lab results. If the environment prevents measurement, describe the concrete code change and the performance check still needed.
