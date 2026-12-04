# OMNI-SADA SRC、众测、漏洞赏金与漏洞数据源 Atlas

> 最后人工核验：2026-07-14。本文用于平台发现、政策核验、目标路由和报告适配，不把任何导航站条目视为永久授权。每次任务必须以目标平台当时的官方项目页、范围页和规则页为准。

## 1. 使用原则与来源优先级

1. **项目当前官方规则页**：in-scope/out-of-scope 资产、禁测动作、速率、账号要求、奖励和披露规则。
2. **平台官方文档**：平台通用流程、严重性模型、报告字段、Safe Harbor/善意研究要求。
3. **厂商 PSIRT/SRC 官方页**：产品漏洞、企业资产和供应链问题的专用入口。
4. **官方漏洞数据源**：CVE、NVD、CISA KEV、FIRST EPSS、OSV、GitHub Advisory、CNVD/CNNVD/NVDB。
5. **第三方导航/社区**：只发现候选平台和历史入口；必须回到官方页确认存续、域名、范围和规则。

不得根据历史文章、导航页面或模型记忆宣称“平台只收某类漏洞”“某资产必然在范围”“某类必然奖励”。内部 `SRC_SCORE >= 7` 只是进入 OMNI-SADA 确认池的必要门，不等于平台一定收录或付费。

## 2. 每个 SRC 任务的政策快照

在 `zc1/platform_policy_snapshot.md` 记录：

| 字段 | 要求 |
|---|---|
| 平台/项目 | 官方名称、项目ID或项目页 |
| 核验时间 | ISO 8601，含时区 |
| 官方规则URL | 直接规则页，不只写平台首页 |
| `scope_mode` | `EXACT_URL`、`EXACT_ORIGIN`、`HOST`、`ROOT_DOMAIN` 或 `CIDR` |
| in-scope | 域名、应用、版本、IP/CIDR、源码或硬件标识 |
| out-of-scope | 第三方、供应商、营销站、社工、DoS、自动扫描等 |
| 测试约束 | 速率、Header/邮箱标记、测试账号、时间窗、数据上限 |
| 不收类型 | Self-XSS、仅安全头、纯版本、无影响配置、重复/已知等 |
| 严重性 | 平台模型及版本；CVSS、VRT或自定义业务等级 |
| 报告字段 | 标题、资产、前置条件、复现、证据、影响、修复、附件 |
| 披露/Safe Harbor | 是否存在、适用条件、保密期 |
| 当前状态 | 开放、邀请制、私有、暂停、无法核验 |

规则页不可访问时不得猜测。将状态写为“无法核验”，只按用户明确授权执行，提交建议保持 `PENDING`。

## 3. 国内综合平台与公共入口

| 类型 | 官方入口 | 任务路由 |
|---|---|---|
| 国家网络空间安全云社区（NCC） | https://nccsec.cn/index | 进入具体活动/项目后再保存范围与规则；首页可达不代表任意资产授权 |
| CNVD 网络安全众测 | https://zc.cnvd.org.cn/project/index | 以项目状态、项目资产、测试时间和帮助页为准 |
| CNVD 漏洞报送 | https://www.cnvd.org.cn/ | 通用产品/行业漏洞协调；与众测项目分开处理 |
| 补天公益 SRC/专属 SRC/众测 | https://www.butian.net/ | 区分公益、厂商专属和定向众测，不跨项目复用范围 |
| 漏洞盒子/企业 SRC/众测 | https://www.vulbox.com/ | 先阅读具体项目页；自助、托管、公开、专业、私有项目规则不同 |
| 国家漏洞库 NVDB | https://www.nvdb.org.cn/ | 作为漏洞协调与数据源入口，按当前报送说明处理 |
| CNNVD | https://www.cnnvd.org.cn/ | 用于漏洞编号/公告交叉核验，不替代目标授权或可利用性验证 |
| CNVD 众测导航页 | https://zc.cnvd.org.cn/project/index | 只测试“进行中”且已获参与资格的项目 |

以下入口来自公开导航，任务时必须重新打开官方项目页确认：春秋云测 `https://www.ichunqiu.com/cqyc`、360 众测 `https://zhongce.360.net/`、雷神众测 `https://www.bountyteam.com/`、上海交大教育 SRC `https://src.sjtu.edu.cn/`。教育、政务、关基和定向护网项目必须以项目授权书/平台范围为最高项目规则。

### 3.1 NCC 当前规则路由（2026-02-03 版）

