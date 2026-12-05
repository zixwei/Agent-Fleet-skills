# Summary Sheet 配方

## 实测数据（10 篇 O 奖）

| 论文 | 摘要词数 | 段落结构 |
|---|---|---|
| 2500759 (2025 C) | 340 | 钩子 → First/Subsequently/Finally 各问 → 建议 |
| 2519935 (2025 D 欧拉奖) | 374 | 钩子 → 预处理（带数量）→ **For task 1/2/3** → 稳健性 + 价值 |
| 2604153 (2026 E) | 399 | 钩子（框架一句话）→ For … (Problem k) × 4 → 敏感性 + 信件 |
| 2501687 (2025 B) | 402 | 钩子 → For Problem k × 3 → 亮点 |
| 2608346 (2026 A) | 408 | 钩子 → **For Task k:** × 4，命名机制 "Functional Depletion" |
| 2611034 (2026 C) | 439 | 钩子 → 预处理 → 每问一段 → 推荐方案 |
| 2627711 (2026 C) | 454 | 钩子 → 预处理（带周数分类）→ **Task k: 标签.** × 4 → 敏感性 |
| 2504223 (2025 F) | 518 | 钩子 → For Task k × 3 → 敏感性 |
| 2625185 (2026 B) | 520 | 钩子 → **For Problem k** × 4 → 敏感性 → 信件 |
| 2500836 (2025 A) | 590 | 钩子 → Model Preparation → 各问 → 敏感性 |

→ 目标 **380–520 词**，一页内；每问一段，段首加粗；关键数字加粗（每段 1–3 个）；模型名加粗。

## 逐段模板

**标题**：`<Hook>: <Method-revealing subtitle>`
- 问句：*Uncovering Hidden Votes: Is the Winner Always the Best Dancer?*（2627711）
- 对仗/比喻：*Taming the Summer, Courting the Winter: An Adaptive Symphony for Passive Design*（2604153）
- 命名框架：*Functional Depletion: A Thermal-Electric-Power Framework for Battery Optimization*（2608346）
- 直述：*Navigating Baltimore's Growth: A Multi-Layer Network Approach to Urban Transportation Optimization*（2519935）
避免：只有方法名（"Based on PCA and LSTM"）、过长（>18 词）、含符号。

**P1 钩子（2–4 句，60–90 词）**
1. 背景 + 张力：`<Phenomenon> <matters because …>, yet <what makes it hard>.`
2. 我们做了什么：`We develop the **<Named Framework>**, which <links A, B and C / reconstructs … / closes the loop from … to …>.`
可选第 3 句：总体发现的一句话预告。

**P2 数据（可选，1–2 句）**：`Before modelling, we <clean/align/classify> the data: <count> …, <count> …`。数量让评委相信你真的处理了数据（欧拉奖：补全 354,420 个缺失路名，删除 9,953 条异常）。

**P3… 每问一段（60–100 词）**
```
**Task k: <3-5 word label>.** We <build/formulate/construct> a **<Model Name>** that <key mechanism in plain words>.
<How it is solved or validated, one clause>. The model <achieves/reveals/predicts> **<number + unit/metric>**
<comparison or context>. <Insight: counter-intuitive finding, named mechanism, or actionable implication>.
```
- 每段必须有至少一个数字，且该数字在正文结果节中原样出现。
- 洞见句是 O 奖与 M 奖的分水岭：如 "Counterintuitively, thermal throttling … may prolong discharge."（2608346），或给机制起名字并解释。

**收尾段（2–3 句）**：`Sensitivity analysis shows that <conclusion> under ±<x>% perturbation of <parameters>; <the one sensitive parameter>.` + `Finally, we <recommend …/ summarise our findings in a memo to …>.`

**Keywords**：4–6 个，具体方法名 + 领域词（`Advection Model; Travel Time; Leave-One-Station-Out Validation; Early Warning`）。

## 自检

- [ ] 每一问都有一段，并且顺序与题目一致
- [ ] 每段有方法名 + 至少一个数字 + 一句意义
- [ ] 数字与正文完全一致（小数位、单位）
- [ ] 没有公式（最多一两个简单符号如 R²、r=3）、没有图表、没有参考文献编号
- [ ] 没有"In this paper, we will …""Our model is very good"等空话
- [ ] 380–520 词，恰好一页
- [ ] 读完只看摘要，评委能复述：问题是什么、用了什么、得到了什么、可信吗、建议是什么
