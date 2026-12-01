# Changelog

All notable changes to this project are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Feedback entry points separated by purpose: GitHub Discussions for open-ended feedback, questions and examples of use; GitHub Issues with the bug template for reproducible failures. Added `.github/ISSUE_TEMPLATE/config.yml` with contact links and a maintainer setup reference at `.github/DISCUSSIONS_SETUP.md`. README and `external-review/feedback-log.md` now describe the split. Discussions must be enabled in repository settings before those links resolve.
- Recorded the first substantive external professional comment in `external-review/feedback-log.md`. It is a public LinkedIn comment, explicitly not a reviewer response and not a validation result; the formal reviewer-response count remains zero.
- Added an optional **B06-anchored** extension to the B05/B06 pilot: a hinted-valuation prompt that tests input drift and reasoning order, rather than relying only on the final memo. The original B06 prompt and failure rules are unchanged; the extension is reported separately and its score rows remain blank until a run is recorded. `score_pilot.py` now lists tasks in observed order so the extension appears only if scored.

### Changed

- Social share cards: every documentation page now declares `og:image` and a `summary_large_image` Twitter card via Jekyll front matter defaults, using a new `docs/assets/og-image.png` (1200x630, editorial paper-ink-brick style). The HTML source for the card is kept at `docs/assets/og-image.src.html` and excluded from the site build.
- The SoftwareApplication JSON-LD `sameAs` list now includes the v1.1.8 version DOI `10.5281/zenodo.24707188` and the concept DOI `10.5281/zenodo.24681411`, alongside the retained v1.1.7 archive DOI.

## [1.1.8] - 2026-12-01

### Fixed

- Chart generation in non-Claude clients: `generate_charts.py` now supports `--doctor`, resolves a relative JSON specification from the skill root when it is not in the current directory, and returns a non-zero exit code when any chart fails. This prevents an agent from reporting a partial chart run as successful.
- Added CLI regression tests for the doctor command, path fallback and non-zero failure exit. CI now installs generator dependencies before running the full test suite.
- `docs/crawler-access.md` no longer calls the deployed crawler rules intended or proposed. It now states that the domain-root `robots.txt` is deployed and the listed rules reflect the active policy.
- README now uses `Methodology Scope` instead of `Scope of v1.0.x`, and describes `docs/` as a hub plus 10 core articles and 2 supporting pages.
- The SAP regression test now asserts that no calculated `Illustrative Receivables Loss Sensitivity =` line appears when the receivables deviation is negative.
- Zenodo archived v1.1.7 as `10.5281/zenodo.24681412` and v1.1.8 as `10.5281/zenodo.24707188`. The all-versions concept DOI is `10.5281/zenodo.24681411`. Citation metadata now uses the v1.1.8 version DOI.

### Changed

- Compatibility documentation now states the local-generator boundary explicitly: `SKILL.md` is portable, but PNG/DOCX generation requires script files, a Python runtime and declared dependencies. Conversational ChatGPT cannot generate charts unless those conditions are met, and generated files must be attached for display.
- Search and generative-engine discoverability: the documentation site uses `docs/_includes/head-custom.html` for robots, keywords, sitemap, `llms.txt` and SoftwareApplication JSON-LD metadata on top of the theme's canonical and Open Graph tags. `docs/_config.yml` records the author as QIAN QIAN with Alfred as alternate name, the current source version, and site keywords.
- A site-root `llms.txt` is now served from the documentation site, matching the repository navigation index. `docs/index.md` links to it.
- GitHub repository metadata now points `homepage` to the documentation site and uses a tighter description plus topics covering quality of earnings, llms.txt, GitHub Pages, and commercial due diligence.
- Human-facing author lines now use `QIAN QIAN (Alfred)`. The formal name is QIAN QIAN; Alfred is the English name.
- Version metadata aligned to v1.1.8 across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields, site config and benchmark source notes. The v1.1.8 tag and Release are created from this commit.

## [1.1.7] - 2026-11-30

### Changed

- Created a citation archive release after enabling the Zenodo GitHub integration for `AlfredQianQian/Business-Investment-Intelligence`. This release exists so Zenodo can archive a complete GitHub release and issue a version DOI.
- README now states that the Zenodo archive has been requested and the DOI is pending. The DOI will be recorded in a later documentation update after Zenodo issues it.
- Version metadata aligned to v1.1.7 across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields, and benchmark source notes. The v1.1.7 tag and GitHub Release are created from this commit.

