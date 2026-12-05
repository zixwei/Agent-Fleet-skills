# 分节短语库

这些是可替换的句式骨架，不是要原样照抄的句子。`<…>` 处必须换成本题的具体内容和数字；一篇论文里同一句式不要用超过两次。

## 目录
1. Introduction（背景、重述、Our Work）
2. Assumptions & Notations
3. Data preprocessing
4. 模型构建
5. 求解与参数
6. 结果解读与图表引用
7. 验证与比较
8. 灵敏度分析
9. 优缺点与延伸
10. 结论
11. 备忘录 / 信件
12. 衔接各问的过渡句

## 1. Introduction

背景：
- `<System> underpins <outcome>, yet <difficulty> makes <task> hard to <measure/predict/control>.`
- `Two features make this problem challenging: <feature 1> and <feature 2>.`
- `Existing approaches either <limitation A> or <limitation B> [k].`

重述（用自己的话，按任务列，加粗标签）：
- `**Task 1: <label>.** Quantify <what> from <which data>.`
- `We restate the problem as three linked questions: …`

Our Work：
- `Figure 1 summarises our approach. Task 1 extracts <X>, which Task 2 uses to <Y>; Task 3 combines both to <Z>.`
- `Our work proceeds in three layers: <diagnosis>, <mechanism>, and <prescription>.`

## 2. Assumptions & Notations

- `**Assumption 2:** <statement>. *Justification:* <evidence/citation>. We relax this assumption in Section <k> and find that <effect>.`
- `To keep the model tractable while preserving <key mechanism>, we assume that …`
- `Table 1 lists the main symbols; symbols used only once are defined where they appear.`

## 3. Data preprocessing

- `The raw data contain <n> records from <m> <units>. We identify three issues: <issue 1> (<count>), <issue 2> (<count>), and <issue 3>.`
- `We treat a reading as an outlier when it deviates from the rolling median by more than <k> MAD; this removes <p>% of the samples.`
- `After alignment, the cross-correlation peak moves from <a> s to 0 s (Figure 3).`

## 4. 模型构建

- `The key idea is to <idea in plain words>. Formally, …`
- `We decompose <quantity> into <component A> and <component B>:` → 公式 → `where …`
- `This formulation has two advantages: it <property 1>, and it <property 2>.`
- `Unlike <baseline>, which <limitation>, our model <difference>.`
- `We choose <method> over <alternative> because <data size / interpretability / physics>.`

## 5. 求解与参数

- `We solve Eq. (k) with <algorithm>, which converges in <n> iterations (tolerance <ε>).`
- `The parameters are estimated from <data> by <method>; Table k reports the values and their 95% confidence intervals.`
- `We select <hyper-parameter> = <value> by <criterion> (Figure k): beyond this value, <metric> changes by less than <x>%.`

## 6. 结果解读与图表引用

结论作主语（首选）：
- `The travel time decreases monotonically with discharge (Figure 5), from <a> s at <Q1> to <b> s at <Q2>.`
- `Three regimes emerge (Figure 6): <regime 1>, <regime 2>, and <regime 3>.`

图表作主语（适度使用，变换动词）：
- `Figure 5 compares <A> with <B>.` / `Table 3 reports …` / `Panel (b) isolates …`

现象 → 机理 → 意义：
- `**Observation.** <what, with numbers>. **Mechanism.** <why, linked to the model>. **Insight.** <what it means for the question>.`
- `This pattern arises because <mechanism>. In practice, it means that <implication>.`

反直觉与命名：
- `Counter-intuitively, <finding>, because <mechanism>.`
- `We call this effect the "<Name>": <one-sentence definition>.`

措辞强度（从强到弱）：`demonstrates / shows` → `indicates / suggests` → `is consistent with / may reflect`。

## 7. 验证与比较

- `On the held-out <unit>, the model achieves <metric> = <value>, compared with <value> for <baseline> (Table k).`
- `Leave-one-<unit>-out validation yields a median R² of <v> (range <a>–<b>), so the fit does not rely on any single <unit>.`
- `Back-testing on <case> reproduces the observed <outcome>, which supports <claim>.`
- `The residuals show no remaining autocorrelation (Ljung–Box p = <v>).`

## 8. 灵敏度分析

- `We perturb each key parameter by ±10% and ±20% while holding the others fixed (Figure k).`
- `The ranking of <alternatives> remains unchanged in <x> of <y> scenarios; only <parameter> above <threshold> changes the top choice.`
- `<Metric> varies by less than <x>% across the tested range, so the conclusions of Section <k> are robust to <parameter>.`
- `The model is most sensitive to <parameter>; we therefore recommend measuring it directly before deployment.`

## 9. 优缺点与延伸

- `**Data-driven yet interpretable:** every component of the model corresponds to a physical quantity (Section k), and the fit holds R² > <v> on all held-out <units>.`
- `**Limited by <data gap>:** because <reason>, the model cannot <capability>. Collecting <data> would remove this limitation.`
- `The framework extends to <other setting> by replacing <component> with <component>.`

## 10. 结论

- `For Task 1, we find that <answer> (<number>).`
- 每问一段，第一句直接回答，第二句给证据，第三句给含义；不引入新结论。

## 11. 备忘录 / 信件

- `To: … / From: Team # … / Date: … / Subject: <action-oriented, ≤ 8 words>`
- `We recommend <action>. Our analysis indicates that it would <benefit, number> at <cost/risk>.`
- `Key findings: (1) <finding, number>; (2) …`
- `Recommendations: 1. **<Action>.** <why>, <expected effect>, <what it needs>.`
- `We would be glad to discuss implementation details.`（结尾简洁，不要过度客套）

## 12. 衔接各问的过渡句

- `Using the <components/estimates> obtained in Section <k>, we now <next task>.`
- `Section <k> established <A>; it did not, however, explain <B>. We address this gap below.`
- `With <quantity> reconstructed, we can ask the question that motivates the problem: <question>?`
- `Having diagnosed <problem>, we turn to prescription: <what we design>.`