官方规则页：`https://nccsec.cn/rules`。NCC 同时存在漏洞列表、通用漏洞提交和安全众测项目；三者不得混用范围。

- 通用漏洞奖励当前聚焦 0Day，以及互联网未公开 PoC、存在大量受影响资产的重要 1Day；通用弱口令不在该类收录范围。
- 黑盒通用漏洞要求提供至少 10 个互联网受影响案例；白盒需提供代码审计/逆向过程、精确测绘语法、准确版本和最新版本证明，并按规则准备报告、PoC/EXP、待测程序和复现录屏。
- 通用型证明材料要求 2 周内并保留时间戳；事件型证明材料要求 3 天内并保留时间戳。
- SRC 测试环境、废弃/测试/长期未更新系统、强鉴权后台前置、低影响无实害问题、已公开漏洞、已在其他平台提交的漏洞等存在明确不收或降权条件。
- 事件型漏洞需要同时满足主体重要性、真实攻破后果和国家安全/国计民生/公共利益影响证据；不能仅凭单位名称抬高。
- Web 通用漏洞受影响案例不足 50 个时，规则说明通常只发积分、不发安全币及证书（知名产品例外）；原创证书另有 CVSS v4.0 和主体条件。
- 安全众测页面为 `https://nccsec.cn/crowdsourced-testing`；具体项目要求个人账号、实名/协议/报名与项目规则，只有报名成功且项目进行中才产生项目授权。

OMNI-SADA 对 NCC 输出必须增加：`ncc_route`（通用/事件/众测）、证据时效、原创/公开状态、受影响资产计数方法、精确测绘语法、主体证明、是否已投其他平台和项目报名状态。未满足时保持 `PENDING/REJECTED`，不得自动标“可收录”。

### 3.2 代表性企业规则快照

| 企业/平台 | 当前官方信息 | OMNI-SADA 适配 |
|---|---|---|
| 腾讯 TSRC | `https://security.tencent.com/uploadimg_dir/other/TSRC.pdf` 当前公开评分标准为 v3.5（2025-06-27）；专项众测可能要求预报备 | 保存标准版本与专项公告；禁止内网扫描/DoS，数据证明最小化，优先自有测试账号；SSRF 使用项目指定验证入口而非扫描内网 |
| 京东 JSRC | `https://security.jd.com/` 当前首页指向“外部威胁处理规则 V9.1”与 AI 安全收录公告 | 每次从首页进入最新版规则；同根因/同系统同类接口有合并与数量限制，报告先做根因归并和重复检查 |
| 字节 ByteSRC | `https://security.bytedance.com/src/` 当前说明收取中国区全线产品及服务的漏洞/情报 | “全线产品”仍需核验具体域名/第三方边界；保存项目页、产品归属与提交入口证据 |
| 百度 BSRC | `https://bsrc.baidu.com/` 同时提供漏洞提交和安全众测入口 | 常规漏洞与众测项目分开；众测必须读取项目期次/范围/报名状态 |
| OPPO OSRC | `https://security.oppo.com/cn/add` 提供 Web/移动/服务器、终端、IoT、隐私等评分标准；国际报告页说明 HackerOne 报送才具奖励资格，邮件报送不具奖励资格 | 记录 CN/Global 通道、受影响产品版本、PoC、附件和奖励资格；遵守修复前不披露及数据最小化 |
| 补天 | `https://www.butian.net/` 明确区分公益 SRC、专属 SRC、补天众测和安全情报 | 先选择产品线；公益提交不能替代专属/众测项目授权 |
| 漏洞盒子 | `https://www.vulbox.com/service` 区分普通、高级、私密众测及企业 SRC | 记录项目类型、研究者资格、范围、保密和平台审核流程 |

企业规则会变更，上表只提供路由基线。任务报告不得把本表日期后的规则变化静默覆盖为旧结论。

## 4. 国内企业 SRC/PSIRT 路由目录

本表是高价值官方入口目录，不声明当前一定开放或付费。运行时对选中的项目执行第2节快照。

