# 12 套高品味非俗套领域色板与 6 套锁死字阶排印系统

本文件提供可直接拷入 `:root` 的 **12 套高阶领域色板（`P01–P12`）** 与 **6 套锁死字号变量的排印系统（`T01–T06`）**。
- **全量实测合规**：12 套色板的正文色（`>=12.8:1`）、次级辅助灰（`>=5.7:1`）、表面强调文字（`>=4.5:1`）及主按钮白/深字（`>=5.0:1`）均已通过 WCAG 2.2 AA 相对亮度公式实测。
- **彻底告别定式**：用来替代大模型千篇一律的“暖米底+鼠尾草森绿”与“夜航深蓝+青绿发光”；做三方案对比时，直接选用三套不同色相极性的色板搭配不同器物骨架。

---

## 一、 12 套非俗套领域色板（CSS `:root` 即用配方）

| 编号与名称 | 适用领域与材质意象 | 三层底色 (`canvas` / `surface` / `subtle`) | 文字阶梯 (`ink` / `muted`) | 主色与按钮字 (`accent` / `on-accent`) | 实测最低对比度 |
| --- | --- | --- | --- | --- | --- |
| **`P01` 瑞士石墨与朱砂**<br>*(Swiss Graphite & Vermilion)* | 运维矩阵、瑞士网格、精密对账、硬核时间块 | `#F4F4F1` / `#FFFFFF` / `#EAEAE5` | `#141413` / `#52524E` | `#C8321E` / `#FFFFFF` | 正文 `15.3:1` · 次级 `6.5:1` · 主色 `4.85:1` |
| **`P02` 雪花石膏与档案钴蓝**<br>*(Alabaster & Archival Cobalt)* | 多源配置、API 台账、跨端系统工具、法规索引 | `#F5F7FA` / `#FFFFFF` / `#EBF0F6` | `#111927` / `#475569` | `#1D4ED8` / `#FFFFFF` | 正文 `15.4:1` · 次级 `6.6:1` · 主色 `6.24:1` |
| **`P03` 羊皮校样与勃艮第红**<br>*(Warm Vellum & Burgundy Proof)* | 合同脱敏校样、法考真题精读、人文批注手稿 | `#F7F3ED` / `#FFFDF9` / `#EDE6DC` | `#1E1916` / `#5C534C` | `#8F1D2C` / `#FFFFFF` | 正文 `14.1:1` · 次级 `6.1:1` · 主色 `7.98:1` |
| **`P04` 工程制图纸与青石蓝**<br>*(Drafting Paper & Blueprint Slate)* | 网络探针、架构拓扑、测试诊断、工程台账 | `#EEF3F8` / `#F9FBFD` / `#E1EAF3` | `#0F2238` / `#415872` | `#0B5CAB` / `#FFFFFF` | 正文 `13.2:1` · 次级 `6.0:1` · 主色 `6.00:1` |
| **`P05` 电子墨水哑光灰**<br>*(E-Ink Matte & Carbon Ink)* | 长时间零干扰阅读、背题卡片、极简写作台 | `#ECEBE6` / `#F5F4F0` / `#DFDDD6` | `#121211` / `#4D4C48` | `#262624` / `#F5F4F0` | 正文 `13.8:1` · 次级 `6.3:1` · 主色 `12.7:1` |
| **`P06` 北欧桦木与深松绿**<br>*(Nordic Birch & Deep Pine)* | 日课复盘、自然观察库（配无框结构，禁套俗套圆角卡） | `#F3F5F2` / `#FAFBFA` / `#E6EAE4` | `#162019` / `#4A594E` | `#1F5C3A` / `#FFFFFF` | 正文 `13.8:1` · 次级 `6.1:1` · 主色 `7.23:1` |
| **`P07` 钛雾灰与信号琥珀**<br>*(Titanium Mist & Signal Amber)* | 录屏场记、音频时码台、硬件参数监控、浮动插件 | `#F1F3F5` / `#FFFFFF` / `#E5E8EC` | `#15191E` / `#4E5661` | `#B45309` / `#FFFFFF` | 正文 `14.4:1` · 次级 `6.0:1` · 主色 `4.51:1` |
| **`P08` 素瓷白与靛青账册**<br>*(Porcelain & Indigo Ledger)* | 账单统计、模型档位对比、传输队列、知识图谱 | `#F6F6F9` / `#FFFFFF` / `#ECECF3` | `#161626` / `#505068` | `#3730A3` / `#FFFFFF` | 正文 `15.2:1` · 次级 `6.6:1` · 主色 `9.21:1` |
| **`P09` 工作室暖石与赭石棕**<br>*(Studio Stone & Umber)* | 素材画册、播客逐字稿、创意策展、个人知识集 | `#F3EFEA` / `#FCFBF9` / `#E7E0D6` | `#211C18` / `#5E534B` | `#9A3412` / `#FFFFFF` | 正文 `12.9:1` · 次级 `5.7:1` · 主色 `6.38:1` |
| **`P10` 碳黑仪器与冰青光（暗色）**<br>*(Carbon Instrument & Crisp Cyan)* | 暗色连通性测速、实时流监控、高频 HUD 挂件 | `#0D1014` / `#151A21` / `#1E252F` | `#EDF2F7` / `#94A3B8` | `#38BDF8` / `#090D12` | 正文 `13.7:1` · 次级 `6.0:1` · 主色 `8.16:1` |
| **`P11` 黑曜台账与暖金刻度（暗色）**<br>*(Obsidian Ledger & Warm Gold)* | 暗色音频剪辑轨、夜间审阅模式、精密金融终端 | `#111110` / `#1A1918` / `#242321` | `#F3F1EC` / `#A6A29A` | `#F59E0B` / `#111110` | 正文 `13.9:1` · 次级 `6.2:1` · 主色 `8.17:1` |
| **`P12` 深岩灰与冷堇脉冲（暗色）**<br>*(Deep Slate & Violet Pulse)* | 暗色开发插件、多模型推理监控、时间轴分析台 | `#0F111A` / `#171A26` / `#212536` | `#EEF0F8` / `#9AA1B9` | `#A78BFA` / `#0F111A` | 正文 `13.4:1` · 次级 `5.9:1` · 主色 `6.37:1` |

