# Vanilla JavaScript

Use this for interactive HTML that needs browser behavior beyond native controls. For state ownership and persistence across features, see the state and data guidance. For a straightforward disclosure, choice, anchor, or form submission, start with the native HTML behavior.

## Start from useful HTML

- Identify what still works before JavaScript loads or when it fails. Keep navigation, content, and ordinary form capabilities in the HTML when they can stand alone. Mark enhancements hidden or unavailable until their prerequisites are present. Attach handlers before exposing controls whose action depends on them.
- For a single-file deliverable, put small page-specific code in an inline classic script near the end of `body` if it must run directly from disk. For a hosted site with a durable code boundary, use a deferred classic script or `type="module"` and split only where a useful responsibility exists. Keep init scoped to its feature root and compatible with repeated mounts.
- Bind to a focused set of elements owned by the feature. Use `data-*` hooks where style classes may change. Delegate from the nearest stable container when item sets are replaced. Check that `event.target` is usable and the matching element belongs to the expected control set. Immutable constant groups can use direct listeners.
- Use the DOM as the owner of native field and disclosure values unless another layer needs them. Derive display from current inputs. Keep non-DOM state in a small object or closure for its feature. Update the narrowest useful region. Avoid replacing the focused element, resetting another input, or rerendering a live region on keystrokes unless needed for feedback.

## Make interactions behave like their controls

- Handle the semantic event. Use `submit` for a form, `change` for committed choices, and `input` for live editing. Allow native link navigation and keyboard behavior by default. Intercept only interactions the script implements, and preserve modified clicks where links can open in another tab. Prefer native live controls over a custom keyboard simulation.
- Keep visible state and DOM semantics aligned. Update expansion attributes and the content's availability together. An element hidden by opacity or pointer-events still needs correct keyboard and assistive-technology behavior. Use `hidden` for unavailable regions and verify that stylesheet display rules preserve it. When hiding a focused region, move focus to the initiating control or a stable fallback.
- Use a stable status element with a short message for meaningful asynchronous changes. Announce the result count or completion when useful. Keep progress and errors beside the action that caused them. For custom overlays, verify keyboard and touch closure, focus containment and restoration, and scroll behavior. Start with native `dialog` where it fits the target browser and interaction.
- Use UI states that match actual operations. An in-browser filter has neutral initial, results, and no-results states. A mutation additionally has pending, failed, and confirmed states. Disable or gate repeated actions according to the behavior of the underlying operation. Preserve the draft while reporting a failure.

## Fetch, interruption, and lifecycle

- Tie request identity to its operation or query. Abort work that the user no longer needs and guard completion, error, and cleanup against stale identities. Preserve the latest intent if a transport completes out of order. Use request-specific signal and cleanup ownership across navigation or removal.
- Check response status before reading a success payload. Handle network failure, malformed data, empty results, and permission or validation errors when relevant. Use text nodes or `textContent` for untrusted display values. Compose URL parameters with `URL` or `URLSearchParams` and validate inputs at their actual data boundary.
- A durable mutation has two distinct outcomes. The UI must associate feedback with the submitting operation. The server must protect the intended write order or duplicate operations when those risks exist. Browser abort alone does not undo a request that was accepted. Use the API's revision, serialization, or idempotency semantics as applicable.
- Scope cleanup to the feature lifetime. For a mounted widget, return a cleanup that removes listeners and releases owned requests, timers, and observers. Use built-in abort signals or a small explicit teardown consistent with the project. Keep initialization idempotent where the host can mount twice. For large lists or expensive renders, measure before batching or virtualizing.

This pattern keeps a read-only query's latest response in charge, even if an old request completes after abort. Adapt the real endpoint and its response contract. `render` owns only the region receiving results.

```js
let activeRequest;

async function loadResults(query) {
  const previous = activeRequest;
  const request = new AbortController();
  activeRequest = request;
  previous?.abort();
  showStatus('Loading results…');

  try {
    const params = new URLSearchParams({ q: query });
    const response = await fetch(`/api/catalog?${params}`, { signal: request.signal });
    if (!response.ok) throw new Error('Catalog request failed');
    const items = await response.json();
    if (activeRequest !== request) return;
    render(items);
    showStatus(items.length ? `${items.length} results` : 'No results');
  } catch {
    if (activeRequest === request) showStatus('Could not load results. Try again.');
  } finally {
    if (activeRequest === request) activeRequest = undefined;
  }
}
```

When disposing, clear the feature's active identity before aborting it. For data that needs to survive reload, make persistence explicit. Use validated URL state for shareable filters and browser storage for appropriate local preferences or drafts. Scope stored values by account and item where needed, handle unavailable storage, and preserve the application's privacy and data lifecycle. Use the existing server adapter for actual saves.

## Verify in the browser

Open the requested entry point. Exercise keyboard submission, empty and non-empty inputs, repeated actions, invalid input, and a disconnected or delayed response where the feature can encounter them. For filters, verify the visible items and announced count after each selection and reset. Author `display: grid` or `flex` can override the browser's hidden styling, so verify a more specific hide rule on affected rows when they use `hidden`. Check URL reload and Back when the query is shareable. For markup that should keep working without a script, disable scripts or serve the unenhanced state and try the underlying navigation or content path. [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
