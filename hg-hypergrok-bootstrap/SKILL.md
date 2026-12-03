---
name: hg-hypergrok-bootstrap
description: >-
  Use when the user explicitly asks to build, repair or readiness-check a
  HyperGrok Hyperliquid desk (Opening Bell, desk doctor, desk record); never
  creates bots or group chats unless the user explicitly asks.
---

> 来源:galleonlabs/hypergrok-trading-desk(MIT),原技能 `hypergrok-bootstrap`,提交 cdce564f65c99f11882017e5a80cd2a47b1bd34f(plugin 1.6.1),原文件 hypergrok-trading-desk/skills/hypergrok-bootstrap/SKILL.md.
> 其它原技能名按 `hg-<原名>` 对应本库同名技能.Python 用 hypergrok-trading-desk/.venv/bin/python(已装 hyperliquid-python-sdk 0.24.0).
> 注意:本机检出是 main 分支 cdce564,而非 v1.6.1 标签提交 3328e93,第 1 步的版本/标签校验会失败,需要时请改为克隆 v1.6.1.第 4 步会创建 7 个 Bot 和 Trading Floor 群组——仅在用户明确要求时执行.

## 运行前提(给其他 AI)

- 依赖与授权:按原文只做研究台.允许公开 `POST /info`.不要索取,读取或保存 API 钱包,私钥,种子或交易所秘密,也不要调用 `/exchange`.第 4 步会新建 bot 和群;除非用户以后亲口要求,否则跳过.当前检出不是 v1.6.1 tag,按本文件是预期.
- 输入 / 输出 / 入口:先读本文件正文.Python 用 hypergrok venv.本地写入范围以草稿为准.
- 未知:其他环境有没有这份检出,未知.公开行情读取不需要本机私钥.
- 完整内容：见本文件正文（原草稿已并入）。缺失：hypergrok-trading-desk/.venv 与 trading-desk 不在本仓库。不得假定其他 AI 可访问该工作目录。
- 环境不符:请总协调安排具备该检出的成员执行.读到方法不等于已经具备能力.

完整说明见本文件正文（来源 galleonlabs/hypergrok-trading-desk @ cdce564,MIT).使用前先用 Read 读完整个文件再照做.Python 用 `hypergrok-trading-desk/.venv`.

重要:原文第 4 步会新建 7 个 bot 和一个 "Trading Floor" 群聊.用户已明确说只装技能,不新增 bot,所以除非用户以后亲口要求,跳过这一步.版本检查会报不是 v1.6.1 tag(当前是 main cdce564),这是预期情况.



# HyperGrok bootstrap

Turn a fresh shared **Desk Lead** into a working HyperGrok desk. Finish with evidence, not a claim that setup probably worked.

## Safety boundary

Bootstrap is research-only.

- Do not request, read or store an API wallet, private key, seed phrase or exchange secret.
- Do not call Hyperliquid `/exchange`, create an order, alter leverage, move funds or change approval settings.
- Public `POST /info` market reads are allowed. State mainnet, request type and UTC time.
- Local writes are limited to `hypergrok-trading-desk` and `trading-desk`.
- Creating the seven named Bots and the private Trading Floor group is in scope. Sharing anything publicly is not.
- If a capability is unavailable, return the exact manual card or step and continue independent supported work. Do not pretend it happened or mark dependent checks complete.

## 1. Install the reviewed release

If `hypergrok-trading-desk` is already a Git checkout, preserve it. Verify that `hypergrok-trading-desk/plugin.json` names version `1.6.1` and that `git rev-parse HEAD` equals `git rev-parse 'refs/tags/v1.6.1^{commit}'`. If the tag is unavailable, the version differs or the commits differ, report the existing version and commit and stop dependent setup. A structural pass from an older release is insufficient; do not overwrite, reset or switch the existing checkout. Otherwise clone the pinned release:

