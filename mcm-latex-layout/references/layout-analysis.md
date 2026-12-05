# 10 篇 O 奖论文的版面分析

样本：2026 — 2608346 (A)、2625185 (B)、2627711 (C)、2611034 (C)、2604153 (E)；2025 — 2519935 (D, 欧拉奖)、2500836 (A)、2501687 (B)、2500759 (C)、2504223 (F)。

## 共同骨架（10/10）

| 页 | 内容 | 观察 |
|---|---|---|
| 1 | Summary Sheet | mcmthesis 页头三栏（Problem Chosen / 年份 MCM/ICM Summary Sheet / Team Control Number）；标题 1–2 行居中；正文 5–7 段；Keywords 3–6 个 |
| 2 | Contents | 9/10 篇目录一页；2627711 两页（三级标题太多，不建议） |
| 3 | 1 Introduction | 1.1 Background（常配一张照片/地图/示意图）→ 1.2 Restatement → 1.3 Our Work（全宽框架图） |
| 4–5 | 2 Assumptions (& Justifications) + Notations | 假设 3–6 条，加粗 "Assumption k:" + "Justification:"；符号表三线表，2–3 列，10–20 行 |
| 5–6 | 3 Data Preprocessing | 流程图 + 示例表；给出处理条数 |
| 6–20 | 4–6 每个 Task 一节 | 节标题 "Task k: <模型名>" 或 "Model I: …"；子节：思路 → 建模 → 求解 → 结果 → 检验 |
| 20–22 | Sensitivity Analysis | 1–2 页，至少一张图 |
| 22–23 | Strengths and Weaknesses（+ Further Discussion） | 加粗短语开头的列表，或"优点—模型—缺点"卡片图 |
| 23 | Conclusion | 8/10 有独立结论；部分合并进 S&W |
| 23–24 | Memorandum / Letter | 题目要求时；1 页 |
| 24–25 | References | 5–16 条 |
| 26+ | Report on Use of AI（美赛） | 不计页 |

## 版式细节

- **文档类**：10/10 使用 mcmthesis 或其衍生（页眉 "Team # xxxx Page x of N"，2500836 等少数为 Word 仿制）。正文 12pt Times，单倍行距，段间距 0.5 行（mcmthesis 默认 `\parskip=.5\baselineskip`）。
- **页码口径**：2604153 目录页为 "Page 1 of 25"（mcmthesis 默认）；2519935 摘要页计为第 1 页、引言为 "Page 3 of 25"（自定义）。两种都被接受，关键是总数不超限。
- **标题**：左对齐阿拉伯数字，一级 Large bold，二级 large bold，三级 normal bold；标题前空白小（mcmthesis 原始设定 0pt，部分论文略增）。
- **列表**：大量使用，但都是"加粗关键词 + 冒号 + 一句话"的结构化列表，不是零碎短句。
- **表**：10/10 三线表；2519935 表头浅蓝底，2611034 青色表头 + 高亮行，2504223 斜纹浅橙底；数值列对齐，小数位一致。
- **图注**：`Figure k: …` 居中（短）或两端对齐（长），多数是名词短语；更好的做法是加一句结论（2608346 的图注写成"名词 + 结论句"）。
- **公式**：每页 0–4 个编号公式；分段函数用 `cases`；长公式下方用 `where` 引出符号解释或列表。
- **强调**：摘要中关键数字加粗；正文中模型名首次出现加粗；没有彩色正文。
- **留白**：几乎没有半页空白；图片大小随内容调整，避免浮动体堆积到章节末尾。

## 子问题之间的版面衔接

- 每个 Task 节开头一段 3–5 句的"本节做什么、为什么、用到前面哪一节的输出"。
- 2604153 每个 Problem 节都以 "Overall Solution Outline" 开头并配一张小流程图，读者每到一节都知道自己在哪。
- 2627711 用 "Model I / II / III / IV" 命名并在目录中体现递进（Reconstruction → Audit → Attribution → Design）。

## 页数预算（25 页上限）

| 部分 | 页数 |
|---|---|
| Summary + Contents | 2 |
| Introduction（含框架图） | 2–3 |
| Assumptions + Notation | 1–1.5 |
| Data preprocessing | 1–2 |
| Task 1 / 2 / 3 | 4–6 each |
| Sensitivity | 1–2 |
| Strengths & Weaknesses + Conclusion | 1–1.5 |
| Memo / Letter | 1 |
| References | 0.5–1 |
