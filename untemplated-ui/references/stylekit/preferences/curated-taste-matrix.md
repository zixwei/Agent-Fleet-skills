# StyleKit 148 款风格四级品味筛选与可用性适配矩阵

本表对 `references/stylekit/` 内全部 **148 款**公开风格（130 款视觉风格 + 18 款布局结构）完成全量人工品味与生产力可用性筛查，旨在同时解决两个极端问题：
1. **打破“默认白名单茧房”**：防止模型因只看少数常见 SaaS 词而跳过素材库，把所有新建界面都写成千篇一律的灰白/暖米圆角卡片；
2. **拦截“重装饰噪声翻车”**：防止模型在效率工具、阅读台账和监控面板中误选游戏 HUD、故障艺术或高眩光海报风，破坏可读性与长时间操作舒适度。

> **使用纪律**：选定任意 `slug` 后，必须实际读取对应的 `../references/styles/<slug>.md` 获取其原始约束，并按本表的**生产力柔化护栏**适配可读性与对比度（上游镜像文件原样保留，适配写在项目 CSS 中）。

---

## 一、 Tier S · 高阶生产力与内容器物严选池（36 款：6 大审美家族）

适用于日常高频工具、监控探针、阅读刷题、审阅校对、配置管理与数据台账。**做多方案设计（如“出三版方案”）时，3 套方案必须分别从以下不同的审美家族（Family 1–5）中取用视觉规格，并搭配不同的布局结构（Family 6 或 [高阶器物库](../../craft-library/bespoke-domain-instruments.md)），严禁在同一家族内仅做浅/深换皮。**

| 审美家族 | 严选 `slug`（共 36 款） | 核心器物气质与差异化特征 | 生产力落地柔化护栏（防生搬硬套翻车） |
| --- | --- | --- | --- |
| **F1 · 理性瑞士网格与工程秩序**<br>*(Rational Grid & Precision)* | `swiss-style` · `data-dense` · `minimalist-flat` · `monochrome` · `blueprint` · `github-style` · `developer-terminal` | 严格数学网格、1px 细分割线、零阴影或极克制阴影、左对齐分类导引线、等宽数字优先，彻底告别臃肿大圆角白卡 | `swiss-style` 将纯黑 `#000` / 纯红 `#f00` 柔化为石墨 `#141413` 与朱砂点缀 `#c8321e`；`blueprint` 作日常工具时改浅色制图纸 `#eef3f8` 配深钴蓝字 `#0f2238`，不整屏刷刺眼纯蓝底；`developer-terminal` 保持正文无衬线可读，仅状态/日志/指标用等宽字体 |
| **F2 · 学术纸本、边注手稿与人文编辑**<br>*(Archival Paper & Margin-Folio)* | `editorial` · `mobile-editorial` · `latex-paper` · `distill-style` · `notion-style` | 纸张级阅读呼吸感、清晰字阶张力、右侧边栏旁注（Margin Notes）、文内跨行批注与章节锚点，极适合错题本、法条合同、文献精读 | `latex-paper` 在屏幕端须放宽行高至 `1.7–1.85`、中文版心取 `34–42em`，中文正文禁用西文斜体；`distill-style` 在 `<1024px` 视口将右侧边注自动收折为行内可展开批注块，防窄屏挤压正文 |
| **F3 · 北欧自然、东方留白与温润器物**<br>*(Nordic & Quiet Organic)* | `scandinavian` · `japanese-fresh` · `warm-organic` · `natural-organic` · `wabi-sabi` | 低饱和矿物/桦木/亚麻中性色阶、舒展组间距、克制的自然色状态点缀，适合长期专注写作、个人知识整理与复习回顾 | **反二代俗套护栏**：严禁无脑滑向“暖米底 + 鼠尾草绿圆角卡片 + 拾X/隐X命名”；优先结合无框分栏或纸页台账结构，`wabi-sabi` 禁用降低对比度的残缺灰字（正文对比度仍须 `>=4.5:1`） |
| **F4 · 精密微光、触感微工具与现代桌面**<br>*(Tactile HUD & Micro-Utility)* | `linear-style` · `macos-vibrancy` · `soft-utility` · `korean-minimal` · `bauhaus` | 紧凑外框、1px 顶部内高光、胶囊分段开关、精密图标对齐与几何功能分区，极适合悬浮插件、录屏计时挂件、API 用量浮窗 | `macos-vibrancy` 半透毛玻璃必须配高不透明度底托保证复杂背景下正文 `>=4.5:1`；`bauhaus` 仅借用几何分栏与单点原色锚点，禁止把工具面板画成色块拼贴画 |
| **F5 · 清爽商业与可信系统台账**<br>*(Trustworthy Ledger & System)* | `stripe-style` · `apple-style` · `corporate-clean` · `fluent-design` · `shopify-clean` · `material-design` | 清晰信息层级、柔和分组内嵌表面（Grouped Inset）、高可预期表单与账单对账秩序，适合多源设置、订阅账单、团队控制台 | 避免把所有字段套进三层嵌套白卡片；设置项优先用分组底色块 + 极淡内缩分割线，账单表用无外框细线台账（Hairline Ledger） |
| **F6 · 高阶正交布局结构（Layout）**<br>*(8 款结构型规格)* | `split-screen` · `bento-grid` · `asymmetric-grid` · `magazine-grid` · `holy-grail-layout` · `dashboard-layout` · `sidebar-fixed` · `timeline-vertical` | 决定页面宏观空间拓扑（双栏对照、主次异构 Bento、非对称主从、时间轴流、固定侧栏工作台），与 F1–F5 视觉规格正交组合 | 只按真实任务取必要区域，**严禁照搬骨架里的营销顶栏、假搜索框、假头像或页脚外链**；`sidebar-fixed` 高度受限时遵守三段式防挤压契约 |

