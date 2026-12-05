# Parts sourcing, stock and lifecycle

Use this file when you check whether a part can be bought in the quantity a build needs, read stock, MOQ, price breaks and lead time from a distributor, judge lifecycle risk (NRND, EOL, last time buy, obsolete), look for a second source or a drop-in replacement, avoid counterfeit channels, or set up the official DigiKey, Mouser and Nexar (Octopart) APIs for `parts-sourcing/scripts/parts_lookup.py` and `parts-sourcing/scripts/bom_check.py`. JLCPCB part classes, feeder fees and LCSC number checks are in `pcb-design/references/part-selection.md`; assembly tiers in `pcb-design/references/jlcpcb-dfm-assembly.md`; the BOM and CPL files the generator writes in `kicad-generator/references/production-files.md`.

Markers: **(computed)** a number derived here; **(common practice)** engineering practice, not taken from a distributor or standard; **(unverified: reason)** could not be checked against a primary source.

## Quick rules

- Confirm the full manufacturer part number (MPN) and the package before any stock or price check. Ordering suffixes change packaging, temperature grade and sometimes the die.
- Stock is a snapshot. Re-check on the day you order; the scripts cache answers for one hour by default.
- Compare stock with the quantity you will really buy: qty per board × boards × (1 + attrition) plus spares, then MOQ and order multiple.
- Price at a quantity is not "break price × quantity". Apply MOQ, the order multiple and the first price break, and check whether the next break costs less in total.
- Active is the only lifecycle state for a new design. NRND means "still sold, plan a replacement". EOL and last time buy mean "buy the product's lifetime need now or redesign". Obsolete means stock only.
- DigiKey's `Discontinued` flag means DigiKey stops selling the part; `EndOfLife` means the manufacturer stopped making it. They are different risks.
- One distributor holding all the stock is a single-source risk. Find a second distributor or a second part before the order, not after.
- "Similar part" results from Nexar are candidates. Check pinout, package and land pattern, ratings and firmware before calling anything a drop-in.
- Buy from the manufacturer or its authorised distributors. When authorised stock is gone, the chance of a genuine part on the grey market is small (Analog Devices).
- Use official APIs only, with your own keys. No scraping and no unofficial endpoints for LCSC, JLCPCB, Octopart or anyone else.
- Never write an LCSC number from memory. Check it on its lcsc.com product page, or leave the line as "check on lcsc.com".
- Keys live in environment variables or a keys file outside the project with mode 0600. Never in `boulder.toml`, never in git, never pasted into a chat.
- Respect the published quotas: DigiKey Product Information 120 calls per minute and 1000 per day; Mouser 30 per minute and 1000 per day; Nexar counts every part returned.
- Nexar's evaluation application has 100 parts for its lifetime. Keep `--nexar-limit` small and use the cache.
- A missing datasheet link is a risk in itself: without the manufacturer's datasheet you cannot check the footprint or the ratings.
- JLCPCB library stock and LCSC stock are held in different warehouses; one can show stock while the other shows none (JLCPCB).

## 1. Reading a distributor listing

### 1.1 Stock, factory stock and on order

| Concept | DigiKey Product Information v4 | Mouser Search API v1 | Nexar (Octopart) |
|---|---|---|---|
| Stock you can order now | `QuantityAvailable` (product, summed over all packagings); `QuantityAvailableforPackageType` (one packaging) | `AvailabilityInStock` (text holding a number); `Availability` (free text) | `offers.inventoryLevel` per seller offer |
| Manufacturer or factory stock | `ManufacturerPublicQuantity` | `FactoryStock` | not used by the scripts |
| Incoming stock | not used by the scripts | `AvailabilityOnOrder` (list of quantity and date) | not used by the scripts |
| Lead time | `ManufacturerLeadWeeks` (weeks until the manufacturer restocks) | `LeadTime` (text) | `offers.factoryLeadDays`, `part.estimatedFactoryLeadDays` (Pro plan) |
| Distributor part number | `ProductVariations[].DigiKeyProductNumber` (unverified: see 7.1) | `MouserPartNumber` | `offers.sku` |
| Product page | `ProductUrl` | `ProductDetailUrl` | `offers.clickUrl`, `part.octopartUrl` |
| Datasheet | `DatasheetUrl` | `DataSheetUrl` | `documentCollections` (Pro plan) |