## [1.1.6] - 2026-11-30

### Fixed

- Removed locally generated Skills CLI install artifacts from version control: `.agents/skills/business-investment-due-diligence/` and `skills-lock.json`. The repository root remains the single source of truth for the skill.
- Added both artifact paths to `.gitignore` so future `git add -A` operations cannot reintroduce them. Local files remain untouched.

### Changed

- Version metadata aligned to v1.1.6 across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields, and benchmark source notes. The v1.1.6 tag and GitHub Release are created from this commit.

## [1.1.5] - 2026-11-30

### Added

- `external-review/` contains a reviewer brief, structured review form, and outreach template for two or three finance professionals. The review targets calculation logic, accounting mapping, and evidence boundaries. No reviewer response is recorded.
- `benchmarks/pilot-b05-b06/` contains the first controlled pilot protocol, run sheet, blank score sheet, and a summary script. It covers B05 missing-data refusal and B06 circular-valuation refusal under Baseline and Treatment conditions. No output or score is pre-filled.

### Changed

- README, `docs/index.md` and `llms.txt` now link to both validation streams and state that prepared protocols are not completed tests.
- Version metadata aligned to v1.1.5 across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields, and benchmark source notes. The v1.1.5 tag and GitHub Release are created from this commit.

## [1.1.4] - 2026-11-30

### Added

- Each public company case now opens with a Screening read and closes with a risk register. The read states the signal, the strongest benign explanation, the decision use, and the next document to obtain. The risk register assigns diligence severity, evidence, a financial boundary, and a named follow-up check.
- `case-template.md` now requires the Screening read and risk register so future cases follow the same decision-oriented structure.

### Fixed

- README status now reflects the live documentation site, generated sitemap, and deployed domain-root robots.txt. The v1.1 status table no longer says Pages is not enabled.
- SAP, Lemonade and Vipshop now use the same uncollectible-rate statement: no rate is supplied by default; any runtime rate is an explicit analyst assumption, and the resulting sensitivity does not establish actual uncollectibility or a QoE adjustment.
- `tests/test_case_calculations.py` now parses a Reproduction checks block from each `case.md` instead of holding hard-coded expected strings. It also asserts that unquantified CSV rows leave `value_type` empty, alongside the existing `statement_class` and `evidence_gap` checks.
- Domain-root `robots.txt` is deployed in the `AlfredQianQian.github.io` User Site repository and verified at <https://alfredqianqian.github.io/robots.txt>. It allows search and user-triggered crawlers and disallows training crawlers.

### Changed

- Version metadata aligned to v1.1.4 across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields, and benchmark source notes. The v1.1.4 tag and GitHub Release are created from this commit.

## [1.1.3] - 2026-11-30

### Fixed

- `calculations.py` and the worked examples now use `Illustrative Receivables Loss Sensitivity`. The script requires an explicit uncollectible-rate assumption, calculates a scenario only for a positive receivables deviation, and states that the mechanical result does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment. `docs/quality-of-earnings.md`, `docs/evidence-based-analysis.md`, `docs/methodology-overview.md`, `references/03_financial_deep_dive.md`, `references/04_data_discipline.md`, `README.md` and the sample report assets were updated with the same wording.
- The evidence model now uses three independent axes: `value_type` (`Disclosed` / `Derived` / `Assumption`), `statement_class` (`Verified Fact` / `Company Claim` / `Analytical Hypothesis`) and `evidence_gap` (`Open` / `Closed` / `Not obtainable`). All three case CSVs and source registers follow the model. Unquantified rows leave the first two fields blank instead of writing `Not disclosed` into `statement_class`.
- `docs/evidence-based-analysis.md` now states that data categories and statement classes are two classification axes, not competing evidence standards.
- Working-capital naming is now `Selected Working-Capital Days Proxy (Two Annual Observations)`. Cases label SAP as `Receivables + Payables Proxy`, Vipshop as `Inventory-inclusive Proxy`, and Lemonade as `Not Quantifiable`. The output states that this is not a Normalised NWC Reference.

### Added

