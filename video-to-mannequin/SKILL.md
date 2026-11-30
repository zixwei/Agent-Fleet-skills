---
name: video-to-mannequin
description: >-
  将任意真人、多人舞蹈或卡通参考视频拆解并转换为高质感 3D 标准白模 / 多人红白模动作母版视频（含精确向上取整时长、标准睁眼眼神复刻、防内容审核误判着装策略、字幕水印净化与无损原音轨合回），并同步输出阶段 2 白模二创转绘提示词。适用于 Seedance 2.0 / 2.5 / 2.5 Flash、即梦、Renoise、ChatCut 等视频生成与参考编辑工作流；当用户要求制作白模视频、红白模视频、绿幕动作母版、去人物保留动作或白模转绘提示词时使用。
---

# Video to Mannequin（标准白模 / 红白模动作母版工作流）

把任意参考视频（单人、多人分批入画、或非人卡通形象）转化为干净、可复用的 **3D 哑光石膏/黏土白模或红白模动作母版视频**，并配套生成 **阶段 2 二创换人换背景转绘提示词**。

## 何时触发

- 用户提供视频并要求「转白模」「做白模视频」「生成红白模」「提取绿幕动作母版」「剥离人物与背景仅保留动作眼神」
- 用户要求为 Seedance 2.0 / 2.5 / 2.5 Flash、即梦、Renoise、ChatCut 编写白模转绘提示词或直接调用工具跑成片
- 用户希望用白模 / 红白模母版做单人或多人防串人二创转绘

---

## 核心工作流（5 步闭环）

### 第 1 步：视频探测与逐帧拆解（必须基于真实帧证据）

运行检查脚本提取元数据与缩略图网格，禁止盲猜人数、站位或入画时间：

```bash
python3 scripts/inspect_video.py "<source_video_path>" --out "<work_dir>"
```

必须确认并记录以下 6 项事实：
1. **画幅比例与分辨率**：映射为目标平台比例（如 `16:9`、`9:16`、`1:1`、`3:4`、`4:3`）。
2. **向上取整时长（Ceil Duration Rule）**：
   - 计算 `target_duration = ceil(source_duration)`（例如 `13.57s → 14s`、`9.73s → 10s`）。
   - **不要**使用会向下截断 1 秒的自动编辑时长；在提示词最后一段显式声明「`source_duration ~ target_duration` 完整播完末尾拍点并自然保持定格与微呼吸收尾」。
3. **人物数量与入画/出场时序**：精确记录所有角色数量、分批入画时间戳（如 `0.00-1.70s` 2 人 → `1.70-2.35s` 第 3 人滑入…）与最终队形顺序。
4. **C 位与体型转换判断**：
   - 单人 → **纯白模**。
   - 多人且存在明显 C 位 / 主角 → **红白模（C 位纯红 + 其余纯白）**，彻底锁死核心视觉焦点与防串人锚点。
   - 多人无主次（平等群舞） → **多人纯白模**（按完整队形从左至右锁定身份）。
   - 非人 / 卡通主角 → 默认转为**标准 3D 写实比例人类白模**（除非用户明确要求保留卡通体型）。
5. **道具与特效分级判断**：
   - **默认洁净素体**：彻底剥离头发、发饰、小发带、宽袖、裙摆、蕾丝等外轮廓（不要无故保留或放大丝带）。
   - **显著特色道具（仅按需保留）**：仅当画面存在与动作强绑定的核心道具（如长舞绸、折扇、兵器等）且用户需要时，按原尺寸与原附着位置单色白/红模化，严禁凭空拉长或改挂手臂。
   - **额外环境/能量特效**（火焰、烟雾、光效、粒子等）：**不做白模化特殊处理**，按原样自然保留或随背景移除。
6. **干扰物清点**：逐一列出需清除的顶部字幕、Emoji、贴纸、角落 `@` 水印、故障花屏与换装闪烁帧。

---

### 第 2 步：确定视觉标准与防风控安全规格

默认采用经实测验证的 **「标准 3D 黏土睁眼白模 + 基础 T 恤长裤 + 绿幕」** 规格（详细模板见 [references/stage1-prompt-templates.md](./references/stage1-prompt-templates.md)）：

