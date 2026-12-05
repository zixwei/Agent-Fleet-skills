---
name: mcm-latex-layout
description: 数学建模竞赛英文论文的 LaTeX 排版（O 奖版式）：基于 mcmthesis（美赛 MCM/ICM）与官方 apmcmthesis（APMCM 亚太赛）的可编译模板、O 奖风格叠加包 o-style.sty（Times 字体、与绘图共享的配色、三线表+表头底色、Assumption/Justification 环境、符号表、关键发现框、备忘录、AI 使用报告）、页数与摘要页控制、图表浮动体与交叉引用规范、提交前自动质检脚本（编译日志、中文字符、占位符、缺图、页数上限、PDF 元数据）。只要用户要把论文排进 LaTeX、改模板、调版面/页数、插图插表、修 LaTeX 报错、检查能否提交，或提到 mcmthesis、apmcmthesis、Overleaf、xelatex、"排版""超页""目录""摘要页"，就使用本技能。中文赛（国赛）中文排版不适用。
---

# 建模论文 LaTeX 排版（O 奖版式）

O 奖论文的版面高度一致：第 1 页 Summary Sheet、第 2 页目录、第 3 页起正文，页眉 `Team # … Page x of N`，Times 字体，三线表，图注在图下、表注在表上，图文交替，最后是参考文献、备忘录/信件、附录与 AI 报告。版面本身不加分，但**版面乱、超页、摘要溢出、残留 `??` 会直接减分甚至违规**。本技能提供可编译模板和一个把这些问题自动找出来的检查脚本。

## 文件

```
assets/template/
  main-mcm.tex          美赛入口（mcmthesis.cls，来自 2026 mcmthesis-demo）
  main-apmcm.tex        亚太赛入口（官方 apmcmthesis.cls + .cfg）
  o-style.sty           O 奖风格叠加层（两种文档类通用）
  sections/*.tex        按 O 奖结构切好的章节骨架（\TBD{} 为占位，交稿前必须清零）
  figures/              示例图（由 mcm-figure-style 生成）
  code/example.py       附录代码示例
scripts/check_paper.py  提交前质检
references/layout-analysis.md   10 篇 O 奖论文的版面与篇幅统计
references/latex-recipes.md      常用片段：子图、长表、公式、算法、TikZ 流程图、备忘录、AI 报告
references/troubleshooting.md    常见编译错误与修复
```

## 工作流

1. **复制模板**到论文目录（不要在 skill 目录里直接写论文）：
   `cp -R <skill>/assets/template paper/`。美赛用 `main-mcm.tex`，亚太赛用 `main-apmcm.tex`，删掉另一个入口及其 cls。
2. **填写元信息**：
   - MCM：`\mcmsetup{tcn=…, problem=…}`；**核对 `\headset` 年份**（2026 demo 的 cls 写死为 2027，比赛年份不同就改）。
   - APMCM：`\tihao{B}`、`\baominghao{apmcm26xxxxxx}`（与报名号完全一致）。页眉只能有队号和页码，不能出现学校或姓名。
3. **选配色**：`\usepackage[palette=steel]{o-style}`，与绘图技能的 `ms.use_style("steel")` 同名。表头底色 `\tabhead`、重点行 `\hlrow`、关键发现框都会跟着变。
4. **逐节写入** `sections/`（写作语言规范见 mcm-paper-writing）。图片放 `figures/`，用 PDF 矢量图；`\includegraphics[width=<frac>\textwidth]` 的 frac 与出图时一致。
5. **编译**：`latexmk -xelatex main-apmcm.tex`（或 XeLaTeX 连跑两遍）。Overleaf 上把 Compiler 设为 XeLaTeX。
6. **质检**：`python scripts/check_paper.py paper/main-apmcm.tex --profile apmcm --compile`，把所有 FAIL 清零、WARN 逐条判断。最后渲染 PDF 逐页目视（`pdftoppm -r 60 -png main.pdf p`）。

## 版式规则与理由

**页数**
- APMCM：正文 ≤25 页（摘要页、目录页之后起算），附录不限；字号 11 或 12；行距等其余版式无硬性规定。官方类默认行距 1.38，比 O 奖常见的单倍行距多占约 3 页——`o-style` 默认改为 1.15（`linespread=` 可调）。
- MCM/ICM：含 Summary Sheet 在内总页数 ≤25，AI 使用报告不计入。mcmthesis 的 "Page x of N" **不含摘要页**，所以 N ≤ 24 才安全。
- 篇幅分配参考（O 奖中位数）：引言+重述+Our Work 2–3 页，假设+符号 1–1.5 页，数据预处理 1–2 页，每个子问题 4–6 页，灵敏度 1–2 页，优缺点+结论 1–1.5 页，备忘录 1 页，参考文献 0.5–1 页。

**Summary Sheet（第 1 页）**
- 必须恰好一页。超出时先删形容词、合并预处理句、把方法名缩成缩写，最后才用 `\small`。检查脚本会在第 2 页不是 Contents 时报 FAIL。
- 标题写在摘要页顶部（`titleinsheet=true`），`titlepage=false` 避免重复标题页；APMCM 版把标题放进 `abstract` 环境开头。