- GitHub Pages is enabled from `main/docs` and verified at the published URL. `jekyll-sitemap` generated a sitemap with 13 URLs. `llms.txt` now uses canonical Pages URLs for methodology pages, and `README.md` links to the published site. Domain-root robots.txt remains pending because the User Site repository does not exist.
- The calculation tests now verify the three evidence axes in every CSV row and assert the exact receivables-loss and working-capital terminology.

### Changed

- `docs/evidence-standard.md` is version 1.3 and defines the three-axis model. Version metadata across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields and benchmark source notes is aligned to v1.1.3. The v1.1.3 tag and GitHub Release are created from this commit.

## [1.1.2] - 2026-11-30

### Fixed

- `.gitignore` now scopes `/charts/` and `/output/` to the repository root. Case-study chart assets built from public filings can be committed instead of being silently ignored. The case-study `charts/README.md` is now tracked.
- README, `case-studies/README.md`, `docs/index.md`, `docs/evidence-standard.md` and `llms.txt` now state the scope split directly: BII studies listed and established companies from public filings; the AI-Native Business Casebook studies AI-native startups, one-person companies and small-team ventures. The Casebook is not this skill's applied-case layer.
- GitHub Wiki index updated to v1.1.2 with links to case studies, benchmark design, calculation tests, the Evidence Standard and the documentation-site status. It no longer advertises v1.0.1 as the current release.

### Changed

- `case-studies/selection-criteria.md` now refers to a case set rather than a single first case.
- Version metadata aligned to v1.1.2 across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields, and benchmark source notes. The v1.1.2 tag and GitHub Release are created from this commit.

## [1.1.1] - 2026-11-30

### Fixed

- `case-studies/01-public-company-qoe/calculations.py` no longer applies an uncollectible rate to a negative receivables deviation. The rate is now optional, defaults to `None`, and produces an `Illustrative Impairment Sensitivity` only when the deviation is positive. The output states that this sensitivity is not an EBITDA adjustment.
- All three case files now report `Selected Working Capital Days Proxy` with the applicable scope: Partial AR/AP Proxy for SAP, not quantifiable for Lemonade, and Inventory-inclusive Proxy for Vipshop. The cases no longer present these figures as a full NWC calculation.
- `docs/evidence-standard.md` now separates Value Type from Statement Class. `Derived` is a value type, never a statement class. The three source registers and case tables follow the two-field model.
- `README.md` now lists the three completed case companies and includes `case-studies/`, `tests/`, and `.github/workflows/` in the directory map.
- `docs/index.md` distinguishes ten core methodology pages from two support pages. `case-studies/selection-criteria.md` now states a case-set selection rule rather than a single-winner rule.
- `CITATION.cff` records the family name as `QIAN QIAN`, matching the author form used in `README.md` and `SKILL.md`. CFF allows double names in `family-names`.
- `docs/crawler-access.md` adds `ChatGPT-User` and explains its role as a user-triggered fetch agent, separate from `OAI-SearchBot` search indexing and `GPTBot` training-data crawling.

### Added

- `tests/test_case_calculations.py` recomputes all three case CSVs, checks the printed figures against `case.md`, and covers the positive-deviation and invalid-rate branches.
- `.github/workflows/case-calculations.yml` runs the calculation tests on every push and pull request.

### Changed

- The Casebook README now points to the same two-field Evidence Standard without defining its own version.
- Version metadata aligned to v1.1.1 across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields, and benchmark source notes. The v1.1.1 tag and GitHub Release are created from this commit; historical run and release labels remain unchanged.

## [1.1.0] - 2026-11-30

### Added

