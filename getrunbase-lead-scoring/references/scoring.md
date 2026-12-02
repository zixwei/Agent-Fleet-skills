# Scoring formulas

The code computes every number here. The AI may extract an attribute from a website or a free-text field, but never decides a match, a score or a tier.

## Normalising a lead

One lead = one account (company, practice, shop, store). Before scoring, map the input columns to the field names the criteria use (`icp_criterion.field`, `score_signal.field`), and show the mapping.

- Missing cell, empty string, "n/a", "?", "unknown": the field is **unknown**, not false and not zero.
- Numbers: strip units and thousands separators (`"1,200 employees"` = 1200). A range (`"11-50"`) is stored as its bounds; it meets `between` only when both bounds are inside the criterion range, fails only when both are outside, else it is unknown.
- Text compares case-insensitively, accents removed, trimmed.
- Domain: lowercase, no scheme, no `www.`, no path (`https://www.Acme.io/pricing` = `acme.io`).
- Lead key: the bare domain (lowercase, no scheme, no `www.`, no path); without a domain, `name:<slug of name>|<slug of city>`, where the slug is kebab-case: lowercase, accents removed, every run of non-alphanumeric characters replaced by `-`, no leading or trailing `-` (`Cabinet Dr Martin`, `Lyon` = `name:cabinet-dr-martin|lyon`). This is the same rule as `dnc_domain.key`, so the do-not-contact check is an exact key match.

## Matching one rule

Same operators as `icp_criterion`: `equals`, `in` (value is a JSON list), `between` (JSON `[min, max]`, inclusive), `gte`, `lte`, `contains` (substring, or list membership when the field is a list), `exists`. Each rule returns `met`, `not_met` or `unknown`. `unknown` when the field has no value, except `exists`, which returns `not_met` on an empty field only when the field was actually checked (a crawled website with no booking widget); when nobody checked, it is `unknown`.

## Do-not-contact gate

Before anything else: if the lead key equals a `dnc_domain.key`, status = `dnc`, no score is computed, reason = the `dnc_domain.reason`. A `dnc_domain` with `needs_matching = true` and no domain is matched on `name:<slug of name>|<slug of city>`; a near match (same name, city unknown) is reported as "to check", never auto-excluded and never auto-cleared.

## Fit (can they buy?)

Applies the `icp` with status `current` for the lead's segment, and its `icp_criterion` records with `active = true`. Same formula as `icp-builder` (its `references/scoring.md`), reproduced here so a workflow applies it identically:

```
if any disqualifier is met: fit = 0, tier = disqualified
known    = positive criteria whose result is met or not_met
coverage = 100 x sum(weight of known) / sum(weight of all positive criteria)
fit      = 100 x sum(weight of met) / sum(weight of known)      (no known: fit = null)
```

A disqualifier whose result is unknown does not disqualify; it goes into `to_check`.

## Need (do they have the problem?) and timing (is it the moment?)

From `score_signal` records of the segment with `active = true`, `kind = need` or `kind = timing`. Need uses the same formula as fit (weights of met over weights of known; null when none known).

Timing decays with age, because a signal from last week matters more than one from last year:

```
age_days    = today - lead[signal.date_field]
freshness_i = signal has date_field, the lead has that date, and max_age_days:
                max(0, 1 - age_days / max_age_days)
              else 1
timing = 100 x sum(weight_i x freshness_i for met) / sum(weight of known)   (no known: null)
```

A timing signal older than `max_age_days` counts as `not_met` (it was true, it is no longer the moment). A timing signal with no date counts at full weight and is flagged "undated".

## Total and tier

Blend weights default to fit 50, need 30, timing 20. The user may change them; they live in the scoring function's config and in its note.

```
total = sum(blend_s x score_s for known sub-scores) / sum(blend_s for known sub-scores)
        (fit = 0 from a disqualifier: total = 0)
tier  = disqualified if a disqualifier is met
        needs_data   if fit coverage < icp.min_coverage, or fit is null
        tier_a if total >= icp.tier_a_min, tier_b if total >= icp.tier_b_min, else tier_c
total = null when tier = needs_data
```

A null sub-score is excluded from both sums, never counted as zero. A `needs_data` lead keeps its fit, need and timing but its total is null, so a sort by total never ranks it above a scored lead. The thresholds come from the `current` icp (defaults 75, 50, 50).

*Ex, B2B SaaS, blend 50/30/20: fit 80 (coverage 90), need 60, timing unknown. Total = (50x80 + 30x60) / 80 = 72.5, `tier_b`.*
*Ex, local cleaning services: a dental practice with fit 100 but coverage 40 % (only city and type known) is `needs_data` with total null, not `tier_a`.*

## Reasons

Every lead stores, per sub-score, three lists: `met`, `not_met`, `unknown`, each item as `criterion key: field = value`. The `reasons` text is built from them in this order: disqualifier (if any), top 3 met by weight, top 2 not met by weight, unknown with the largest weight first. *Ex: "met: sites 5-50 (+30), uses spreadsheets for shifts (+25); not met: region outside France (-15); unknown: POS tool (20 pts)".*

## Angle

One angle per lead, chosen by rule from the `message` records of the lead's segment (status `testing` or `winner`), in this order:

1. A timing signal is met and a message with angle `trigger` exists: that one.
2. A need signal is met and a message with angle `pain` exists: that one.
3. A competitor or a current tool is known on the lead and a message with angle `alternative` exists: that one.
4. Else the `winner` message of the segment with the highest `reply_rate`; else the highest `test_priority`.

Within one angle, prefer the persona with role `decision_maker`. Store the `message.key` in the lead's `message` field, and the rule number that picked it as `angle_reason`. No `message` for the segment: `message` empty, and say once to run `messaging-framework`.

## Rescoring

Scores are a pure function of the lead fields, the current criteria, the signals and the blend. Changing a weight, deactivating a criterion or promoting a new `current` icp rescores every lead without any paid call. A rescore that moves a lead across a tier boundary records the old tier in `previous_tier`.
