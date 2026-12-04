# 设计规范、来源与量化微质感转换律

用于选择设计依据、把抽象的“好看/柔和/现代”转化为可执行的 CSS 标尺，并解决规范冲突。涉及新界面设计（Track B）或存量界面审美精修（Track A）时必读本专题。

## 一、 Apple HIG 优先与跨体系协同

在所有设计规范中，以 [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) 为最高优先级：先用它决定内容层级、留白分组、文字排印、语义色彩和交互反馈，再由其他体系补充平台或复杂业务细节。不能把 Material、Fluent、Carbon、Ant Design 或 StyleKit 与 HIG 等权混搭；出现冲突时优先服从 HIG 的清晰度（Clarity）、谦逊感（Deference）与层次感（Depth）。

| 判断维度 | 在设计中落实的具体做法 | 官方入口 |
| --- | --- | --- |
| **内容、控件与层级** | 相关项目用背景明度差与留白自然分组，**不为了分组给每块内容套生硬实线卡片**；控制区服务于内容区，主操作一目了然，次要内容按需收起且入口可发现 | [布局](https://developer.apple.com/cn/design/human-interface-guidelines/layout) |
| **窗口与环境变化** | 依据内容何时放不下决定断点与重排，兼顾安全区、窗口缩放与支持的方向；主要操作保持首屏或就近可达，不把全幅背景误解为填满所有留白 | [布局](https://developer.apple.com/cn/design/human-interface-guidelines/layout) |
| **字体与阅读张力** | 用少量有明确对比的字阶组织层级；小字不用过细字重，数字区域使用等宽数字；原生端优先系统文本样式，Web 使用干净无衬线字体栈与可靠中文回退 | [字体排印](https://developer.apple.com/cn/design/human-interface-guidelines/typography) |
| **颜色与柔和表面** | 按语义角色使用颜色，亮暗模式分别校准表面明度与前景对比度；状态表达结合图标/文案，不单独依赖高饱和色块 | [颜色](https://developer.apple.com/cn/design/human-interface-guidelines/color) |
| **交互与物理反馈** | 优先平台习惯一致的控件；提供明确的悬停、按下微阻尼、加载与恢复路径；按操作频率控制动效时长 | [组件](https://developer.apple.com/cn/design/human-interface-guidelines/components)、[模式](https://developer.apple.com/cn/design/human-interface-guidelines/patterns) |
| **包容性与无障碍** | 满足对比度、200% 文字放大重排、足够命中区、键盘焦点与 `prefers-reduced-motion` 降级，详见 [无障碍检查](accessibility.md) | [无障碍](https://developer.apple.com/cn/design/human-interface-guidelines/accessibility) |

## 感知与操作参数的适用边界

以下是可调整的设计启发，不是数学美学定律。当前明确要求、品牌和组件基线优先；同一产品可以采用不同密度与表现方式。

- **多维美感与对齐秩序**：参考 VisAWI 研究（[Moshagen & Thielsch, 2010](https://doi.org/10.1016/j.ijhcs.2010.05.006)）与计算界面美学（[Miniukovich & De Angeli, 2015](https://doi.org/10.1145/2702123.2702575)），用户审美判断同时依赖简洁秩序（Simplicity）、主次张力（Diversity）、色彩协调（Colorfulness）与工艺完成度（Craftsmanship）。收敛无用途对齐轴、用明度差替代多重框线可降低轮廓噪点，但可计算指标仅能解释部分美感方差，不能替代实际画面观察。
- **OKLCH**：可用明度 L、色度 C、色相 H 组织表面和语义色，便于有方向地调整。它不保证任何色差都产生完全相同的主观观感；同 Alpha 也不等于同亮度。仍检查实际合成、色域、目标主题和文字对比。依据：[CSS Color 4](https://www.w3.org/TR/css-color-4/#ok-lab)。
- **极性对比与暗色可读性**：Web 对比度底线按 [WCAG 2.2](https://www.w3.org/TR/WCAG22/) 核对（普通文本 `>= 4.5:1`，大字与关键非文本 `>= 3:1`）。同时结合极性对比感知（参见 [APCA 研究](https://github.com/Myndex/SAPC-APCA)）规避暗色模式两类失真：避免 `#000000` 纯黑底配 `#ffffff` 纯白字引起眩光；暗色背景上的次级灰字即使擦边过 `4.5:1`，在细字重或 `<12px` 下仍易发虚，建议保持字号 `>= 12px`、字重 `450–500` 并在真实合成背景复核。
- **字阶与间距**：1.2–1.25 的字号倍率、1.5 左右的间距递进可作为起点；小字号差并不自动低于可觉阈值。结合字重、色彩和位置判断层级，不用全页最大/最小字号比推断每个组件是否清晰。
- **圆角与焦点**：内外圆角相减只适用于对应贴边、等距几何，边框和实际间距要算入；不能要求任意父子元素同心。主要任务应突出，但不强制 90/10 面积或单一主指标布局。
- **阅读行宽**：英文长文可从 60–70ch、行高 1.65–1.8 试起；中文及中英混排持续阅读参考 [W3C 中文排版需求（CLREQ）](https://www.w3.org/TR/clreq/)，宜按方块字版心从 `32–42em`、行高 `1.65–1.85` 试起，并检查混排标点、数字间距与基线协调。ch 是数字 0 的进宽，不能固定换算为 780px 或中文字符数，参见 [CSS 单位](https://www.w3.org/TR/css-values-4/#ch)。[WCAG 1.4.8](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html) 是 AAA 的可调整视觉呈现要求，不能写成所有网页的固定默认值。
- **目标获取与分组**：参考 [费茨模型及其条件](https://www.yorku.ca/mack/hhci2018.html)，减少重复动作的重定位并检查速度/误触。操作超过四项只是分组复查信号；[Cowan 的容量研究](https://memory.psych.missouri.edu/assets/doc/articles/2001/cowan-bbs-2001.pdf) 不是四按钮上限的证据，不能与希克定律或米勒研究混称。

## 二、 从“平庸毛坯”到“简约柔和”的 8 条量化微质感转换律（Aesthetic Craft Tokens）

以下数值是本 skill 在“简约柔和”方向下的可调整配方，不是 Apple HIG 或 WCAG 的官方数值要求，也不能凭数值命中证明界面美观。仅应用任务需要且获准改变的维度，已有品牌、组件与明确风格优先；文字、配色、命中区与动效仍须满足 [无障碍检查](accessibility.md)。

模型在去除了冗余小字后仍可能缺少层次。**Track A（存量 UI 精修）** 与 **Track B（新界面设计）** 可用以下 8 条标尺建立具体设计起点，再结合真实内容、平台与画面调整：

### 1. 三层柔和表面阶梯（3-Tier Soft Surface Elevation）
- **问题根源**：全页纯白 `#ffffff` 底板配 `#cccccc` 粗灰框，或暗色模式全页死黑 `#000000` 配刺眼白框，显得生硬廉价。
- **量化规则**：建立至少 3 层微妙的明度阶梯，让卡片与分组靠底色自然浮现：
  - **浅色参考阶梯**：`--bg-canvas: #f8fafc`（或暖调 `#faf9f6`） -> `--bg-surface: #ffffff`（主卡片/面板） -> `--bg-subtle: #f1f5f9`（内嵌槽/次级胶囊/代码块底）。
  - **深色参考阶梯**：`--bg-canvas: #0b0f17` -> `--bg-surface: #111827` -> `--bg-elevated: #1e293b`（悬浮卡/弹层，表面越靠前明度略微抬升，而非靠加深黑影区分）。

### 2. 圆角同心律（Optical Concentric Border Radius）
- **问题根源**：外层卡片与内部按钮/子块全部机械使用同一个圆角（如全写 `border-radius: 8px`），导致四角内边距在视觉上显得厚薄不均。
- **量化规则**：当外层容器（圆角 `R_outer`）包裹**贴边等距嵌套的矩形子块**（圆角 `R_inner`），且两者间距为 `P` 时，遵循 **`R_outer = R_inner + P`**（或允许 `±2px` 视觉容差）。**状态胶囊（`9999px`）与圆形头像属于独立语义几何，豁免此相减公式**。
  - **常用黄金组合**：外卡 `16px` + 内边距 `8px` -> 内块 `8px`；外卡 `14px` + 内边距 `6px` -> 内块 `8px`；紧凑工具条外框 `10px` + 内边距 `4px` -> 胶囊按钮 `6px`。

### 3. 微边框与双层弥散阴影（Hairline Borders & Layered Diffuse Shadows）
- **问题根源**：使用单层重黑阴影（如 `0 4px 10px rgba(0,0,0,0.3)`）或高对比度实线边框（`1px solid #d1d5db`），导致界面充满沉重的“网格线感”。
- **量化规则**：
  - **浅色表面**：边框使用极低透明度同色系线条 `1px solid rgba(15, 23, 42, 0.06)`，配合双层柔和阴影 `0 1px 2px rgba(15, 23, 42, 0.03), 0 6px 20px -4px rgba(15, 23, 42, 0.05)`。
  - **深色/悬浮表面**：外边框使用 `1px solid rgba(255, 255, 255, 0.07)`，并在卡片顶部叠加 `inset 0 1px 0 rgba(255, 255, 255, 0.06)` 模拟环境微高光。

### 4. 空间间距倍增梯度（Proportional Spacing Multiplier）
- **问题根源**：页面边距、卡片间距、卡片内边距、文字行距全部设为相近数值（例如到处都是 `12px` 或 `16px`），导致没有呼吸节奏，视觉成团。
- **量化规则**：严格遵循 **`外部区块间距 >= 1.5x 卡片内边距 >= 1.5x 内部元素间距`**（以 `4px` 为基准单位）：
  - **紧凑插件/工具面板**：组内控件间距 `6px-8px` -> 面板内边距 `12px-14px` -> 分组间距 `16px-20px`。
  - **标准阅读/工作台**：元素内间距 `8px-10px` -> 卡片内边距 `18px-24px` -> 区块间距 `28px-36px`。

### 5. 字阶张力与数字等宽对齐（Typographic Contrast & Tabular Numerals）
- **问题根源**：标题与正文字号仅差 `2px`（如 `16px` 标题配 `14px` 正文），去掉说明小字后页面失去主次；或者余额、Token 计数刷新时因字符宽度不同导致左右抖动。
- **量化规则**：
  - **三级清晰字阶**：每个卡片或区块最多使用 3 档字号——**主指标/区块标题**（字重 `600-700`，大号数字或标题配紧凑字距 `letter-spacing: -0.02em`）、**正文/主体项**（字重 `400-500`，行高 `1.5-1.75`，深灰 `#0f172a` 而非纯黑）、**元数据/单位标签**（字号 `12px-13px`，字重 `500`，柔和次级灰 `#64748b`，绝不低于 `11px`）。
  - **数字强制等宽**：所有金额、余额、Token 计数、题号、进度比分（`3/20`）、百分比、倒计时（`12:34`）与动态延迟读数，必须声明 `font-variant-numeric: tabular-nums`。

### 6. 状态色去刺眼化（Desaturated Semantic Tints）
- **问题根源**：成功、警告、错误或峰谷计费状态直接使用高饱和度纯绿（`#00ff00`）、纯红（`#ff0000`）作为背景块，视觉极其刺眼且破坏柔和感。
- **量化规则**：状态徽标（Badge/Pill）与提示条一律采用 **“10%-15% 透明度语义底色 + 1px 20% 透明度同色边框 + 高可读深色/亮色文字”**：
  - **浅色模式**：绿/低谷 `bg: rgba(16, 185, 129, 0.10); color: #047857`；红/高峰/异常 `bg: rgba(239, 68, 68, 0.10); color: #b91c1c`；琥珀警告 `bg: rgba(245, 158, 11, 0.12); color: #b45309`。
  - **深色模式**：底色透明度保持 `0.12-0.16`，文字提亮至 `300/400` 色阶（如 `#6ee7b7`、`#fca5a5`、`#fcd34d`），确保对比度 >= 4.5:1。

### 7. 视觉重心与操作层级（Focused Anchor & Button Hierarchy）
- **问题根源**：同一行或同一面板摆满 4-5 个同等实心填色的按钮，或者所有统计卡片长成一模一样的等分网格。
- **量化规则**：
  - **按钮三层权重**：每个操作区最多 **1 个实心主按钮（Primary Solid）**；次要并列操作（如“检查更新”“查看详情”）使用 **柔和浅底或微边框次按钮（Secondary Subtle/Outline）**；低频辅助操作（如“重置”“复制”）使用 **幽灵/图标按钮（Ghost/Icon）**。
  - **网格破除均质**：单任务界面突出 1 个主卡或主指标，将次要统计收拢为紧凑副格或次级横条；双栏对照或校对任务可保留相关的两个内容阅读面，但主确认操作仍只设 1 个视觉锚点。

### 8. 频率门控的微交互反馈（Frequency-Gated Micro-Motion）
- **问题根源**：要么毫无交互反馈像静态死图，要么给高频点击加上冗长的 `0.5s` 弹跳动画，或滥用 `transition: all` 引发不可控重排。
- **量化规则**：
  - **先判是否需要动效**：键盘高频切题、切标签或即时筛选以零延迟切换为优；仅保留必要的颜色/透明度微反馈，不强加位移动画。
  - **严格限定过渡属性**：**禁止 `transition: all`**，只显式过渡 `transform`、`opacity`、`background-color`、`border-color`、`color`；高频控件悬停与聚焦用 `120ms-160ms ease-out`，按下可加 `:active { transform: scale(0.98); }`，不改变外框布局尺寸；触屏悬停状态用 `@media (hover: hover) and (pointer: fine)` 隔离。
  - **中低频状态与弹层**：抽屉展开、弹层进入、扣费飘字使用 `180ms-260ms cubic-bezier(0.22, 1, 0.36, 1)` 柔和减速入场（退场略快于入场，约 `120ms-160ms`），弹层沿触发器设 `transform-origin` 并从 `opacity: 0; transform: scale(0.96) translateY(4px)` 起始，绝不从 `scale(0)` 突兀放大。

## 三、 补充规范来源与启发式评审

| 来源 | 何时补充调用 |
| --- | --- |
| [WCAG 2.2 快速参考](https://www.w3.org/WAI/WCAG22/quickref/) | 核对前景/背景对比度（普通文本 >= 4.5:1，大号文本与关键非文本 >= 3:1）、24x24 CSS px 命中区与键盘可达性 |
| [Material Design 3](https://m3.material.io/) | Android 与移动端组件行为中 HIG 未覆盖的触摸涟漪、底部抽屉或导航栏细节 |
| [Fluent 2](https://fluent2.microsoft.design/) | Windows 桌面宿主、高密度键鼠悬停与窗口边缘材质细节 |
| [Carbon](https://carbondesignsystem.com/)、[Ant Design](https://ant.design/docs/spec/introduce-cn) | 复杂数据表格、多条件筛选与企业级表单状态细节；仅借局部模式，不推导全站换库 |
| [Jakob Nielsen 易用性启发式原则](https://www.nngroup.com/articles/ten-usability-heuristics/) | 走查状态可见性、用户语言一致性、误操作撤销与高代价错误预防 |

## 用启发式原则补充评审

沿用户真实任务检查状态与操作结果是否明确、名称是否符合用户语言、选项是否可识别、误操作能否取消或恢复，以及高代价错误是否得到预防。将问题落到具体操作、受影响状态和预期结果，表单执行规则见 [组件与状态](components-and-states.md#表单文案与操作)。不为了展示原则增加常驻说明、确认步骤或删减任务必需信息。

## 数值、版本与资源

- 引用决定实现的数值时，保留平台与单位：Apple 逻辑点（pt）、Android 的 dp、Web 的 CSS px 与物理像素不可直接混同。
- [中文 HIG](https://developer.apple.com/cn/design/human-interface-guidelines/) 便于快速参考；涉及新特性或中英文差异时核对英文原页。
- 官方资源（[Apple Design Resources](https://developer.apple.com/design/resources/)、[SF Symbols](https://developer.apple.com/sf-symbols/)、[Apple Fonts](https://developer.apple.com/fonts/)）在嵌入或分发前须遵守其许可条款；Web 端优先使用系统字体栈 `-apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif` 与等宽栈 `ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace`。

## 可调整的明暗 CSS 起点

以下两套 Hex 模板可服务阅读、设置、紧凑工具与看板等场景，不是四套独立风格。按项目已有变量名映射，不直接覆盖全局主题；OKLCH 是上文介绍的可选调色方法，代码没有声称 Hex 与某组 OKLCH 数字精确等价。实心强调按钮使用 text-on-accent，不能默认两个主题都配白字。阴影、透明层与状态底色在真实背景下复核。

--padding-card 用于普通内容留白；仅在内层表面实际按 --padding-inset 等距贴边时，才用 radius-inner 的圆角计算。不能把 20px 内容内边距与 16px 外圆角当成可直接推导 10px 内圆角的同一几何关系。

### 浅色阅读与设置起点

```css
:root {

  --bg-canvas: #f7f7f5;
  --bg-surface: #ffffff;
  --bg-subtle: #f0efeb;
  --bg-elevated: rgba(255, 255, 255, 0.88);

  --text-primary: #18181b;
  --text-secondary: #52525b;
  --text-muted: #676770;

  --accent-primary: #2563eb;
  --text-on-accent: #ffffff;
  --accent-subtle: rgba(37, 99, 235, 0.10);
  --status-ok-bg: rgba(16, 185, 129, 0.11);
  --status-ok-text: #065f46;
  --status-warn-bg: rgba(245, 158, 11, 0.12);
  --status-warn-text: #92400e;
  --status-err-bg: rgba(239, 68, 68, 0.11);
  --status-err-text: #b91c1c;

  --border-hairline: 1px solid rgba(24, 24, 27, 0.07);
  --shadow-soft: 0 1px 2px rgba(24, 24, 27, 0.03), 0 6px 20px -4px rgba(24, 24, 27, 0.05);

  --radius-outer: 16px;
  --padding-card: 20px;
  --padding-inset: 6px;
  --radius-inner: calc(var(--radius-outer) - var(--padding-inset));
  --radius-pill: 9999px;
  --reading-measure: 66ch;
  --reading-measure-cjk: 38em;
  --ease-snappy: cubic-bezier(0.22, 1, 0.36, 1);
}
```

### 深色工具与看板起点

```css
:root[data-theme="dark"], .theme-dark {

  --bg-canvas: #0b0f17;
  --bg-surface: #111827;
  --bg-subtle: #1e293b;
  --bg-elevated: rgba(30, 41, 59, 0.85);

  --text-primary: #f1f5f9;
  --text-secondary: #94a3b8;
  --text-muted: #94a3b8;

  --accent-primary: #60a5fa;
  --text-on-accent: #0b0f17;
  --accent-subtle: rgba(59, 130, 246, 0.15);
  --status-ok-bg: rgba(16, 185, 129, 0.14);
  --status-ok-text: #6ee7b7;
  --status-warn-bg: rgba(245, 158, 11, 0.15);
  --status-warn-text: #fcd34d;
  --status-err-bg: rgba(239, 68, 68, 0.15);
  --status-err-text: #fca5a5;

  --border-hairline: 1px solid rgba(255, 255, 255, 0.07);
  --shadow-soft: inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 8px 24px -4px rgba(0, 0, 0, 0.45);

  --radius-outer: 12px;
  --padding-card: 10px;
  --padding-inset: 6px;
  --radius-inner: calc(var(--radius-outer) - var(--padding-inset));
}
```
