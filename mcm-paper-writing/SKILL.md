---
name: mcm-paper-writing
description: 数学建模竞赛英文论文（MCM/ICM 美赛、APMCM 亚太赛等）的 O 奖级写作：全文结构与各问之间的逻辑链、Summary Sheet 配方、标题写法、假设+理由、结果段落"现象→机理→意义"、图表引用与图注、优缺点、备忘录/信件、灵敏度分析叙述；英文语言规范（第一人称复数、时态、主动语态、简单句、过渡词、数学表达习惯）、措辞与证据强度匹配、中式英语与 AI 腔清理；附带可运行的英文检查脚本。只要用户要写或改建模论文的任何英文段落（摘要、引言、假设、模型、结果、结论、备忘录）、把中文初稿翻成英文、润色、检查语法和用词、压缩字数、或问"这段怎么写更像 O 奖"，就使用本技能，即使用户只贴了一小段。不用于中文论文写作或普通英文邮件。
---

# 建模论文英文写作（O 奖标准）

评审第一轮主要看 Summary Sheet 是否完整、是否回答了所有问题、是否有足够数学内容和检验；终评才细读模型。MCM_Training 讲义的结论很直接：思路清晰、结构合理、语言流畅的论文，即使模型不是最好，也常比模型更好但写作差的论文得分高。所以写作的目标是**让评委在最短时间内确认：每一问都被回答了，答案有数字、有依据、经过检验**。

## 先读什么（按需）

- 全文结构、各问逻辑、O 奖语言手法的完整分析：`references/o-award-language-analysis.md`
- Summary Sheet 配方、标题模式、逐句模板：`references/summary-recipe.md`
- 分节短语库（引言、假设、模型、结果、灵敏度、优缺点、备忘录）：`references/phrase-bank.md`
- 句子级规范、中式英语、AI 腔、措辞强度对照：`references/style-fixes.md`
- 自动检查：`python scripts/lint_english.py <file.tex|.md|.txt>`

## 三条底线

1. **只写有出处的内容。** 每个数字、每个结论都必须能指向结果表/代码输出/图；没有出处就不写，或标注待补。不编造数据、参考文献、实验、引用。宁可弱一点的结论有证据，也不要强结论没证据。
2. **措辞强度 = 证据强度。** 多次检验支撑 → shows/demonstrates；单次检验 → indicates/suggests；外推 → may/is consistent with。"significant" 只在有检验（p 值、置信区间）时用；"optimal" 只在有最优性证明或精确求解时用；相关不写成因果。
3. **全文一致。** 摘要、正文、结论、备忘录里同一个数字必须一字不差（同样的小数位）；同一概念同一术语、同一符号。

## 工作流

1. **建立"论点—证据"清单**（claim map）：每个子问题列出 1–3 个要传达的结论，每个结论配：数字、来源文件、对应图/表、检验方式、局限。缺证据的结论先删。
2. **定全文骨架与各问逻辑**（见下节）。写出每节的一句话主旨，先和队友对齐再展开。
3. **按"中间→两头"的顺序写**：模型与结果（Task 节）→ 灵敏度与优缺点 → 引言/假设/数据 → 结论 → 备忘录 → **Summary 最后写**（从正文复制数字，避免不一致）。
4. **段落写法**：每段一个主题句开头；结果段用"现象（数字）→ 机理/原因 → 对问题的意义"；图表段先引出再解读，解读至少 2–3 句。
5. **语言打磨**：按 `references/style-fixes.md` 逐条过；运行 `lint_english.py`，逐条判断而不是机械替换。
6. **一致性核对**：摘要/结论/备忘录中的数字与结果文件逐个对照；所有假设在后文被点名使用；所有图表被引用。
7. 交给排版（mcm-latex-layout）后，再读一遍编译出来的 PDF——很多错误只有在版面里才看得出来。

## 全文骨架（10/10 篇 O 奖共同结构）

Summary Sheet → Contents → **1 Introduction**（Background / Restatement / Our Work + 框架图）→ **2 Assumptions & Justifications + Notations** → **3 Data Preprocessing** → **4–6 每问一节**（"Task k: <模型名>"）→ **Sensitivity Analysis** → **Strengths & Weaknesses (+ Further Discussion)** → **Conclusion** → References → **Memo/Letter**（题目要求时）→ Appendix →（美赛）Report on Use of AI。

## 各问之间的逻辑（O 奖论文最容易被忽视的加分点）

评委会看"这是一个整体解决方案，还是三道独立习题"。O 奖论文用以下四种方式之一把各问串起来，并在 1.3 Our Work 的框架图和每个 Task 节的首段明确说出来：

1. **流水线（pipeline）**：前一问的输出是后一问的输入。2026 C 题 O 奖：重建隐藏投票 → 用重建结果做反事实审计 → 归因分析 → 设计新机制。写法：每个 Task 节首句点明"Using the X reconstructed in Section 4, we …"。
2. **分层递进（layered investigation）**：同一对象由浅入深。2026 C 题另一篇把问题重述成 "Layer 1 / 2 / 3"，2627711 用 Model I–IV 命名。
3. **扩展与泛化（extend → generalize）**：先在基准场景建模，再加变量/换场景，最后给出泛化规则。2026 E 题 O 奖：热带改造 → 寒带加热（扩展决策变量）→ 多气候泛化（映射规则）→ 新建筑 → 给校方的信。
4. **诊断 → 处方（diagnose → prescribe）**：先评估影响，再优化方案，最后验证方案收益。2025 D 题欧拉奖：评估大桥坍塌影响 → 设计公交线路 → 新建地铁并量化收益。

