# OMNI-SADA 安全标准版本与证据映射

> 用途：固定报告所用标准版本，避免把不同标准的编号互相替代。状态核验日期：2026-07-13。本文只做分类和证据映射，不替代漏洞可达性验证。

## 1. 当前权威版本

| 标准 | 本 Skill 采用版本 | 用途 | 权威入口 |
|---|---|---|---|
| OWASP Top 10 | 2025；保留 2021 兼容映射 | Web 风险意识分类，不作为测试用例全集 | <https://owasp.org/Top10/> |
| OWASP API Security Top 10 | 2023 | API 风险分类与业务流覆盖 | <https://owasp.org/API-Security/editions/2023/en/0x11-t10/> |
| OWASP ASVS | 5.0.0 | Web/API 安全控制和白盒验证要求 | <https://owasp.org/www-project-application-security-verification-standard/> |
| OWASP WSTG | v4.2 stable | Web 动态测试用例；编号写成 `WSTG-v42-*` | <https://owasp.org/www-project-web-security-testing-guide/v42/> |
| OWASP MASVS/MASTG | 使用报告生成时的明确版本或 commit | 移动端与小程序宿主/H5/本地存储/通信验证 | <https://mas.owasp.org/> |
| FIRST CVSS | v4.0；必要时并列 v3.1 | 严重性向量与分值 | <https://www.first.org/cvss/v4.0/specification-document> |

## 2. 标准不得混用的规则

1. WSTG 是测试场景编号；OWASP Top 10 和 API Top 10 是风险分类。报告可以同时映射，但不得捏造 `WSTG-APIx`。
2. WSTG v4.2 没有 JWT 专属测试编号。JWT 使用 ASVS、OWASP JWT Cheat Sheet 和协议规范补证。
3. BOLA 是 `API1:2023`；BFLA 是 `API5:2023`；`API6:2023` 是 Unrestricted Access to Sensitive Business Flows。
4. CVSS v4.0 Base 向量必须写全 `AV/AC/AT/PR/UI/VC/VI/VA/SC/SI/SA`。不存在 `ATT` 基础指标。
5. ASVS 要求引用时固定版本，例如 `v5.0.0-1.2.5`；不得只写会随最新版漂移的裸编号。
6. “标准覆盖”只表示检查项已纳入计划；只有真实证据通过确认门才可写“已确认漏洞”。

## 3. Web/API 检查映射

| 检查族 | WSTG v4.2 / ASVS | API Top 10 2023 | 五轮落点 |
|---|---|---|---|
| SQL/NoSQL 注入 | `WSTG-v42-INPV-05` 及其子测试 | API8 配置、API10 上游消费可作为关联风险 | R1 枚举输入，R2 source-to-sink/差异验证，R5 负向控制 |
| XML/XXE | `WSTG-v42-INPV-07` | API10 | R2 协议/解析器验证，R3 上游/异构协议拓展 |
| SSTI | `WSTG-v42-INPV-18` | 依业务入口映射 | R2 模板上下文与无害回显，R5 重放 |
| XSS | `WSTG-v42-INPV-01/02`、`CLNT-01` | API3 属性暴露可形成链 | R1 sink 枚举，R2 上下文验证，R3 DOM/H5/WebView 拓展 |
| CSRF | `WSTG-v42-SESS-05` | API6 敏感业务流 | R2 token/SameSite/Origin 验证，R4 状态机与重放 |
| 对象/功能授权 | `WSTG-v42-ATHZ-04` + ASVS V8 | API1 BOLA、API3 BOPLA、API5 BFLA | R1 权限矩阵，R2 A/B 对照，R4 属性/租户矩阵，R5 反证 |
| GraphQL | `WSTG-v42-APIT-01` | API1/API3/API4/API5 | R1 schema/入口，R2 鉴权与资源消耗，R3 alias/batch/subscription |
| CORS/Clickjacking | `WSTG-v42-CLNT-07/09` | API8 | R1 配置检查；仅在可证明安全边界影响时升级为正式漏洞 |
| 业务流/竞态 | ASVS V8/V11/V13 | API4、API6 | R2 业务不变量，R4 状态机/幂等/并发，R5 负向控制 |

## 4. 小程序与移动映射

### 4.1 小程序特有证据

- 小程序前端不等于可信边界：`openid`、`unionid`、`session_key`、手机号授权结果、价格、角色和云对象标识均须服务端校验。
- R1 记录主包/分包、页面、插件、域名、`wx.request`、云函数/数据库/存储、WebView、分享 scene 和订阅跳转。
- R2 建立账号—openid—租户—对象—动作矩阵，验证服务端二次鉴权、签名、支付回调和云权限。
- R3 拓展隐藏分包、历史域名、H5、插件、第三方 SaaS、相邻后端和不同云环境。
- R4 深挖状态机、重放、竞态、缓存、属性级越权与跨端信任；真实支付和真实业务数据修改禁止执行。
- R5 对每个确认项重放并设置正常、异常、错误归属等负向控制。

### 4.2 MASVS/MASTG 使用方式

报告记录实际采用的 MASVS/MASTG 版本或 commit，不复制可能漂移的旧编号。MASVS 用于控制组，MASTG 用于测试过程；微信平台特有 API 仍须结合服务端代码、真实请求和微信官方行为验证。

## 5. 九语言白盒映射

适用语言：Java、.NET、PHP、Go、Python、Node.js、C++、Ruby、Rust。

| 证据层 | 必须内容 | 禁止的确认方式 |
|---|---|---|
| 文件层 | 文件真实存在、语言/框架/构建系统识别 | 仅凭文件名猜技术栈 |
| 路由层 | 路由、方法、参数、鉴权、中间件、租户边界 | 只搜索 Controller 关键词 |
| 数据流层 | source→transform/validation→sink 完整调用链 | 只看到危险函数就确认漏洞 |
| 可达层 | 入口可达、配置生效、依赖版本解析、运行条件成立 | 只凭依赖声明或 CVE 名称 |
| 反证层 | 参数化、编码、白名单、类型约束、鉴权、事务、沙箱等是否阻断 | 忽略框架默认安全控制 |
| 运行层 | 能构建/运行时做最小无害验证；不能运行时明确静态置信度 | 伪造请求、响应或执行结果 |

## 6. CVSS v4.0 交付门

1. 先写事实：攻击路径、权限、交互、脆弱系统影响和后续系统影响，再生成向量。
2. Base 示例：`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`。
3. Threat、Environmental、Supplemental 指标与 Base 分开记录；Supplemental 不直接改变基础严重性。
4. 报告保存计算器名称/版本或官方计算链接、完整向量、分值和评估假设。
5. SRC 平台仍要求其自有等级时，并列展示“平台等级 / CVSS v4.0 / 业务影响”，不得相互冒充。

## 7. 版本漂移处理

- 执行新任务前，如网络可用，核对上述权威入口的稳定版本。
- 新版本未完成映射审查前保留旧版编号，并在报告写明版本；不得静默把旧编号解释为新标准。
- `references/update-mechanism.md` 的标准同步任务必须更新本文、SKILL/README 统计、四份提示词和验证器测试样例。
