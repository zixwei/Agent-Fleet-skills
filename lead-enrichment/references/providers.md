# Providers and the enrichment functions

The user picks the providers and their order. The names below are examples of what users bring, not recommendations: FullEnrich (waterfall aggregator, async), Dropcontact (EU email finder, async), Apollo (database, sync for single lookups), Kaspr or Lusha (phones), a firmographics API for company facts, an Apify actor that reads emails and phones from the lead's website or Google Maps listing. Read the provider's current API docs (or the actor's input schema on Apify) before writing its adapter; never write an endpoint from memory.

## Provider kinds

- **HTTP API** (most enrichment services): called from `fn.enrich-contact`. Its host must be in the workspace `allowedDomains`; ask the admin to add it in step 1, before the first run.
- **Apify actor** (one kind among others, never a default): runs through the native `node.apify.run_actor` and `node.apify.get_dataset_items` nodes with `apiKey` = the secret name the user picked. No custom HTTP adapter and no `allowedDomains` entry. Example: a contact-details actor given the lead's website URL returns the emails and phones found on the site. Good for local businesses without a B2B footprint; it needs a website, or a Google Maps place, not a work domain. Show its compute and result cost in the dry run.

## Function shape

One job per function, under 10 s (`timeoutMs` at most 120000), no sleep and no polling loop inside, no record writes: the workflow writes with `record.upsert` steps.

```
fn.enrich-contact({ target, provider }) -> { status: "found" | "not_found" | "submitted" | "error", jobId?, mapped, credits, creditsEstimated, error? }
fn.poll-enrichment({ provider, jobId })  -> same shape, status "running" while not done
mapped: { email?, email_status?, sendable?, sendable_reason?, phone?, phone_type?, company? }
```

- The API key comes from the secret the user named, read inside the function. It is never logged, returned or written to a record.
- Map the provider's verdict to `email_status` with the table in [rules.md](rules.md). An unmapped verdict is `unknown`, never `deliverable`.
- Return only the mapped fields and the credits, never the raw response.

## Async jobs: wait in the workflow

1. `fn.enrich-contact` submits and returns `submitted` with the `jobId`. The next step upserts `provider_call` with status `submitted` and the `job_id`, so a crash never loses a paid job.
2. Per-job wait loop in the **Enrich leads** workflow: a `wait` block (1 min, then 5 min, then 15 min), then `fn.poll-enrichment`; repeat while `running`, up to the provider's documented max time, then set `error`. When the provider can call back, use `wait.until` on a webhook received through `trigger.webhook` instead of the timed loop.
3. For Apify: `node.apify.run_actor` with `waitForFinishSecs` 60; if `status` is not `SUCCEEDED`, a `wait` then a new status check, then `node.apify.get_dataset_items` on `defaultDatasetId`, then `fn.map-contact-details`.
4. On done: upsert `provider_call` (`found` or `not_found`, `finished_at`, credits) and the enriched record, then send the misses to the next provider (after the cache check).
5. Never a separate scheduled workflow that reads a status another workflow set.
6. Errors: HTTP 429 or 5xx, the workflow retries the step (3 attempts); 401 or 403, stop the whole run and say the secret is wrong or expired; other 4xx, set `error` with the message and move on.

## Dry run

`workflows.dry_run` returns a null output for connector nodes. Pin a sample output in `definition.pins` for every paid step (Apify run: `{ status, defaultDatasetId }`; dataset: 2 sample items; `fn.enrich-contact`: one `found` and one `submitted` result) before the dry run, or steps reading `{{steps.<id>.output.defaultDatasetId}}` fail and activation stays blocked.

## Examples of runs

- **B2B SaaS**: 120 ops directors at restaurant chains, email only, FullEnrich then Dropcontact.
- **Local services**: 85 physiotherapy clinics, many without a domain; an Apify contact-details actor on their websites and Google Maps listings first, `gmail.com` and `orange.fr` allowed for this segment, then a phone provider by name. Domain-based email finders skip the domain-less clinics (`no_domain`).
- **Agency**: 60 marketing agencies, the founder's email and headcount, Apollo for both.
- **Ecommerce**: 40 Shopify brands, tech stack and the head of ecommerce's email, a firmographics API then an email finder.