```bash
mkdir -p . && cd .
git clone --depth 1 --branch v1.6.1 https://github.com/galleonlabs/hypergrok-trading-desk.git hypergrok
cd hypergrok-trading-desk
git rev-parse HEAD
bash hypergrok-trading-desk/scripts/check.sh
```

Run `bash hypergrok-trading-desk/scripts/check.sh` for an existing verified checkout too. Stop if the structural check fails. Record the printed commit for `desk.md`.

Before using any agent profile or System prompt, run `git diff --exit-code refs/tags/v1.6.1 -- agents/` in the checkout. A matching HEAD can still have changed working files. If the command reports differences or fails, name the affected paths, stop dependent setup and preserve the user's files.

## 2. Ring the Opening Bell

Show useful output before asking the user configuration questions:

```bash
cd hypergrok-trading-desk
hypergrok-trading-desk/.venv/bin/python hypergrok-trading-desk/scripts/opening_bell.py --coin ETH
```

Return the output verbatim. It is a public market snapshot, not a signal. If it is unavailable, say so and continue offline; do not substitute stale or invented figures.

## 3. Prepare the desk

```bash
mkdir -p trading-desk/{proposals,briefs,research,strategies,data,journal/incidents,watch}
cd hypergrok-trading-desk
hypergrok-trading-desk/.venv/bin/python hypergrok-trading-desk/scripts/desk_doctor.py --desk-root trading-desk
```

A warning for the not-yet-written desk record is expected at this stage. A failed repository or public API check is not.

## 4. Build the team

Read `hypergrok-trading-desk/docs/ARCHITECTURE.md`, `skills/desk-operating-model/SKILL.md`, every file in `agents/`, and `skills/README.md`.

Select one Bot for each agent file's **Bot profile** and **System prompt**:

1. Desk Lead
2. Market Analyst
3. Research Analyst
4. Strategist
5. Risk Manager
6. Execution Trader
7. Trade Reviewer

Read back each selected Bot's native Name, Job and Description and compare them exactly with its profile. Verify its standing instructions before reuse or after creation. Supported evidence is either the complete stored System prompt matching this release, or readback of the exact full System prompt delivered as a standing-instructions message, the Bot's acknowledgement that it follows the pinned agent file, and that local file's hash matching the expected bytes from `git show 'refs/tags/v1.6.1:agents/<name>.md'`. Hashing an arbitrary local file is insufficient. Label the latter `delivery-and-pointer`: it proves delivery and the checked target, not byte-identical persistent memory. A matching Description, summary or path alone is insufficient.

If an existing seat differs, is missing or cannot be verified, create a separate Bot from the reviewed profile and deliver its full System prompt as directed in `hypergrok-trading-desk/SETUP.md` section 4. Preserve existing Bots; reuse does not authorize replacing an unrelated desk's profiles, prompts or memories. If a needed creation step or both supported verification methods are unavailable, return that role's exact manual card and keep its readiness pending. Record the native Bot ID for every verified seat.

Use `assets/mascot.jpg` as the avatar when the product supports it. Do not add unrelated memories, conversation history or private files. Continue independent local preparation and checks; keep Bot and group readiness pending until existence and instruction evidence are verified.

Inspect the shared skills before installing anything. A Desk Lead added from the public HyperGrok template carries the reviewed bootstrap skill. Install the remaining release skills from this checkout; do not create duplicate skills. Verify actual native shared instructions before recording them as `template`; that status means an already-present verified skill, not that all seventeen were exported by the public share.

Use supported native readback to inspect each skill's exact name, exact description and complete Markdown body. Grok stores name and description separately and rebuilds the YAML wrapper without source license or metadata. Compare the body after removing frontmatter, leading empty lines and the final newline only; preserve all internal text, spaces and line breaks. Do not strip trailing spaces from internal lines or summarize content. Full-file hashes in `hypergrok-trading-desk/template/grok-bot.json` continue to verify all seventeen pinned checkout files. Checkout hashes and staged save arguments do not prove what the native product stored.

For each of the seventeen `skills/*/SKILL.md` files:

