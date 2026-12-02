---
name: prompting-tcrei
description: Write effective prompts with the TCREI framework (Task, Context, References, Evaluate, Iterate), iterate prompts with four concrete methods, and tune sampling parameters (temperature, top-p). Use whenever writing or improving a prompt for any AI model, especially when the output is vague, off-format, or inconsistent.
---

# Prompting with TCREI

TCREI = Task（任务）, Context（上下文）, References（参考）, Evaluate（评估）, Iterate（迭代）. 提示词写不好，九成是这五步里缺了一步。

## Task：先写角色、产出、格式

- 角色：你是谁。例：你是一名资深美股分析师。
- 产出：要什么。例：写一段 100 字以内的 $TSLA 简评。
- 格式：长什么样。例：用要点列出，先结论后理由。
- 三句合成一句完整任务，别只说"写个分析"。

## Context：背景越长越好

- 背景、受众、目的、约束，全写进去。上下文是五步里可以最长的一段。
- 受众决定深浅：给新手写要解释术语，给同行写直接给结论。
- 目的决定角度：要决策就给倾向和风险，要科普就给定义和例子。

## References：给例子、给资料、给结构

- 贴一个你满意的例子，AI 会照着它的结构和语气写。
- 贴资料时用结构分段：标题、过渡词、XML 标签或 Markdown 标题，把不同部分隔开。
- 资料和指令分开写，别混在一段里。

## Evaluate：对照标准打分

- 写之前先定 2-3 条标准：准确吗、格式对吗、语气对吗。
- 输出逐条对照，哪里不对改哪里，别直接拿来用。
- 事实类内容逐项核实，AI 会一本正经地编造。

## Iterate：ABI = Always Be Iterating

- 回头检查框架：五步哪一步缺了，补上。
- 拆成短句：一句只说一件事，长句拆开。
- 换措辞和类比：同一个意思换个说法，换个类比。
- 加约束条件：字数、格式、不能写什么，越具体越好。

## 采样参数

- 温度低（0.1-0.4）：求准，事实、总结、核对用低温。
- 温度高（0.8-1.0）：求创意，头脑风暴、起名、写故事用高温。
- top-p：推荐用，控制候选词范围；top-k 保持默认不动。
- 创意任务组合：高温 + top-p 0.95。

## 示例：TCREI 写一遍

任务：你是资深美股分析师，写一段 100 字以内的 $TSLA 简评，用要点列出，先结论后理由。
上下文：读者是刚入门的美股投资者，目的是判断要不要继续持有，刚公布的财报显示交付量超预期但毛利率下滑。
参考：贴一段你以前写过的简评当格式例子。
评估：结论明确吗、数字对吗、100 字以内吗。
迭代：数字错了就补数据重写，太长就加字数约束。
