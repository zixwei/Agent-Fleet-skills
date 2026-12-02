# Campaign scoring and success rules

The AI extracts the inputs; this code decides. Every input that is unknown stays `null` and is never read as 0 or false.

## Priority score (which hypothesis to run first)

Each input is a number from 1 to 5, given with one line of reason:

- `segment_priority`: from `segment.priority`, rescaled: `min(5, max(1, round(segment.priority / 3)))` (gtm-strategy priority runs 4 to 20). Unknown segment priority (standalone): use the user's rank from step 2: `max(1, 6 - rank)`.
- `angle_strength`: 5 if the message angle has a `proof_point` with status `proven`, 3 if `partial`, 1 if `unproven`; unknown when no proof point is linked.
- `channel_score`: from `channel.score` (0 to 100): `min(5, max(1, ceil(channel.score / 20)))`; 3 when the channel status is `test` and the score is empty.
- `offer_cost`: how cheap the offer is for the prospect to accept: 5 = free and instant (audit, sample, benchmark), 3 = a call, 1 = a paid commitment.
- `speed`: 5 if `min_volume` can be reached in under 2 weeks at the weekly capacity from step 2 question 4 (never `channel.capacity` or `channel.weekly_target`); unknown when `min_volume` or that capacity is unknown, 3 under 4 weeks, 1 otherwise.

```
known   = inputs that are not null
priority = round( sum(known) / (5 * count(known)) * 100 )      // 0-100
confidence = count(known) / 5
```

`priority` is null when fewer than 3 inputs are known: say which ones are missing. Never fill a missing input to raise a score. Null priorities rank after the scored ones, by the tie-breakers of SKILL.md step 3.6 (sum of known inputs, then message status, then `message.test_priority`, then segment rank).

## Minimum volume

Volume needed before any verdict:

```
min_volume = ceil( 10 / baseline_rate )
```

`baseline_rate` = the expected rate of the success metric per unit of volume (for example 0.03 replies per email sent). Take it, in order, from: the user's past results for this channel, `channel` notes, or the user's answer. If none, do not guess: the test is exploratory (below). With 10 expected successes the verdict is no longer noise. Cap: if `min_volume` exceeds 4 weeks of channel capacity, flag the hypothesis `too_slow` and propose a cheaper channel or a narrower metric.

Exploratory test (no baseline rate): `min_volume = 2 * weekly capacity`, `target` empty. After week 1: `baseline_rate = actual / volume` if `actual` >= 1, then compute `min_volume` and `target` as above; if `actual` = 0, keep exploring to `min_volume` and judge `kill` at the stop date if still 0.

## Success criterion

Every hypothesis has exactly one:

- `metric`: one measurable event (`replies`, `meetings`, `orders`, `bookings`, `signups`, `quotes_requested`).
- `target`: `target = max( ceil(min_volume * baseline_rate), goal )`, where `goal` is the user's goal for this test if given. With the 10-success rule this is 10 unless the goal is higher. Exploratory test: empty until week 1.
- `stop_date`: the date after which the test is judged, even if `min_volume` is not reached.

Verdict, applied in order (same rule names as `gtm-review`):

1. `no_data`: `actual` or `volume` is null.
2. `wait`: `volume < min_volume` and today is before `stop_date`.
3. `double_down`: `actual / target >= 1.5`.
4. `keep`: `actual / target >= 1`.
5. `kill`: today is after `stop_date` and `actual / target < 0.5`.
6. `fix`: everything else.

Show each input and the rule that fired: *"local-dentists-trigger-audit-gbp: 9 bookings vs 6 target (1.5), volume 120 of 100 min: double_down"*.
