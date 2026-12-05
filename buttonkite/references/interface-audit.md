# Interface audit

## Source review

Read the affected markup, styles, and handlers as one flow. For each relevant path below, establish its effect and location before ranking findings. Group related issues in the response while retaining each distinct cause and fix.

| Path | Check before closing the review |
| --- | --- |
| Forms and mutations | Classify every button inside the form by its actual type. Trace Enter, Clear, pending submission, re-entry, error, and stored result. `aria-disabled` describes state. Prove that every submission entry is gated separately from the busy visual. Inspect draft clearing and storage acquisition as well as writes. |
| Dialogs and removal | Check native modality, labeling, useful initial focus, and return focus. Trace Cancel and Confirm separately. If confirmation removes the trigger, require an explicit surviving focus target. |
| Search and filtering | Trace rapid changes, clear, status announcements, and whether the results hide visually as well as semantically. Check whether `display` rules undo `hidden`. |
| Layout and motion | Inspect real long content and narrow reflow. For indefinite automatic movement, inspect the normal-motion experience for a stop or static alternative and test the reduced-motion path. |

Before reporting, reread the exact source at each cited line. Credit sound native controls and existing attributes. State the proposed reproduction separately from any check actually run.

## Follow the task, then inspect the implementation

Start at the entry point and follow one representative task to an acknowledged outcome. Include an interruption that the task can reach, such as failed submission, a reload, a disconnected client, or an out-of-order response. Inspect the route using the available browser or code. Mark browser observations and source-derived conditions with the evidence used.

| Where the issue appears | What to examine |
| --- | --- |
| First view and narrow layout | Realistic content, wrap and overflow, zoom, scroll owners, sticky regions, and whether the main action is reachable |
| Tab, Enter, Space, and Escape | Focus order and indicator, label and role, current and expanded state, focus inside collapsed content, and return focus |
| Form or mutation | Submitted fields, ownership of the result, error association, pending UI, slow-first and fast-second completion, real persistence, and reload |
| Theme or feedback | Displayed foreground against its actual background, active status visible without relying on hue, notification discoverable by assistive technology |
| Redesign and motion | Whether the audience can finish the same task, inspect hierarchy and density, check interrupted and reduced-motion behavior |

## Prioritize and substantiate

- Lead with loss of data, misleading success, and tasks a supported user cannot complete. Rank a defect based on its impact, likelihood, and available workaround. Distinguish the defects a shared cause produces without inflating the issue count.
- Give each finding a short symptom, code location or browser evidence, reproduction or precondition, user consequence, and a targeted correction. Where relevant, state what regression check would prove the fix. Quantify a measurable issue when the inputs or tooling support it. Avoid asserting a whole-page pass from a single static measurement.
- Keep a review read-only. For a requested fix, update the smallest surface that restores correctness and then retest the main path and implicated edge. Report genuine uncertainty when an issue requires a runtime, viewport, or service condition that was unavailable.

Example for an async form: start save A for an older value, change the draft, then start B for the new value. Return B before A. Check the visible status and persisted result independently. If a backend write can be reordered, a client request guard alone protects only the UI. Choose serialization, a version check, or idempotent mutation semantics supported by the actual service.

## Inspect failure paths and working controls

- Follow the event that actually runs. A button inside a form may submit implicitly. A busy style or `aria-disabled` can convey state while leaving the action callable by keyboard, another submitter, or scripted submission. For duplicate-sensitive operations, check the submit handler and persistence boundary. Inspect snapshot ownership, edits made while saving, and draft retention after a rejected write. Check browser storage acquisition as well as reads and writes when storage access may be unavailable. [ARIA disabled](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-disabled) · [Local storage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)
- Follow focus from the trigger through an overlay to the next reachable action. Verify modality, accessible name, useful starting focus, Escape, and the destination after closing. If the action removes the trigger, choose a surviving element where the user can continue. Native disclosures and correctly managed non-modal surfaces can be valid for their role. [Dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- Check if the state update actually supplies the advertised information. For search, inspect query clearing, stale responses, and how the meaningful result or count is announced. For narrow layouts, test the widest real identifier, localization, or text sizing. For continuous movement, check how a user stops it and what reduced-motion mode shows.
- Keep valid controls out of the defect list. Check whether a native control already provides the behavior, whether project CSS or platform defaults supply it, and whether the relevant criterion has an applicable exception. Decorative icons hidden from assistive technology, native disclosures, and visible focus rules can be appropriate. Flag a limitation as conditional when its failure depends on a browser, viewport, or runtime state you have yet to observe.
