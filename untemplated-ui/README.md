# Untemplated UI

帮助 AI 编程助手（如 ChatGPT Desktop Agent、Codex、Claude Code、Gemini 等）完成**存量界面的微质感精修（Track A）**与**新界面/多方案的破定式创作（Track B）**，诊断空间、溢出、交互状态和预览落地偏差，并在授权范围内完成 UI 实现与三级质量验收（Floor / Reflex / Finish）。适用于 Web、移动端/平板、桌面端应用、插件面板和触屏 WebView；内置全量筛查分级的 StyleKit 风格素材库（148 条风格素材，MIT）与自研**高阶品味与去卡片化器物素材库（Craft Library）**，让模型跳出“万物皆圆角白卡”与“夜航/拾X/隐X”等后训练固化模板。

## 核心特性

1. **双轨制执行分流 + 反定式破局协议（Dual-Track & Anti-Collapse）**
   - **Track A（存量 UI 精修轨 — Polish & Quieten）**：针对已有项目的设置面板、悬浮监控卡、刷题工作台等进行微创美学提质——保留既有 DOM 骨架、组件契约、独立动作与原版高辨识度数据编码，通过三层柔和表面、圆角同心、间距梯度、字阶反差与 `tabular-nums` 消除粗糙感。
   - **Track B（新界面与正交多方案创作轨 — De-Cliché & Craft）**：编码前执行首念俗套显式废除、实读严选风格规格、选定去卡片化领域器物载体、锁死 `:root` 字阶变量（`>=12px`）并融入领域任务加速器；同题多方案强制在**空间拓扑、核心载体、跨审美家族色板**三轴正交发散，告别同骨架换色。
2. **148 款风格四级品味筛选 + 自研高阶器物素材库**
   - `references/stylekit/preferences/curated-taste-matrix.md` 将 148 款风格筛分为 Tier S（36 款，6 大生产力审美家族）、Tier A（31 款叙事策展）、Tier B（23 款受控触感）与 Tier X（58 款游戏/故障默认隔离池）。
   - `references/craft-library/` 提供八大领域去卡片化器物结构骨架、12 套全量通过 WCAG 2.2 AA 实测的非俗套领域色板、6 套锁死字阶排印系统与 20 款主动提效任务加速器配方。
3. **8 条量化微质感转换律 + 本地 HTTP 真图门禁 + 双检查脚本**
   - 将抽象的“美观与内行感”转化为可检验的 CSS 与几何关系，并规定 `file://` 受阻时的零安装本地 HTTP 真实视口取证门禁（严禁 `jsdom` 或假 DOM 盲测）。
   - `scripts/score-style-source.py` 支持 `--html` / `--css` 与 `--check-aesthetics` 静态审计（含 `--fs-*` 字阶统计、`<11px` 过小字号声明、`oversized-inline-data-uri` 超大内联媒体告警、未点名二代撞名套路提示、`transition: all`、`100vh` 风险、`hidden-display-override`、`box-decoration-break: clone` 断框提示、暗色阴影分级与倒计时/比分 `tabular-nums`）；`scripts/inspect-style-roles.js` 支持 `inspectAestheticCraft()` 浏览器端 15 类几何与微质感检测（含圆角同心、按钮组对齐、等宽数字、`<11px` 小字、`<label>` 扩充热区、溢出裁切与 `.sr-only` 豁免、同容器重名动作、工具栏折行、`[hidden]` 失效覆盖、流内隐态占高、浮层边缘裁切、侧栏夹心挤压坍塌 `collapsedSubpanelIssues` 及触控横向白滚动槽 `exposedTouchScrollbarIssues`）。

## 人体工学与设计参数补充

