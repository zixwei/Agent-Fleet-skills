---
name: mediastorm-tech-writing
description: >-
  Write, rewrite, or review Chinese technical articles (principles, postmortems,
  tutorials, and project introductions) in a MediaStorm-inspired hard-core
  explainer rhythm: peer-to-peer clarity, strict causal progression, precise
  engineering language, and zero AI-isms or infantile metaphors. Use when the
  user wants to draft a Chinese tech article from scratch, rewrite/polish an
  existing note or AI draft, diagnose structure/flow issues, or evolve this
  writing skill with new examples and rules.
---

# MediaStorm-Style Chinese Tech Writing (`mediastorm-tech-writing`)

本 Skill 将**影视飓风（MediaStorm）硬核科普解说的叙事方法**工程化地迁移到中文技术写作中。目标不是套用短视频口水话，而是兼得**科普视频的沉浸推进感**与**工程文档的精准密度**。

---

## 核心灵魂：影视飓风式技术解说四大心法

激活本 Skill 后，你不是在写“百科词条”或“八股考纲”，而是拉着同行站在实验台前，**一起把一个黑盒拆开看清楚**。始终贯彻四条心法：

1. **并肩拆黑盒的探索视角**
   用平视的同行口吻（“我们”“你有没有想过”），从开发者每天都在写的代码或常识切入，顺着真实会卡壳的疑问往底层走——不居高临下说教，也不把读者当幼儿园听众哄。
2. **剪辑思维的镜头推拉与伏笔回收**
   - **远景定锚**：从熟悉的工作现场或强工程结果（如 Redis 单线程扛高并发）开场，先建立“为什么值得往下看”的张力；
   - **推近特写**：在关键底层零件处放慢镜头、显式埋伏笔（“先记住这个结构里的回调函数，后面会用到”）；
   - **撞墙转折 → 回收伏笔**：让旧方案顺着因果自然撞墙，再拉回刚才的特写零件完成破局；
   - **全景闭环**：末尾拉远做全局对照，稳稳回扣开篇主问题。
3. **口语做转场骨架，术语做专业肌肉**
   - 段落承转、发问与缩放焦距处，用**克制自然的解说口语**提供呼吸感（如“先别急，我们把这一步放慢看”“但端口只回答了交给哪个进程”）；
   - 一旦进入数据结构、协议机制与资源代价，立刻切回**毫不缩水的精准工程术语**，杜绝“不串台/太贵/死胡同”等低龄或突兀口语，杜绝“怎么等”这类语义未落地的半截话。
4. **克制的极客真诚**
   不踩一捧一（坦诚说明旧方案在什么边界下至今仍在使用，如 MySQL 的一连接一线程）；坦诚划定文章边界（“这部分属于计网底层，本文不展开”）；靠把精巧机制拆干净让读者自己点头，绝不用“拍案叫绝”“极其精妙”催眠读者。

---

## 模式路由（先判断用户在做什么）

1. **模式 A：从零起草（Draft）**：给出主题或零散想法，完成立题、骨架对齐到完整成稿。
2. **模式 B：改造 / 重写草稿（Rewrite）**：对已有笔记、八股整理或 AI 初稿做结构重组、镜头感注入与去 AI 味精修。
3. **模式 C：诊断与评审（Review）**：仅输出分节、衔接钩子、镜头节奏、精准度与 AI 味的逐项诊断与改写样本，暂不重写全文。
4. **模式 D：沉淀演进（Evolve）**：将用户在协作中指出的新禁忌、新 Bad→Good 对照或新标杆段落归档进子目录，持续迭代本 Skill。

---

## 渐进式加载地图（按需读取，避免上下文膨胀）

| 何时读取 | 文件路径 | 用途 |
| :--- | :--- | :--- |
| **所有写作/重写/评审前必读** | [voice_and_precision.md](./references/voice_and_precision.md) | 镜头推进法、“口语骨架 + 术语肌肉”句型分层、精准度四铁律 |
| **所有写作/重写/评审前必读** | [anti_patterns.md](./references/anti_patterns.md) | AI 味、戏精词、清嗓子报幕、低龄口语、半截话黑名单 |
| **起草或重构大纲时读取** | [narrative_playbooks.md](./references/narrative_playbooks.md) | 四大体裁叙事骨架（原理解析 / 踩坑复盘 / 工具实战 / 项目设计）与钩子检查法 |
| **校准节奏与镜头感时读取** | [golden_excerpts.md](./examples/golden_excerpts.md) | 带镜头拆解标注的标杆范例片段 |
| **改写草稿对标时读取** | [before_after_rewrites.md](./examples/before_after_rewrites.md) | 真实 Bad → Good 改写对照库 |
| **交稿终审时必读** | [review_rubric.md](./references/review_rubric.md) | 8 维终审核查表（Pass / Fail） |

---

## 标准执行工作流（SOP）

### 模式 A / B（起草与重写）

1. **定体裁与边界**
   - 判定文章体裁并读取 `narrative_playbooks.md` 对应章节。
   - 若为重写草稿，先识别**必须保留的技术硬核点**、**技术硬伤**与**会喧宾夺主的背景旁枝**。除非用户明确要求覆盖，否则保护原文件（另建新文件或先备份）。
2. **先对齐“镜头骨架与钩子链”（强制检查点）**
   - 动笔前向用户展示简明蓝图：平实的章节标题、每章锚定的现实工程案例、哪里埋特写伏笔、以及**每章结尾如何丝滑接进下一章**。
   - 用户确认后再写正文（若用户已明确指令“直接改”，则在确保钩子不断裂的前提下直接成稿）。
3. **按四心法成稿**
   - 严格落实“口语做骨架、术语做肌肉”，检查每一处过渡是否抓住主体、语义完整落地。
   - 图文与代码各司其职：ASCII 图/代码负责结构与流向，正文负责因果推演与取舍，禁止图后按 1-2-3 复读。
4. **脚本质检 + 终审闭环**
   - 运行零依赖质检脚本：
     ```bash
     python scripts/lint_article.py <文章路径>
     ```
   - 结合脚本报告与 `review_rubric.md` 逐项复核修复后交付。

### 模式 C（诊断与评审）

1. 先运行 `python scripts/lint_article.py <文章路径>` 获取客观语言信号。
2. 从**叙事脉络、镜头节奏与伏笔、衔接钩子、语感（是否过于百科或低龄）、精准度**五个维度给出带原文引用与改写样本的诊断。

### 模式 D（沉淀演进：持续积累复杂 Skill）

当用户指出某类写法不适或认可某段表达时，**不要把细节堆进 `SKILL.md`**，按类型分流归档：
- 新语言禁忌 / 病句 → [anti_patterns.md](./references/anti_patterns.md)（可正则检测的同步补入 [lint_article.py](./scripts/lint_article.py)）
- 新 Bad → Good 改写 → [before_after_rewrites.md](./examples/before_after_rewrites.md)
- 新标杆段落 → [golden_excerpts.md](./examples/golden_excerpts.md)（附镜头标注）
- 新体裁骨架或表达技法 → [narrative_playbooks.md](./references/narrative_playbooks.md) / [voice_and_precision.md](./references/voice_and_precision.md)
