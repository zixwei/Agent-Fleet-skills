# 20 款领域任务加速器与防翻车微工艺组件配方

高阶 UI 与普通 AI 作品拉开代差的关键，除了宏观去卡片化结构，还在于**“主动帮用户省一步操作的领域任务加速器（Task Accelerators）”**与**“经得起窄视口和连击考验的微工艺”**。按任务性质挑选 1–3 个自然融入，不强塞无关控件。

---

## 一、 主动提效的领域任务加速器（1–10）

1. **带实时命中计数的规则开关 / 筛选胶囊（Scented Toggle & Facet Count）**  
   - *痛点*：光秃秃摆一排 `[x] 姓名`、`[x] 身份证` 开关，用户不知道文档里到底有没有这项内容。  
   - *高阶做法*：在开关或分类标签右侧用柔和等宽数字标出实时命中数（如 `姓名 · 8`、`身份证 · 2`、`0` 项置淡），切换开关立即联动正文高亮与汇总计数。
2. **长文校对 / 搜索 / 批注的步进定位器（Hit Stepper `< ↑ 3/14 ↓ >`）**  
   - *痛点*：长合同或长日志标了 14 处高亮，却让用户自己滚屏大海捞针。  
   - *高阶做法*：在审阅区页眉右侧放置紧凑的 `[↑] 3 / 14 [↓]` 步进组（配 `tabular-nums`），点击即 `scrollIntoView({ behavior: "smooth", block: "center" })` 并给当前命中项加焦点描边。
3. **详情页标题区的首屏回源锚点（Above-the-Fold Context Return）**  
   - *痛点*：错题精读或摘录卡片把`[回看原题语境]`埋在几千字解析最底下，首屏根本看不见。  
   - *高阶做法*：将来源标签与 `[↗ 原题语境]` 紧凑放在标题正下方的元数据行，首屏一眼可点。
4. **单行精华结论锚定条（1-Line Takeaway Strip）**  
   - *痛点*：大段解析字号一样大，扫读抓不住重点。  
   - *高阶做法*：在正文上方或解析首行提取一条 `3px` 左色条修饰的简短核心结论（如 `✦ 区分关键：是否已着手实行犯罪行为`），不加花哨大卡片框。
5. **表格行旁就近算式 / 明细微浮层（Anchored Breakdown Popover）**  
   - *痛点*：看某笔费用怎么算出来的，点一下弹出遮住全屏的模态大框。  
   - *高阶做法*：使用原生 `popover` 或相对于触发按钮定位的紧凑微浮层，就近展示 `未缓存输入 × 单价 + 输出 × 单价 = 本行小计`，按 `Esc` 或点外部即收。
6. **表头单位收敛与列右对齐（Header Unit Consolidation）**  
   - *痛点*：每行单元格重复写 `12.4 MB/s`、`8.1 MB/s`、`0.0 MB/s`，视觉嘈杂。  
   - *高阶做法*：表头写 `速度 (MB/s)`，单元格只右对齐渲染等宽数值 `12.4`、`8.1`、`—`（异常与 `0` 严格区分）。
7. **长耗时异步任务的读秒与真中止条（Elapsed Timer & Abort Bar）**  
   - *痛点*：AI 批改或批量测速耗时数十秒，只转一个死圈，用户以为卡死。  
   - *高阶做法*：超过数秒的任务显示 `正在校验节点 (已完成 18/48 · 已用时 00:12)` + `[取消任务]`（绑定 `AbortController` 或真实状态回滚，取消后保留已有结果不白屏）。
8. **双层健康度解耦指示（Host Alive vs. Route Degraded）**  
   - *痛点*：电信线路丢包 20%，却把整台正常运行的服务器卡片刷成红底报错，引发误判。  
   - *高阶做法*：主机标题维持绿色在线点 `● 运行正常`，仅在下方对应运营商单元格用琥珀色虚线框标注 `丢包 20%`。
9. **桌面端无感键盘快捷键微提示（Quiet Keycap Hints）**  
   - *高阶做法*：在桌面高频切题、步进或搜索框右侧用极克制的 `1px` 浅框 `<kbd>J</kbd> <kbd>K</kbd>` 标注键盘通道，触屏视口下通过 `@media (pointer: coarse)` 自动隐藏。
10. **内联紧凑空态条（Inline Quiet Empty State）**  
    - *痛点*：某个子模块（如“近期告警”或“未录入续费价格”）为空时，画一个占高 `220px` 的大插画空盒子。  
    - *高阶做法*：用单行 `40px` 高的柔和灰条说明现状并配右对齐 `[填写]` 小按钮（如 `暂未填写续费价格与到期日 · [填写]`）。

---

## 二、 防崩坏与微质感工程组件（11–20）