- `docs/` — documentation hub plus twelve published methodology articles. Each page contains definitions, reasoning, worked examples with hypothetical figures, explicit boundaries, and a `source_version` field for verification against `references/`.
- `benchmarks/` — controlled comparison design: methodology and integrity rules, ten fixed tasks (B01–B10), a six-dimension scoring rubric with fixed 0–3 anchors, result templates, and a de-identified sample-output store. Every result file is marked not started / not published; no scores or improvement percentages are pre-filled.
- `CITATION.cff` — CFF 1.2.0 machine-readable citation metadata, enabling GitHub's "Cite this repository" entry. No DOI is declared because none has been issued.
- `llms.txt` — navigation index for AI systems and documentation tools, linking to the methodology pages, skill entry point, reference frameworks, evaluation material, benchmark design, and scope boundaries.
- `README.md` — Documentation, Benchmark, Citation, and "Toward v1.1" sections; version-pinned Skills CLI install command; environment compatibility matrix; precise directory-visibility note (skills.sh listing still 404).
- `docs/evidence-standard.md` — canonical Evidence Standard shared with the Casebook: three statement classes, an independent Unknowns / evidence-gap register, and five-field date semantics. Neither repository extends the definition separately.
- `case-studies/` — applied-methodology framework and three completed Public-Information-Based QoE Screens: SAP SE (NYSE: SAP, IFRS SaaS), Lemonade, Inc. (NYSE: LMND, US GAAP insurance) and Vipshop Holdings Limited (NYSE: VIPS, US GAAP platform commerce). Each screen has a source register, SEC-filed figures in `financial-data.csv`, a six-part case, falsifiability conditions and an independent Unknowns register. The shared `calculations.py` recomputes every derived figure from CSV inputs and reports gaps instead of estimating. Planned skeletons for pharmaceutical commercialization and SaaS/marketplace unit economics remain.
- `docs/crawler-access.md` — documents the RFC 9309 placement rule (robots.txt must be at the domain root), the recommended search-vs-training crawler rules, and the distinction between proposed and deployed configuration. No ineffective robots.txt placed in the project subpath.
- `docs/_config.yml` — GitHub Pages configuration for a project site served from `/docs`.

### Fixed

- `references/04_data_discipline.md` §4 worked example still used the superseded 34.2% / 12.8% / RMB 18m figures. Unified with the illustrative case in `examples/` and the README demo extract: 27.6% receivables versus 12.7% revenue growth (14.9pp gap), excess receivables RMB 11.4m, approximately RMB 1.7m EBITDA overstatement at an assumed 15% uncollectible rate, with the rate explicitly labelled as an assumption.
- `docs/index.md` links to repository-root files now use absolute GitHub URLs so they resolve both on GitHub and on a GitHub Pages site served from `/docs`.
- Stale README wording implied documentation pages still needed promotion to `published`; all twelve pages are now published.

### Changed

- `SKILL.md` frontmatter now includes the optional Agent Skills fields `license`, `compatibility`, and `metadata` (author, version, repository). Description retained verbatim at 981 characters, within the 1,024-character limit. Official `skills-ref validate` passes on a correctly named skill directory.
- `case-studies/01-public-company-qoe/calculations.py` now accepts a company label, period, receivables metric and runtime assumption rate, supports IFRS and US GAAP field mappings, and emits partial net-liquidity bridges rather than treating unconfirmed debt-like items as zero.
- Version metadata aligned to v1.1.0 across `CITATION.cff`, `SKILL.md`, `README.md`, `llms.txt`, documentation `source_version` fields, benchmark and case-study source notes. The v1.1.0 tag and GitHub Release are created from this commit; `EVALUATION.md` retains its historical v1.0.1 run label.

## [1.0.1] - 2026-11-30

Patch release from field testing. No methodology changes; all fixes are in tooling, documentation, and usability.

### Added

- Feedback section in `README.md` directing users to open GitHub Issues with agent, task, what worked, what failed, and reproduction details.
- `.github/ISSUE_TEMPLATE/skill-feedback.md` — structured template for feedback and bug reports.
- Note in `README.md` that a Star and a CLI install help visibility, but a specific issue is more valuable than either.
- `Related Research` section in `README.md` linking to the AI-Native Business Casebook, the companion evidence-led case collection.
- `risk_list` report block: one risk-register table with a single header, replacing repeated `risk` blocks. The legacy `risk` block remains supported.
- Benchmarking worksheet in `references/06_industry_playbook.md` so the model-specific metric sets can be used directly for group-level peer comparison.
- `wacc` / `g` fraction warning in `dcf_sensitivity` and an explicit "fractions, e.g. 0.09" note in the docstring and `references/05_report_outline.md`.

### Fixed

