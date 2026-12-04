# 风格证据、三级美学评审与自动化脚本

风格与美学检查要回答的是“目标页面实际呈现了什么，以及它是否达到了简约、实用、柔和的微质感标准”，而不是“源码里声明过什么变量”。通用结论边界见 [证据能证明什么](preview-and-verification.md#证据能证明什么)。

## 一、 证据分层（四层取证体系）

1. **源码与静态美学初筛（Source & Aesthetic Lint）**：统计源文件里的颜色角色、CSS 变量，并扫描是否存在生硬边框、单一间距、刺眼纯色状态底、缺少 `tabular-nums` 等静态粗糙信号。适合在编码后第一时间自动纠偏，不能单独替代浏览器渲染检查。
2. **浏览器计算后样式与微质感几何（Computed Style & Craft Geometry）**：在目标页面加载后读取指定元素的计算后样式、可见性、视口位置，并校验**表面明度差、圆角同心关系（`R_outer ≈ R_inner + Padding`）、字阶反差比与同行控件等高对齐**。
3. **交互与动态反馈验证（Interaction & Motion Check）**：执行动作并记录状态变化（如打开菜单、取消关闭、切换选项、保存重试、按钮 `:active` 阻尼与高频切换无跳动）。
4. **整页视觉观察（Visual Observation）**：通过浏览器观察或截图检查整体视觉重心（Signature Element）、留白呼吸感、前景/背景实际对比度、裁切与溢出。

## 按任务做视觉评审

评审新设计（Track B）或存量优化（Track A）时，按以下三个递进层级逐一核对，避免只满足“不报错、不溢出”就草率交付：

| 层级 | 检查项 | 合格标准与常见反模式拦截 |
| --- | --- | --- |
| **1. Floor（底线合规）** | 可读性、可达性与范围守恒 | 正文对比度 >= 4.5:1（大字/关键非文本 >= 3:1）；无意外截断、遮挡或横向溢出；Track A 下原有控件、独立动作与保留区域无遗漏 |
| **2. Reflex（模型条件反射纠偏）** | 拦截 AI 默认粗糙写法 | **无刺眼纯色底**：不使用未柔化的 `#ff0000`/`#00ff00` 作状态底色；**无生硬黑灰框套框**：不连续 3 层套用高对比实线边框；**无均质间距**：卡片内边距明显大于内部行距；**无模板化废话**：无复述功能的说明小字或无任务依据的假导航；**无 `transition: all`**：只过渡具体高频属性 |
| **3. Finish（微质感收尾）** | 简约、实用、柔和细节 | **三层表面清晰**：Canvas、Surface、Subtle 具有可辨明度差；**贴边圆角同心**：内外嵌套矩形圆角自然协调（胶囊/圆形豁免）；**数字零跳动**：动态金额、Token、百分比、倒计时与比分启用 `tabular-nums`；**主视觉重心清楚**：单任务 1 个焦点，对照任务双中心平衡，辅助控件安静对齐；**无设计剧场**：计划承诺的层次与字阶已在计算样式中兑现 |

对确有问题的项记录“位置与状态 -> 观察证据 -> 对任务或美感的影响 -> 最小修正 -> 复查结果”；定位视觉不足时可结合四维美感视角（秩序简洁 Simplicity、主次张力 Diversity、色彩协调 Colorfulness、工艺细节 Craftsmanship）写清具体区域边界。先修 Floor 阻塞问题，再修 Reflex 与 Finish 细节；未实际观察的项保持“未验证”。

## 匹配现有主题

- **延续已有主题（Track A）**：沿共享主题、平台覆盖、主题选择器和加载顺序定位实际生效规则，按受影响的语义角色（背景、卡片、主操作、选中态、弹层）比较计算后样式。相关反例见 [C19：复制主题变量后仍与实装配色不一致](cases/c19-theme-source-mismatch.md)。
- **参考图与透明材质**：按 [参考与材质](reference-and-material.md) 核对半透明/毛玻璃表面在真实背景上的可读性，避免文本后方出现亮斑或高频噪点。

## 四、 本专题自动化检查脚本（已增强美学审计能力）

### 1. 源码初筛与静态美学审计：`scripts/score-style-source.py`

支持两种可组合的运行模式，并可传入 `--html` 与/或一个或多个 `--css` 独立样式文件：
- **模式 A（静态美学与反平庸扫描 `--check-aesthetics`）**：无需事先手写 `checks.json`，提取 HTML 的 `<style>`、行内样式及 `--css` 指定的外链样式表，扫描背景值、圆角与间距取值、阴影、`tabular-nums`（含货币、百分比、千分位、倒计时与进度比分）、纯色、边框、`transition: all` 与缺少 `dvh` 保护的 `100vh` 等候选信号；不会自行追踪 HTML `<link>` 下载外链或执行 CSS 级联：

    python scripts/score-style-source.py --html path/to/page.html --check-aesthetics
    python scripts/score-style-source.py --html path/to/page.html --css path/to/styles.css --check-aesthetics

- **模式 B（属性字面量候选核对 `--checks checks.json`）**：按清单收集属性字面量候选，CSS 变量声明单列；选择器仅随清单保留，不执行选择器或级联求值（可与 `--check-aesthetics` 同时传入）：

    python scripts/score-style-source.py --html path/to/page.html --checks checks.json --check-aesthetics

脚本会输出 `aestheticAudit`（含各项微质感指标状态与具体改进建议；除对比度、圆角、间距、`tabular-nums`、`transition: all`、`100vh`、`<11px` 静态过小字号声明（`sub-minimum-font-size`）、`:root` `--fs-*` 字阶统计、超大内联 Base64 媒体提示（`oversized-inline-data-uri`）、未点名二代高频撞名套路提示（`second-order-cliche-naming`）与明暗阴影分级外，还检查 HTML `hidden` 属性是否缺少全局 `[hidden] { display: none !important; }` 保护导致被 `display: flex/grid` 覆盖占高，以及跨行高亮标注 `mark` 是否缺少 `box-decoration-break: clone` 防止折行断框），帮助桌面端 Agent 在交出预览前快速消除粗糙 CSS 写法与上下文压缩遗忘。

`passed`/`passedCount` 仅表示源码启发式命中，不是质量通过项。未使用的背景变量也会计入三层表面数量，不同圆角或间距可能来自无关组件，`rem` 暂按 16px 估算。先判断信号是否适用，再读取真实元素样式与画面；不得为提高命中数添加无用 tokens、强行改风格或宣称已验证美观。

### 2. 浏览器渲染样式与微质感几何检查：`scripts/inspect-style-roles.js`

注入到已打开的浏览器页面后，提供两个全局检查函数：

- **`inspectStyleRoles(checks)`**：读取指定选择器的计算后样式、可见性、视口命中与期望值匹配情况（现已扩展支持颜色、圆角、字号、字重、行高、字距、阴影、边框宽度、内边距、间距、`font-variant-numeric`、`backdrop-filter` 等全套微质感属性）：

    inspectStyleRoles([{ id: "balance-num", selector: ".balance-value", property: "font-variant-numeric", expected: "tabular-nums", source: "craft-token" }])

- **`inspectAestheticCraft(options)`**：读取真实 DOM（可见性过滤已沿祖先链排除 `display: none`、`visibility: hidden`、`opacity: 0` 与 `content-visibility: hidden`，并自动排除标准无障碍 `.sr-only`/`visually-hidden` 裁剪节点；返回 `rootMatched` 标记），输出 15 类启发式候选：
  1. **圆角关系（`concentricRadiiIssues`）**：比较贴边矩形父子左上圆角与父级内边距；已自动排除 `>=999px` 胶囊、圆形徽标及非贴角元素，仍需结合实际几何复查。
  2. **操作组对齐（`actionGroupAlignmentIssues`）**：检查 flex 容器第一行候选控件（含原生按钮/链接/输入/选择/`summary` 及 `[role="button"|"tab"|"switch"]`）的高度与垂直中心（已排除“多行摘要块 + 行尾窄动作按钮”的内容行）；不覆盖所有布局和换行。
  3. **数字等宽（`missingTabularNums`）**：通过金额、百分比、千分位、倒计时（`12:34`）与比分（`3/20`）文本筛选叶节点，检查 `tabular-nums` 或名称含 mono 的字体；不能识别所有动态值，也不能证明字体实际等宽。
  4. **操作数量（`hickChunkingIssues`）**：只统计 flex 容器首行的候选控件，超过四项提示复查，不能识别同级语义或证明决策困难。
  5. **宽文本（`fovealMeasureIssues`）**：只筛选至少 100 字符且容器宽于 780px 的 P/ARTICLE/BLOCKQUOTE；不能等价为实际行长、70ch 或阅读疲劳，与第 4、10 项各截取前十条。
  6. **过小文字（`subMinimumTextIssues`）**：筛选计算字号小于 `11px` 的可见非空文本叶节点（前 15 条）。
  7. **过小热区（`undersizedTargetIssues`）**：筛选渲染盒小于 `24 × 24 CSS px` 的非行内交互控件（复选框/单选框会合并评估包裹它的可见 `<label>` 点击热区；前 15 条），作为 WCAG 2.5.8 复查线索（未自动计算间距例外）。
  8. **隐式溢出裁切（`clippedOverflowIssues`）**：筛选未声明 `text-overflow: ellipsis` 但 `overflow-x/y` 为 `hidden` 或 `clip` 且发生内容溢出的可见容器（前 15 条）。
  9. **同容器重名动作（`duplicateActionLabels`）**：筛选同容器或同组相邻卡片内出现多个完全相同文案的可见按钮/链接（排除纯数字分页与 `nav`，前 15 条）。
  10. **工具栏多行折行（`wrappedToolbarIssues`）**：筛选横排 `header`、`nav`、`[role="toolbar"]` 或名称含 `toolbar`/`topbar`/`header`/`tabbar` 的 flex 容器内控件发生多行折行的候选（前 10 条）。
  11. **`[hidden]` 失效覆盖（`hiddenAttributeOverrides`）**：筛选声明了 HTML `hidden` 属性但计算样式 `display` 未设为 `none` 且仍占用渲染尺寸的元素（前 15 条）。
  12. **流内隐态占高（`invisibleFlowSpaceIssues`）**：筛选处于 `static`/`relative`/`sticky` 文档流中、`opacity: 0` 或 `visibility: hidden` 且尺寸不小于 `24 × 24 CSS px` 的占位节点（排除脱离文档流且不拦截指针或无可见子节点的浮层容器，前 15 条）。
  13. **浮层视口边缘裁切（`viewportClippedFloats`）**：按 `fixed` 与 `absolute` 真实包含块区分局部裁切容器，筛选与视口相交但左/上/右/下边缘超出视口边界的浮层或气泡（前 15 条）。
  14. **侧栏/分栏夹心子面板挤压坍塌（`collapsedSubpanelIssues`）**：检测未被样式隐藏（排除 `display: none`、`[hidden]`、闭合 `<details>` 及 `max-height: 0` 手风琴）、宽度 `>=100px` 且内容高度 `scrollHeight >= 80px`，但在弹性/网格纵向抢高中可见高度被挤压至 `<36px`（含 `0px`）的子面板或滚动区（前 15 条）。
  15. **触控横条暴露原生滚动槽（`exposedTouchScrollbarIssues`）**：检测高度 `<=180px`、存在横向溢出的横向选择轨/胶囊条是否未声明 `scrollbar-width: none` 而暴露原生横向滚动条（前 15 条）。

静态脚本另输出 `fontSizeStepsPx`、字号总跨度与数量候选，不执行相邻层级判断，也不测量韦伯阈值。规则名 `weber-type-scale`、`hickChunkingIssues`、`fovealMeasureIssues` 为兼容保留。

当前浏览器自动扫描没有实现 `typographyScale`、表面明度或对比度合成检测。其可见性过滤仍未排除纯视口外但非隐藏祖先的节点；不存在的 `rootSelector` 会退回整个 body（此时 `rootMatched` 为 `false`），多数清单最多返回 15 条。调用前确认根区域，逐项核对目标与可见状态；空结果不代表全页通过。需要准确的单元素样式证据时使用 `inspectStyleRoles`，字阶、合成对比度与整页观感另行核对。

调用方式示例：

    inspectAestheticCraft({ rootSelector: "body" })