**目录（第 2 页）**
- `tocdepth=2`，一页放下；`o-style` 已收紧 mcmthesis 的目录行距。章节标题短（≤8 个词），子问题节用"Task k: <模型名>"。

**标题层级**
- 最多三级（1 / 1.1 / 1.1.1）；三级以下用加粗段首词（`\textbf{Step 1: …}`）而不是 `\paragraph`。APMCM 官方类是居中罗马数字标题，`o-style` 默认改为 O 奖论文常见的左对齐阿拉伯数字（`apmcmheadings=false` 可恢复官方样式）。

**图**
- 图注在下、表注在上；`[htbp]` 为默认，`[H]` 只在图必须紧跟某句话时使用（过多 `[H]` 会造成大片空白）。
- 每个浮动体在正文中被 `\cref{…}` 引用，并在出现前后各有至少 2–3 句解释；不要连续放 3 个以上浮动体。
- 图注写成"名词短语 + 一句结论"：`Predicted vs. observed CO. The model stays within the 90\% band except near the stage switch.` 不要只写 `Result of Task 2`。
- 并排子图用 `subfigure`（各 0.48\textwidth），子标题在子图下方，`(a)(b)` 由 LaTeX 自动生成；全宽框架图放在 1.3 Our Work。
- 不允许截图（控制台、Excel、网页）。表格数据一律做成 LaTeX 表。

**表**
- 只用 booktabs 三条线（`\toprule \midrule \bottomrule`），不用竖线；表头可加 `\tabhead` 浅底色（O 奖 C/D 题论文常用），关键行 `\hlrow`；数字右对齐或按小数点对齐（`siunitx` 的 `S` 列），同一列同样的小数位。
- 符号表用 `notation` 环境，三列 Symbol / Description / Unit，按"观测量 / 决策变量 / 参数"用 `\notationgroup{}` 分组（2026 C 题 O 奖做法）。

**公式**
- 只给被引用的公式编号（其余用 `\[ \]` 或 `equation*`）；公式后紧跟 `where …` 解释所有新符号；句子不以符号开头；公式是句子的一部分，按需加逗号句号。
- 向量/矩阵统一用 `\mathbf{}` 或 `\bm{}` 之一；函数名正体（`\operatorname`、`\mathrm{d}` 用 `\dif`）；单位用 `\SI{3.2}{\volt}`。

**假设**
- `\begin{assumptions}\assume{陈述}{理由}\end{assumptions}`：每条假设紧跟 *Justification*，并在后文用到时点名（"By Assumption 2, …"）。这是 10 篇里 9 篇的共同格式。

**强调**
- 每个子问题最多一个 `keyfinding` 框；正文强调用粗体关键词，不用颜色字、不用下划线、不用斜体整句。

**备忘录 / 信件**
- 题目要求时才写；`memo*` 环境独占一页，To/From/Date/Subject + 执行摘要 + 带数字的发现 + 编号建议；不放公式。可以在右上放一张小图，但不要整页底图（影响阅读和打印）。

**参考文献与附录**
- APMCM 格式：`[J]` 期刊、`[M]` 书（含页码）、网络资源含访问日期；正文用 `[1]` 方括号引用。只列真实核对过的文献。
- 附录放核心代码（`\lstinputlisting`），完整代码进支撑材料；附录不计入 APMCM 页数。
- 美赛必须有 Report on Use of AI（`sections/ai-report.tex`），亚太赛 2026 规则未要求。

## 提交前清单

- [ ] `check_paper.py` 0 FAIL；WARN 已逐条确认
- [ ] 摘要页一页、目录一页、正文页数在上限内
- [ ] 全文与图中无中文字符（APMCM 违规即取消资格）
- [ ] 页眉只有队号与页码；PDF 元数据无姓名/学校（`o-style` 已清空 author/creator）
- [ ] 所有图为矢量或 ≥300 dpi，最小字号 ≥7 pt，配色全文一致
- [ ] 所有 `\ref` 已解析（无 `??`），所有图表在正文被引用
- [ ] 摘要、正文、结论、备忘录中的同一数字完全一致
- [ ] 文件命名符合规则（APMCM：`B<队号>.pdf`，支撑材料 `B<队号>fj.zip`）

## 常见坑（详见 references/troubleshooting.md）

- `assumption` 已被 apmcmthesis.cfg 定义为定理环境 → 本模板命令叫 `\assume`。
- apmcmthesis 在 `\begin{document}` 时才加载 cfg，会覆盖图注样式 → `o-style` 已在 `\AtBeginDocument` 中重设。
- `tabularx` 不能包在自定义环境里；`bm` 与 `unicode-math` 冲突 → 本模板用 newtxmath + fontspec。
- Overleaf 上 `latexmk` 默认 pdfLaTeX：apmcmthesis 在 pdfLaTeX 下也能编译（走 CJK 分支），但字体与 XeLaTeX 略有不同，提交前以最终编译器为准。
