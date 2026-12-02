# Enrichment rules

Every decision below is code, not judgment.

## Keys

- **Company key**: the `lead.key` of `lead-sourcing`: the domain (lowercase, no `www.`, no path), else `name:<slug of name>|<slug of city>`. Slug = kebab-case: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-`.
- **Request key**: what was asked, independent of the provider: `{field}:{company key}:{person}` where person is the slug of `first_name-last_name`, else `linkedin:{slug of the LinkedIn handle}`, else `role:{slug of the role}`. For a company request, `company:{company key}`.
- **Cache key**: `provider_call.key` = `{provider}:{request key}`.

## Skip rules (in this order, each counted)

1. `dnc`: the company domain is in `dnc_domain`.
2. `no_identity`: no domain and no name.
3. `no_domain`: the company has no domain (a `name:...|city` key) and the provider needs one (`needs_domain` in its config, true for most email finders). The target still goes to providers that do not need a domain (a website or Google Maps contact source, a phone database by name).
4. `cached`: a `provider_call` exists for this request key with status `found` or `not_found` (any provider in the waterfall). A cached `not_found` is retried only after 180 days, and only if the user asks.
5. `recent`: an `enriched_contact` (or `enriched_company`) for this target with `enriched_on` in the last 90 days.
6. `cap`: beyond `run_cap`, or when `month_spent + next worst-case cost > monthly_cap`.

## Cost

- Worst case per provider p: `targets_p x sum(credits per requested field) x price_per_credit`, where `targets_p` = all targets for the first provider, and all targets for each next one (a worst case assumes every earlier provider missed).
- Expected (only if the user gave a hit rate h for earlier providers): `targets_p = targets x product(1 - h_i)` over earlier providers.
- Spent: the sum of `provider_call.credits` reported by providers, times the price. When a provider does not report credits, use the estimate and set `credits_estimated` = true.
- Month spent: the sum over `provider_call` with `called_at` in the current calendar month.

## Email status and sendable

Map each provider's verdict to one `email_status`:

| Provider says | `email_status` |
|---|---|
| valid, verified, deliverable, safe | `deliverable` |
| accept-all, catch-all | `catch_all` |
| risky, probable, medium confidence | `risky` |
| invalid, bounced, undeliverable | `undeliverable` |
| nothing, or an unknown label | `unknown` |

`sendable` = `email_status = deliverable` and one of, checked in this order, which sets `sendable_reason`:

1. `company_domain`: the email domain equals the company domain.
2. `alias_domain`: the email domain is one the user listed as an alias of this company.
3. `allowed_free_mail`: the email domain is a free-mail domain the user allowed for this lead's segment (step 1, Q7; for example `gmail.com` or `orange.fr` for small clinics), and the email was found on the lead's own website or listing, or by a provider for this company.

Otherwise `sendable = false` with `sendable_reason` = `not_deliverable` (status not `deliverable`) or `other_domain`. A lead with no domain can only reach rule 3. An `undeliverable` email is not stored as an `enriched_contact`; the `provider_call` keeps it as `not_found`.

Waterfall stop: stop at the first provider that returns a `deliverable` email (for email) or a mobile number (for phone). A `risky` or `catch_all` result is kept, and the next provider is still asked unless the user turned that off; the best status wins (`deliverable` > `catch_all` > `risky` > `unknown`).

## Normalising

- Email: trim, lowercase.
- Phone: E.164 with the company country; a number that does not parse stays raw with `phone_type = unknown`.
- Headcount: a range becomes its midpoint, flagged in the note. Revenue keeps the provider's band as text.
