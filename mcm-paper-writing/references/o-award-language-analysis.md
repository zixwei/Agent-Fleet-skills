# O 奖论文语言、结构与逻辑分析

## 样本与方法

| 编号 | 年份/题 | 题目（简） | 备注 |
|---|---|---|---|
| 2519935 | 2025 D | Navigating Baltimore's Growth: multi-layer network | **欧拉奖**（O 奖冠名）；pdfTeX + mcmthesis，有文字层 |
| 2500836 | 2025 A | Stairs: The Glory of the Ordinary | 图像处理 + PSO + Navier–Stokes |
| 2501687 | 2025 B | Economy, Ecology, and Social Welfare: sustainable tourism | CVM + 多目标规划 + PSO |
| 2500759 | 2025 C | Olympic Multi-dimensional Predictive Integrator | PCA-LSTM-XGBoost-Bootstrap、SHAP、DID |
| 2504223 | 2025 F | Changing rules on the virtual battlefield | VBGMM、多期 DID、Cox、SEM |
| 2608346 | 2026 A | Functional Depletion: thermal-electric-power battery framework | 二阶 Thevenin + Arrhenius + 功耗分解 |
| 2625185 | 2026 B | Moon Colony Blueprint: Transport and Survival | 能量/成本模型 + 可靠性 + 水资源 |
| 2627711 | 2026 C | Uncovering Hidden Votes | 约束满足反演 + 反事实审计 + LMM/Cox + 反馈控制 |
| 2611034 | 2026 C | Balancing Fairness and Excitement: E-FIRE | 最大熵反演 + 混合效应 + 新规则设计 |
| 2604153 | 2026 E | Taming the Summer, Courting the Winter | 可微光线追踪 + Voronoi + RC 热网络 |

除 2519935 外，COMAP 发布版为光栅图像；本分析用 macOS Vision OCR 提取文本（约 7.8 万词），并逐页目视缩略图。统计数字是近似值（OCR 会丢公式、误识少量字符）。

## 1. 语料统计

- 句长：中位 23 词，均值 27，90 分位 51（含长列举句）。→ 目标：多数句 15–30 词，超过 35 词需要理由。
- 人称：`we` 约每万词 75 次，`our` 22 次，`this paper` 2 次。→ 用 we。
- 被动（be + -ed）约每万词 48 次：被动并不少见，主要出现在数据处理与方法描述；结论句多用主动。
- 衔接词（每万词）：therefore 6.6、however 4.0、additionally 3.4、thus 3.4、furthermore 2.7、in contrast 2.2、specifically 1.9、consequently 1.7、moreover 0.9。→ 因果与转折为主，递进词不宜堆叠。
- 证据词：significant(ly) 13.7、p 值 5.5、95% CI / confidence interval 4.3、R²/RMSE 2.9 —— "significant" 基本伴随检验出现。
- "Justification" 4.3/万词：几乎每篇都有成段的假设理由。
- 几乎不用：obviously（0）、plays an important role（0）、it is worth noting（0.1）、novel（0.1）。
- 图引用：as shown in 2.0、figure k shows/illustrates 1.0、as illustrated in 0.4 —— 引用句式并不密集，更多是把结论写成主语再括注图号。

## 2. 全文结构（10/10 一致）

Summary → Contents → Introduction（Background / Restatement / [Literature] / Our Work）→ Assumptions (& Justifications) → Notations → Data Preprocessing → Task/Model 节 × k → Sensitivity → Strengths & Weaknesses (+ Further Discussion) → Conclusion → References → Memo/Letter → Report on Use of AI。

细节差异：
- 2608346（A 题）有 1.3 Literature Review，按"电化学模型 / 数据驱动 / 等效电路"三类各一句话评述，再说明选择等效电路的理由——机理类题目值得学。
- 2604153 每个 Problem 节先写 "Overall Solution Outline"。
- 2627711 问题重述写成 "Layer 1 / 2 / 3"，模型命名 Model I–IV，章节标题带动作（Reconstruction, Forensic Audit, Attribution, Design）。
- 2625185 的第 9 节 "Model Extension" 主动提出题目未要求的优化（货物释放高度），属于加分的"超出题目一步"。

## 3. 各问之间的逻辑