Rules for reading them:

- DigiKey's product-level `QuantityAvailable` adds all packagings together (cut tape, reel, Digi-Reel). The quantity you can get on one packaging is the variation's figure. The script reports one offer per packaging.
- Mouser returns stock as text. The script reads `AvailabilityInStock` as a number and falls back to the leading number in `Availability`; when neither gives a number it keeps the text as a note and treats stock as not stated.
- Nexar uses negative codes instead of a quantity (Altium documentation):

| `inventoryLevel` | Meaning | Script treatment |
|---|---|---|
| ≥ 0 | units in stock | stock = value |
| −1 | non-stocked: the seller does not carry the part | stock = 0 |
| −2 | in stock, no quantity given | stock not stated |
| −3 | unknown | stock not stated |
| −4 | RFQ: ask the seller for a quote | stock not stated |

- Lead time is the time to get more from the factory. It says nothing about whether today's stock will last until your order ships (common practice).
- Stock shown on two aggregators may differ from the distributor's own API because each refreshes on its own schedule (common practice). Trust the distributor's own API for the final check.

### 1.2 Matching the right part

- Match on the MPN with spaces removed and case ignored. The scripts flag results that are not exact matches instead of silently using them.
- Check the manufacturer too: some short MPNs exist at several makers. `bom_check.py` compares the BOM's manufacturer column with the offer's manufacturer when both exist.
- DigiKey's documentation warns that some manufacturer numbers collide with unrelated products and that its product-details and substitutions calls work best with a DigiKey number. The script uses keyword search and reads `ExactMatches` first.
- The package on the listing is a hint, not a check. Compare the datasheet package drawing with the footprint (`pcb-design/references/part-selection.md` section 4).

## 2. MOQ, order multiples, price breaks and packaging

### 2.1 Terms

| Term | Meaning | Where it comes from |
|---|---|---|
| MOQ | smallest quantity the seller accepts on that listing | DigiKey `MinimumOrderQuantity` (per packaging), Mouser `Min`, Nexar `moq` |
| Order multiple | quantities must be a multiple of this | Mouser `Mult`; DigiKey and Nexar not read by the scripts |
| Price break | unit price that applies from a quantity upward | DigiKey `StandardPricing` (`BreakQuantity`, `UnitPrice`, `TotalPrice`), Mouser `PriceBreaks` (`Quantity`, `Price`, `Currency`), Nexar `prices` (`quantity`, `price`, `currency`) |
| Cut tape | a length cut from a reel; fine for prototypes and many assemblers | packaging name on the listing |
| Tape and reel | a full manufacturer reel; lowest unit price, large MOQ | packaging name on the listing |
| Digi-Reel | DigiKey reel made to your quantity for a reeling fee | `ProductVariations[].DigiReelFee`; the `DigiReelPricing` call returns `ReelingFee`, `UnitPrice`, `ExtendedPrice` |
| Reeling | Mouser offers reeling for the part | Mouser `Reeling` (true / false) |

### 2.2 How the scripts price a quantity

For a requested quantity N on one offer (computed):

1. order quantity = max(N, MOQ, first break quantity), rounded up to the order multiple;
2. unit price = the largest break at or below the order quantity;
3. extended price = unit price × order quantity;
4. "better value": any higher break whose total (break quantity × its unit price) is below the extended price.

Worked example (computed), breaks 1 → 4.10, 10 → 3.70, 100 → 3.00:

| Need | Order | Unit | Extended | Better value |
|---|---|---|---|---|
| 5 | 5 | 4.10 | 20.50 | none |
| 50 | 50 | 3.70 | 185.00 | none (100 × 3.00 = 300) |
| 90 | 90 | 3.70 | 333.00 | 100 at 3.00 = 300.00 |

With MOQ 10 and multiple 10, a need of 84 becomes an order of 90 (computed). `bom_check.py` reports this as "buy 90 for 84 needed".

### 2.3 Attrition and spares

