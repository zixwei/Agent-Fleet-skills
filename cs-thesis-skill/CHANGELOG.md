# Changelog

All notable changes to `cs-thesis-skill` will be documented in this file.

## [0.4.0] - 2026-12-04

### Added
- **Skill 7: `thesis-related-work`** — Chapter 2 Related Work drafting, Chapter 1 paired task–method table design, and 100% live multi-API citation verification workflow (`skills/thesis-related-work/`):
  - First-principles task–method decoupling & Twin-Table Isomorphism (`references/twin-table-and-style.md`): separates task complexity progression from method selection; provides pure-keyword, zero-prose LaTeX templates for paired Chapter 1 tables (`Table 1-1: Task Characteristics` + `Table 1-2: Foundational Method Characteristics`) sharing identical `✓/✗` discriminant columns with generous spacing (`\arraystretch{1.18}`, `\tabcolsep=7pt`, `\addlinespace[4pt]`), full Chinese names without chapter numbers or English acronym clutter, and abstract-style Chapter 2 transitions.
  - Formal impersonal doctoral prose discipline: eliminates first-person pronouns (`我们`/`笔者`), colloquialisms, prompt-leak phrasing, and AI clichés, while enforcing gentle, varied 1–2 sentence limitations at the end of every subsection bridging naturally to thesis method chapters.
  - Reusable live citation verifier `scripts/verify_bib_references.py` & GB/T 7714 checklist (`references/citation-verification-and-latex.md`): audits all `.bib` entries against DBLP, arXiv, and OpenAlex APIs for real existence, formal conference/journal venue upgrades from stale preprints, `@inproceedings` vs. `@article` typing, full author completeness, citation-key year consistency, `.tex` cross-checks, and compile-after-every-edit PDF visual QA + Overleaf sync.
- Updated `using-cs-thesis` entry router, `check_skill_integrity.py`, plugin manifests (`0.4.0`), and cross-platform docs to register Stage 7.

## [0.3.0] - 2026-12-04

### Added
- **Skill 6: `thesis-chapter-method-figure`** — Per-chapter `X.2` core method architecture diagram creation, localization, harmonization, and OOXML quality-assurance workflow (`skills/thesis-chapter-method-figure/`):
  - Three-track construction strategy (`references/three-track-design-and-style.md`): Track A (faithful localization + TOC module-name alignment of source paper `.pptx` figures), Track B (pixel-level style inheritance + contribution-proportional layout amplification), and Track C (SOTA paradigm survey / user-sketch pictorial redesign + cross-figure icon consistency).
  - Academic serif typography discipline (`Songti SC` / `SimSun` + `Times New Roman`, strict 3-tier sizing) to prevent post-translation "generic slide" quality loss, plus a pictorial-first visual vocabulary eliminating prose walls.
  - Deep PPTX/OOXML engineering & rescue playbook (`references/ooxml-pitfalls-and-qa.md`): strict ECMA-376 `<a:rPr>` child order (`latin → ea → cs` preventing PowerPoint from silently stripping Chinese serif fonts), `<mc:AlternateContent>` English fallback unwrapping, 600 DPI `stix` LaTeX formula rendering, 7-point custom polygon arrows, atomic temp-file saving + ZIP CRC-32 / PIL verification against concurrent PowerPoint lock corruption, and SHA-256 slide locking.
  - Reusable CLI & Python toolkit `scripts/method_pptx_toolkit.py` (`audit`, `fix-fonts`, `render-latex`, `extract-slide`, `merge`, `demo`), generic CS template `templates/example-chapter-method.json`, and rendered preview `img/example-chapter-method.png`.
- Updated `using-cs-thesis` entry router, `check_skill_integrity.py`, plugin manifests (`0.3.0`), and cross-platform docs to register Stage 6.

## [0.2.0] - 2026-12-01

### Added
- **Skill 5: `thesis-chapter-problem-figure`** — Per-chapter `X.1` key-problem figure design and generation workflow (`skills/thesis-chapter-problem-figure/`):
  - 3 battle-tested layout patterns (`references/layout-patterns.md`): `2×3` Contradiction–Solution Matrix, 3-Column Paradigm Shift Flow, and Dual-Bottleneck Vector Canvas.
  - Picture + minimal phrase visual metaphor toolkit, faithful source-paper Chinese localization checklist, and matte academic box palette guide (`references/visual-metaphors-and-palette.md`).
  - Native editable generator `scripts/generate_chapter_problem_figure.py` supporting dual editable outputs (main `.pptx` + standalone sub-figure `mid_results.pptx`), `--only-slide N` safe incremental updates, and `--restyle-boxes-only` scoped structural-box restyling (`#143270` Deep Navy / `#263F66` Oxford Blue / `#1E4D5C` Deep Teal / `#3D3466` Deep Indigo) with macOS-safe bold `PingFang SC` rendering.
  - Generic CS examples (`templates/example-chapter-problem-2x3.json`, `templates/example-chapter-problem-3col.json`) and rendered previews in `img/`.

## [0.1.0] - 2026-12-01

### Added
- Initial public release of **计算机硕博毕业论文写作助手 (`cs-thesis-skill`)**.
- Entry router skill `using-cs-thesis` with stage detection, hard gates, and anti-rationalization Red Flags.
- **Skill 1: `thesis-brainstorming`** — Structured CS thesis brainstorming for synthesizing 2–4 works into a unified, non-fragmented progression ladder with blind-review defense and key scientific problem distillation.
- **Skill 2: `thesis-title`** — CS thesis title formulation with character-length bounds (≤20–23 chars), single-core unification, big-field/small-field terminology hazard audit, parallel chapter-binding test, and 6-dimension evaluation matrix.
- **Skill 3: `thesis-outline`** — Adaptive CS Master's (5–6 chapters) and PhD (6–7 chapters) outline architecture with strict 3-level TOC symmetry, compact 4-section method chapter template, `框架设计与材料依据.md` rationale template, and LaTeX sync checklist.
- **Skill 4: `thesis-overview-figure`** — Editable-first thesis master overview diagram workflow with visual specification, JSON schema, and `scripts/generate_thesis_overview.py` supporting native editable `.pptx` and `.drawio` generation.
- Project scaffolding templates (`plan-template/`), generic Master's/PhD diagram JSON examples (`templates/`), `scripts/init_thesis_plan.sh`, and `scripts/check_skill_integrity.py`.
- Multi-platform adapter configs for Claude Code, Cursor, Codex, OpenCode, VS Code Copilot, and Gemini CLI.
