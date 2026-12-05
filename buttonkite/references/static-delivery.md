# Static delivery

Use this when a page must open directly from disk, be deployed as static files, or render without a client framework. Establish the launch and hosting contract before choosing file boundaries or resource hints.

## Single-file page

Use this section for a bounded standalone build. Work from the requested content, select a brief-specific visual direction, and implement the first view, primary action, and narrow layout in the same file. Give the page a title, language, visible heading, and meaningful landmarks. Use anchors for navigation, buttons for actions, and native `details` for disclosures. Include a visible focus indication and let long content wrap. Match text and controls to readable colors on their actual backgrounds.

For an offline handoff, put the style and any necessary classic script in the HTML. Use local font stacks and embedded essential assets. Keep content present without JavaScript and reveal enhancement controls only after binding their handlers. See Choose the delivery contract if the brief requires other files or a hosted route.

For a local filter, keep matching items readable, update the selected control, and announce a concise count through a persistent `role="status"` element. Ensure the filtered elements have a matching hide rule even when their base layout sets `display: grid` or `flex`. For example, use these rules for rows controlled by `row.hidden`.

```css
.session { display: grid; }
.session[hidden] { display: none; }
```

Check the **rendered** number of matching items for each selection, including reset to All. A DOM simulation that only checks `.hidden` cannot detect a CSS display override. When no browser is available, explicitly inspect the component CSS for an effective hide rule, test the state logic separately, and report what each check establishes. Confirm the list is readable and scripted controls stay hidden before initialization. [HTML hidden attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden)

## Choose the delivery contract

| Requested output | Practical shape | Verify |
| --- | --- | --- |
| One local HTML file | One `index.html` with inline CSS and small inline classic JavaScript only when behavior needs it. Embed essential assets when the single-file requirement includes them. | Open the actual file directly, with external network unavailable if offline use is requested |
| Local files with an asset folder | `index.html`, a small stylesheet, and relative asset paths. Use a classic script for local interactions if it must open from disk. | Move or unpack the folder, then open the entry page from its new location |
| Static HTTP site | HTML plus shared CSS, assets, and JavaScript modules when warranted. Build tooling only when the project needs its transformations or reuse. | Serve at the intended path, reload deep links, and check network errors and MIME types |
| Existing server-rendered site | Extend the actual template, asset pipeline, forms, and links. Add enhancement locally to meaningful server HTML. | Run the original route and check partial failures and non-JavaScript behavior where supported |

Native ES module imports and fetching separate local data files expect an appropriate serving origin. Use embedded data for a self-contained page, or choose HTTP explicitly for a site that needs those features. For local portability, avoid origin-dependent paths and browser APIs unless the user can use the necessary host. A root-relative path like `/assets/logo.svg` needs an asset base that makes it resolve. Test a deployment at its expected subpath rather than assuming origin-root hosting. [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)

## Plan media from its role

- Identify the visible content that actually needs an image or video. Choose an asset that belongs to the product and fits its dimensions. Preserve readable text over images. Give responsive crops an accessible text equivalent when their subject matters. A purely decorative background needs a readable underlying color.
- Use `srcset` and `sizes` for different resolutions of the same image when beneficial. Match `sizes` to the displayed width and check the selected source in DevTools. Use `picture` for different crops or formats with a reliable `img` fallback. Always declare meaningful intrinsic dimensions or stable CSS geometry. Account for crops with different proportions at the breakpoint where they change.
- Treat the likely initial largest image and below-fold content differently. Make important initial images discoverable in HTML and avoid lazy loading them. Lazy-load lower content if it helps. Give a measured critical request a priority hint when useful. Preload only when the request discovery is late and the preload matches the real URL, media, and responsive choice. Check for duplicate downloads. [Responsive images](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)
- Keep asset sizes proportional to the display and expected network. Inline tiny icons or essential graphics when it serves the delivery format. Avoid turning a large photo library into base64 inside the HTML. For a single-file brief, use a small, justified embedded asset or choose a visual treatment that works within the file’s byte budget.

## Fonts and initial rendering

- Start with an intentional fallback stack. If a specific font matters, ship only the needed families and weights where licensing permits. Use appropriate formats and loading behavior for the project. Inspect fallback and final typography at the same viewport for layout shifts, long names, buttons, and localization. A visual polish pass should work before a delayed font arrives.
- Keep nonessential scripts deferred. Avoid remote font, analytics, or animation tooling when the brief promises offline use or the resource serves no feature. For CSS, keep shared rules reusable and split only when unrelated routes are paying real cost. Inspect total initial bytes and request count before proposing optimizations.
- For static forms, sync the real endpoints with the request. A relative link to a downloadable schedule is appropriate when it actually exists. An on-device draft or demo state should show that accurately. Avoid success messages that imply a server or persistence layer the deliverable lacks.

## Check the handoff

Use the browser and actual entry path the user will use. Verify local assets, expected anchors, form behavior, all links that affect the task, and built-in fallbacks. Check a representative narrow and wide viewport and reduced motion when affected. For offline work, inspect the network requests and test after reload without external access. For hosted work, check missing assets, cache update behavior, URL bases, and the production request waterfall. A static read-through can validate structure and paths. Record browser-only behavior separately when rendering is unavailable.
