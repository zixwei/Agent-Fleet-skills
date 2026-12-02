# City read-out

Computed in code, per city, across every segment of the play (the segments with a `play_run` record with `play` = `play-local-services`), from objects the play reads only. Segments are category x city, so the comparison between cities is a comparison between segments; a city in several segments (two categories) sums them.

## Join

- A lead belongs to a city by `lead_score.city`, normalised: lowercase, accents removed, trimmed. Empty city: the row `unknown city`, never dropped.
- Enrollments are limited to the play: keep only those whose `enrollment.sequence` is the `key` of a `sequence` whose `sequence.segment` is one of the play's segments. Others are ignored.
- A kept enrollment belongs to a city through `enrollment.lead_score` = `lead_score.key`. A kept enrollment with an empty or unmatched `lead_score` is counted once in `unknown city`.

## Counts

| Count | Rule |
|---|---|
| `leads` | `lead_score` records of the play's segments in that city, `tier` not in (`dnc`, `disqualified`); `needs_data` counts (unknown never counts as false) |
| `qualified` | `tier` in the first two `tier` options (read the options with `objects.get`, for example `tier_a`, `tier_b`) |
| `contacted` | enrollments with `status` not `queued` |
| `replies` | enrollments with `reply_outcome` not empty |
| `positive` | enrollments with `reply_outcome` = `positive` |

## Rates

- `reply_rate` = `replies / contacted`, null when `contacted` = 0.
- `positive_rate` = `positive / contacted`, null when `contacted` = 0.
- `qualified_share` = `qualified / leads`, null when `leads` = 0.

## Verdict, first rule that applies

1. `too_early` when `contacted` < 30.
2. `scale` when `positive_rate` >= 0.03 and `qualified_share` >= 0.2: source more categories or nearby areas.
3. `pause` when `replies` = 0 and `contacted` >= 60: stop new queries in this city.
4. `fix` when `reply_rate` < 0.02: change the angle or the asset before sending more.
5. `keep` otherwise.

The thresholds are defaults; the user may change them, and the play stores the chosen ones in `presets` of the step 1 `play_run` record. *Ex: Lyon, 140 leads, 42 qualified, 60 contacted, 4 replies, 2 positive: positive rate 0.033, qualified share 0.30, verdict `scale`. Villeurbanne, 25 contacted: `too_early`.*