- Pick-and-place lines lose parts at feeder splices and on rejects. JLCPCB says SMD lines may need extra parts for attrition and that the spare cost is usually included in its components fee; many SMD parts have a minimum quantity charged at that minimum, and unused parts are not returned (JLCPCB PCBA FAQ part 2, September 2026).
- Ask the assembler for its attrition rule before ordering parts yourself. `bom_check.py` never guesses one: pass `--attrition <percent>` and `--min-extra <pieces>`; with neither it adds no spares and says so.
- Typical practice is a fixed number of extra pieces for small passives and a percentage for larger parts (common practice). Use the assembler's own numbers when it gives them.

## 3. Lifecycle terms

### 3.1 Definitions with sources

| Term | Meaning | Source |
|---|---|---|
| Preview | not in production; samples may be bought, the part may still change | TI product life cycle page |
| Active / Production | released and sold; newer alternatives may exist | TI; Nexar value `Production` |
| New | recently introduced | Nexar value `New` |
| NRND | still sold for existing designs; the maker recommends another part for new designs | TI |
| Last time buy (LTB) | the part is being discontinued; final orders are being taken | TI |
| EOL | end of life announced; Nexar uses `EOL` as one homogenised value | Nexar |
| Obsolete | no longer made; only remaining stock can be sold | TI; Nexar value `Obsolete` |
| DigiKey `EndOfLife` | the manufacturer stopped making it; DigiKey stops stocking it when stock runs out | DigiKey v4 Swagger description |
| DigiKey `Discontinued` | DigiKey no longer sells it and will stop stocking it | DigiKey v4 Swagger description |
| DigiKey `DateLastBuyChance` | last date the part can be bought (ISO 8601) | DigiKey v4 Swagger description |
| Mouser `LifecycleStatus`, `IsDiscontinued` | text fields; Mouser documents no values | Mouser Swagger (no descriptions) |

Discontinuance notices: JEDEC J-STD-048A (December 2025) is the notification standard for product discontinuance and supersedes JESD48. The minimum notice and last-order periods it sets are not given here (unverified: the standard text was not read). Read the dates in the manufacturer's own discontinuance notice.

Nexar keeps two lifecycle attributes in `specs`: the homogenised `lifecyclestatus` (values Production, New, NRND, EOL, Obsolete; it may come from the maker, a distributor or a third party) and the raw `manufacturerlifecyclestatus`. Its `displayValue` carries the status plus when it was last updated. Both need the Pro plan (specs).

### 3.2 How the scripts classify

| Raw text contains | Class | Effect in `bom_check.py` |
|---|---|---|
| obsolete | obsolete | line fails |
| NRND, not recommended, not for new design | nrnd | warning |
| last time buy, LTB, end of life, EOL, discontinued (by the maker) | eol | line fails |
| active, production, new, preview, preliminary | active | none |
| "discontinued at DigiKey" or similar distributor wording, empty, anything else | unknown | note "lifecycle not reported" |

The line's lifecycle is the worst class any source reports; "unknown" never hides a known class. A distributor's own discontinued flag is reported as a separate risk.

### 3.3 What to do per state (common practice)

| State | New design | Existing product |
|---|---|---|
| Active | use | nothing |
| NRND | avoid; pick the maker's recommended part | qualify a second source now |
| EOL / LTB | do not use | lifetime buy (stock × remaining build years), or redesign before the last-order date |
| Obsolete | do not use | broker stock only with inspection; redesign |
| Unknown | ask the maker or check its product page | check before each build |

## 4. Second sourcing and drop-in checks

A second source is either the same MPN from another authorised distributor (same part, different stock) or a different part that fits the same footprint and circuit. Check a candidate part against this list (common practice):