- 按任务核对阅读行宽（含中文 `em` 版心起点）、字号变化后的重排、高频操作位置、实际命中区、图形状态与必要标签，以及操作分组的可发现性。
- 增加 OKLCH 配色与暗色极性对比思路、字阶与间距组织、两套明暗 CSS 变量模板；按项目已有 tokens 映射，不把模板值当作官方阈值。
- 静态脚本新增字号分布候选、独立 CSS 扫描与 `transition: all` / `100vh` / `hidden-display-override` / `multiline-mark-box-break` 提示；浏览器脚本新增操作组数量、宽文本、过小字、过小热区、隐式裁切、同容器重名按钮、工具栏折行、`[hidden]` 失效、流内透明占位与浮层视口裁切候选，并排除隐藏祖先；所有输出均需结合真实操作和画面复核。
- [设计理念与证据边界](DESIGN_PHILOSOPHY.md) 说明规则、代码模板和观察工具如何配合，不承诺跨模型的确定性美学提升。

## 使用入口与目录

将整个目录作为一个 skill 保存到支持该格式的工具中，保留内部相对路径。模型从 [SKILL.md](SKILL.md) 开始，先执行双轨分流、防错与反平庸约束及 [默认偏好与四象限路由](preferences/user-defaults.md)，再按任务读取相关专题。

- `SKILL.md`：双轨执行分流、前置防错与反平庸约束、按需专题路由与轻量化执行门禁。
- `preferences/user-defaults.md`：“简约、实用、柔和”基调与四象限场景美学路由（含双栏对照工作台与创作主题边界）。
- `references/design-standards.md`：Apple HIG 优先原则与 **8 条量化微质感转换律（Aesthetic Craft Tokens）**。
- `references/new-ui-design.md`：Track A（存量精修）与 Track B（破定式创作 + 多方案正交发散 + 本地 HTTP 真图门禁）工作流。
- `references/craft-library/`：自研高阶品味与去卡片化器物素材库，入口见 [README.md](references/craft-library/README.md)（含反定式矩阵、8 大领域器物骨架、12 套非俗套色板、6 套锁死字阶与 20 款任务加速器）。
- `references/style-evaluation.md`：四层取证体系、三级美学门禁（Floor / Reflex / Finish）与检查脚本说明。
- `references/space-and-layout.md`、`references/components-and-states.md`、`references/overflow-and-regression.md`、`references/accessibility.md`、`references/preview-and-verification.md`、`references/interaction-assertions.md`、`references/cross-platform-parity.md`、`references/reference-and-material.md`：空间诊断、组件状态、无障碍、跨端对照与预览验证专题。
- `references/casebook.md` 与 `references/cases/`：C01–C25 独立匿名化排障案例，按症状按需读取。
- `scripts/score-style-source.py` 与 `scripts/inspect-style-roles.js`：源码静态美学初筛（HTML/CSS）与浏览器渲染样式/微质感几何检查助手。
- `assets/review-template.md`：置顶 5 行轻量化微计划与完整多轮审查模板。
- `references/stylekit/`：内置 148 条风格素材库，入口见 [guide.md](references/stylekit/guide.md)，四级品味筛选见 [curated-taste-matrix.md](references/stylekit/preferences/curated-taste-matrix.md)，选型默认见 [selection-defaults.md](references/stylekit/preferences/selection-defaults.md)，来源与许可见 [NOTICE.md](references/stylekit/NOTICE.md)。
- `agents/openai.yaml`：skill 展示元数据。

## 案例与许可

案例正文自包含，不依赖私人对话地址或个人设备文件。历史经验摘要与独立复现实验须明确区分；原始记录未随包提供时，不声称读者可直接复验历史结论。新增或更新案例请遵循 [案例维护约定](references/casebook.md#新增与更新案例)。

发布前检查新增文件的隐私、素材分享权限和相对链接。Untemplated UI 本体采用 [MIT 许可证](LICENSE)。`references/stylekit/` 内的 StyleKit 素材按 MIT 许可（Copyright (c) 2026 AnxForever）分发，转载时须保留其归属声明。
