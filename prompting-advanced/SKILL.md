---
name: prompting-advanced
description: Advanced prompting techniques: prompt chaining, chain-of-thought, tree-of-thoughts, meta-prompting, role prompts, and zero/one/few-shot. Use when a single prompt is not enough, when reasoning quality matters, or when output format needs to be locked down with examples.
---

# Advanced Prompting

## 提示链：上一步输出当下一步输入

- 把大任务拆成小步：先出大纲，再逐段写，最后汇总。
- 每一步的输出原样贴进下一步的上下文。
- 适用：长文、调研、多轮分析。一步写完质量差就拆。

## 思维链：让 AI 写出推理过程

- 加一句"请写出推理过程"或"一步一步想"。
- 适用：算数、逻辑、需要多步推理的判断。
- 推理过程写出来，错在哪一步一眼能看到。

## 思维树：多条思路并行探索

- 让 AI 列出多条思路，各往下推几步，再比较选最优。
- 适用：方案选择、开放问题、没有唯一答案的决策。
- 先发散再收敛，别让 AI 第一条路走到黑。

## 元提示：让 AI 帮你写提示词

- 把你的目标告诉 AI，让它写提示词，再用写好的提示词去跑任务。
- 适用：不知道怎么措辞、提示词总调不好。
- 写完先小范围试一遍，效果好再固定下来。

## 角色提示

- 模板：You are a [persona]. Please write a [fill in the blank].
- 角色越具体越好：不是"专家"，是"有十年经验的美股期权交易员"。
- 角色决定视角、术语和深浅。

## 零样本、一样本、少样本

- 零样本：不给例子，直接下指令。适合简单明确的任务。
- 一样本：给一个例子。适合格式有要求的任务。
- 少样本：给 2-3 个例子。适合格式严格、风格要统一的任务。
- 例子越多，格式越稳；例子要覆盖你想要的各种情况。
