# Lead inputs and enrichment

## Where leads come from

- **Pasted list or CSV**: any columns. *Ex: a trade-show badge scan (B2B SaaS), a Google Maps export of bakeries in Lyon (local services), a list of Shopify stores from a directory (ecommerce), last year's inbound form fills (agency).*
- **An existing Runbase object**: a `company`, `account`, `contact`, `deal` or inbound form object the user already has, or later the `lead` object that `lead-sourcing` will create. Read its fields with `objects.get`, never change its schema; the score lives in `lead_score`, which points back to the source record.
- **A CRM export**: treated as a pasted list.

Contacts (people) are rolled up to their account: one score per account, the contact count kept as an attribute.

## What the AI may extract

When a criterion field is missing but the input holds raw text (a website, a description, a job post), the AI may extract a value into a typed attribute, validated against a schema: the expected type, the allowed values for a select, and the source snippet. A value without a snippet stays unknown. The AI never sets `met` or `not_met`; the rule does.

The AI provider is the one the user chose and connected. There is no default provider. If none is connected, skip extraction and leave the fields unknown.

## Paid enrichment (optional)

Website signals (tech stack, CMS, booking or checkout widget, contact page, SEO basics) can come from an Apify actor such as `api_harbor/website-intelligence`, through the user's own Apify connection.

1. Count the leads where an enrichable field is unknown and carries weight. Enrich only those, never a lead already enriched in the last 30 days (`enriched_on`), never a `dnc` lead.
2. Show the dry run: number of leads, the fields it may fill, the estimated cost from the actor's price, and the cap. Default cap: 200 leads per run.
3. Wait for a yes. Then run, write the attributes with `enriched_on`, and rescore.

Never pay for the same lead twice in one run; never contact a lead from this skill.