| 论文 | 逻辑类型 | 链条 |
|---|---|---|
| 2627711 | 流水线 + 分层 | 重建隐藏投票 → 用重建票做反事实审计 → 归因（谁受益）→ 设计新机制并回测 |
| 2611034 | 流水线 | 最大熵反演票数 → 比较两种计分法 → 混合效应找影响因素 → 新规则（公平+刺激两个指标） |
| 2604153 | 扩展→泛化 | 热带遮阳 → 寒带蓄热（加变量）→ 气候映射规则 → 新建筑一体化 → 信件 |
| 2519935 | 诊断→处方 | 坍塌影响评估 → 公交三层网络 + 新线路 → 新地铁 + 量化收益 → 备忘录 |
| 2608346 | 机理→预测→分析→建议 | 连续时间模型 → TTE 预测 + 命名机制 → 灵敏度/结构检验 → 使用与系统级建议 |
| 2625185 | 基准→扰动→资源→环境 | 运输成本与时间 → 故障情形 → 水资源保障 → 环境影响与演化 → 信件 |
| 2500759 | 预测→因果→洞见 | 奖牌预测（带区间）→ "名帅效应" DID → 新洞见 → 备忘录 |
| 2504223 | 描述→评估→关联 | 风险聚类与多层回归 → 政策 DID + Cox → 人口学 SEM |

共同做法：(1) 框架图上用箭头把各问连起来；(2) 每节首段回指上一节的产出；(3) 后一问往往引入新信息/新约束，结果按预期方向变化，并在文中解释"为什么变化"；(4) 结论与备忘录按问题顺序逐一回答。

## 4. 语言手法（可迁移）

1. **给发现命名并贯穿全文**：Functional Depletion、Temperature Cliff、Anti-Collapse Scheduler（2608346）；Logos vs Pathos、Adaptive Meritocracy System、Elite Circuit Breaker（2627711）；E-FIRE、Judge Gap Edge System（2611034）。名字在摘要、结果、结论、备忘录中重复出现，评委更容易记住。命名要有解释，且不超过 3–4 个。
2. **带标签的段首词**：`Step 1: Observation – … Step 2: Mechanism – … Step 3: Insight`（2608346）；`Audit Result: … Quantitative Evidence: … Systemic Feature: …`（2627711）；`Strategy 1 (Post-Repair Catch-up) …`（2625185）。让结果段像证据链。
3. **数字 + 不确定性**：`HR = 0.61 (95% CI: 0.54, 0.69), p < 0.001`；`RMSE ≈ 0.022 V and R² exceeding 0.98`。每个主结论都带误差或检验。
4. **反直觉句**：2608346 摘要指出高负载下的热降频反而可能延长放电时间。一句反直觉但有机理解释的结论，比十句"结果符合预期"更有分量。
5. **案例回测**：2627711 用具体赛季的争议案例检验审计模型和新机制（"intercepting the Season 27 anomaly in Week 8"）；2611034 同样用 Bobby Bones 案例。把模型放回真实事件中验证，说服力很强。
6. **Assumption + Justification**：9/10 篇。理由引用文献、数据或物理量级（如 Bi ≪ 1 支持集总热模型）。
7. **区间与阶段命名**：2625185 把时间轴分为三个区域并给名字；2519935 把网络分为 core / bridge / outer 三层。
8. **决策语言**：建议给出条件与阈值（"when ρ < 0, raise the judges' weight to 85%"；"maintain a 40% buffer for aged batteries"），而不是"应当加强管理"。

## 5. 欧拉奖论文 2519935 的特点

- 摘要 374 词：钩子 3 句（坍塌事件 → 交通优化重回视野 → 本文的多层网络模型）；预处理一段带具体条数；三个 "For task k" 段各有加粗关键数字（+14%、−25%、18.3%、82.9%、65 minutes、2.31 times）；收尾一句稳健性 + 一句价值。
- 语言朴素，句子中等长度，几乎没有华丽辞藻；胜在**每一段都有具体数字**、**图多且统一**（25 张，紫-桃-蓝配色贯穿），以及**利益相关者视角**（commuters / non-commuters / tourists / college students 分别讨论）。
- 框架图三条色带：Problems to Address → Foundations → Task 1/2/3 → Sensitivity & Safety。
- 结果段常用 "We further visualize … in the figure below. … It can be observed that … This suggests that …"——观察 → 推断。
- 优缺点用三列卡片图（Strengths | Model | Weaknesses），备忘录配一张地铁照片。
- 也有瑕疵：图注是名词短语（"Figure 2: The Framwork"，还有拼写错误）、个别图字太小。说明 O 奖并不要求完美，但**内容、证据和一致性必须到位**。

## 6. 对 APMCM 的启示

APMCM 评审标准与美赛同源（假设合理、建模有效、检验与灵敏度、优缺点、摘要完整）。差异只在格式：全文英文且不得出现任何中文字符；正文 ≤25 页、附录不限；参考文献 [J]/[M] 格式；无 AI 报告要求。语言与结构标准直接沿用本文件。
