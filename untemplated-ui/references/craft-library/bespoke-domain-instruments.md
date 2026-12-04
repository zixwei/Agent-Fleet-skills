# 八大领域“去卡片化专属器物（Bespoke Instruments）”结构与 CSS 配方库

为什么普通模型生成的 UI 一眼像模板？因为它们把所有问题都翻译成**“侧边栏 + 若干个 `border-radius: 16px` 的白卡片（Card Grid）”**。高阶产品设计的核心秘诀是：**先问“这个工具在真实专业场景里是什么器物”，用专属结构代替万能白盒子。**

以下 8 套器物骨架均为零外部依赖的现代语义 HTML + 原生 CSS，实施时按任务取用匹配的 **1 套** 并结合所选色板与字阶微调，不生搬无关区块。

---

## 器物 1 · 精密遥测与多节点探针带（Telemetry Strip & Node Matrix）

**适用场景**：服务器探针、多机存活监控、三网延迟巡检、服务健康状态页。  
**反套路要点**：用**顶部全局健康胶囊横幅 + 高密度无卡片套娃的遥测分舱 + 主机存活与外部线路丢包视觉解耦**代替松散大白卡；低频日志/账单收折为单行手风琴。

```css
/* 遥测状态带与双层健康解耦骨架 */
.telemetry-banner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px 20px;
  padding: 12px 18px;
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
}
.node-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr));
  gap: 16px;
}
.node-bay {
  display: grid;
  grid-template-rows: auto auto 1fr;
  gap: 14px;
  padding: 18px 20px;
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: 14px;
}
/* 资源计量细轨：6px 克制高度 + 右对齐等宽数值 */
.meter-row {
  display: grid;
  grid-template-columns: 56px 1fr auto;
  align-items: center;
  gap: 12px;
  font-variant-numeric: tabular-nums;
}
.meter-track {
  height: 6px;
  border-radius: 999px;
  background: var(--bg-subtle);
  overflow: hidden;
}
/* 外部线路子舱：与主机自身存活圆点明确分离，异常项单独虚线警示 */
.carrier-strip {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px;
  padding-top: 12px;
  border-top: 1px solid var(--border-subtle);
}
.carrier-cell {
  padding: 10px 12px;
  border-radius: 8px;
  background: var(--bg-subtle);
  font-variant-numeric: tabular-nums;
}
.carrier-cell[data-degraded="true"] {
  background: var(--status-warn-bg);
  border: 1px dashed var(--status-warn-border);
}
/* 48 点采样新鲜度微色块轨 */
.sample-ticks {
  display: grid;
  grid-auto-flow: column;
  grid-auto-columns: minmax(3px, 1fr);
  gap: 2px;
  height: 12px;
}
```

---

## 器物 2 · 智识精读、错题积累与学术边注页（Distill Margin-Folio）

**适用场景**：法考/公考/外语错题本、文献精读、案例研习、笔记回顾库。  
**反套路要点**：借鉴学术期刊与 Distill 旁注排版——宽屏采用**“左锁高目录流 + 中舒适纸面正文（`34–42em`）+ 右边注解析轨”**；窄屏（`<840px`）自动退回**“目录 -> 纯净跟手横滑详情”**；标题元数据区首屏直达`[回看原题]`，文内配 1 条`✦ 核心结论锚定条`，底部绝不塞`<上一题 / 下一题>`工具栏。

```css
.folio-workbench {
  display: grid;
  grid-template-columns: 280px minmax(0, 1fr);
  height: 100vh;
  height: 100dvh;
  background: var(--bg-canvas);
}
.folio-index {
  border-right: 1px solid var(--border-subtle);
  overflow-y: auto;
  overscroll-behavior: contain;
  padding: 16px 12px;
}
.folio-stage {
  overflow-y: auto;
  overscroll-behavior: contain;
  padding: clamp(20px, 4vw, 44px);
}
/* 宽视口下正文与右侧旁注并置；中窄视口自动收折为单列 */
.folio-sheet {
  display: grid;
  grid-template-columns: minmax(0, 40em) minmax(200px, 240px);
  gap: 32px;
  max-width: 980px;
  margin: 0 auto;
  align-items: start;
}
@media (max-width: 1120px) {
  .folio-sheet { grid-template-columns: minmax(0, 40em); }
}
@media (max-width: 839px) {
  .folio-workbench { grid-template-columns: 1fr; height: auto; min-height: 100dvh; }
}
.folio-body {
  font-size: var(--fs-base);
  line-height: 1.78;
  text-wrap: pretty;
}
/* 跨行高亮批注：强制 clone 保证折行处圆角与边框完整闭合 */
.inline-annotation, mark.note-mark {
  padding: 1px 5px;
  border-radius: 4px;
  background: var(--mark-bg);
  border: 1px solid var(--mark-border);
  -webkit-box-decoration-break: clone;
  box-decoration-break: clone;
}
/* 一句话核心结论记忆锚点 */
.takeaway-callout {
  margin-top: 20px;
  padding: 12px 16px;
  border-left: 3px solid var(--accent);
  background: var(--bg-subtle);
  border-radius: 0 8px 8px 0;
}
```

