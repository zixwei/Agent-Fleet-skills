# 100% 真实参考文献核验、GB/T 7714 避坑与编译质检指南

## 一、为什么“仅检查 BibTeX 语法”远远不够？

即使引用直接复制自作者已发表的小论文 `.bib` 文件，在学位论文盲审层面仍常隐藏以下 6 类致命问题：
1. **预印本未升级**：原小论文投稿时引用的 `arXiv preprint` 在一两年后已正式发表于 `Nature`、`TPAMI`、`TKDE`、`NeurIPS`、`ICLR`、`ICML`、`KDD`、`WWW`、`AAAI`、`CIKM`、`COLM` 等顶会顶刊，继续挂旧 arXiv 既显得文献追踪滞后，又可能年份失准；
2. **正式录用后标题变更**：不少论文在录用 camera-ready 阶段会修改主标题（或增补方法简称前缀），直接抄旧 arXiv 标题会与官方论文集不一致；
3. **条目类型错误（`@article` 误标会议论文）**：许多网上导出的 BibTeX 把 ICLR/NeurIPS/WWW 论文写成 `@article` + `journal={...}`，在中文高校国标 `gbt7714-numerical.bst` 下会被错标为期刊 `[J]` 而非会议 `[C]`；
4. **年份与引用键错位**：例如 `pan2025xxx` 里却写着 `year={2024}`（arXiv 提交年 vs 会议正式年）；
5. **作者过度截断**：只有 7～14 位作者的论文被懒省事写成 `First Author and others`；
6. **低质/虚假文献混入**：旧 `.bib` 中偶有边缘低影响力期刊，或模型凭记忆补写时产生不存在的论文/错配 arXiv ID。

---

## 二、四源交叉核验标准流程

使用本仓库配套脚本 `scripts/verify_bib_references.py`，对 `main.bib` 中的**全部条目**并行接入四个权威数据源交叉核验：

```bash
python3 scripts/verify_bib_references.py \
  --bib main.bib \
  --tex chapters/02-related-work.tex \
  --out bib_audit.json
```

核验维度包括：
1. **DBLP API**：校验计算机顶会顶刊正式出处、年份、卷期页码与标准作者列表；
2. **arXiv API**：核对 `arXiv:XXXX.XXXXX` 编号对应的真实标题、完整作者列表，并读取 `<arxiv:journal_ref>` 与 `<arxiv:comment>` 捕获已录用会议通知（如 `Accepted to NeurIPS 2025`、`ICML 2025 Spotlight`、`Nature volume ...`）；
3. **OpenAlex API**：补充校验非 DBLP 覆盖的跨学科期刊与近期录用信息；
4. **GitHub / 网页查证**：对开源系统 `@misc` 条目确认仓库 URL 真实可访问、创建时间与作者组织无误。

> **零幻觉硬规则**：任何未在上述至少一个权威来源中查证匹配的文献，**严禁写入 `main.bib`**。

---

## 三、中文高校 GB/T 7714 (`gbt7714-numerical.bst`) 排版避坑清单

1. **保护英文专有名词与缩写大小写**：GB/T 7714 样式默认将英文标题转为句首大写（Sentence Case），必须用花括号保护专有缩写与算法名（如 `{LLM}`、`{RL}`、`{LSTM}`、`{AI}`、`{OpenHands}`、`{GRPO}`），否则会渲染成 `llm`、`lstm`、`ai`、`Openhands`！
2. **正确区分 `@inproceedings` 与 `@article`**：会议论文必须用 `@inproceedings` + `booktitle={...}`（渲染 `[C]`），期刊论文用 `@article` + `journal={...}`（渲染 `[J]`），arXiv 预印本用 `@article` + `journal={arXiv preprint arXiv:XXXX.XXXXX}`（渲染 `[A]`），开源代码仓用 `@misc` + `howpublished={\url{...}}`（渲染 `[EB/OL]`）。
3. **引用键年份一致性**：引用键中的年份应与 `year={...}` 完全一致（如升级为 2026 正式出版时同步更新键名及正文 `\cite{...}`）。
4. **清除冗余未转义特殊字符**：正文与 `title`/`booktitle` 中的 `&`、`%`、`_`（URL 字段除外）必须正确转义。

---

## 四、每改必编译与视觉质检闭环

1. **优先检测本地 TeX 引擎**：在 macOS 上除标准 `/Library/TeX/texbin/xelatex` 外，注意检查 `/opt/homebrew/bin/tectonic`（内置 XeTeX + BibTeX 多轮自动编译，单命令 `tectonic -X compile main.tex` 即可完成全套编译）。
2. **核查编译日志 3 项指标**：
   - `0` 编译 Error；
   - BibTeX `.blg` 日志 `0` Warning（无缺失字段、无未定义引用）；
   - 定点检查修改章节是否存在 `Overfull \hbox` 或表格内 `Underfull \hbox (badness 10000)`。
3. **PDF 抽页渲染肉眼终检**：可用 Ghostscript（`gs -sDEVICE=png16m -r150 -dFirstPage=N -dLastPage=N ...`）或 `pdftoppm` 渲染改动页（第 1 章双表页、第 2 章首页、小结表页、参考文献首末页），确认无表头单字折行、无旋转标签偏心、无缩写变小写。
4. **Overleaf 同步检查**：上传覆盖修改后的 `.tex`/`.bib` 后，务必确认 Overleaf 编译器为 **XeLaTeX** 并点击 **Recompile** 验证 **0 errors**。
