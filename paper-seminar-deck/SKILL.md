---
name: paper-seminar-deck
description: >-
  Build publication-grade academic paper deep-dive slide decks (.pptx + .pdf) for research
  seminars and reading groups. Use when asked to dissect a research paper and generate or
  revise a seminar deck covering task context, motivation, top-down method and equation
  breakdown, mechanism disambiguation, cropped figures/equations/tables, ablation verification,
  predecessor lineage, experiment-to-story analysis, critical reflection, and lab takeaways,
  with customizable presenter metadata, university/lab logo, and built-in or custom .pptx
  templates.
---

# Paper Seminar Deck (`paper-seminar-deck`)

Build a crisp, figure-heavy, top-down-then-reverse-engineered academic seminar presentation from a target paper PDF (plus optional companion papers or reading notes), runnable locally in **Claude Code (Claude Opus)** or any coding agent.

Read the sibling references as needed:
- Narrative architecture, mechanism disambiguation, fact-audit, and spoken-ready Chinese rules: [narrative-and-writing.md](references/narrative-and-writing.md)
- `deck_config.yaml`, built-in vs. custom `.pptx` templates, 450 DPI equation graphics, and render/lint gates: [layout-and-render-engine.md](references/layout-and-render-engine.md)
- Local Claude Code (Claude Opus) setup, parallel subagent visual QA, and lab `CLAUDE.md` presets: [claude-code-opus-workflow.md](references/claude-code-opus-workflow.md)

## Workflow

### Step 1: Configure Deck Profile & Audit Paper Facts
1. Load or initialize `deck_config.yaml` from [config/deck_config.example.yaml](config/deck_config.example.yaml) with the user's presenter name, affiliation, date, theme palette, optional school/lab logo, and template mode (`builtin` or `custom_pptx`). If the user supplied a custom `.pptx` template, inspect its slide/shape layout first:
   ```bash
   python3 scripts/deck_engine.py --inspect-template <custom_template.pptx>
   ```
2. Read the entire target paper (main text and appendix) plus any companion papers or user notes. Record numbered equations verbatim, datasets/backbones/metrics, hyperparameter selection criteria, ablations, and **fact-audit discrepancies** (main-text claims vs. appendix tables, undisclosed implementation details, citation mismatches). Verify acceptance tiers (e.g., Oral/Spotlight) and follow-up works before citing them.
3. Crop figures, zoomed sub-panels (such as training diagrams), and full comparison tables at 300 DPI into `figs/` using [scripts/eq_assets.py](scripts/eq_assets.py). Crop complex numbered equations at **450 DPI** (transparent theme-tinted PNGs without trailing punctuation) and render derived stacked-fraction or counterfactual equations at **400 DPI** via `matplotlib` Computer Modern. Inspect crops and a stitched `_eq_preview.png` sheet through a read-only visual subagent to verify margins and extract normalized `[x0, y0, x1, y1]` callout coordinates.
- **Done when**: `deck_config.yaml` is populated, every figure/table/equation crop is verified clean, all paper claims and numbers are audited against the PDF, and predecessor lineage plus reverse experiment-to-story angles are documented.

### Step 2: Author Zero-Forward-Reference Slide Specification
1. Plan the four-part slide deck (typically 24–34 slides for a full deep dive, or 16–22 slides for a shorter seminar) following [narrative-and-writing.md](references/narrative-and-writing.md):
   - **Part 1 (`背景与动机`)**: Cover (customized metadata, venue/tier, optional logo), TOC, Paper Info (plain summary with zero premature internal acronyms), Task Background + formalization, Motivation (paradigm trade-offs and capability matrix), and a **Framework Derivation Bridge** (top-level control equation + Pain → Design → Mechanism table + one-sentence synthesis).
   - **Part 2 (`核心方法`)**: Progressive pixel-locked callouts over the full architecture figure, top-down formula decomposition, **Mechanism Disambiguation** (1-line algebraic counterfactual + look-alike paradigm contrasts), **Concrete Toy-Number Example (`计算示例`)** for abstract operators, and a **Zoomed Training Walkthrough (`训练策略`)** with concrete tensor/resolution numbers when training uses a non-obvious self-supervised scheme.
   - **Part 3 (`实验与机制验证`)**: Progressive callouts over cropped full comparison tables + native charts, ablation/robustness slides opening with a single-line **`验证目的`** bar (stating hyperparameter selection and auditing efficiency claims against appendix tables), plus an optional **Practical Boundaries & Adoption (`边界与落地`)** slide.
   - **Part 4 (`演进脉络、论证与启发`)**: Predecessor comparison + multi-era lineage & verified frontier forks, 1–2 slides of **Experiment-to-Story (`写作分析`)** reverse analysis (with native stacked ratio bars when secondary modules contribute modest main-metric gains), optional **Top-Venue/Oral Retrospective (`顶会复盘`)** reconstructing submission-deadline concurrent work, 2×2 critical **Technical Reflection**, and actionable **Lab Takeaways**.
2. Keep slide prose natural, concise, and spoken-ready; place pacing notes, derivations, and anticipated Q&A answers into speaker notes.
- **Done when**: Every math symbol and paper-specific acronym is defined at or before first appearance, every content slide title is a declarative takeaway (<= 44 Chinese chars), and zero meta-narrative or flagged clichés remain.

### Step 3: Build Reusable Generator, Lint & Render Locally
1. Author a deterministic `build_deck.py` importing [scripts/deck_engine.py](scripts/deck_engine.py) and loading `deck_config.yaml`. Use shared `stage` functions for progressive callout groups so shared regions stay pixel-locked (`max_diff = 0`).
2. Generate `.pptx`, run the automated linter + AI-flavor gate, and render `.pdf` + `1600×900` slide PNGs locally via LibreOffice + Poppler:
   ```bash
   python3 build_deck.py
   python3 scripts/lint_deck.py <output.pptx>
   bash scripts/render.sh <output.pptx> ./render
   ```
- **Done when**: Zero `[孤字]` orphan-character warnings, zero layout overflow/overlap flags, zero critical `lint_deck.py` warnings, zero genuine AI-flavor pattern hits, embedded CJK/math fonts verified via `pdffonts`, and all slide PNGs rendered cleanly.

### Step 4: Subagent Visual QA Loop & Delivery
1. Dispatch 1–2 parallel read-only visual QA subagents (keeping rendered PNG batches out of the primary Opus coding context) to audit every `render/p-*.png` slide for: text clipping/overflow, equation-PNG crispness and heading clearance, left-accent-bar flush alignment, progressive `0`-pixel lock, badge alignment, footnote clearance, and toy-example arithmetic accuracy.
2. Patch every reported issue in `build_deck.py`, rebuild, re-lint, re-render, and spot-check modified slides until 100% PASS.
- **Done when**: Every slide passes visual QA, `.pptx` and `.pdf` match the latest build and slide count, and file paths are reported to the user.
