# 案例索引与维护约定

本目录收录匿名化的历史经验摘要，每个案例独立存储，包含场景、已有证据与结果、可迁移的处理方法和适用边界。使用这些案例不需要访问原对话、私人研究报告或特定设备路径。

案例不是附带原始运行记录的复现实验，也不表示某个产品当前仍有问题。它们用于选择调查方向，不能直接证明新问题的根因；没有记录的验证不能补写为已通过。

## 按需选择

先在此定位症状，再只读取相关案例文件；不默认加载全部案例。开始设计时必须注意的常见错误已保留在 [skill 入口](../SKILL.md)，不能等读取案例后才应用。

- [C01：减小间距仍有大片空白](cases/c01-space-constraints.md)
- [C02：关闭概览后角色也变小](cases/c02-container-scaling.md)
- [C03：视口单位错误使空间结论反转](cases/c03-viewport-units.md)
- [C04：菜单裁切与触发器错位](cases/c04-popup-clipping.md)
- [C05：样式失效看起来像空间设计错误](cases/c05-style-mismatch.md)
- [C06：有些空白应保留，有些空壳应删除](cases/c06-purposeful-whitespace.md)
- [C07：外形缩小不等于点击区缩小](cases/c07-hit-targets.md)
- [C08：去掉小字不等于去掉所有辅助信息](cases/c08-necessary-copy.md)
- [C09：构建通过仍缺最终视觉核验](cases/c09-visual-evidence.md)
- [C10：首次进入快，连续操作仍卡顿](cases/c10-repeated-interaction.md)
- [C11：读过规则，预览仍替换原控件](cases/c11-scope-drift.md)
- [C12：内部隔离演变成多余管理功能](cases/c12-unnecessary-management.md)
- [C13：16 个组合通过仍缺局部证据](cases/c13-validation-coverage.md)
- [C14：空白承担等高的视觉关系](cases/c14-equal-height.md)

- [C15：换成独立 HTML 后偏离实装基线](cases/c15-preview-carrier.md)
- [C16：旧区删除了，原控件没有完整迁移](cases/c16-migration-parity.md)
- [C17：图标入口文字化，整组操作缺少布局核对](cases/c17-action-group.md)
- [C18：错误日志变成常驻按钮](cases/c18-contextual-actions.md)
- [C19：复制主题变量后仍与实装配色不一致](cases/c19-theme-source-mismatch.md)
- [C20：顶栏折行、小集合过度筛选与网格折行空洞](cases/c20-chrome-crowding-and-grid-void.md)
- [C21：主从列表失控拉长、同屏重名按钮与长耗时无反馈](cases/c21-master-detail-scroll-and-slow-task.md)
- [C22：手势替换按钮后缺单击路径，且子流程占用资产库导航](cases/c22-gesture-fallback-and-ia-slot.md)
- [C23：“举一反三”越界重绘未报障页、流内隐态占位与内层横滑死区](cases/c23-overreach-redesign-and-sticky-ghost-space.md)
- [C24：插件浮窗全屏留白、边缘气泡裁切、[hidden] 失效与重绘叠字](cases/c24-floating-plugin-void-clipping-and-hidden-override.md)
- [C25：多方案滑向“夜航/拾X”固定模板、侧栏三段挤压坍塌与 file:// 受阻盲交卷](cases/c25-template-collapse-and-blind-delivery.md)

## 新增与更新案例

- 保持案例编号稳定，新增案例使用新编号；更新内容时同步检查索引和相关专题链接。
- 每个案例必须独立说明场景、已有证据与结果、处理方法、适用边界。区分用户设计要求、模型提议、历史报告、实际观察和独立测试；未复现就明确说明。
- 将有价值的事实与必要上下文写进案例，不以“见某次对话”或外部私人文档代替正文。确需代码、截图或数据时，取得分享权限并脱敏后随案例存储，使用相对链接；不可分享的证据只保留不泄露隐私的摘要和证据限制。
- 去除身份信息、账户或业务数据、密钥、私人对话地址、内部服务地址和个人设备路径；示例改用明确的虚构值。公开且有必要的规范来源可保留公开链接。
- 不把单次比例、像素值、布局偏好或特定项目结论写成通用规则。新发现的习惯性错误若应在设计前避免，应提炼进入口或对应必读约束，不能只追加到案例末尾。