| Check | What to compare | Typical trap |
|---|---|---|
| Pinout | every pin, including NC pins, the exposed pad and its net | NC on one part is internally connected on the other |
| Package and land pattern | body size, pitch, pad sizes, height, exposed pad size | same package name, different body width or pad |
| Absolute maximum ratings | voltage, current, power, temperature | lower input maximum than the original |
| Recommended operating conditions | supply range, logic thresholds, temperature grade | commercial grade replacing industrial |
| Key parameters | reference accuracy, quiescent current, timing, gain, Rds(on), ESR range for stability | LDO that needs a different output capacitor ESR |
| Thermal | junction-to-ambient on the same copper | higher thermal resistance in the same package |
| Firmware | device ID, register map, protocol, timing | same footprint, different I2C address or ID register |
| Qualification and compliance | AEC-Q grade, RoHS / REACH, MSL | higher MSL needs a bake before reflow |
| Supply | stock at more than one authorised distributor | the "second source" has the same single distributor |

Sources of candidates in this skill:

- `parts_lookup.py alternates <MPN>` asks Nexar for `similarParts` and reads Mouser's `SuggestedReplacement`. Nexar describes similar parts as similar in specification and functionality; it does not promise a drop-in. Mouser documents no meaning for `SuggestedReplacement`.
- DigiKey has a `Substitutions` call (`GET /products/v4/search/{productNumber}/substitutions`). It is not implemented here: its response model could not be read (7.1).
- The manufacturer's own "recommended replacement" on its product page or discontinuance notice is the strongest lead. Check it with the same table.

Design for second sourcing early (common practice): choose packages that several makers build to the same drawing, leave footprints that accept two body sizes where the land pattern allows, and record the second source in the part table (`pcb-design/references/part-selection.md` section 9).

## 5. Counterfeit risk and authorised distributors

- Analog Devices' guidance is to buy only from approved sources, not to shop on price alone, to plan long-lead parts early so urgency does not push buyers to unofficial channels, and to know the authorised sources for each IC. It also notes that when authorised sources have no stock, the probability of finding a genuine device on the grey market is close to zero.
- DigiKey and Mouser listings in this skill are their own stock. Nexar returns many sellers: `sellers.isAuthorized` marks authorised ones, and `sellers(authorizedOnly: true)` is the script default. `--nexar-all-sellers` widens to all sellers except brokers (`includeBrokers: false`); brokers are never requested.
- Nexar may show `totalAvail` of 1 when only brokers report stock (Altium documentation). Treat that as "no authorised stock".
- If you must buy outside authorised channels (common practice): ask for traceability to the manufacturer, a certificate of conformance, date codes within an agreed age, and inspect markings, package and X-ray against a known-good part; test samples electrically before fitting.
- JLCPCB Global Sourcing says it prefers local authorised distributors for non-stock parts and that parts may come from different batches within 5 years (JLCPCB help, September 2026).

## 6. JLCPCB and LCSC

### 6.1 Part classes, consigned and global parts

- **Basic** parts are common parts (chip resistors, capacitors and similar) kept loaded on the machines; **Extended** parts are loaded by hand for a feeder fee; **Preferred Extended** parts are former Basic parts, loaded by hand but without the feeder fee on Economic assembly (JLCPCB PCBA FAQ). Fees and the class strategy are in `pcb-design/references/part-selection.md` section 2.
- **Consigned parts** (My Parts library): your own parts held in JLCPCB stock. At order time the system uses your stock first when enough is there, matches unrecognised parts by manufacturer part number or JLCPCB part number, and falls back to the public library when your stock is short. Consigned and Global Sourcing stock can be combined; public stock combines only with pre-ordered parts (JLCPCB help, September 2026).
- **Global Sourcing**: JLCPCB buys a part that is not in its library from distributors for your assembly. Review 1–3 business days, purchasing normally 9–20 business days, payment within one hour, no cancellation or return after payment; some categories add customs duty of 3–30 % and an inspection fee (JLCPCB help, September 2026).

### 6.2 LCSC numbers

- An LCSC number (C followed by digits) identifies one LCSC catalogue item. The product page is `https://www.lcsc.com/product-detail/<C-number>.html`. Check the MPN, maker and package there before trusting a number (`pcb-design/references/part-selection.md` section 8).
- `bom_check.py` never invents, changes or looks up LCSC numbers. A line with only an LCSC number is reported as "check on lcsc.com (no official API)" with the product link; a value that is not C plus digits is flagged.
- Add the MPN to every BOM line (the kicad-generator `make_bom.py` file has a `Manufacturer Part` column) so the official APIs can check stock elsewhere.

