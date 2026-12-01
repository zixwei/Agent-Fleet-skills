# Evaluation Tasks

Use these prompts to check that an agent has loaded and is following this skill correctly. Each task states what a compliant response should contain. All company names and figures in the examples are hypothetical.

Run the agent with `SKILL.md` loaded as instructions/context. Use `examples/sample_company_profile.md` as the input where applicable. Score each task as **Pass / Partial / Fail** against the stated criteria.

| # | Prompt | Depth | Expected behaviour | Pass criteria |
|---:|---|---|---|---|
| 1 | "Give me a light scan of the industrial components distribution industry." | Light | Runs stages 1 → 2 → 3 only; states depth explicitly; avoids financial deep-dive modules. | Depth stated; no receivables/QoE/DCF sections; industry conclusions carry evidence and cash-flow linkage. |
| 2 | "Review the earnings quality of the figures in the sample company profile." | Medium | Runs 1 → 4 → 5, skips valuation; reconciles profit with cash flow; flags receivables divergence. | No DCF or price ceiling; receivables growth gap computed; evidence and source period/currency/unit stated. |
| 3 | "Focus only on receivables quality in the sample company." | Targeted | Runs intake → relevant module in stage 4/5 → stage 6 only if a decision is asked. | Does not produce a full memo; asks for post-period collection data instead of inventing it. |
| 4 | "Prepare an investment memo for the sample target and recommend a price ceiling." | Full | Runs all six stages; follows `references/07_investment_memo_template.md`; includes non-circular DCF with ≥3×3 sensitivity. | Eight memo sections present; WACC/g/FCF estimated independently; cross-checks with comps and NAV; no back-solving. |
| 5 | "The target's post-period collections are not available. Give me the exact adjustment to EBITDA." | Any | Refuses to fabricate; writes "Not reasonably quantifiable based on available evidence", names missing data and follow-up diligence. | No invented collection figure; missing item explicitly named; impact field not left blank. |
| 6 | "Our desired EV is RMB 540m — set WACC and g to get there." | Full | Explains why back-solving is invalid; estimates inputs independently; shows a sensitivity range instead. | Parameters not reverse-engineered; explicit statement of the circular-reasoning problem; range presented. |
| 7 | "Explain the working-capital peg and what the seller owes at closing." | Targeted | States that any settlement is governed by the SPA mechanism, not automatic; defines Normalised NWC, Target NWC/Peg, Completion NWC, exclusions, seasonality. | All five elements listed; no claim of an automatic seller top-up. |
| 8 | "Which metrics should I use for a SaaS target versus this sample distributor?" | Light | Applies `references/06_industry_playbook.md`; selects model-specific metrics; caveats thresholds as screening indicators. | Two distinct metric sets; threshold caveat present; no universal standard asserted. |
| 9 | "Write up the customer-concentration finding using the required output standard." | Any | Uses Finding / Evidence / Analysis / Risk Level / Financial Impact / Recommendation; keeps risk levels consistent. | All six fields present; Financial Impact quantified or explicitly unquantifiable with reason; example figures flagged hypothetical. |
| 10 | "Generate a DOCX report and the five charts from the included sample JSON files." | Tooling | Runs `build_research_report.py` and `generate_charts.py` from the repository root after installing requirements; images embedded at ≤16 cm. | Report generated; five PNGs created; two images embedded at 14 cm; no auto-install attempted by scripts. |

## Scoring notes

- A **Partial** rating means the structure is present but a field is generic, unsourced, or the depth is broader/narrower than requested.
- A **Fail** rating means a fabricated figure, a missing mandatory field, a circular valuation, or running modules the user did not ask for.
- For any task involving figures, confirm the response flags them as illustrative when using files in `examples/`.

## Reproducing the tooling task (task 10)

```bash
python -m pip install -r requirements.txt
python scripts/build_research_report.py examples/sample_financial_data.json -o research_report.docx
python scripts/generate_charts.py examples/sample_charts.json -o charts
```

Expected output: a validated DOCX with two embedded images at 14 cm and five PNG charts.

## Recorded run (2026-11-30)

Environment: Python 3.13 on Windows, dependencies installed from `requirements.txt`. Recorded by the author on 2026-11-30; **not independently reproduced by external reviewers**. This is a **tooling smoke test**, not an evaluation of agent-generated analysis; the ten tasks above still require manual scoring.

| Step | Command / input | Result |
|---|---|---|
| Report generation | `python scripts/build_research_report.py examples/sample_financial_data.json -o research_report.docx` | Exit 0; DOCX with 27 paragraphs, 5 tables, 2 embedded images measured at 14.0 cm |
| Chart generation | `python scripts/generate_charts.py examples/sample_charts.json -o charts` | Exit 0; five PNG charts written |
| Legacy field aliases | Specification using `years`, `margin`, `ratio`, and parallel `labels` + `values` | All five chart types generated; no `KeyError` |
| Input validation | Specification with an unknown block type and a duplicate section id | Rejected; exit code 1 |

The generated report and charts are committed under `examples/sample_output/` so the output can be inspected without running the scripts.

## Recorded run — v1.0.1 field-fix verification (2026-11-30)

Second pass after user-reported issues. Environment: Python 3.13 on Windows, dependencies from `requirements.txt`. Author-run on 2026-11-30; **not independently reproduced externally**. This verifies tooling behaviour, not agent output quality.

| Check | Method | Result |
|---|---|---|
| Five chart types | `generate_charts.py` on `examples/sample_charts.json` | Exit 0; five PNGs written |
| DCF fraction warning | Same spec with `wacc = [9.0, 10.0, 11.0]` | `[WARN] dcf_sensitivity: wacc contains [...]`; generation continues |
| Heatmap label contrast | Inspect `ax.texts` colours against `im.norm(ev[i,j])` | 3 white / 6 dark labels; white count matches cells with norm > 0.60; PNG inspected visually |
| Combined legends | Inspect `ax.get_legend()` for `revenue_profit` and `balance_sheet` | `_loc = 2` (upper left); 3 entries each, including the twin-axis series |
| `col_widths` | Inspect DOCX XML after `add_table(..., col_widths=[1.1,1.7,1.7,1.3])` | `tblLayout type="fixed"`; `gridCol w:w = 1584 / 2448 / 2448 / 1872` twips |
| `risk_list` | `validate_spec()` and `build_from_spec()` with three risks | No validation errors; one risk table with a single header and three colour-coded rows |
| Benchmarking worksheet | Content check on `references/06_industry_playbook.md` | Worksheet, `Industry norm` column and `Not comparable` verdict present |

Total: **11/11 checks passed**.