| 行业/企业 | 官方入口 |
|---|---|
| 阿里巴巴 | https://security.alibaba.com/ |
| 蚂蚁集团 | https://security.alipay.com/ |
| 阿里本地生活 | https://asrc.alibaba.com/ |
| 京东 | https://security.jd.com/ |
| 腾讯 | https://security.tencent.com/ |
| 百度 | https://bsrc.baidu.com/ |
| 字节跳动 | https://security.bytedance.com/ |
| 美团 | https://security.meituan.com/ |
| 携程 | https://sec.ctrip.com/ |
| 滴滴 | https://sec.didichuxing.com/ |
| 货拉拉 | https://llsrc.huolala.cn/ |
| 小米 | https://sec.xiaomi.com/ |
| 360 | https://security.360.cn/ |
| 58同城 | https://security.58.com/ |
| 网易 | https://aq.163.com/ |
| 快手 | https://security.kuaishou.com/ |
| 哔哩哔哩 | https://security.bilibili.com/ |
| 爱奇艺 | https://security.iqiyi.com/ |
| 微博 | https://wsrc.weibo.com/ |
| OPPO | https://security.oppo.com/cn/ |
| vivo | https://security.vivo.com.cn/ |
| 荣耀 | https://security.hihonor.com/src/ |
| 华为 PSIRT/赏金 | https://bugbounty.huawei.com/ |
| 大疆 | https://security.dji.com/ |
| 海康威视 | https://www.hikvision.com/cn/support/CybersecurityCenter/ |
| 科大讯飞 | https://security.iflytek.com/ |
| 深信服 | https://security.sangfor.com.cn/ |
| 天融信 | https://src.topsec.com.cn/ |
| 统信软件 | https://src.uniontech.com/ |
| 银联 | https://security.unionpay.com/ |
| 微众银行 | https://security.webank.com/ |
| 平安 | https://security.pingan.com/ |
| 度小满 | https://security.duxiaoman.com/ |
| 顺丰 | https://sfsrc.sf-express.com/ |
| 中通 | https://sec.zto.com/ |
| 同程旅行 | https://sec.ly.com/ |
| 东方航空 | https://src.ceair.com/ |
| 蔚来 | https://niosrc.bugbank.cn/ |
| 理想汽车 | https://security.lixiang.com/ |
| T3出行 | https://security.t3go.cn/ |
| TCL | https://src.tcl.com/zh/index |
| 贝锐 | https://security.oray.com/ |
| UCloud | https://src.ucloud.cn/ |
| 金山办公 | https://security.wps.cn/ |
| 菜鸟 | https://sec.cainiao.com/ |
| 得物 | https://security.dewu.com/ |
| 贝壳 | https://security.ke.com/ |
| BOSS直聘 | https://src.zhipin.com/ |
| 智联招聘 | https://src.zhaopin.com/ |
| 有赞 | https://src.youzan.com/ |
| 哈啰 | https://src.hellobike.com/ |
| Soul | https://security.soulapp.cn/ |
| 途虎 | https://security.tuhu.cn/ |
| 东方财富 | https://security.eastmoney.com/ |
| 金山云 | https://kysrc.vulbox.com/ |
| 泛微 | https://weaversrc.vulbox.com/ |
| 人民教育出版社 | https://pep.butian.net/ |
| 奇安信 | https://qianxin.butian.net/ |

不要因为同一 IP、同一证书、同一备案主体、同一集团或导航站收录就自动扩权。只有项目政策或用户授权明确覆盖时才执行交互测试。

## 5. 国际漏洞赏金与 VDP 平台

| 平台 | 官方入口 | 特点与路由 |
|---|---|---|
| HackerOne | https://hackerone.com/directory/programs | 每个项目独立 scope/rewards/guidelines；区分 closed/open scope、bounty 与 VDP |
| Bugcrowd | https://bugcrowd.com/programs | 先读 Program Brief；使用当前 VRT/项目自定义优先级 |
| Intigriti | https://www.intigriti.com/researchers/bug-bounty-programs | 规则、资产、奖励和研究者资格按项目核验 |
| YesWeHack | https://yeswehack.com/programs | 公共/私有项目分开，按项目政策和地区要求执行 |
| Immunefi | https://immunefi.com/bug-bounty/ | Web3/智能合约为主，强调可导致资金/治理影响的 PoC 与项目专属规则 |
| Synack Red Team | https://www.synack.com/red-team/ | 邀请/审核制，不把公开厂商资产视为自动可测 |
| Open Bug Bounty | https://www.openbugbounty.org/ | 以协调披露为主，先核验其当前接收范围与网站所有者政策 |

国际平台共同执行顺序：读取项目页 → 记录 Safe Harbor/善意研究条件 → 锁定资产标识与奖励资格 → 读取禁止测试/数据上限 → 使用测试账号或平台 Header → 最小化证明 → 按平台严重性模型输出。平台通用 Safe Harbor 不会扩大项目 scope。

