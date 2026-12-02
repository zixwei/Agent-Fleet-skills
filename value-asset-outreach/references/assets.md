# Building the assets

## Shared part, once per segment

From the `value_asset` design and the `static_content` of its `value_asset_section` records with scope `segment`, write once:

- **Title** with the prospect's name as the only variable. *Ex: "{name}: your Google reviews vs the 5 nearest clinics".*
- **Intro**, 2 sentences: what was checked, when, and from which public sources.
- **Sections**, 2 to 4, each with one metric, its formula, the benchmark it compares to, and one sentence per outcome (above, below, not checked).
- **Method note**: sources, dates, sample size of each benchmark.
- **CTA**: one action, the user's link.

## Examples by business

| Business | Asset | Sections (metric: formula) |
|---|---|---|
| Agency (SEO / AI visibility) | AI-visibility audit for agencies | cited: number of the 3 core-service queries where the domain appears in the top 10; gap: competitors cited minus prospect cited; pages: service pages found on the site |
| Local services (cleaning) | Reviews benchmark for clinics | rating gap: `rating - benchmark median`; volume gap: `reviews_count / benchmark median`; reply rate: owner replies / last 20 reviews |
| B2B SaaS (scheduling) | Staffing cost calculator | sites: count from the website; weekly hours: from opening hours; estimated planning hours: `sites x hours_per_site_per_week` (rate from the user's own customer data, cited) |
| Ecommerce (CRO agency) | Checkout teardown | payment methods: count shown at checkout vs benchmark median; fixes: count of the 6 checklist items missing (rule above); speed gap: `load_seconds - benchmark median` |
| Agency (CRO) | Landing-page teardown | fixes: count of checklist items missing; form fields: `form_fields - 5`; speed gap: `load_seconds - benchmark median` |

## From a rule to a section object

`value_asset.rules` holds one free-text rule per section key. Turn each one into an explicit object in code, once per segment, and show it to the user with the shared part:

- `benchmark`: the `asset_benchmark.metric` it compares to (benchmarks are keyed by `metric`), or none.
- `kind`: `gap` (difference, target 0), `ratio` (division, target 1), `count` (checklist or count, no target unless a benchmark), `estimate` (a plain number).
- `compute(values, benchmark)`: returns a number. `better`: `higher` or `lower`.

Worked conversion. Rule `{"rating_gap": "rating - benchmark median rating"}`, benchmark record `{ metric: "rating_median", value: 4.5, source: "200 clinics sourced, 2026-11" }`:

```js
{ key: "rating_gap", inputs: ["rating"], benchmark: "rating_median", kind: "gap",
  compute: (v, b) => v.rating - b, better: "higher" }
// rating 4.7 -> result 0.2, target 0 -> "above"; rating 4.1 -> -0.4 -> "below"
```

Checklist rule (CRO agency, landing-page teardown): `{"fixes": "count of the 6 checklist items missing: headline states outcome, CTA above the fold, social proof, page under 3 s, form under 5 fields, mobile CTA visible"}`. Each item is an input with value `true`, `false` or unknown:

```js
{ key: "fixes", inputs: ["headline_outcome", "cta_above_fold", "social_proof", "fast_load", "short_form", "mobile_cta"],
  kind: "count", allowPartial: true, compute: (v) => Object.values(v).filter((x) => x === false).length, better: "lower" }
// 4 items checked, 2 missing -> result 2 ("2 of 4 checked items missing"); the 2 unchecked are listed, never counted as missing
```

## fillAsset and checkAsset

```js
// design.sections: section objects built above (scope "prospect").
// prospect.inputs: { rating: { value, source, date } } ; missing key = unknown
// benchmarks: { [asset_benchmark.metric]: { value, source } }
const TARGET = { gap: 0, ratio: 1 };
export function fillAsset(design, prospect, benchmarks) {
  const sections = design.sections.map((s) => {
    const values = {}; const missing = [];
    for (const k of s.inputs) {
      const i = prospect.inputs[k];
      if (!i || i.value === null || i.value === undefined || i.value === "") missing.push(k);
      else values[k] = i.value;
    }
    // A checklist counts only the checked items; it needs at least half of them checked.
    if (missing.length && (!s.allowPartial || missing.length * 2 > s.inputs.length)) return { id: s.key, status: "unknown", missing };
    const b = s.benchmark ? benchmarks[s.benchmark] : undefined;
    if (s.benchmark && (!b || !b.source)) return { id: s.key, status: "unknown", missing: [s.benchmark] };
    const result = s.compute(values, b ? b.value : undefined);
    if (typeof result !== "number" || !Number.isFinite(result)) return { id: s.key, status: "unknown", missing: s.inputs };
    // Compare the result to its target (0 for a gap, 1 for a ratio), or to the benchmark for a raw count.
    const target = s.kind in TARGET ? TARGET[s.kind] : b ? b.value : undefined;
    const outcome = target === undefined ? "measured"
      : (s.better === "higher" ? result >= target : result <= target) ? "above" : "below";
    return { id: s.key, status: "computed", result, outcome, inputs: values, unchecked: missing, benchmark: b ?? null };
  });
  const computed = sections.filter((s) => s.status === "computed");
  const missing = [...new Set(sections.flatMap((s) => s.missing ?? s.unchecked ?? []))];
  return { sections, sectionsComputed: computed.length, missing };
}

// Default threshold: all but one of the prospect sections, at least 2.
export const minSectionsFor = (design) => Math.max(2, design.sections.length - 1);

// Every number in text must come from the inputs, the results or the benchmarks.
export function checkAsset(text, filled, minSections) {
  const allowed = new Set();
  const add = (v) => { allowed.add(String(v)); allowed.add(String(Math.round(v))); allowed.add(v.toFixed(1)); };
  for (const s of filled.sections) {
    if (s.status !== "computed") continue;
    for (const v of [s.result, ...Object.values(s.inputs), s.benchmark?.value]) {
      if (typeof v !== "number") continue;
      add(v); add(Math.abs(v));            // "-0.4" and "0.4 below"
      add(v * 100); add(Math.abs(v * 100)); // ratio 0.32 written as 32%
    }
  }
  const numbers = (text.match(/-?\d+(?:[.,]\d+)?/g) ?? []).map((n) => n.replace(",", "."));
  const untraced = numbers.filter((n) => !allowed.has(n) && !allowed.has(String(Number(n))));
  if (untraced.length) return { status: "needs_data", reason: `untraced number: ${untraced.join(", ")}` };
  if (filled.sectionsComputed < minSections) return { status: "needs_data", reason: `missing: ${filled.missing.join(", ")}` };
  return { status: "ready", reason: "" };
}
```

Test cases, run before any batch (`functions.test` in the Runbase mode, by hand in the standalone mode):

- rating 4.7, median 4.5, rule `rating_gap`: result 0.2, outcome `above`.
- rating 4.1: text "your rating is -0.4 below the median" passes `checkAsset`; so does "0.4 below".
- ratio 0.32 (`reviews_count / median`): text "32% of the median" passes.
- 3 prospect sections: `minSectionsFor` gives 2; 4 sections give 3.
- checklist with 4 of 6 items checked, 2 `false`: result 2, the 2 unchecked listed as missing, not counted.

Rules:

- Unknown is not false: an input not checked gives a section `unknown`, shown as "not checked", never as zero or "below".
- `not_found` (the check ran and the prospect is absent, for example not in the top 10) is a real value: the formula counts it.
- The top finding is the computed section with the largest gap to its benchmark, with its source. It is the fact `hook-and-sequence` cites.
- The personal line uses only the title variables and the top finding. A failed check is rewritten at most twice, then left out.