无论哪种，都要：(a) 在 Our Work 用 2–3 句说明依赖关系；(b) 框架图用箭头体现；(c) 每个 Task 节首段回指前文；(d) 结论按问题逐一回答；(e) 灵敏度分析覆盖每一问的关键参数，而不是只做一个模型。

## 每个 Task 节的内部结构

1. **开场段（3–5 句）**：这一问要什么 → 朴素做法为什么不够 → 我们怎么做（模型名）→ 用到前面哪一节的结果。
2. **Model Construction**：先用文字讲思想，再给公式，公式后立刻 `where …` 定义每个新符号；说明参数从哪来（数据估计/文献/标定）。
3. **Model Solution**：算法步骤（可用 Step 1/2/3 或算法框）、求解器、关键超参数及选择依据。
4. **Results**：图/表 + 解读段。O 奖常用"带标签的段首词"组织结果：`Observation:` → `Mechanism:` → `Insight:`（2026 A 题），或 `Audit result:` / `Quantitative evidence:` / `Systemic feature:`（2026 C 题）。给发现起名字（如 "Temperature Cliff"、"Functional Depletion"），定义一次、全文复用、写进摘要。
5. **Validation**：留出法/交叉验证/与基线比较/物理一致性/案例回测，给数字。
6. 可选一个 `keyfinding` 框：这一问最值得评委记住的一句话。

## 假设怎么写

只写会改变模型的假设（3–6 条）。格式：**Assumption k: 陈述。** *Justification:* 为什么合理（数据证据/文献/物理常识）+ 不成立时的影响或在哪里检验（"relaxed in Section 7"）。后文用到时点名："Under Assumption 2, the travel time depends only on …"。删掉"Assume the data are accurate"这类不影响模型的空话——如果担心数据质量，就写清你怎么检查和处理了它。

## 结果段与图表引用

- 引用句式要变化，不要每段都以 "As shown in Figure k" 开头（O 奖语料中该短语每万词仅 2 次）。更好的做法是让结论当主语：`The travel time shrinks as discharge increases (Figure 5), …`。
- 每张图后至少 2–3 句：看什么 → 看到了什么（带数字）→ 为什么 → 意味着什么。
- 图注 = 名词短语 + 一句结论：`Figure 5: Estimated travel time versus river discharge. The travel time falls approximately as 1/Q.`
- 表格出现前用一句话说明比较维度和"越大/越小越好"。

## 语言规范（来自 MCM_Training + O 奖语料统计）

- **人称**：用 we（O 奖语料中 "we" 作主语约每万词 75 次，"this paper" 仅 2 次）；不用 I，不用 "the authors"。
- **时态**：描述模型、公式、结论、图表内容用一般现在时；描述已完成的数据处理、实验步骤可用一般过去时；引用他人工作用过去时，定理与事实用现在时。同一段内不要无故切换。
- **语态**：优先主动语态（"We estimate the travel time by …"），被动语态用于强调对象而非执行者的方法描述。
- **句子**：一句一个意思；O 奖句长中位数 23 词，超过 35 词就考虑拆分；不要写祈使句。
- **用词**：动词优于名词化（investigate 而非 conduct an investigation into）；简单词优于复杂词（because 而非 due to the fact that；use 而非 utilize）；不用缩写形式（cannot 而非 can't）。
- **过渡**：用 However / Therefore / In contrast / Consequently / Specifically 表明句间关系；"on the other hand" 只在前面有 "on the one hand" 时用；避免连续三句同样的开头。
- **数学表达**：不以符号开头一句（"The function f is …"）；只出现一次的符号不必引入；每个符号只有一个含义；提到已定义的量时带上名称（"the matrix A"）；两个式子之间用文字隔开；if 与 then 成对；量词写清（for every / for some）；≤10 且作形容词的数字用单词（three models），带单位的数字用阿拉伯数字（5 s）；assume / suppose 后加 that。

## Summary Sheet（详见 references/summary-recipe.md）

O 奖摘要 340–590 词（中位约 430），严格一页：
1. **钩子段（2–4 句）**：背景 → 难点 → 我们构建的框架（起名字、加粗）。
2. **数据段（可选，1–2 句）**：预处理做了什么，带数量。
3. **每问一段**：`**Task k: 短标签.**` + 加粗的模型名 + 加粗的关键数字 + 一句洞见（最好是反直觉或可执行的）。
4. **收尾段**：灵敏度/稳健性结论（带数字）+ 建议或交付物（信件/备忘录）。
5. **Keywords**：4–6 个，具体到方法名。
标题用"主标题：副标题"——主标题抓眼球（比喻、问题、反差），副标题点明方法。

## 优缺点、结论、备忘录

- **Strengths**：3–5 条，每条"加粗标签: 具体证据"（"holds R² > 0.85 on all twelve held-out stations"），不写"comprehensive and robust"这种无证据形容。
- **Weaknesses**：2–3 条，每条连到某条假设或数据缺口，并给出改进方向。
- **Conclusion**：每问一段，直接回答问题并给出主数字；不引入新结论。
- **Memo/Letter**：读者是非技术决策者。To/From/Date/Subject；首段两句给出建议与收益；"Key findings"带数字；"Recommendations"编号、可执行、含成本/风险；不放公式；一页。

## 中译英

不要逐句直译，先抓意思再用英文结构重写：中文长句拆成两到三个英文短句；"本文"→ We；"显然/众所周知"删掉或给出理由；"一定的/较好的效果"必须量化；"对……进行了分析"→ 直接用动词 analyse。详见 `references/style-fixes.md`。

## 交付

修改他人文本时：给出修改后的段落 + 简短的修改说明（改了什么、为什么），对被弱化的结论和需要作者补证据的地方单独列出，不要静默删除作者的论点。