| 维度 | 默认标准（已验证高过审 & 高还原） | 可选变体 |
|---|---|---|
| **主体结构** | 光滑连续的 3D 写实比例哑光石膏/黏土人类素体（无机械球关节环），光头无发、无肤色、无眉毛腮红彩妆 | 3D 球关节素体人偶（无五官蛋形头，极致过审兜底） |
| **眼睛与眼神** | **双眼自然清晰睁开**（严禁无故闭眼/眯眼），**白色眼白 + 深灰黑色清晰瞳孔与虹膜 + 利落上眼睑轮廓线**，精准复刻视线方向、眨眼与半垂/圆睁反差表情 | 完全无五官平滑蛋形头（纯剪影动作母版场景） |
| **标准着装** | 剪裁清晰、衣褶分明的**同色哑光圆领短袖 T 恤 + 修身长裤**（彻底规避同色紧身背心短裤被审核误判为裸露人体！） | 男/女基础打底套装（注意保留清晰衣领袖口边界） |
| **背景光影** | 均匀平整、无纹理、无绿溢的标准哑光绿幕无缝影棚（`Matte Studio Chroma Key Green`）+ 柔和棚拍漫反射主光与细腻 AO | 纯净无缝浅灰白色影棚（`Clean Matte Light-Grey Cyclorama`） |
| **音轨策略** | **模型侧静音生成（`audioGeneration: false`）+ 本地 FFmpeg 无损合回原音轨** | 网页端无版权语音素材可直接保留模型音频 |

更多踩坑规避细节（输出审核拦截、眯眼变睁眼、1s 前遮挡露边、丝带失控拉长等）见 [references/troubleshooting-and-safety.md](./references/troubleshooting-and-safety.md)。

---

### 第 3 步：双阶段提示词输出（每次必须成套交付）

无论用户是否直接调用模型生视频，每次均成套输出以下两段即用提示词：

1. **阶段 1 提示词（原视频 → 白模 / 红白模母版）**：
   - 按 [references/stage1-prompt-templates.md](./references/stage1-prompt-templates.md) 组装，包含精确分段时间戳、标准睁眼眼神规范、防风控 T 恤长裤规范、干扰物清除清单与 `ceil(duration)` 收尾段。
   - 若供用户手动粘贴到即梦 / Seedance / 其他平台，统一用通用引用 **`@视频1`**；若通过 Renoise MCP 直接提交，替换为实际 `@material:<id>`。
2. **阶段 2 提示词（白模 / 红白模母版 → 二创换人换背景）**：
   - 按 [references/stage2-restyle-templates.md](./references/stage2-restyle-templates.md) 自动匹配当前人数模式（单人 / 多人红白 C 位锁人 / 多人全白），附带素材职责分离与防串人规则。

---

### 第 4 步：执行生成与逐帧质检（当环境有视频生成工具时）

当用户要求直接生成（如通过 Renoise / ChatCut 等 MCP 工具）：

1. **先用快速低成本档位验证**：推荐首选 `Seedance 2.5 Flash`（`480p`、`duration = ceil(source_duration)`、显式原片比例、`audioGeneration: false`）。
2. **扣费前必须报价确认**：先调用费用预估工具并向用户展示预估积分与当前余额，获得明确确认后再提交任务。
3. **成片下载与多时间点抽帧验收**：
   - 检查实测时长 `>= source_duration` 且无异常截断。
   - 按关键节点抽帧（至少覆盖开头、各入画/表情切换点、结尾）+ 头部放大特写，人工/视觉核验：
     - 眼睛是否清晰睁开、视线方向准确（无误判眯眼）
     - 人物数量、入画时机与红白颜色是否全程锁定（无串色、无遮挡提前露边）
     - 原片字幕、水印、花屏、多余丝带/服装残影是否彻底清除
     - 若被内容审核拦截，参照 [references/troubleshooting-and-safety.md](./references/troubleshooting-and-safety.md) 定位并修正后再请用户确认重跑。

---

### 第 5 步：无损合回原音轨（默认交付双版本）

若原视频包含有效音轨，生成静音白模视频后立即执行无损合轨脚本（0 积分、无重编码损失、彻底避免 AI 重绘音频导致的走调或音乐版权拦截）：

```bash
bash scripts/mux_original_audio.sh "<silent_mannequin.mp4>" "<source_video.mp4>" "<output_with_audio.mp4>"
```

最终同时向用户交付：
- **带原音轨成片**（`*_with_audio.mp4`，直接观看验收与发布）
- **纯静音母版**（`*.mp4`，方便直接丢进下一轮白模二创工作流）

---

## 参考资料与案例

- 阶段 1 全场景提示词模板：[references/stage1-prompt-templates.md](./references/stage1-prompt-templates.md)
- 阶段 2 二创转绘提示词模板：[references/stage2-restyle-templates.md](./references/stage2-restyle-templates.md)
- 实测避坑与审核风控手册：[references/troubleshooting-and-safety.md](./references/troubleshooting-and-safety.md)
- 实战案例 1（16:9 5 人分批入画红白模 14s）：[examples/case1-multi-dance-redwhite.md](./examples/case1-multi-dance-redwhite.md)
- 实战案例 2（9:16 单人卡通转人类白模 10s）：[examples/case2-cartoon-to-human.md](./examples/case2-cartoon-to-human.md)
