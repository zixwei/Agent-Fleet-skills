# Verification

## Pick checks for the change

| Change | Verify |
| --- | --- |
| Small visual or responsive fix | Rendered before/after at affected widths, long content, and the closest layout that shares styles |
| New flow or redesign | The primary journey, narrow and wide layouts, real or representative content, reachable request states, keyboard and touch |
| Shared component API | Representative existing callers, variants, focus and semantics, controlled behavior, and existing tests |
| Async or state-heavy interaction | Slow response, failure, retry, stale response, identity changes, and navigation or unmount where relevant |
| Motion | Entry and exit, rapid retriggers, interruption, input availability, and reduced motion |
| Performance | A reproducible baseline, the changed metric under comparable conditions, and interaction regressions |

## Review in the running product

1. Run relevant existing lint, type, test, or build commands using the repository’s package manager and scripts. Add focused regression coverage where the project requires it or where an existing test would miss a concrete failure.
2. Open the actual route or surface when a browser is available. Drive the interaction as a user and inspect the result. Test representative narrow and wide viewports, supported themes or embedded webviews when affected, and localizations when text expansion matters. Exercise real data paths where feasible. Use fixtures to reproduce rare states and identify any integration still awaiting verification.
3. Look for console errors, failed requests, unexpected focus movement, inaccessible hidden controls, layout shifts, and clipped content on the changed path. Use screenshots for visual evidence and interaction traces or tests for behavioral evidence.
4. For a review, report issues by user impact with a reproducible condition, relevant code location, and actionable fix. For implementation, summarize the changes and relevant assumptions and state exactly which checks passed, failed, or could not be run.

For async regression tests, control callback or response order rather than relying on timing sleeps. For visual verification, compare at the same viewport, content, theme, and playback state. Record the route, browser or device, viewport, and tested path alongside screenshots or traces when they are needed for handoff.

## Check the specific claim

Use existing project tooling for an interaction smoke test when it can run the actual entry point. Record at least the affected journey and the interruption changed by the patch. For example, enter a draft, attempt a save that fails, check the retained text and status, retry, and reload to confirm the durable result. For a supposed accessibility improvement, drive the native keyboard sequence through the changed control, including focus restoration after an overlay or deletion. Treat a static inference or simulated event-handler pass as evidence at that level. Inspect the rendered composition and real input behavior separately when available.