### 6.3 LCSC and JLCPCB APIs (not implemented)

| Provider | What exists | Access conditions | Why not implemented |
|---|---|---|---|
| LCSC | an API with product search, item details, categories, brands, orders and shipment, on host `ips.lcsc.com`; default limits 1000 searches per day and 200 per minute | LCSC account, then an application form that LCSC evaluates; higher limits by approval | access by application; the request signature is not described on the public page |
| JLCPCB | PCB, stencil, 3D printing and Parts APIs (parts library data, availability and pricing) | JLCPCB account, application at api.jlcpcb.com; approval depends on order history, company and business; not every application is approved | access by approval only |

If you hold approved access to either, add a provider to `parts_lookup.py` from the documentation you receive. Do not reverse-engineer the lcsc.com or jlcpcb.com web pages.

## 7. API setup per provider

### 7.1 DigiKey Product Information v4

1. Register at developer.digikey.com. Create or join one organization for your company.
2. Under the organization, create a production app and subscribe it to the Product Information V4 product. Copy the Client ID and Client Secret (keep them private).
3. Set `DIGIKEY_CLIENT_ID` and `DIGIKEY_CLIENT_SECRET`, or put them under `[digikey]` in your keys file.
4. Optional: create a sandbox app to test the connection. The sandbox host is `sandbox-api.digikey.com`; answers have the production structure but the data is not real and may not match the request (`--digikey-sandbox`).

