# Sending: the Runbase function and the workflow

Sending is a Runbase function the skill writes in the user's workspace. No core connector is needed and no tool is assumed: the function calls the sending tool the user already has (an SMTP relay's HTTP API, a transactional email API, or their outreach tool's API).

Read `workflows.guide` and a reference from `workflows.examples` first: the function format, how a function reads a secret, and the allowed domains (`workspace.settings`) come from there. Add the sending tool's API domain to the allowed domains only with the user's yes.

## Secret

1. Ask the user for the name of the secret, suggesting one from their tool (*ex: "SMTP_RELAY_TOKEN", "OUTREACH_API_KEY", "MAIL_SENDER_KEY"*). Never pick a fixed name.
2. Store the key with `secrets.set` under that name. Never write the key in a note, a record or the chat summary.
3. The function takes the secret name as its `key_secret` argument and reads the secret by that name. The workflow passes the same name.

## Function `send_touch`

Arguments: `touch_key`, `to`, `from`, `subject`, `body`, `key_secret`, `endpoint` (the tool's send URL, chosen with the user), `dry_run` (bool).

Behaviour:

1. Refuse when `to` is empty, when `dry_run` is not explicitly `false`, or when the body has no opt-out line. In dry run, return the request that would be sent, without calling the tool.
2. Call the tool once, with `touch_key` as the idempotency key or custom header when the tool supports it.
3. Return `{ ok, provider_id, error }`. Never retry inside the function: a failed send is marked `failed` and shown to the user, so a timeout can never turn into a double send.

Sketch, to adapt to the format in `workflows.guide` and to the user's tool:

```js
// send_touch: sends one approved touch through the user's own sending tool.
export default async function sendTouch(args, ctx) {
  const { touch_key, to, from, subject, body, key_secret, endpoint, dry_run } = args;
  if (!to) return { ok: false, error: "missing_recipient" };
  if (!/unsubscribe|opt out|desinscri/i.test(body)) return { ok: false, error: "missing_opt_out" };
  const request = { to, from, subject, text: body, idempotency_key: touch_key };
  if (dry_run !== false) return { ok: true, dry_run: true, request };
  const key = await ctx.secret(key_secret); // accessor name: check workflows.guide
  const res = await fetch(endpoint, {
    method: "POST",
    headers: { "content-type": "application/json", authorization: `Bearer ${key}` },
    body: JSON.stringify(request),
  });
  if (!res.ok) return { ok: false, error: `http_${res.status}` };
  const data = await res.json().catch(() => ({}));
  return { ok: true, provider_id: data.id ?? data.messageId ?? null };
}
```

Adapt the request body and the auth header to the tool's documentation; the user confirms the endpoint. Test with `functions.test { dryRun: true }`, then one real send to the user's own address after their yes.

## Workflow "Send due touches"

Schedule: every sending day, at the start of the sending window, in the sequence's time zone.

1. **Select (code block)**: read `touch` records with status `approved`, channel `email`, `due_at` on or before today; join their `enrollment` and the `suppression` list; apply the sending rules from the skill in order (status, suppression, never twice, follow-ups first, daily cap per sequence). Output the list and the skip reasons.
2. **Mark skipped**: touches of a `replied`, `unsubscribed`, `bounced` or `stopped` enrollment become `skipped` with the reason.
3. **Send**: for each selected touch, call `fn.send_touch` with `dry_run: false` and the user's `key_secret`.
4. **Write back**: `sent` with `sent_at` and `provider_id`, or `failed` with the error. Set the enrollment's `next_touch_at` to the next touch's `due_at`, or `done` after the last one.

Before `workflows.activate`: `workflows.validate`, then `workflows.dry_run`, then show the user the dry run (count per sequence, skipped and why, cost) and wait for an explicit yes. Pausing is `workflows.deactivate`.

## What the skill never does

- Send LinkedIn messages or invitations: those are manual tasks on the page.
- Read a mailbox or a reply webhook: replies and bounces are logged by hand on the page, or pasted to the agent.
- Retry a failed send automatically.