1. If an existing shared skill passes complete native readback against the release, enable it for the selected Desk Lead and record `template`.
2. If it is missing, save the exact source name, description and normalized body. Read the saved skill back and record `installed` only when they match.
3. If the product cannot save that body, save the source name and description with a pointer instructing it to read `hg-<name>/SKILL.md`. Verify the complete stored pointer text and the target's full-file hash, then record `pointer`.
4. If native content differs or cannot be read back completely, record `mismatch` with the reason and fail native readiness. Do not overwrite shared content used by unrelated desks without user authority. Never claim a skill is current from its name, a local file or a staged argument alone.

The final receipt must contain exactly seventeen unique skill names and one status for each: `template`, `installed`, `pointer` or `mismatch`.

Create a private group chat named **Trading Floor** with the six selected Bot IDs for Desk Lead, Market Analyst, Research Analyst, Strategist, Risk Manager and Execution Trader. Reuse an existing group only when its ID is already selected for this desk and native readback confirms exactly those member IDs; its name alone is insufficient. Preserve prior groups. Record the Floor ID and member IDs and direct the welcome message and role checks to that group. The Trade Reviewer stays in DM. If group creation or membership readback is unavailable, return the exact manual step and keep group readiness pending.

## 5. Record the research desk

Unless the user explicitly selects testnet or mainnet, create a research desk:

Record only verified Bot, group and member IDs as observed; mark uncreated, manual or unverified roles and any unverified Floor as pending rather than copying the desired seven-Bot/six-member inventory as an observed result.

```markdown
# Desk record

- created: <UTC time>
- instructions commit: <commit from step 1>
- engagement level: research
- network: mainnet-for-reads
- account: none
- bots: Desk Lead, Market Analyst, Research Analyst, Strategist, Risk Manager, Execution Trader, Trade Reviewer
- bot ids: <role to verified native Bot ID>
- group chats: Trading Floor (6)
- trading floor id and member ids: <verified native group and six Bot IDs>
- risk limits: not yet written
- standing approvals: none
- exchange approval gate: unverified; required before provisioning any API wallet key
- unprotected position deadline: not applicable
- status: research-only; no API wallet provisioned
```

Write it to `trading-desk/desk.md`. Do not provision trading access during bootstrap.

## 6. Verify and return the receipt

Run:

```bash
cd hypergrok-trading-desk
hypergrok-trading-desk/.venv/bin/python hypergrok-trading-desk/scripts/desk_doctor.py --desk-root trading-desk
hypergrok-trading-desk/.venv/bin/python hypergrok-trading-desk/scripts/opening_bell.py --coin BTC
```

Then perform the five role checks in `hypergrok-trading-desk/SETUP.md` section 9. Return:

- release tag and installed commit
- Opening Bell source, network and UTC time
- each Bot: ID, created/reused/manual card, profile comparison and standing-instruction proof method; state any `delivery-and-pointer` limitation
- each skill: status, native readback method or unavailable reason, normalized stored body length/hash and comparison result; identify pointer evidence separately
- Trading Floor ID and verified member IDs
- desk doctor results, including warnings
- five role-check results
- exact local paths for `desk.md` and the repository
- this sentence: **Setup stayed read-only: no key requested and no order created or sent.**

Do not say the desk is ready if a required check failed. Name the failed check and the next safe action.

## 固定规则(Grok Bot 安装附加)

- 默认先做研究和只读分析;下单,平仓,改杠杆等交易功能可以使用,但须遵守下面的确认规则.
- AI 是镜子和刹车,不荐股,不承诺收益.
- 真实下单,转账,使用私钥签名等动用资金的操作,执行前必须在聊天里得到用户本人明确确认;私钥只存在本地私密文件或环境变量,绝不打印到聊天.
- 任何有后果的操作必须先得到用户本人明确同意.
- 时间一律美东(America/New_York);交易所原始 UTC 时间戳可附在括号内.
- 结尾加"仅供研究参考,不构成投资建议".
