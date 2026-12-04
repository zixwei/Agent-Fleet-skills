# CS Thesis Skill (`cs-thesis-skill`)

> 📄 中文版说明: [README.md](README.md)

A modular, multi-platform Agent Skill repository designed specifically for **Computer Science Master's and PhD theses** (计算机相关专业硕士/博士毕业论文).

Instead of generic prose polishing, `cs-thesis-skill` focuses on the highest-leverage structural bottlenecks in CS graduate theses: synthesizing disparate papers into a coherent storyline, defending titles against blind-review terminology traps, enforcing symmetric 3-level chapter outlines, and generating **natively editable** overview figures (`.pptx` and `.drawio`).

## Current Skills (v0.4.0)

| Skill | Path | Purpose |
|---|---|---|
| `using-cs-thesis` | `skills/using-cs-thesis/` | Entry router, stage detection, and anti-shortcut quality gates |
| `thesis-brainstorming` | `skills/thesis-brainstorming/` | Inventory 2–4 works, build an assumption-relaxation progression ladder, construct first-principles method necessity proofs, and distill key scientific problems |
| `thesis-title` | `skills/thesis-title/` | Concise Chinese/English title formulation (≤20–23 Chinese chars), single-core unification, big-field/small-field terminology hazard audit, and parallel chapter-binding verification |
| `thesis-outline` | `skills/thesis-outline/` | Adaptive Master's (5–6 ch.) / PhD (6–7 ch.) pure 3-level TOC templates, symmetric mirroring checks, design rationale documentation, and LaTeX sync |
| `thesis-overview-figure` | `skills/thesis-overview-figure/` | Editable-first academic master overview figure workflow with `scripts/generate_thesis_overview.py` outputting both native `.pptx` and `.drawio` vector files |
| `thesis-chapter-problem-figure` | `skills/thesis-chapter-problem-figure/` | Per-chapter `X.1` key-problem figure workflow: picture+phrase minimalism, faithful Chinese localization of source paper figures, dual editable outputs (main `.pptx` + `mid_results.pptx`), matte deep-navy box restyling, and `--only-slide` safe updates |
| `thesis-chapter-method-figure` | `skills/thesis-chapter-method-figure/` | Per-chapter `X.2` core method architecture diagram workflow: three-track construction, unified serif academic typography (`Songti SC` + `Times New Roman`), pictorial-first contribution layout, 600 DPI STIX LaTeX rendering, strict ECMA-376 `<a:rPr>` ordering, atomic CRC-safe saving, and lossless multi-slide merge (`scripts/method_pptx_toolkit.py`) |
| `thesis-related-work` | `skills/thesis-related-work/` | Chapter 2 Related Work drafting & Chapter 1 paired pure-keyword `✓/✗` task–method tables, formal impersonal doctoral prose with gentle 1–2 sentence limitations per subsection, live multi-API citation verification (`scripts/verify_bib_references.py` via DBLP/arXiv/OpenAlex), and compile-after-every-edit PDF/Overleaf QA |

## Quick Start

```bash
git clone https://github.com/SiweiPro/cs-thesis-skill.git ~/.agents/repos/cs-thesis-skill

# Generate sample PhD (4-work) editable overview diagram
pip install python-pptx
python3 ~/.agents/repos/cs-thesis-skill/scripts/generate_thesis_overview.py \
  --config ~/.agents/repos/cs-thesis-skill/templates/example-phd-4works.json \
  --pptx out/phd-overview.pptx \
  --drawio out/phd-overview.drawio

# Run repository integrity check
python3 ~/.agents/repos/cs-thesis-skill/scripts/check_skill_integrity.py
```

## Generated Overview Diagram Examples (100% Native Editable `.pptx` / `.drawio`)

![PhD 4-work overview example](img/example-phd-overview.png)

![Master 3-work overview example](img/example-master-overview.png)

## Generated Per-Chapter Key-Problem Figure Examples (v0.2.0)

![Chapter key-problem 2x3 matrix example](img/example-chapter-problem-2x3.png)

![Chapter key-problem 3-column flow example](img/example-chapter-problem-3col.png)

## Generated Per-Chapter Method Architecture Figure Example (v0.3.0)

![Chapter method architecture example](img/example-chapter-method.png)

## Roadmap

Built iteratively alongside active CS PhD thesis writing. Planned next modules include evidence-driven Introduction & Related Work writing, method/experiment chapter drafting, de-AI academic polishing, and blind-review Q&A simulation.

## Acknowledgements

Architecture and multi-platform skill conventions are inspired by [Norman-bury/research-writing-skill](https://github.com/Norman-bury/research-writing-skill).

## License

[MIT](LICENSE)