| Item | Value |
|---|---|
| Token | POST `https://api.digikey.com/v1/oauth2/token`, form fields `client_id`, `client_secret`, `grant_type=client_credentials`; token valid 10 minutes, no refresh token |
| Calls | `Authorization: Bearer <token>` and `X-DIGIKEY-Client-Id` on every call; locale headers `X-DIGIKEY-Locale-Site` (default US), `-Language` (default en), `-Currency` (default the site's primary currency; the script sends it only when `--currency` is set or the site is US) |
| Search used | POST `/products/v4/search/keyword`, body `Keywords` (up to 250 characters), `Limit` (1–50), `Offset`; answer `Products`, `ProductsCount`, `ExactMatches`, `SearchLocaleUsed` |
| Other calls (not used) | `productdetails`, `pricing`, `pricingbyquantity`, `substitutions`, `alternatepackaging`, `digireelpricing`, `media`, `associations` |
| Limits | 120 requests per minute and 1000 per day for Product Information; HTTP 429 with `Retry-After` and burst or daily headers when exceeded; every answer carries `X-RateLimit-Limit` and `X-RateLimit-Remaining` |
| Errors | `DKProblemDetails` (`type`, `title`, `status`, `detail`, `instance`, `correlationId`, `errors`) |
| Part numbers in a URL path | URL-encode them (a `/` becomes `%2F`) |

Unverified items: DigiKey's published Swagger file is cut off by the fetch tool before the `ProductVariation`, `ProductStatusV4`, `ProductDetails` and `ProductSubstitutesResponse` models. The changelog confirms that `MinimumOrderQuantity`, `QuantityAvailableforPackageType`, `DigiReelFee` and `MaxQuantityForDistribution` sit in `ProductVariations`, that package type and pricing moved there, and that keyword search returns `StandardPricing` only. The names `DigiKeyProductNumber`, `PackageType` (`Id`, `Name`) and `StandardPricing` (`BreakQuantity`, `UnitPrice`, `TotalPrice`) are taken from other v4 models (unverified: ProductVariation model not readable). The script reads `ProductStatus` without assuming its inner field names and relies on the documented `EndOfLife`, `Discontinued` and `DateLastBuyChance` fields for lifecycle.

### 7.2 Mouser Search API

1. Log in to (or create) a My Mouser account.
2. Fill in the Search API request form linked from mouser.com/api-search. Mouser e-mails the key.
3. Set `MOUSER_API_KEY`, or `api_key` under `[mouser]` in the keys file.

| Item | Value |
|---|---|
| Auth | the key in the query string: `?apiKey=<key>` |
| Keyword search | POST `https://api.mouser.com/api/v1/search/keyword`, body `SearchByKeywordRequest` with `keyword`, `records`, `startingRecord`, optional `searchOptions` (None, Rohs, InStock, RohsAndInStock) |
| Part number search | POST `/api/v1/search/partnumber`, body `SearchByPartRequest` with `mouserPartNumber` (up to 10 numbers separated by `|`, each 3–40 characters) and `partSearchOptions` (None or Exact) |
| Answer | `Errors` (list of `Id`, `Code`, `Message`, ...) and `SearchResults` with `NumberOfResult` and `Parts` (MouserPart) |
| Limits | 50 results per call, 30 calls per minute, 1000 calls per day |
| Price format | `Pricebreak.Price` is text and its format is not documented; the script accepts common forms ("$1.25", "1,25 €", "1,234.50") |

The documentation does not say whether `mouserPartNumber` also matches manufacturer numbers, so `parts_lookup.py` falls back to a keyword search when the part-number search finds no exact match. The key travels in the URL, so the scripts never print URLs and redact the key from every error message.

### 7.3 Nexar (Octopart data)

1. Sign in at portal.nexar.com and create an application with the Supply scope. Copy the Client ID and Client Secret (the secret is shown once).
2. Set `NEXAR_CLIENT_ID` and `NEXAR_CLIENT_SECRET` (the names Nexar's own examples use), or put them under `[nexar]` in the keys file.
3. Check the part limit and usage in the portal.

| Item | Value |
|---|---|
| Token | POST `https://identity.nexar.com/connect/token`, form fields `grant_type=client_credentials`, `client_id`, `client_secret`, `scope=supply.domain`; token valid 24 hours (`expires_in` 86400) |
| Calls | POST `https://api.nexar.com/graphql`, JSON body `{"query": ...}`, header `Authorization: Bearer <token>` |
| Queries used | `supSearchMpn(q, limit, country, currency)` for part numbers, `supSearch(q, limit)` for keywords; `results { part { ... } }` |
| Part fields used | `mpn`, `shortDescription`, `octopartUrl`, `manufacturer { name }`, `sellers(authorizedOnly: true) { company { name } isAuthorized offers { sku inventoryLevel moq packaging factoryLeadDays clickUrl prices { quantity price currency convertedPrice convertedCurrency } } }`, `similarParts { mpn name octopartUrl manufacturer { name } }` |
| Pro plan fields | `specs { attribute { shortname } displayValue }` (lifecycle status, case / package) and `documentCollections { name documents { name url } }` (datasheets): only with `--nexar-pro` |
| Quota | every part returned by a `sup` query counts; usage resets on the 1st of each month; the evaluation app has 100 parts for its lifetime; `supSearchMpn` returns 10 parts unless `limit` is set (maximum 100) |
| Region | default country is US; pass `country` and `currency` for other regions |

The scripts request 3 parts per query by default and cache every answer. If Nexar refuses the Pro fields, the script retries once without them and says that lifecycle and datasheets are missing. Whether `similarParts` entries count toward the part limit is not stated (unverified: not in Nexar's part-limit article).

### 7.4 Summary

| Provider | Env vars | Implemented | Per minute | Per day / period |
|---|---|---|---|---|
| DigiKey | `DIGIKEY_CLIENT_ID`, `DIGIKEY_CLIENT_SECRET` | search, mpn | 120 | 1000 per day |
| Mouser | `MOUSER_API_KEY` | search, mpn, alternates (SuggestedReplacement) | 30 | 1000 per day |
| Nexar | `NEXAR_CLIENT_ID`, `NEXAR_CLIENT_SECRET` | search, mpn, alternates (similarParts) | not published | part limit per plan |
| LCSC | none | not implemented: application-only access, signature not public | 200 (by default) | 1000 per day |
| JLCPCB | none | not implemented: approval-only access | not published | not published |

Read each provider's API terms before storing or sharing results: DigiKey API User Agreement, Mouser API Terms of Service, Nexar terms in the portal.

## 8. Keys and privacy

- Keys identify you and your quota. Treat them like passwords.
- Store them in environment variables (shell profile, a password manager's CLI, or the CI system's secret store) or in a keys file outside the project, for example `~/.config/boulder-hardware/keys.toml` with mode 0600:

```toml
[digikey]
client_id = "..."
client_secret = "..."

[mouser]
api_key = "..."

[nexar]
client_id = "..."
client_secret = "..."
```

- `parts_lookup.py` refuses a keys file inside the project folder and refuses key-like names (`secret`, `api_key`, `client_id`, `token`, `password`) in `boulder.toml`. It warns when the keys file is readable by other users.
- Access tokens are cached in the user cache folder (`tokens.json`, mode 0600, folder mode 0700), indexed by a hash so the client ID is not stored in clear. Cached API answers hold product data only.
- The scripts never print, log or cache a key or token; error messages are scrubbed of key values before they are shown.
- If a key leaks (pushed to git, pasted in a ticket), revoke or regenerate it at the provider at once; deleting the commit is not enough (common practice).
- Ask the user for keys only when a lookup is actually needed, and tell them which variables to set; never ask them to paste a secret into the conversation.

## 9. Using the scripts

```sh
parts_lookup.py providers                                  # which keys are set, quotas, cache
parts_lookup.py mpn USBLC6-2SC6 --qty 250                  # stock and best price for 250
parts_lookup.py search "LDO 3.3V SOT-23-5" --providers digikey,mouser --limit 5
parts_lookup.py alternates AP2112K-3.3TRG1 --providers nexar
bom_check.py out/board_BOM.csv --boards 100 --attrition 3 --min-extra 5 --md bom_report.md
bom_check.py bom.csv --boards 20 --cache-only               # re-run without using quota
```

Non-secret defaults go in `boulder.toml`:

```toml
[parts_lookup]
providers = ["digikey", "mouser"]
currency = "EUR"
digikey_site = "DE"
country = "DE"
cache_ttl = 3600

[bom_check]
boards = 50
attrition = 3
min_extra = 5
```

Quota-saving habits: run `bom_check.py --no-lookup` first to fix column and grouping problems offline; keep the cache on; use `--cache-only` for report tweaks; give Nexar the smallest `--nexar-limit` that still finds the part.

## 10. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| DigiKey HTTP 401 on every call | app not subscribed to Product Information V4, or sandbox keys used against production | subscribe the production app; use `--digikey-sandbox` only with sandbox keys |
| DigiKey sandbox always returns the same product | sandbox answers are structural only | switch to production once the connection works |
| DigiKey HTTP 429 | burst (120 per minute) or daily (1000) limit | wait for `Retry-After`; use the cache; spread BOM checks over days |
| Mouser finds nothing for an MPN | part-number search did not match, keyword fallback found nothing | check the MPN spelling and suffix; try `search` with the base number |
| Mouser stock shows "?" | `Availability` holds text without a number (for example on order only) | open the product page; treat as not in stock |
| Nexar answers but no lifecycle or datasheet | Pro plan fields not requested or refused | use `--nexar-pro` with a Pro plan, or read the datasheet from DigiKey / Mouser |
| Nexar stock "in stock, quantity not given" | `inventoryLevel` −2 | ask the seller; do not count on it for a large order |
| Prices in a different currency than asked | seller reports native currency; Nexar converted only when `convertedCurrency` matches | set `--currency`; totals are split per currency |
| Part found but `bom_check.py` says "not found" | offer MPN differs (suffix, packaging code) | put the full orderable MPN in the BOM |
| Many lines `lcsc_only` | BOM has LCSC numbers but no MPNs | add a Manufacturer Part / MPN field to the symbols |
| "single-source check needs two providers or Nexar" | only one distributor API configured | add a second provider's keys or Nexar |
| Keys file refused | file inside the project folder | move it under `~/.config/` and chmod 600 |

## Corrections to common advice

- "The stock figure is what I can order on my packaging." DigiKey's product-level quantity sums all packagings; the per-packaging figure is separate (DigiKey v4 Swagger).
- "Nexar −1 means unknown stock." −1 means the seller does not carry the part; −3 is unknown (Altium Octopart API documentation, Inventory).
- "NRND means I can no longer buy it." NRND parts are still sold for existing designs; the maker recommends another part for new ones (TI product life cycle page).
- "DigiKey Discontinued means obsolete." It means DigiKey stops selling it; `EndOfLife` is the manufacturer's end (DigiKey v4 Swagger).
- "Unit price × quantity is the cost." MOQ, order multiples and the next price break change the order quantity and the total (computed in 2.2).
- "Similar parts are drop-in replacements." Nexar describes them as similar in specification and function only (Nexar support, Similar Parts); run the checks in section 4.
- "The sandbox shows live DigiKey stock." Sandbox data may be incomplete and may not match the request (DigiKey documentation, Developer and Sandbox).
- "Scraping lcsc.com or octopart.com is fine for a quick check." LCSC and Octopart both offer official access (LCSC API by application, Octopart through Nexar); use those or check the page by hand.
- "JLCPCB and LCSC show the same stock." They draw from different warehouses (JLCPCB PCBA FAQ part 2).
- "The Mouser API is unlimited for small users." It allows 30 calls per minute and 1000 per day (Mouser Search API page).

## Sources

https://developer.digikey.com/products/product-information-v4
https://developer.digikey.com/products/product-information-v4/productsearch
https://developer.digikey.com/node/2357/oas-download
https://developer.digikey.com/documentation?atab=tab_link_1
https://developer.digikey.com/documentation?atab=tab_link_2
https://developer.digikey.com/documentation?atab=tab_link_3
https://developer.digikey.com/documentation?atab=tab_link_4
https://developer.digikey.com/dk-api-changelogs/productsearch-changelog
https://developer.digikey.com/faq/search-question
https://developer.digikey.com/resources
https://www.mouser.com/api-search/
https://api.mouser.com/api/docs/V1
https://api.mouser.com/api/docs/V2
https://support.nexar.com/support/solutions/articles/101000471994-authorization
https://support.nexar.com/support/solutions/articles/101000434642-do-you-have-a-curl-example-for-a-query-
https://support.nexar.com/support/solutions/articles/101000494582-nexar-playground-graphql-query-examples
https://support.nexar.com/support/solutions/articles/101000472564
https://support.nexar.com/support/solutions/articles/101000434416-migration-from-octopart-v3-api
https://support.nexar.com/support/solutions/articles/101000476314-part-limits-and-how-they-work
https://support.nexar.com/support/solutions/articles/101000542739-plan-add-on-specific-data-fields
https://support.nexar.com/support/solutions/articles/101000434626-supply-lifecycle-information-for-parts
https://support.nexar.com/support/solutions/articles/101000434631
https://support.nexar.com/support/solutions/articles/101000434621
https://support.nexar.com/support/solutions/articles/101000497339-how-do-i-access-part-compliance-documentation
https://www.altium.com/documentation/altium-developer-center/octopart/api
https://www.altium.com/documentation/altium-developer-center/octopart/api/authorization
https://www.altium.com/documentation/altium-developer-center/octopart/api/inventory
https://www.altium.com/documentation/altium-developer-center/octopart/api/search
https://www.altium.com/documentation/altium-developer-center/quick-starts/octopart-api
https://github.com/NexarDeveloper/nexar-first-supply-query
https://www.ti.com/quality-reliability/quality/product-life-cycle.html
https://www.jedec.org/standards-documents/docs/j-std-048
https://www.jedec.org/standards-documents/docs/jesd-48b
https://www.analog.com/en/resources/technical-articles/counterfeit-ics8212the-serious-problem-that-only-we-can-make-go-away.html
https://jlcpcb.com/help/article/pcb-assembly-faqs
https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2
https://jlcpcb.com/help/article/pcb-assembly-price
https://jlcpcb.com/help/article/how-to-use-my-own-parts-for-pcb-assembly-order
https://jlcpcb.com/help/article/How-to-use-JLCPCB-Global-Sourcing-Parts-Service
https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad
https://jlcpcb.com/help/article/jlcpcb-online-api-available-now
https://www.lcsc.com/docs/openapi/index.html
https://www.lcsc.com/help-center/api/get-lcsc-apis
https://www.lcsc.com/help-center/api/api-access-frequency
https://www.lcsc.com/agent
https://www.lcsc.com/product-detail/C7519.html
