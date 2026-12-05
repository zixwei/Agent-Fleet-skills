# Product flows

## Live responses and streaming chat

- Give the conversation, message, and generation distinct identities. Define draft ownership separately from transcript storage and the current run. Changing the selected conversation must have explicit behavior for an in-flight run. If parallel background generation is supported, route events to their owning conversation and run.
- Model a run from start through chunks to exactly one accepted terminal event. Invalidate ownership before calling transport abort or publishing a terminal state. Treat callbacks that happen during setup, callbacks that arrive during abort, and stale transport cleanup as ordinary cases. If setup returns an abort handle after ownership was lost, release it when doing so is safe for the transport contract.
- Decide whether retry replaces the previous partial message or creates a new attempt. Preserve usable partial content on interruption when possible. Show a specific status and allow retry under the same conversation without granting callbacks from the old run access to the new one. Keep incremental output updates separate from composer input state.
- Use a controlled transport in tests. Start A, deliver text, stop A, start B for the same conversation, then deliver A’s completion and error. Repeat while switching conversations and with a transport that completes or aborts synchronously.

## Search and filter controls

- Decide whether text is live, debounced, or committed explicitly. Keep input responsive while results render. Handle IME composition before initiating search. Use stable URL parameters when the results should be shareable, and choose which changes create history entries. Reset pending debounces when back or forward navigation restores the committed state.
- Distinguish first load, no records, no matches, retained results during refresh, and request failure. If previous results remain visible while another query runs, keep their meaning and stale status clear. Test result ordering with reversed responses and keep focus predictable when items disappear.

## Scarce inventory and checkout

- Put the session, item, quantity, current price, and relevant access information where users decide. Keep availability visible beside the decision it affects. Only claim that inventory is held when the backend provides an active hold. Show expiry and a recovery path when holds exist.
- Use the venue or service time zone for date-based availability. Show the date together with the time when a session can cross midnight or the buyer may be in another time zone. Keep the same date semantics in selection, checkout, and confirmation.
- Revalidate changing inventory and pricing before charging. If a request times out after a durable action, check the original operation status before encouraging a retry. Preserve valid selections and contact details when inventory changes. Offer available alternatives with their changed time, price, quantity, and access features, then require explicit review of the new summary.

## Editing a record

- Initialize a draft for the selected entity and retain it after save failure. Decide how a refresh updates a clean draft and how a dirty draft handles conflicts. Decide whether input can change during a pending save and indicate useful progress.
- Reconcile persisted data after success. Keep form feedback, focus changes, and editor dismissal scoped to the edit session that initiated the save. A successful save from a previous session may update remote data without closing the current editor.

## Offline work and drafts

- Preserve the last confirmed data with its age and the current connectivity state. Key persisted snapshots and drafts to the relevant account and record. Define what the empty state says before the first successful load and keep refresh from silently replacing the record the user is editing.
- Separate the draft from a durable offline mutation. If the requirement is continued composing, keep and visibly identify a local draft until it can be submitted. If offline submit is supported, store a retryable operation with its stable identity, payload, and original record revision. Show queued and confirmed states separately.
- On reconnect, reconcile pending work for the same account and record. Make duplicate attempts safe with the server’s supported operation identity. If the record changed or no longer exists, retain the user’s draft, show what changed, and offer a review or recovery path. Keep local drafts available through navigation and reload where the product promises that behavior.