## 6. 重点厂商官方赏金/PSIRT

| 厂商 | 官方入口 | 交付重点 |
|---|---|---|
| Apple Security Bounty | https://security.apple.com/bounty/ | 产品/服务类别、完整技术说明、PoC、Target Flags（如适用） |
| Google Bug Hunters | https://bughunters.google.com/ | 选择具体 VRP，遵守该项目 rules 与产品范围 |
| Microsoft Bounty | https://www.microsoft.com/en-us/msrc/bounty | 选择具体 bounty program，不把一般 MSRC 报送自动视为奖励项目 |
| Meta Bug Bounty | https://bugbounty.meta.com/ | 按当前产品范围、测试账号与数据规则执行 |
| GitHub Bug Bounty | https://bounty.github.com/ | 分别读取 scope、targets、rules、rewards 与 ineligible submissions |
| Mozilla Security | https://www.mozilla.org/security/bug-bounty/ | 区分客户端、Web 与产品项目 |
| Zoom Security/VDP | https://www.zoom.com/en/trust/vulnerability-disclosure/ | 先读取当前漏洞披露政策和其中指向的提交通道；安全公告页只用于已修复漏洞核对，不是报送入口 |

厂商 PSIRT、产品 CVE 报送和 Web 赏金可能是三条不同通道；报告前必须选择正确入口，不能只按品牌名决定。

## 7. 官方漏洞与利用优先级数据源

| 数据源 | 官方入口 | OMNI-SADA 用法 |
|---|---|---|
| CVE Program | https://www.cve.org/ | CVE ID、CNA、状态和官方记录；编号存在不证明目标受影响 |
| NVD | https://nvd.nist.gov/ | CPE、CVSS、引用和版本范围；注意 Awaiting Analysis/Rejected/数据变更 |
| CISA KEV | https://www.cisa.gov/known-exploited-vulnerabilities-catalog | 已知在野利用优先级；不是漏洞确认条件 |
| FIRST EPSS | https://www.first.org/epss/ | 未来30天利用概率与百分位；不得替代影响或 CVSS |
| OSV | https://osv.dev/ | 开源生态、包版本和 commit 范围；与锁文件和运行可达性交叉验证 |
| GitHub Advisory Database | https://github.com/advisories | GHSA/CVE、生态版本和修复信息；与上游公告核对 |
| CNVD | https://www.cnvd.org.cn/ | 国内漏洞公告与报送协调 |
| CNNVD | https://www.cnnvd.org.cn/ | 国内漏洞信息交叉核验 |
| NVDB | https://www.nvdb.org.cn/ | 国内漏洞数据和协调入口 |

优先级建议：目标精确版本且组件可达 → CVE/上游公告核对 → KEV/EPSS/公开利用状态排序 → 选择只读/无害验证 → 真实目标证据。`KEV=true`、高 EPSS、Nuclei 命中或公开 PoC 均不能直接进入 `CONFIRMED`。

## 8. 导航与社区发现源

以下页面用于补充平台候选，不作为授权或当前政策证据：

- 安全客 SRC 导航：https://www.anquanke.com/src
- newsrc 导航：http://www.newsrc.cn/ （2026-07-14 核验时返回 502）
- 3wapp 历史 SRC 列表：https://3wapp.github.io/Hack/src_env.html
- 八方网域企业 SRC 导航：https://wiki.bafangwy.com/doc/253/
- 八方网域漏洞赏金平台导航：https://wiki.bafangwy.com/doc/523/

发现源条目可能停运、迁移、被接管或改变规则。对每个候选至少检查 HTTPS、官方主体、最新公告、登录/提交入口、项目状态和规则更新时间；无法确认时不执行交互测试。

## 9. 平台适配输出

每个确认漏洞至少生成：

1. `zc1/platform_policy_snapshot.md`：政策快照与范围证据。
2. `zc2/evidence_pack.md`：正常/异常/负向或 A/B 对照、时间、请求/响应、影响边界。
3. `zc3/platform_submission_gate.md`：范围、重复、影响、严重性、禁测项、数据最小化、复现稳定性。
4. `zc3/submission_quality_gate.md`：12项证据门、五分钟复现、自检结论。
5. `zc4/src_submission.md` 和 `zc4/src_submission.html`：按目标平台字段生成，不编造平台规则。

没有确认漏洞时仍生成零状态文件，写明平台、范围、已测面、待验证面、限制和“0个可提交漏洞”；R5 仍执行最终一致性检查。
