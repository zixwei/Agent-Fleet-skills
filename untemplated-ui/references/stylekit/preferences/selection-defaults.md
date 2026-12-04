# 选择默认与高阶场景美学映射（可替换）

本文件是使用者的偏好默认，位于 `references/stylekit/preferences/selection-defaults.md`。项目强制规则与用户当前明确要求优先于本文件；默认值可按项目替换。

## 一、 核心选型原则：跳出固定模板，实现“领域器物感 + 克制高品味”

1. **已指定风格 `slug`**：直接读取对应 `../references/styles/<slug>.md` 完整约束区块，无须绕行整组表。
2. **已有项目局部精修（Track A）**：严守项目现有色板、组件契约与原版高辨识度数据编码；仅在缺少局部层级或组件细节时按需参考配方，不重换整页风格。
3. **从零新建界面（Track B 单方案）——强制激活严选池，告别“零读取凭本能套卡片”**：
   - 严禁不读任何具体风格或器物配方就直接凭模型默认记忆写“暖米灰底 + 鼠尾草绿 + 均质圆角白卡”。
   - 先按 [148 款四级品味筛选矩阵](curated-taste-matrix.md) 从 **Tier S（6 大审美家族，36 款）** 中选取 **1 款最契合产品领域气质的视觉规格** 并实际读取其 `../references/styles/<slug>.md`，同时结合 [高阶品味与器物素材库](../../craft-library/README.md) 选定对应的**去卡片化器物载体**：
     - **遥测探针、连通性、服务器与开发者工具** -> 优先从 **F1 理性瑞士与工程秩序**（`swiss-style`、`data-dense`、`minimalist-flat`、`blueprint`、`github-style`）或 **F4 精密微光**（`linear-style`）选型，搭配状态带/细线台账载体。
     - **真题精读、错题本、法规合同与长文校对** -> 优先从 **F2 学术纸本与边注手稿**（`distill-style`、`latex-paper`、`editorial`、`mobile-editorial`、`notion-style`）或 **F3 温润器物**（`scandinavian`、`japanese-fresh`）选型，搭配实体纸页/边注书页载体。
     - **桌面悬浮挂件、录屏场记、快捷胶囊与紧凑插件** -> 优先从 **F4 精密微光与触感微工具**（`soft-utility`、`macos-vibrancy`、`korean-minimal`、`linear-style`、`bauhaus`）选型，搭配边缘挂件/紧凑单行浮窗载体。
     - **多源配置、订阅账单、传输记录与统计复盘** -> 优先从 **F5 可信系统台账**（`stripe-style`、`apple-style`、`corporate-clean`、`fluent-design`）或 **F1 `swiss-style`** + **F6 `bento-grid` / `asymmetric-grid`** 选型，搭配无框分组底色/细线对账单载体。
     - **创意策展、品牌专题与作品集展示** -> 扩展至 **Tier A（31 款叙事与策展池）**（如 `studio-bold`、`swiss-poster`、`luxe-lookbook`、`risograph`、`gallery-dark`）。
4. **同题多方案提案（Track B 2–3 版方案）——跨家族正交发散硬约束**：
   - **严禁做“同骨架换三套颜色（如澄白 / 夜航 / 瓷蓝）”**！
   - 每一版方案必须分别选自 `curated-taste-matrix.md` 中**互不相同的审美家族（F1–F5 / Tier A）**，实际读取各自对应的 `styles/<slug>.md`，并在**空间拓扑与核心对象载体**上拉开正交差异（具体组合表见 [反定式与多方案正交矩阵](../../craft-library/anti-collapse-and-divergence.md)）。

## 二、 组合、柔化与隔离护栏

- **结构与视觉正交组合**：最多用 **1 条结构规格/器物骨架决定宏观分区 + 1 条视觉规格决定表面与排印**，绝不混叠多个强表现主义视觉风格。
- **生产力可读性底线优先**：源规格中的极端海报取值（如纯黑 `#000000` 配纯红 `#ff0000`、过窄行高、无边框纯阴影按钮）在落入日常工具时，按 [筛选矩阵护栏](curated-taste-matrix.md) 与 [非俗套高阶色板库](../../craft-library/chromatic-and-type-systems.md) 做低眩光柔化（确保正文对比度 `>=4.5:1`、最小字号 `>=12px`），并用一句“来源取值 -> 本次取值 -> 原因”记录适配。
- **Tier X 隔离保护**：游戏 HUD、赛博故障、反设计等 58 款 Tier X 风格默认对生产力与阅读工具关闭，仅在用户明确点名时启用。