- `dcf_sensitivity` heatmap labels now switch to white on dark cells (`im.norm(value) > 0.60`); high-EV cells were previously illegible.
- `col_widths` in `add_table()` now sets `table.autofit = False`, writes `tblLayout type="fixed"`, and synchronises `w:tblGrid / w:gridCol w:w` (inches × 1440). Word and LibreOffice had been rendering equal-width columns.
- Combined the twin-axis legend into one upper-left legend for `revenue_profit` and `balance_sheet`; a separate upper-right legend covered the tallest bar.
- `requirements.txt` now states that dependencies must be installed in a dedicated virtual environment, with the macOS hardened-runtime / dyld code-signature failure documented.

### Verified

- 11/11 local checks passed: five chart types, fraction warning, contrast-aware labels, both combined legends, fixed table layout and grid columns, `risk_list` validation and rendering, and the benchmarking section. Generated PNGs inspected visually. Recorded by the author; not an independent reproduction.

## [1.0.0] - 2026-11-30

First stable release. Promotes the project from the 0.1.x reliability series to a versioned public release: a documented, runnable, and evaluable Agent Skill for evidence-driven business and investment intelligence.

### Added

- Skills CLI installation entry in `README.md`, with a `--list` discovery check and a verified non-interactive example for Claude Code. The CLI was confirmed to detect the single root skill and install all 26 files, byte-identical to the repository apart from line endings.
- All 0.1.x deliverables now ship under one stable version: six-stage workflow with depth routing, six-part Evidence Output Standard, seven reference frameworks, two local generators, reproducible examples, and ten evaluation tasks.

### Notes

- The skills.sh directory page is not yet available (returns 404); the official install badge will be added once the project is indexed.
- Cross-agent claims remain deliberately narrow: only the Claude Code installation was tested; README still recommends explicit `SKILL.md` loading for other agents.

## [0.1.3] - 2026-11-30

Consistency fixes in the illustrative case. No methodology or code changes.

### Fixed

- `examples/sample_financial_data.json` §3 stated receivables growth of 34.2% while the company profile, executive summary, and investment memo all use 27.6%; unified to 27.6% receivables versus 12.7% revenue growth, a 14.9 percentage-point gap.
- The illustrative RMB 4.6m EBITDA adjustment had no stated base. Replaced with a reproducible calculation: excess receivables = RMB 97.5m − (RMB 76.4m × 1.127) = RMB 11.4m; 15% uncollectible ≈ RMB 1.7m. Updated the report JSON, investment memo, README demo extract, and regenerated the sample DOCX.
- Clarified in `examples/sample_investment_memo.md` that RMB 470–538m is a preliminary triangulated range, distinct from the DCF-only sensitivity span of RMB 433–570m.
- `EVALUATION.md` now states that the recorded run was performed by the author and has not been independently reproduced by external reviewers.

### Notes

- Verification against fresh remote raw content confirmed that the sample JSON is syntactically valid (`python -m json.tool`, exit 0), neither script auto-installs dependencies, NumPy is imported inside the guarded block, and the chart-field and narrative-proportionality documentation is current. Those items had been reported as outstanding from a stale or CDN-cached snapshot.
- When checking published raw files, append a cache-busting query parameter; an uncached fetch of `README.md` showed v0.1.2 correctly, while the plain URL returned an older cached copy.

## [0.1.2] - 2026-11-30

Documentation and reproducibility improvements following a second external review. The six issues raised in that review were checked against the published `main` branch and found to be already resolved in v0.1.1; the entries below record only the genuine remaining additions.

### Added

- "Reproducible demo — verified output" section in `README.md`, with an inline chart, an extract from the generated report, and recorded run results.
- "Recorded run" table in `EVALUATION.md` covering report generation, chart generation, legacy field aliases, and invalid-spec rejection — explicitly labelled as a tooling smoke test, not an evaluation of agent-generated analysis.
- Explicit "Narrative and Evidence Proportionality" guidance in `references/04_data_discipline.md`: length and depth scale with scope, materiality, and evidence; benchmarks are never fabricated; Light and Targeted reviews prioritise decision-relevant findings over narrative length.

### Notes

- No code changes in this release. The reviewer's P0 items (chart field names, NumPy import order, README install command, `requirements.txt`), P1 items (narrative rigidity, illustrative-figure labels, bank-verification wording), and Evaluation Tasks were all already present on `main` in v0.1.1.

## [0.1.1] - 2026-11-30

Reliability release. Fixes issues that affected actual execution and makes the documented examples runnable end to end.