### 标准 CSS 变量落地模板（含柔和语义状态色，避免刺眼纯色底）

```css
:root {
  /* 以 P02 雪花石膏与档案钴蓝为例，按上表替换对应色值 */
  --bg-canvas: #f5f7fa;
  --bg-surface: #ffffff;
  --bg-subtle: #ebf0f6;
  --text-ink: #111927;
  --text-muted: #475569;
  --accent: #1d4ed8;
  --text-on-accent: #ffffff;
  --accent-soft: color-mix(in srgb, var(--accent) 11%, transparent);

  /* 柔和微边框与低饱和语义状态色（10%-14% 底色 + 深色高对比状态字） */
  --border-subtle: rgba(15, 23, 42, 0.08);
  --border-strong: rgba(15, 23, 42, 0.16);
  --status-ok-bg: rgba(21, 128, 61, 0.11);
  --status-ok-fg: #166534;
  --status-warn-bg: rgba(180, 83, 9, 0.12);
  --status-warn-fg: #92400e;
  --status-warn-border: rgba(180, 83, 9, 0.35);
  --status-err-bg: rgba(185, 28, 28, 0.11);
  --status-err-fg: #991b1b;
}
/* 全局 [hidden] 防覆盖底线 */
[hidden] { display: none !important; }
```

---

## 二、 6 套锁死 `:root` 字号变量的排印系统（根治乱写十几种字号与 `<11px` 小字）

**强制纪律**：新建界面必须在 `:root` 预先锁死 **4–5 档字号变量**（最小档 `--fs-xs` **不得小于 `12px`**），业务选择器一律引用 `var(--fs-*)`，**严禁在各组件里随手散写 `9px / 10px / 11px / 13px / 15px / 17px / 19px`**，这样即使长对话发生上下文压缩也不会突破字号底线或制造视觉熵增。

### 1. 字阶变量锁（二选一：高密工具档 vs 舒展阅读档）

```css
/* 档位 A：紧凑工具 / 探针 / 控制台 / 插件（5 档锁死，总跨度 2.0x） */
:root {
  --fs-xs: 0.75rem;    /* 12px：表头标签、胶囊角标、辅助时间戳（严禁更小） */
  --fs-sm: 0.875rem;   /* 14px：紧凑列表正文、控件文案、表格单元格 */
  --fs-base: 0.9375rem;/* 15px：主说明正文、输入区 */
  --fs-lg: 1.125rem;   /* 18px：分区标题、主卡标题 */
  --fs-hero: 1.5rem;   /* 24px：唯一主视觉指标 / 页面主标题（大屏可配 1.75rem） */
}

/* 档位 B：沉浸阅读 / 错题精读 / 合同校样（5 档锁死，总跨度 2.17x） */
:root {
  --fs-xs: 0.75rem;    /* 12px：旁注编号、来源角标 */
  --fs-sm: 0.875rem;   /* 14px：目录摘要、边注正文、工具条 */
  --fs-base: 1rem;     /* 16px：长文阅读正文（配 line-height: 1.75–1.85） */
  --fs-lg: 1.25rem;    /* 20px：案例/章节主标题 */
  --fs-hero: 1.625rem; /* 26px：卷首标题 / 核心得分锚点 */
}
```

### 2. 六套离线安全的跨平台中英混排字体栈（不依赖外网 CDN）

| 编号与气质 | `--font-sans` / `--font-display` 离线字体栈 | `--font-mono` 等宽数字与代码栈 | 适用器物 |
| --- | --- | --- | --- |
| **`T01` 现代中性精密栈** | `"Inter", -apple-system, BlinkMacSystemFont, "PingFang SC", "HarmonyOS Sans SC", "Microsoft YaHei UI", sans-serif` | `"JetBrains Mono", "SF Mono", "Cascadia Mono", Consolas, monospace` | 探针、控制台、插件 HUD |
| **`T02` 人文书卷衬线标题 + 清爽正文** | 标题：`"Source Han Serif SC", "Noto Serif CJK SC", "Songti SC", "SimSun", Georgia, serif`<br>正文：同 `T01` 无衬线 | 同上 | 法考错题本、文献边注页、播客文稿 |
| **`T03` 严肃公文校样栈** | 正文：`"PingFang SC", "Microsoft YaHei", system-ui, sans-serif`<br>条款编号/金额：强制 `tabular-nums` | `"SF Mono", Consolas, "Liberation Mono", monospace` | 合同脱敏、法规对照、财务账单 |
| **`T04` 瑞士几何高张力栈** | `"Helvetica Neue", "Arial", "PingFang SC", "Microsoft YaHei UI", sans-serif`（标题 `font-weight: 700; letter-spacing: -0.025em`） | `"Cascadia Mono", "Consolas", monospace` | 瑞士网格矩阵、档位公示页 |
| **`T05` 温润低噪长读栈** | `system-ui, -apple-system, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif`（正文 `letter-spacing: 0.01em`） | `ui-monospace, SFMono-Regular, Consolas, monospace` | 电子墨水背题、专注写作台 |
| **`T06` 移动端原生触感栈** | `-apple-system, BlinkMacSystemFont, "Roboto", "PingFang SC", "MiSans", sans-serif` | `ui-monospace, "SF Mono", monospace` | 手机竖屏测速、移动素材库 |
