---
name: agent-rag
description: Build and use AI agents and RAG: agent = base model + tools + reasoning loop, ReAct (Think/Act/Observe), four tool types, multi-agent collaboration, and RAG (retrieve, augment, generate) with grounding to verifiable sources. Includes Google Cloud Agent Search and Gemini Enterprise CX notes. Use when building an agent, connecting AI to live data, or reducing hallucinations with retrieval.
---

# Agents and RAG

## 智能体三组件

- 基础模型：底层的语言模型，负责理解和生成。
- 工具：连接外部世界的扩展，能查数据、调接口、执行动作。
- 推理循环：决策核心，决定下一步做什么。

## 演进路线

- 确定性智能体：固定规则，按流程走。
- 无 RAG 的生成式智能体：模型自由发挥，但只靠训练时的知识。
- 带 RAG 的生成式智能体：边查资料边回答，最实用。

## ReAct：想-做-看

- 想一步，做一步，看结果，再想下一步。
- 重外部交互：需要查数据、调工具时用 ReAct。
- 思维链重内部推理：需要多步推导时用思维链。两者可以结合。

## 四种工具

- 扩展：调 API 连外部服务。
- 数据存储：接数据库和文档库。
- 函数：定义具体动作，让模型按名字调用。
- 插件：加新能力。
- 选工具先看任务需要什么，再决定接哪种。

## 多智能体协作

- 一个任务拆给多个智能体，各干各的再汇总。
- 例：订旅行，一个管机票，一个管酒店。
- 分工要清晰，交接要写明输入输出。

## RAG 三步

1. 检索：从你的资料里找出相关片段。
2. 增强：把检索到的内容放进提示词。
3. 生成：模型基于检索到的内容回答。
- Grounding 是核心：把输出连到可验证来源，没 RAG 的输出更容易过时和编造。

## Agent Search（Google Cloud）

- 智能数据连接 + 接地 + 生成式 AI。
- 搜索方案：文档、媒体、医疗、电商；推荐方案：媒体、零售。
- 还有搜索摘要、带追问的 AI 回答、企业级细粒度权限和高级分析。
- 电商案例：AI 识图帮顾客找到说不出口的商品。
- Cymbal Taxes 案例：客服智能体 24 小时多语言准确回答，缓解报税季压力。

## Gemini Enterprise for CX（Google Cloud）

- CX Agent Studio：确定性规则保合规 + 生成式 AI 保灵活。
- Agent Assist：帮人工客服。
- CX Insights：分析客户情绪、生成 FAQ。
- CCaaS：云原生联络中心，全渠道。
- Gemini Enterprise 应用是企业专家智能体的统一入口；NotebookLM 只用你上传的资料。