---

## 器物 3 · 实体纸页校样、红线比对与脱敏台（Paper-on-Desk Proofing Galley）

**适用场景**：合同脱敏、原文与译文/修订稿对照、OCR 校对、作文批改工作台。  
**反套路要点**：拒绝把公文/合同撑满全屏白底当后台表格看！用**微灰桌面底板（Desk Canvas）托起带页边距与柔和层叠阴影的实体白纸（Paper Sheet）**；页眉粘性放置 **`< 上一处 3/14 下一处 >` 步进跳转器**；左侧边栏遵守**三段式防挤压契约**（队列列表 + 带实时命中计数的规则开关共享滚动区，仅主导出按钮吸底，确保 `1024×768` 下绝不把规则或队列挤成 `0px`）。

```css
.proofing-layout {
  display: grid;
  grid-template-columns: 272px minmax(0, 1fr);
  height: 100vh;
  height: 100dvh;
  background: var(--bg-canvas);
}
/* 三段式侧栏防挤压契约：上标题固定 + 中段(队列与规则共用滚动) + 底主动作固定 */
.proofing-sidebar {
  display: grid;
  grid-template-rows: auto minmax(0, 1fr) auto;
  border-right: 1px solid var(--border-subtle);
  background: var(--bg-surface);
  min-height: 0;
}
.sidebar-scroll-body {
  overflow-y: auto;
  overscroll-behavior: contain;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}
/* 桌面托纸页舞台 */
.desk-stage {
  display: grid;
  grid-template-rows: auto minmax(0, 1fr);
  min-width: 0;
  min-height: 0;
}
.galley-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 10px 20px;
  background: var(--bg-surface);
  border-bottom: 1px solid var(--border-subtle);
}
.galley-scroll {
  overflow-y: auto;
  padding: clamp(16px, 2.5vw, 32px);
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: clamp(14px, 2vw, 24px);
  align-items: start;
}
@media (max-width: 1100px) {
  /* 1024px 窄窗口优先压缩内边距保持双栏可读，或提供顺畅单栏对照切换，绝不横向溢出 */
  .proofing-layout { grid-template-columns: 236px minmax(0, 1fr); }
  .galley-scroll { padding: 14px; gap: 12px; }
}
.paper-sheet {
  background: var(--bg-paper, #fffdf9);
  border: 1px solid var(--border-subtle);
  border-radius: 6px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 8px 24px rgba(15, 23, 42, 0.04);
  padding: clamp(20px, 3vw, 40px);
  line-height: 1.8;
}
```

---

## 器物 4 · 触感边缘挂件与非模态紧凑插件窗（Tactile Edge Pod & Utility HUD）

**适用场景**：录屏悬浮球、计时器挂件、桌面 API 余额微卡、浏览器扩展侧窗/弹窗。  
**反套路要点**：控制窗必须是**贴合实际内容高度的非模态紧凑浮窗（严禁画成占满画面的重型后台大壳，也严禁在模拟桌面上刷无意义的英文鸡汤海报大字）**；挂件内部按钮保持单行图标或紧凑短词（绝不挤成两行竖排单字）；头顶反馈气泡根据视口上下左右余量自动翻转换边。

```css
/* 紧凑可拖拽挂件舱 */
.edge-pod {
  position: fixed;
  z-index: 40;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 10px;
  border-radius: 999px;
  background: var(--bg-hud);
  border: 1px solid var(--border-hud);
  box-shadow: 0 4px 16px rgba(15, 23, 42, 0.12), inset 0 1px 0 rgba(255, 255, 255, 0.14);
  user-select: none;
  touch-action: none;
  font-variant-numeric: tabular-nums;
}
/* 边缘自适应气泡：默认在上方，靠近视口顶边时翻到下方，靠近右/左边时水平对齐安全边 */
.pod-bubble {
  position: absolute;
  bottom: calc(100% + 8px);
  left: 50%;
  transform: translateX(-50%);
  white-space: nowrap;
  padding: 6px 12px;
  border-radius: 8px;
  pointer-events: none;
}
.pod-bubble[data-flip-y="bottom"] {
  bottom: auto;
  top: calc(100% + 8px);
}
.pod-bubble[data-align-x="end"] {
  left: auto;
  right: 0;
  transform: none;
}
.pod-bubble[data-align-x="start"] {
  left: 0;
  right: auto;
  transform: none;
}
/* 非模态贴合内容小窗：宽度受控、高度由内容自然撑开并设视口上限 */
.utility-window {
  width: min(460px, calc(100vw - 32px));
  max-height: calc(100dvh - 48px);
  display: flex;
  flex-direction: column;
  border-radius: 14px;
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  box-shadow: 0 12px 36px rgba(15, 23, 42, 0.12);
}
```

