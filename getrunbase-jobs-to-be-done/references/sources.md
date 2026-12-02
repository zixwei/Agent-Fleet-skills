# Sources

## Accepted sources

| Source | Ref format | Outcome |
|---|---|---|
| Call or interview transcript | file name, for example `call-2026-03-acme.txt` | as given by the user |
| Sales or CRM notes | `crm-{deal-id}` | from the deal stage (won, lost) |
| Support ticket or churn survey | `ticket-{id}`, `churn-{id}` | churned when from a churn survey |
| Public review | `review-{place-slug}-{review-id}` or `review-{site}-{n}` | unknown unless the user matches it to a deal |
| User statement | `user` | unknown |

Remove names, emails and phone numbers from stored quotes.

## Google Maps reviews through Apify (Runbase mode, optional)

Useful for local services, clinics, restaurants, shops, and to read competitors' unhappy customers (push forces against the old way).

- Token: Apify is not an OAuth connection, so `connections.list` never shows it. The user stores their Apify API token as a workspace secret under any name they choose. List the names with `secrets.list`, ask which one holds the token, and write that name in the `apiKey` input of every Apify step. Never propose a fixed name, never ask for the value. No secret, no pull: ask the user to create one, or to paste reviews.
- Run, as a workflow:
  1. `node.apify.run_actor` with actorId `compass/google-maps-reviews-scraper` and `apiKey`. Read its live input schema with the MCP tool blocks.schema (`type: "node.apify.run_actor"`, `field: "input"`, `input: { actorId, apiKey }`) and fill only the fields it lists: place URLs, the actor's own per-place review limit set to the cap, newest first, the user's language. Never guess field names such as `maxReviews`.
  2. `node.apify.get_dataset_items` on the run's `defaultDatasetId`. `run_actor` waits at most 60 s, so a 300-review run may still be `RUNNING`: read the dataset in a later step (or a later run) once the status is `SUCCEEDED`, never treat an empty dataset from a running actor as zero reviews.
- Before the paid call: `workflows.validate`, then `workflows.dry_run` with a pin on the `run_actor` step (the dry run outputs null for it), so the next steps are checked on a realistic output.
- Price: read the actor's current price on its Apify Store page before the estimate; never quote it from memory.

`place-slug` = kebab-case(place name + " " + city), built as in `job.key`: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`. Example: "Clinique Saint-Jean", Bordeaux gives `clinique-saint-jean-bordeaux`. The same listing always gives the same slug, so a rerun finds earlier pulls.

Dry run before any call:

1. List the places and, for each, whether it was pulled in the last 30 days (any `job` or `job_force` `source_refs` starting with `review-{place-slug}-`, or the note on the `job` object listing pulls with dates). Skip those.
2. Show: places, reviews per place (default 100), total (cap 300 per run), estimated cost.
3. Wait for a yes, run, then append `{place-slug}: {date}, {n} reviews` to the note on the `job` object.

Keep only reviews with text. Never store the reviewer's name or profile link.