### Added

- `requirements.txt` declaring `python-docx`, `matplotlib`, and `numpy`.
- `examples/` with a sample company profile, report JSON, chart JSON, investment memo, and generated `sample_output/` (DOCX plus five PNG charts).
- `EVALUATION.md` with ten reproducible evaluation tasks, expected behaviours, and pass criteria.
- Explicit "Illustrative example — all figures are hypothetical" labels in `SKILL.md`, `references/04_data_discipline.md`, and all example files.
- Capability boundary in `README.md`: a methodology-driven skill plus report/chart generators, not automated data collection, financial modelling, or valuation software.
- Compatibility note in `README.md`: authored and tested as a Claude Code Agent Skill; explicit loading required for other agents, whose auto-discovery is not verified.

### Changed

- Both scripts now fail fast with a clear `pip install -r requirements.txt` message instead of silently installing packages or pinning a mirror URL.
- Bank-deposit guidance is risk-based: material, high-risk, restricted, pledged, related-party, or unusual accounts are prioritized for independent confirmation; lower-risk accounts may be sampled.
- Narrative length and comparison-anchor requirements now scale with engagement scope, materiality, and available evidence rather than fixed paragraph/word counts.
- `README.md` installation commands now use the real repository URL and state dependencies explicitly.

### Fixed

- NumPy was imported before the dependency check, so a missing NumPy raised a raw `ImportError` before any helper could run. The import now sits inside the guarded block.
- Chart field aliases are accepted for backward compatibility: `years` → `periods`, `margin` → `net_margin`, `ratio` → `leverage`, and parallel `labels` + `values` → `steps`. All five chart types verified with legacy field names.
- `references/05_report_outline.md` chart field table now matches the fields the code actually reads; both nested `{"type","cfg","title"}` and flat forms are documented.
- Financial Impact may now read "Not reasonably quantifiable based on available evidence" when the evidence does not support a defensible estimate, with the missing data and follow-up diligence stated.

## [0.1.0] - 2026-11-30

First public release. The project brand describes the long-term direction; this release honestly covers industry research, business-model assessment, and business & financial due diligence.

### Added

- Six-stage workflow with depth-based routing (Light / Medium / Full / Targeted).
- Evidence-driven output standard: Finding / Evidence / Analysis / Risk Level / Financial Impact / Recommendation.
- `references/01_industry_business.md` — PESTLE / SWOT / Five Forces / value chain, plus a data-input checklist and quantified-conclusion requirement.
- `references/02_financial_checklist.md` — author's original financial checklist, extended with asset title, transferability, and effective-control checks.
- `references/03_financial_deep_dive.md` — revenue quality, profitability, cash flow, red flags, QoE, NWC, net debt, valuation.
- `references/04_data_discipline.md` — data integrity, source verification, evidence standard with a worked example.
- `references/05_report_outline.md` — report skeleton and chart specifications.
- `references/06_industry_playbook.md` — industry-specific metric sets and threshold caveats.
- `references/07_investment_memo_template.md` — final investment memo structure.
- `scripts/build_research_report.py` — JSON → DOCX, with `--blank` template and risk-table colouring.
- `scripts/generate_charts.py` — five chart types including a DCF sensitivity heatmap.

### Changed

- Project brand renamed to **Business & Investment Intelligence**; GitHub repository `business-investment-intelligence`.
- Core skill named `business-investment-due-diligence` — the product is defined by current capability, not by the broader brand.
- DCF logic corrected: WACC, terminal growth, and cash flows are estimated independently before computing EV; reverse-solving parameters to a pre-set EV is explicitly prohibited.
- NWC peg reframed as a transaction-agreement mechanism with five defined elements, not an automatic seller top-up.
- Threshold table marked as screening indicators, not universal standards.

### Fixed

- `generate_charts.py` now accepts the documented nested JSON form `{"type": ..., "cfg": {...}}` as well as a flat form. Previously it read configuration keys only from the top level, so specifications written exactly as documented failed with `KeyError` for all five chart types.

### Notes

- Author: QIAN QIAN (Alfred) — https://www.linkedin.com/in/qqian/
- Out of scope: secondary-market data, technical indicators, and fund or stock recommendations.
- For research and internal decision-making only; not investment, legal, or audit advice.