---

## 二、 Tier A · 品牌专题、数字策展与视觉叙事池（31 款）

适用于独立专题页、作品集、产品发布页、书影音画廊、个人空间主页，或在多方案探索中需要提供 **1 套强表现张力候选方案** 的场景。用于生产力工具时必须收敛字号跨度与动效幅度：

- **版式与画廊张力（12 款）**：`studio-bold` · `gallery-dark` · `swiss-poster` · `luxe-lookbook` · `luxury-retail` · `fresh-market` · `oversized-typography` · `kinetic-typography` · `horizontal-gallery` · `masonry-flow` · `card-stack` · `dark-mode`
- **人文、年代与印刷质感（11 款）**：`zen-garden` · `ink-wash` · `terracotta` · `dark-academia` · `mid-century-modern` · `risograph` · `constructivism` · `art-deco` · `neo-brutalist-soft` · `f-pattern-layout` · `z-pattern-layout`
- **现代材质与叙事滚动（8 款）**：`liquid-glass` · `glassmorphism` · `modern-gradient` · `launch-keynote` · `marble-luxury` · `immersive-photo` · `parallax-editorial` · `scrollytelling`

> **护栏**：`neo-brutalist-soft` 的实线边框须控制在 `1–1.5px` 石墨色与小偏移阴影（`2px 2px 0`），不画粗黑调试框；`terracotta` 与 `dark-academia` 注意检查次级灰字对比度；`liquid-glass` / `glassmorphism` 严禁在密集数据表正文下铺高噪点彩色光斑。

---

## 三、 Tier B · 受控情绪、手作与触感组件池（23 款）

仅在产品题材本身明确指向**手作记账、儿童/轻生活应用、复古硬件拟物控件（如录音机按键/旋钮局部借鉴）或情绪打卡**时按需取用，不作为通用办公或开发者工具的默认皮肤：

- **局部触感与柔和消费级（10 款）**：`skeuomorphism`（适合提取物理旋钮、拨杆、磁带计数器局部触感，勿整页仿皮革木纹） · `soft-ui` · `neumorphism`（**严禁无边框纯阴影按钮**，交互控件必须保留 `1px` 可辨边界） · `claymorphism` · `pastel-ui` · `kawaii-minimal` · `warm-dashboard` · `dopamine-design` · `tropical-paradise` · `geometric-bold`
- **纸艺、手绘与年代情怀（13 款）**：`paper-craft` · `sketch-style` · `watercolor-style` · `watercolor-art` · `hand-drawn-doodle` · `collage-art` · `solarpunk` · `cottagecore` · `retro-vintage` · `frutiger-aero` · `memphis` · `neo-brutalist` · `neo-brutalist-playful`

---

## 四、 Tier X · 生产力与阅读工具默认隔离池（58 款：点名才启用）

以下 58 款属于**强世界观游戏 UI、赛博霓虹、故障/酸性实验艺术、重度历史纹样或高能耗全屏视频壳**。除非用户在提示词中**明确点名对应风格或游戏/动漫/艺术题材**，否则在常规 Web 应用、移动端工具、学习工作台与管理面板中**一律禁止选用**：

- **游戏、动漫与幻想 HUD（20 款）**：`arcade-crt` · `cel-shading` · `cyber-anime` · `cyber-wafuu` · `cyberpunk-neon` · `ghibli-style` · `gothic-lolita` · `jrpg` · `magic-circle` · `mecha` · `neon-samurai` · `neon-tokyo` · `pixel-anime` · `pixel-art` · `sci-fi-hud` · `shoujo-manga` · `steampunk` · `vhs-aesthetic` · `visual-novel` · `witchcore`
- **极端实验、故障与反可用性（14 款）**：`acid-graphics` · `anti-design` · `broadcast-glitch` · `brutalist-web` · `cubism` · `generative-art` · `glitch-art` · `graffiti-street` · `holographic` · `kinetic-constructivism` · `maximalism` · `op-art` · `pastel-goth` · `surrealism`
- **重度戏剧化年代、艺术画派与民俗节庆（18 款）**：`african-textile` · `art-nouveau` · `comic-style` · `cyber-chinese` · `film-noir` · `gothic` · `impressionist-oil` · `indian-festive` · `islamic-geometric` · `medieval-manuscript` · `outrun` · `pop-art` · `synthwave` · `ukiyo-e-digital` · `vaporwave` · `victorian-botanical` · `y2k`
- **高干扰营销巨幕与着色器背景（6 款）**：`cinematic-video-hero` · `full-page-scroll` · `hero-fullscreen` · `neon-gradient` · `particle` · `shader-gradient`
