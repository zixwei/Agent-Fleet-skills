# OMNI-SADA Reference Section Audit

> 本报告逐章节统计来源证据、内容质量和重复度。评分用于检索排序，不证明或否定漏洞事实。

## 全局统计

- Reference：70
- 章节：73173
- 信任等级：`{"A": 6, "B": 9236, "C": 63873, "D": 58}`
- 来源范围：`{"file": 52113, "none": 10493, "section": 10567}`
- 来源层级：`{"attributed-upstream": 1086, "externally-cited": 1707, "file-attributed-official": 122, "file-attributed-upstream": 51991, "internally-attributed": 6797, "official-cited": 977, "unverified-provenance": 10493}`
- 重复度：`{"exact": 3521, "near": 447, "unique": 69205}`

## 逐文件审计

| 文件 | 章节 | 平均信任 | 最低信任 | A/B/C/D/F | unique/exact/near | 主要异常信号 |
|---|---:|---:|---:|---|---|---|
| `direction-anthropic-03-malware-and-forensics.md` | 1562 | 59.35 | 51 | 0/0/1561/1/0 | 1510/9/43 | file-manual-verification:1562, file-level-upstream-attribution:1237, author-or-source-marker:293, license-marker:114 |
| `direction-pentest-code-audit-and-ghsa-all.md` | 703 | 59.39 | 49 | 0/0/702/1/0 | 697/0/6 | author-or-source-marker:55, reference-marker:22, external-source-url:20, upstream-path-attribution:13 |
| `direction-pentest-hack-skills-malware-crypto-network-ai.md` | 832 | 61.83 | 43 | 0/0/827/5/0 | 623/209/0 | file-level-upstream-attribution:764, upstream-path-attribution:46, reference-marker:30, author-or-source-marker:23 |
| `direction-pentest-hack-skills-ad-cloud-mobile-binary.md` | 478 | 61.9 | 59 | 0/0/478/0/0 | 346/131/1 | file-level-upstream-attribution:426, upstream-path-attribution:39, reference-marker:28, author-or-source-marker:13 |
| `direction-pentest-hack-skills-web-injection-auth-recon.md` | 1501 | 61.94 | 59 | 0/0/1501/0/0 | 1090/410/1 | file-level-upstream-attribution:1332, author-or-source-marker:98, upstream-path-attribution:81, reference-marker:47 |
| `direction-pentest-pentest300-ad-network-redteam.md` | 856 | 62.01 | 62 | 0/0/856/0/0 | 388/466/2 | file-level-upstream-attribution:634, author-or-source-marker:222, reference-marker:4 |
| `direction-pentest-pentest300-cloud-malware-osint-ot-vuln.md` | 1051 | 62.01 | 62 | 0/0/1051/0/0 | 478/572/1 | file-level-upstream-attribution:794, author-or-source-marker:257, reference-marker:6 |
| `direction-pentest-pentest300-web-mobile-ai.md` | 811 | 62.01 | 62 | 0/0/811/0/0 | 377/433/1 | file-level-upstream-attribution:626, author-or-source-marker:185, reference-marker:4 |
| `direction-pentest-pentest-tools-single-skills.md` | 1444 | 62.03 | 48 | 0/0/1443/1/0 | 1204/231/9 | file-level-upstream-attribution:1243, author-or-source-marker:154, reference-marker:83, upstream-path-attribution:56 |
| `direction-anthropic-08-web-api-testing.md` | 1301 | 62.09 | 45 | 0/2/1293/6/0 | 1280/2/19 | file-level-upstream-attribution:946, author-or-source-marker:348, license-marker:87, reference-marker:41 |
| `direction-pentest-penetration-skill-all.md` | 1811 | 62.1 | 57 | 0/1/1810/0/0 | 1800/7/4 | file-level-upstream-attribution:1570, author-or-source-marker:232, reference-marker:71, external-source-url:18 |
| `direction-anthropic-09-detection-and-endpoint.md` | 1371 | 62.15 | 45 | 0/6/1360/5/0 | 1285/37/49 | file-level-upstream-attribution:1099, author-or-source-marker:259, license-marker:114, reference-marker:45 |
| `direction-anthropic-04-network-and-incident-response.md` | 1404 | 62.17 | 51 | 0/5/1396/3/0 | 1350/16/38 | file-level-upstream-attribution:1081, author-or-source-marker:305, license-marker:99, reference-marker:45 |
| `direction-anthropic-02-cloud-and-container.md` | 1654 | 62.19 | 51 | 0/4/1649/1/0 | 1599/8/47 | file-level-upstream-attribution:1243, author-or-source-marker:387, license-marker:116, reference-marker:55 |
| `direction-anthropic-08-compliance-and-ztna.md` | 888 | 62.19 | 62 | 0/2/886/0/0 | 831/23/34 | file-level-upstream-attribution:706, author-or-source-marker:172, license-marker:60, reference-marker:28 |
| `direction-pentest-pentest-tools-cn-skills.md` | 90 | 62.19 | 62 | 0/0/90/0/0 | 85/4/1 | file-level-upstream-attribution:86, reference-marker:8, author-or-source-marker:3, external-source-url:1 |
| `direction-anthropic-05-vulnmgmt-and-devsecops.md` | 989 | 62.23 | 53 | 0/4/984/1/0 | 949/10/30 | file-level-upstream-attribution:802, author-or-source-marker:170, license-marker:77, reference-marker:42 |
| `direction-anthropic-07-mobile-and-ot-ics.md` | 605 | 62.23 | 62 | 0/1/604/0/0 | 600/1/4 | file-level-upstream-attribution:456, author-or-source-marker:147, license-marker:49, reference-marker:28 |
| `direction-anthropic-01-ad-and-red-team.md` | 1219 | 62.25 | 45 | 0/10/1207/2/0 | 1163/25/31 | file-level-upstream-attribution:877, author-or-source-marker:329, license-marker:83, reference-marker:46 |
| `direction-anthropic-10-ai-and-ransomware-phishing.md` | 305 | 62.28 | 45 | 0/3/301/1/0 | 298/0/7 | file-level-upstream-attribution:239, author-or-source-marker:65, license-marker:25, reference-marker:12 |
| `direction-anthropic-06-threatintel-and-deception.md` | 902 | 62.32 | 57 | 0/3/899/0/0 | 868/5/29 | file-level-upstream-attribution:644, author-or-source-marker:225, license-marker:62, reference-marker:50 |
| `direction-pentest-pentest-tools-reference.md` | 14 | 62.43 | 62 | 0/0/14/0/0 | 14/0/0 | file-level-upstream-attribution:13, reference-marker:3, author-or-source-marker:1, upstream-path-attribution:1 |
| `direction-dictionaries.md` | 16 | 63.12 | 60 | 0/0/16/0/0 | 12/0/4 | placeholder-content:5, author-or-source-marker:2, reference-marker:1 |
| `direction-anthropic-mitre-coverage-reference.md` | 62 | 64.35 | 45 | 0/14/47/1/0 | 61/0/1 | file-level-official-attribution:38, official-source-url:17, author-or-source-marker:9, reference-marker:3 |
| `direction-advanced-exploits.md` | 4166 | 64.95 | 47 | 0/1/4157/8/0 | 4165/0/1 | file-manual-verification:4166, file-level-upstream-attribution:3756, upstream-path-attribution:248, author-or-source-marker:174 |
| `direction-vuln-database.md` | 6038 | 65.14 | 65 | 0/99/5939/0/0 | 6036/1/1 | reference-marker:102, author-or-source-marker:74, official-source-url:66, external-source-url:39 |
| `direction-av-evasion-skills.md` | 1657 | 65.19 | 55 | 0/12/1645/0/0 | 1653/2/2 | author-or-source-marker:73, reference-marker:69, external-source-url:14, generated-content-marker:3 |
| `direction-vulnclaw-agent.md` | 3288 | 66.1 | 49 | 0/283/2989/16/0 | 2400/851/37 | author-or-source-marker:853, external-source-url:469, reference-marker:218, official-source-url:79 |
| `direction-re-assistant.md` | 872 | 67.21 | 57 | 0/66/806/0/0 | 869/0/3 | file-level-upstream-attribution:790, author-or-source-marker:67, reference-marker:62, external-source-url:13 |
| `direction-ctf.md` | 2677 | 67.24 | 51 | 0/494/2177/6/0 | 2675/0/2 | file-level-upstream-attribution:2008, reference-marker:532, upstream-path-attribution:447, author-or-source-marker:213 |
| `direction-dfir-blue-team.md` | 23039 | 67.33 | 57 | 0/1520/21519/0/0 | 22967/65/7 | file-level-upstream-attribution:20742, author-or-source-marker:1455, reference-marker:1288, license-marker:819 |
| `direction-poc-lab.md` | 816 | 67.33 | 57 | 0/59/757/0/0 | 815/0/1 | file-level-upstream-attribution:730, author-or-source-marker:58, reference-marker:49, external-source-url:43 |
| `direction-defense-modules.md` | 2427 | 67.7 | 55 | 0/388/2039/0/0 | 2426/0/1 | file-level-upstream-attribution:1949, official-source-url:222, external-source-url:195, author-or-source-marker:67 |
| `direction-payload-library.md` | 38 | 68.82 | 68 | 0/8/30/0/0 | 37/0/1 | file-manual-verification:38, external-source-url:6, author-or-source-marker:3, reference-marker:2 |
| `direction-blockchain.md` | 522 | 71.9 | 62 | 0/521/1/0/0 | 515/0/7 | file-level-upstream-attribution:448, upstream-path-attribution:46, external-source-url:21, author-or-source-marker:18 |
| `direction-devsecops.md` | 110 | 71.93 | 62 | 0/108/2/0/0 | 109/0/1 | file-level-upstream-attribution:98, author-or-source-marker:12, license-marker:4, reference-marker:2 |
| `direction-threat-intel.md` | 108 | 71.93 | 62 | 0/107/1/0/0 | 107/0/1 | file-level-upstream-attribution:101, author-or-source-marker:7, reference-marker:1, upstream-path-attribution:1 |
| `direction-binary.md` | 101 | 71.94 | 62 | 0/100/1/0/0 | 101/0/0 | file-level-upstream-attribution:99, reference-marker:2, author-or-source-marker:2, upstream-path-attribution:1 |
| `direction-crypto.md` | 110 | 71.95 | 62 | 0/109/1/0/0 | 110/0/0 | file-level-upstream-attribution:74, author-or-source-marker:36, reference-marker:2, upstream-path-attribution:1 |
| `direction-webpentest-tools.md` | 474 | 72.0 | 68 | 0/472/2/0/0 | 473/0/1 | file-level-upstream-attribution:469, author-or-source-marker:3, placeholder-content:2, reference-marker:1 |
| `direction-forensics.md` | 116 | 72.02 | 72 | 0/116/0/0/0 | 115/0/1 | file-level-upstream-attribution:111, author-or-source-marker:5, reference-marker:1, upstream-path-attribution:1 |
| `direction-redteam.md` | 142 | 72.03 | 72 | 0/142/0/0/0 | 141/0/1 | file-level-upstream-attribution:140, reference-marker:2, author-or-source-marker:2, upstream-path-attribution:1 |
| `direction-reverse.md` | 69 | 72.03 | 72 | 0/69/0/0/0 | 67/0/2 | file-level-upstream-attribution:68, reference-marker:1, author-or-source-marker:1, upstream-path-attribution:1 |
| `direction-compliance.md` | 107 | 72.04 | 72 | 0/107/0/0/0 | 106/0/1 | file-level-upstream-attribution:105, reference-marker:2, author-or-source-marker:2, upstream-path-attribution:1 |
| `direction-cloud.md` | 124 | 72.05 | 72 | 0/124/0/0/0 | 123/0/1 | file-level-upstream-attribution:119, author-or-source-marker:5, license-marker:2, reference-marker:1 |
| `direction-iot.md` | 78 | 72.05 | 72 | 0/78/0/0/0 | 77/0/1 | file-level-upstream-attribution:77, reference-marker:2, author-or-source-marker:1, upstream-path-attribution:1 |
| `direction-mobile.md` | 64 | 72.06 | 72 | 0/64/0/0/0 | 63/0/1 | file-level-upstream-attribution:63, reference-marker:2, author-or-source-marker:1, upstream-path-attribution:1 |
| `direction-js-reverse.md` | 816 | 72.07 | 70 | 0/816/0/0/0 | 816/0/0 | file-level-upstream-attribution:775, author-or-source-marker:39, reference-marker:30, upstream-path-attribution:3 |
| `direction-av-evasion-tools.md` | 93 | 72.13 | 70 | 0/93/0/0/0 | 92/0/1 | file-level-upstream-attribution:79, external-source-url:7, reference-marker:6, author-or-source-marker:5 |
| `ai-app-all.md` | 55 | 72.64 | 62 | 0/54/1/0/0 | 54/0/1 | file-level-upstream-attribution:26, external-source-url:16, author-or-source-marker:11, official-source-url:6 |
| `ai-security-combined.md` | 123 | 72.78 | 59 | 0/118/5/0/0 | 122/0/1 | external-source-url:58, file-level-official-attribution:40, author-or-source-marker:25, official-source-url:12 |
| `ai-data-identity-model-all.md` | 70 | 73.07 | 72 | 0/70/0/0/0 | 68/1/1 | external-source-url:43, file-level-official-attribution:16, author-or-source-marker:12, official-source-url:4 |
| `web-specialized-atlas.md` | 371 | 75.32 | 65 | 0/370/1/0/0 | 369/1/1 | author-or-source-marker:30, reference-marker:12, upstream-path-attribution:4, generated-content-marker:1 |
| `reference-catalog.md` | 12 | 77.83 | 77 | 0/12/0/0/0 | 12/0/0 | file-level-upstream-attribution:9, reference-marker:5, author-or-source-marker:3 |
| `src-combined.md` | 194 | 77.83 | 55 | 0/192/2/0/0 | 193/0/1 | file-level-upstream-attribution:183, author-or-source-marker:11, reference-marker:4, prompt-like-content:2 |
| `misc-combined.md` | 349 | 77.86 | 62 | 1/343/5/0/0 | 349/0/0 | file-level-upstream-attribution:327, author-or-source-marker:21, reference-marker:12, prompt-like-content:5 |
| `prompt-combined.md` | 36 | 77.97 | 55 | 0/35/1/0/0 | 35/0/1 | file-level-upstream-attribution:24, reference-marker:22, author-or-source-marker:12, external-source-url:4 |
| `web-vuln-logic-api.md` | 733 | 77.98 | 62 | 0/731/2/0/0 | 732/0/1 | file-level-upstream-attribution:692, author-or-source-marker:40, upstream-path-attribution:8, reference-marker:5 |
| `web-recon-report.md` | 367 | 78.0 | 67 | 0/366/1/0/0 | 366/0/1 | file-level-upstream-attribution:332, author-or-source-marker:35, reference-marker:4, upstream-path-attribution:4 |
| `web-code-audit-combined.md` | 292 | 78.01 | 67 | 0/291/1/0/0 | 291/0/1 | file-level-upstream-attribution:252, author-or-source-marker:40, reference-marker:7, upstream-path-attribution:5 |
| `codeaudit-language-sink-atlas.md` | 65 | 78.03 | 78 | 0/65/0/0/0 | 65/0/0 | file-level-upstream-attribution:62, author-or-source-marker:3, reference-marker:1 |
| `web-modern-safety.md` | 393 | 78.03 | 62 | 1/390/2/0/0 | 391/1/1 | file-level-upstream-attribution:333, author-or-source-marker:58, reference-marker:15, upstream-path-attribution:10 |
| `direction-nday-expanded.md` | 77 | 78.13 | 78 | 0/77/0/0/0 | 77/0/0 | file-level-upstream-attribution:71, author-or-source-marker:6, reference-marker:5 |
| `main-entry-five-round-playbooks.md` | 26 | 78.23 | 78 | 0/26/0/0/0 | 26/0/0 | file-level-upstream-attribution:21, author-or-source-marker:5, reference-marker:3 |
| `self-learning.md` | 14 | 78.29 | 77 | 0/14/0/0/0 | 14/0/0 | reference-marker:9, file-level-upstream-attribution:9, author-or-source-marker:5 |
| `direction-nday-index.md` | 26 | 78.46 | 78 | 1/25/0/0/0 | 26/0/0 | file-level-upstream-attribution:23, author-or-source-marker:3, reference-marker:3, official-source-url:1 |
| `update-log.md` | 4 | 79.0 | 77 | 0/4/0/0/0 | 4/0/0 | file-level-upstream-attribution:3, reference-marker:3, author-or-source-marker:1, license-marker:1 |
| `update-mechanism.md` | 23 | 79.09 | 77 | 1/22/0/0/0 | 23/0/0 | file-level-official-attribution:21, reference-marker:10, official-source-url:1, author-or-source-marker:1 |
| `security-standards-crosswalk.md` | 10 | 79.5 | 78 | 1/9/0/0/0 | 10/0/0 | file-level-official-attribution:7, author-or-source-marker:2, official-source-url:1 |
| `src-platform-bounty-atlas.md` | 12 | 80.17 | 78 | 1/11/0/0/0 | 12/0/0 | file-level-upstream-attribution:5, external-source-url:5, reference-marker:2, author-or-source-marker:1 |

## 使用规则

1. 精确重复默认返回最高来源/质量章节，其他副本保留但降权。
2. 近似重复用于减少上游母库重复召回，不作为删除依据。
3. D/F章节默认降低排序；仍可通过精确文件检索和 `--include-noise` 读取。
4. file-attributed 只表示文件头或融合说明可追溯，权重低于章节直接引用；不得当作逐句官方背书。
5. official-cited表示章节含官方域名引用，不表示章节中的每个结论都已经官方确认。
6. 任一reference变化后必须重新构建索引并重新执行本审计。
