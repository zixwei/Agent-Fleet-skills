# Presets for the e-commerce play

Each block is what the play hands to the skill so its intake asks only for gaps. Every preset is a starting hypothesis: the owner skill scores, keeps or drops it with its own rules. "Manual" is the next step when the skill is not installed.

## gtm-strategy

- Segments to propose (2 or 3, from step 0): `{platform} stores in {niche}` by revenue band, for example "Shopify beauty brands 1-10M EUR", "WooCommerce food shops under 1M EUR", "online stores within 100 km of Lyon" (local). The skill scores fit, size and reachability.
- Motion hint: `acv` under 1k with app-store install suggests `product_led`; demo or project over 3k suggests `sales_led`; a radius around the user suggests `local`. The skill decides.
- Manual: write the 9 parts of the plan by hand from these presets.

## icp-builder

- Technographic criteria: store platform (Shopify, WooCommerce, PrestaShop, Magento, BigCommerce, Wix), apps installed (reviews, subscriptions, returns), checkout or payment provider.
- Firmographic: niche, revenue band (or product count and price range as proxies), country and shipping regions, team size.
- Disqualifiers to check: platform not supported, dropshipping-only stores when the offer needs stock, stores closed or without a checkout.
- Do-not-contact: current customers' store domains, partner agencies.
- Manual: list 5 criteria with a rule each.

## persona-builder

- Roles: founder or e-commerce manager (decision maker), operations or customer service lead (user), the agency or developer that runs the store (blocker or ally).
- Channels to check: email, LinkedIn for brands over 20 people, founder communities and platform forums.

## positioning and messaging-framework

- Alternatives to name: the native platform feature, a competing app, a spreadsheet or manual work, the agency doing it by hand.
- Proof that stores can verify: app store rating and reviews, case results on named stores, installs.

## channel-strategy

- Channels to score first: app store or partner directory listing, partner agencies, cold email to store owners, platform communities, content on the platform's use cases. For local offers add visits and phone. For wholesale add trade fairs and marketplaces for retailers.
- Reference: the "Ecommerce tool" pattern of `channel-strategy` (app store listing, agencies as partners, communities).

## lead-sourcing

- Sources: Google Search for `site:` and platform footprints (for example `"powered by Shopify" {niche}`), Google Maps for local stores with a website, CSV from a store directory or a technology lookup tool the user already pays for.
- Website analysis on found leads: store platform, apps, checkout, contact page, so the ICP technographic criteria can be checked. Never a source by itself.
- Lead key: the store's bare domain.

## lead-enrichment

- Company: platform, revenue band, product count, countries shipped to.
- Contact: founder or e-commerce manager email; generic `contact@` is allowed for stores under 5 people.

## lead-scoring and intent-signals-radar

- Need signals: missing feature on the store (no reviews widget, no subscription offer, slow mobile page), negative reviews about delivery or returns, out-of-stock banners.
- Timing signals: platform migration (tech change between two snapshots), new app installed or removed, new collection or new country launched, funding, hiring an e-commerce role, traffic growth seen in a public estimate.
- Freshness: 30 days for tech changes and launches, 90 days for funding and hiring.

## value-asset-designer and value-asset-outreach

- Types to score first: store audit (speed, checkout steps, reviews, mobile), benchmark against 5 stores of the same niche, revenue-at-risk estimate from public numbers only, a sample (wholesale) or a test shoot (studio).
- Every number must come from a public, timestamped source the store owner can check.

## campaign-hypotheses and hook-and-sequence

- Angles: `trigger` (migration, launch, new country), `pain` (public reviews on delivery or returns), `outcome` (result on a similar named store).
- Sequence default: 3 emails over 10 days, daily cap 40 per mailbox, sample or audit as the offer.

## gtm-dashboard and gtm-review

- Funnel: stores sourced, scored tier A, contacted, replied, meeting or install, customer. For app-store motions, installs replace meetings.