11. **扩充至 `>=28×28px` 点击热区的无障碍复选框行（Label-Wrapped Checkbox）**  
    ```css
    /* 严禁裸写 15x15px 的孤立 input[type="checkbox"] 导致热区违规 */
    .check-item {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      min-height: 32px;
      padding: 4px 8px;
      border-radius: 6px;
      cursor: pointer;
    }
    .check-item input[type="checkbox"] {
      width: 18px;
      height: 18px;
      margin: 0;
    }
    ```
12. **窄侧栏防截字原生下拉框（Overflow-Safe `<select>`）**  
    - 侧边栏宽度 `<280px` 时，**严禁同行并排塞两个 `<select>`**（极易把“全部罪名 / 专题”硬截成“全部罪名 / 专”）；一律改为上下单列满宽或折叠进筛选 Popover，并设 `min-width: 0; max-width: 100%; text-overflow: ellipsis`。
13. **侧栏三段式防挤压契约（Sandwich-Safe Sidebar）**  
    - 固定 `100dvh` 高度的侧栏同时包含“顶部标题 + 文档/任务列表 + 规则/参数开关 + 底部导出按钮”时，必须将**列表与规则放进同一个 `minmax(0, 1fr)` `overflow-y: auto` 滚动体内**（或给上列表加 `max-height: 40vh`），绝不让上下两块在 `768px` 矮屏下把中间层挤成 `0px`。
14. **固定列表高度防半行“腰斩”（Clean Scroll Clipping & Fade Hint）**  
    - 紧凑浮窗内的列表使用 `max-height` 滚动而非写死截在半行文字腰部的死高度，内边距留足行高整数倍余量。
15. **父容器重绘不重置的独立层连击飘字（Detached Floating Toast Layer）**  
    - 高频连击（如连续打标记、连续扣费跳字）的 `@keyframes` 飘字必须挂载在**不被主状态重绘 `innerHTML` 清空的独立浮层容器**中，每条带微小的水平/纵向错位偏移，动画 `animationend` 后自行移除节点。
16. **完整包围盒视口夹紧与四向翻转气泡（Clamped Drag & 4-Way Flip）**  
    - 可拖拽挂件在 `pointermove` 与 `resize` 时按 `clamp(margin, pos, innerWidth - rect.width - margin)` 夹紧；当 `rect.top < bubbleHeight + 16` 时自动将头顶气泡翻转至挂件下方。
17. **防止单字竖排“面条字”的时间轴/标签保护（Anti-Vertical-Noodle Guard）**  
    - 右侧动态列表、操作按钮与状态列必须为文本容器保留合理最小宽度或 `flex: 1 1 12rem`，短状态词加 `white-space: nowrap`，杜绝因窄列挤压断成一串单字竖排。
18. **触屏模拟容器隐去粗灰原生滚动槽、留足底栏余量与轻量音频合成（Clean Touch Scrollport & Lightweight Audio）**  
    - 移动端的横向胶囊筛选轨、横向节点选择器与滑动切卡视口必须设置 `scrollbar-width: none`（配合 `::-webkit-scrollbar { display: none; }`），避免深色或卡片背景露出突兀的浅灰横向滚动条；桌面长表格采用 `6px` 细滑块滚动条。页面有固定底栏时，主滚动区底部预留 `padding-bottom: calc(var(--bottom-bar-h, 64px) + 16px + env(safe-area-inset-bottom, 0px))`；离线演示音频统一使用运行时 `Web Audio API` 合成，严禁内联 `>100 KB` 未压缩 WAV Base64 撑爆单文件体积。
19. **产品画面外的正交多方案对比顶栏（External Scheme Switcher Bar）**  
    - 当单文件交付 2–3 套设计方案供用户对比时，把方案切换器做成**位于产品画布外侧顶部的独立深/浅细控制条**（标明：`方案切换 [A 瑞士矩阵] [B 边注纸页] [C 紧凑微舱] · 当前取舍说明`），**绝不混进产品自身的导航栏里冒充业务菜单**，且切换方案时保持同一条选中数据不丢失！
20. **`file://` 受阻时的零安装本地 HTTP 真实取证配方（Zero-Install HTTP Gate）**  
    - 当宿主浏览器禁止打开 `file://` 本地文件时，严禁安装 `jsdom` 或手写假 DOM 跳过看图；直接在后台启动本机只读临时服务：
      ```powershell
      python -B -X utf8 -m http.server 0 --bind 127.0.0.1 --directory "<交付目录>"
      ```
      读取实际监听端口后，用内置浏览器或无头 Chrome/Edge 在 `1440×900` 与 `1024×768`（移动端加 `393×852`、`360×800`）真实打开页面、运行 `inspectAestheticCraft()` 并截图目视检查首屏无截字、无半行腰斩、无夹心层坍塌，验收完毕立即关闭临时服务进程。
