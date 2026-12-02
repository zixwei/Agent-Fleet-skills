# Publishing function

Runbase mode only, and only when the user named a publishing tool (scheduler, CMS, newsletter tool, social API). No tool is assumed or recommended by default.

## Contract

Name: `publish-content` (kebab-case, verb first), called from a workflow as `fn.publish-content`.

`publish-content({ item_key, key_secret, mode })`, `mode` = `schedule` or `draft` when the tool supports it.

1. Read the `content_item` by `item_key`. Refuse unless `status` = `approved`, and refuse if `published_url` or `provider_id` is set (never publish twice).
2. Read the key from the secret named by `key_secret` (the name the user chose; never a fixed name).
3. Call the tool's API with title, body and `link` (UTM included). The tool's domain must be in `allowedDomains` (`workspace.settings`); ask the user to add it if not.
4. Return `{ provider_id, published_url, status: "scheduled" | "published" }`, or throw an `Error` with the tool's message. The workflow writes the fields.

## Before the first real call

Show: the piece, the destination account, the date, the tool's cost per call if any. Wait for a yes. Test with `functions.test { dryRun: true }`, then once for real to a private or draft destination.

## By hand

Without a tool, no function and no publish workflow: approved pieces stay on the calendar; the user sets `published`, `published_url` and `published_at` on the page.
