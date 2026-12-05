# 句子级规范与常见问题

## 目录
1. MCM_Training 讲义规则（坏例 → 好例）
2. 数学表达
3. 中式英语对照
4. AI 腔与空话
5. 措辞强度与过度声明
6. 标点、数字与格式

## 1. 讲义规则（杭电数模组《美赛论文写作规范》）

| 规则 | 坏 | 好 |
|---|---|---|
| 第一人称复数 | I see that the latent variable is normal. | We show that the latent variable is normally distributed. |
| 现在时（读者正在读） | The volume was 4 m³ (in the section being read) | We see that the volume is 4 m³. 引用前文：Since we computed the volume in Section A, … |
| 他人工作用过去时，定理用现在时 | They show the problem was NP-hard. | They showed that the problem is NP-hard. |
| 主动语态 | A desirable conclusion was produced by the model. | The model produced a desirable conclusion. |
| 动词表示动作 | We conducted an investigation into the efficiency … | We investigated the efficiency … |
| 简单句 | The value of the parameter, which was used in the previous section to determine the height, can also be used to determine its width. | In the previous section, we used the parameter to determine the height. We can also use it to determine the width. |
| 简单词 | Due to the fact that the temperature is rising, … | Since the temperature is rising, … |
| 不要过短 | We will assume x > 0. | We assume that x > 0. |
| 过渡词 | Climate change can melt the ice caps. The ocean levels will rise. | … ice caps. Consequently, ocean levels will rise. |
| 对比要有对象；慎用 on the other hand | Most buildings were completed on time. The skyscraper took more time. | … on time. However, the skyscraper took longer than planned. |
| 避免单调重复 | First we solved an equation. Then we solved another equation. | First we solved an equation; its solution allowed us to solve the second. |
| 代词指代清楚 | The function and its derivative are continuous; it is also nonnegative. | …; the function is also nonnegative. |
| 段落 | 一段多个主题；大量一两句的超短段 | 一段一个主题；避免频繁的一句话段落 |
| 不用缩写 | can't, don't, it's | cannot, do not, it is |

## 2. 数学表达

| 规则 | 坏 | 好 |
|---|---|---|
| 只用一次的符号不要引入 | A differentiable function f is continuous. | A differentiable function is continuous. |
| 用符号让句子更清楚 | If F is evaluated at the critical point of f, the result is positive. | Let a be the critical point of f; then F(a) > 0. |
| 一个符号一个用途 | x 既表示原始指标又表示得分 | 原始指标 x_ij，得分 S_i |
| 不用符号代替文字 | x = 2 ⇒ x² − 4 = 0. The two functions are =. | Since x = 2, we know x² − 4 = 0. The two functions are equal. |
| 不以符号开头 | f is differentiable. | The function f is differentiable. |
| 用文字隔开两个式子 | Since a = 2, a² = 4. | Since a = 2, we have a² = 4. |
| 提示已定义量的名称 | Hence A is invertible. | Hence the matrix A is invertible. |
| 引用假设要具体 | By our assumptions, f is continuous. | Since we assumed that the density is continuous (Assumption 2), f is also continuous. |
| if/then 成对，前提与结论分开 | If x = 1, y = 2, x + y = 3. | If x = 1 and y = 2, then x + y = 3. |
| 量词明确 | For x > 0, f(x) > 0. | For every x > 0, f(x) > 0. |
| 下标顺序一致 | x_i < x_j when j < i | x_i < x_j when i > j |
| 标题不放符号 | 3.2 Estimation of τ | 3.2 Estimating the Travel Time |
| 正体/斜体 | sin(x) 写成 *sin*(x)；单位斜体 | 变量斜体，标准函数与单位正体 |
| 只给被引用的公式编号 | 每个式子都编号 | 后文不引用的式子不编号 |
| 数字作形容词（≤10）用单词 | There are 3 solutions. | There are three solutions. 带单位用数字：The rod is 5 m long. |

## 3. 中式英语对照

| 中文习惯 | 常见误译 | 建议 |
|---|---|---|
| 本文 | This paper will … / In this paper, we will … | We … |
| 显然、众所周知 | Obviously, … / As we all know, … | 删除；若不显然就给理由（O 奖语料出现 0 次） |
| 一定的 / 较好的效果 | has a certain effect / achieves good results | 给数字：reduces RMSE by 31% |
| 对……进行分析 | We make an analysis of … / carry out analysis on … | We analyse … |
| 随着……的发展 | With the development of … | 删除，直接写具体事实 |
| 起着重要作用 | plays an important role | 写清作用是什么、多大（O 奖语料 0 次） |
| 越来越多 | more and more | increasingly / 给趋势数据 |
| 首先/其次/最后 | Firstly, Secondly, Lastly | First, Second, Finally（或用更具体的衔接） |
| 由此可知 | From this we can know that … | This indicates that … / Hence, … |
| 结果表明 | The result shows that …（单数用于多个结果） | The results show … / 直接写结论 |
| 为了 | In order to | To |
| 由于 | Due to the fact that | Because / Since |
| 综上所述 | To sum up / In a word | In summary（或直接写结论段） |
| 数据 | the data is / datas | the data are（或 the dataset is）；不说 datas |
| 精度较高 | high accuracy | 用指标：R² = 0.92 / MAPE = 3.1% |
| ……的影响 | the influence of X to Y | the effect of X on Y |
| 文中使用了…… | used the … method to … | We use … to … |

## 4. AI 腔与空话（评委对此越来越敏感）

删除或改写：`delve into`, `In today's rapidly evolving …`, `It is worth noting that`, `It should be noted that`, `plays a pivotal/crucial role`, `a comprehensive and robust framework`（无证据时）, `seamlessly`, `groundbreaking`, `cutting-edge`, `paradigm`, `holistic`, `tapestry`, `landscape`（比喻义）, `navigate the complexities`, `unlock`, `harness the power of`, `In conclusion, …` 每段都用, 连续使用 `Furthermore / Moreover / Additionally` 开头。

替代思路：把形容词换成证据。`Our robust model` → `The ranking stays unchanged under ±20% weight perturbation`。

## 5. 措辞强度与过度声明

| 证据 | 用词 |
|---|---|
| 多种检验一致（交叉验证 + 稳健性 + 物理一致） | shows, demonstrates, confirms |
| 单一检验或有限范围 | indicates, suggests, supports |
| 外推、未检验、只有相关 | may, is consistent with, appears to |
| 没有证据 | 不写 |

需要警惕的词：`prove`（经验结果用 show）、`guarantee`、`always/never`、`optimal`（无最优性证明时用 best among tested / near-optimal）、`significant(ly)`（无统计检验时改 substantially 并给数字）、`cause/lead to`（只有相关时用 is associated with）、`novel/first`（无法核实时删除）、过多小数位（0.883214 → 0.88）。

## 6. 标点、数字与格式

- 数字与单位之间空格：`5 s`, `25 °C`, `3.2 V`；百分号紧跟：`18.3%`。
- 千分位：`354,420`；同一列同样的小数位。
- `e.g.,` 与 `i.e.,` 后加逗号；`etc.` 尽量不用（列举完整或用 such as）。
- 引号用 LaTeX 的 ``…''，不要用 "…" 直引号。
- 连字符：复合形容词 `two-stage model`, `leave-one-out`; 范围用 en dash `2014–2022`（LaTeX `--`）。
- 缩写首次出现写全称：`principal component analysis (PCA)`；摘要里单独再定义一次。