---

## 器物 5 · 无框分组控制台与异步任务舱（Grouped Inset Console）

**适用场景**：多供应商服务配置、订阅规则更新、AI 批改参数与长耗时任务队列。  
**反套路要点**：用 **Grouped Inset 同色系内嵌底块 + 1px 极淡内缩分割线** 取代“外框套卡片再套输入框边框”的三重黑框；双栏设置按**常态可见项**配平高度（默认折叠的扫码框/高级日志不预占半屏空白）；超过 5 秒的异步任务内置**实时已耗时读秒（`tabular-nums`）与真实中止入口**。

```css
.inset-group {
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  overflow: hidden;
}
.inset-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 12px 16px;
}
.inset-row + .inset-row {
  border-top: 1px solid var(--border-subtle);
}
/* 窄栏内禁止并排硬塞两个易截断的原生 select，低于 280px 自动单列满宽 */
.filter-pair {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(132px, 1fr));
  gap: 8px;
}
```

---

## 器物 6 · 细线对账单与高密度状态表（Hairline Ledger & Severity Rail）

**适用场景**：Token 消耗流水、传输记录明细、套餐档位公示对比、延迟排名表。  
**反套路要点**：砍掉表格外围厚重圆角框与斑马纹底色，改用**无外框顶底细线表 + 表头集中标注单位（如 `速度 (MB/s)`，单元格不再重复刷单位）+ 行首 `3px` 语义严重度竖条 + 行旁轻量算式 Popover**。

```css
.hairline-ledger {
  width: 100%;
  border-collapse: collapse;
  font-variant-numeric: tabular-nums;
}
.hairline-ledger th {
  text-align: left;
  font-size: var(--fs-xs);
  font-weight: 600;
  color: var(--text-muted);
  padding: 10px 12px;
  border-bottom: 1px solid var(--border-strong);
}
.hairline-ledger td {
  padding: 11px 12px;
  border-bottom: 1px solid var(--border-subtle);
  vertical-align: middle;
}
.hairline-ledger th.num,
.hairline-ledger td.num {
  text-align: right;
}
/* 行内 3px 语义色条：比整行刷红绿底克制且高辨识度 */
.severity-cell {
  position: relative;
  padding-left: 16px;
}
.severity-cell::before {
  content: "";
  position: absolute;
  left: 4px;
  top: 8px;
  bottom: 8px;
  width: 3px;
  border-radius: 999px;
  background: var(--row-severity, transparent);
}
```

---

## 器物 7 · 时码轨道与分段标记工作台（Timecode Track & Chapter Deck）

**适用场景**：播客/视频剪辑摘要、会议录音重点回放、自动化流水线时序诊断。  
**反套路要点**：用**可视化比例分段色带（Segmented Timeline）+ 可点击时码锚点列表**代替死板的图文卡片，点击任一标记点同步高亮对应段落与时码游标。

```css
.timeline-ribbon {
  position: relative;
  display: flex;
  align-items: center;
  gap: 2px;
  height: 28px;
  padding: 4px;
  border-radius: 8px;
  background: var(--bg-subtle);
}
.timeline-segment {
  height: 100%;
  border-radius: 4px;
  background: var(--seg-color, var(--accent-soft));
  transition: opacity 140ms ease-out;
}
```

---

## 器物 8 · 专注阶段画布与非对称复盘格（Focused Stage & Asymmetric Bento）

**适用场景**：番茄钟与深度工作台、每日学习复盘、个人目标进度看板。  
**反套路要点**：践行“把大胆只花在一处”——首屏用 **1 个无干扰大字号主焦点舱（占 55%–65% 视觉权重）** 搭配 **右侧或下方的紧凑次级统计格**，彻底消灭“4 个一样大的统计卡片排一排”。

```css
.asymmetric-bento {
  display: grid;
  grid-template-columns: minmax(0, 1.65fr) minmax(260px, 1fr);
  gap: 16px;
  align-items: stretch;
}
@media (max-width: 839px) {
  .asymmetric-bento { grid-template-columns: 1fr; }
}
```
