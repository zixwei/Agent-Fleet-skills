---
name: hg-desk-post-trade-review
description: >-
  Use after any Hyperliquid send, when a trade closes, or for weekly/incident
  reviews: journal entries and process-vs-outcome trade reviews from the
  exchange record.
---

> 来源:galleonlabs/hypergrok-trading-desk(MIT),原技能 `desk-post-trade-review`,提交 cdce564f65c99f11882017e5a80cd2a47b1bd34f(plugin 1.6.1),原文件 hypergrok-trading-desk/skills/desk-post-trade-review/SKILL.md.
> 其它原技能名按 `hg-<原名>` 对应本库同名技能.Python 用 hypergrok-trading-desk/.venv/bin/python(已装 hyperliquid-python-sdk 0.24.0).

## 运行前提(给其他 AI)

- 依赖与授权:复盘方法(过程与结果分开)可以读,也可以借鉴到模拟盘;借鉴不是交易授权.按交易所记录写日记时,需要成交和持仓来源.地址按账户技能未配置.不打印密钥.
- 输入 / 输出 / 入口:工单,成交记录或已有日记.日记路径在草稿的 `trading-desk/journal/`.先读本文件正文.
- 未知:该日记目录在其他环境是否存在,未知.
- 完整内容：见本文件正文（原草稿已并入）。缺失：hypergrok-trading-desk/.venv 与 trading-desk 不在本仓库。不得假定其他 AI 可访问该工作目录。
- 环境不符:没有成交记录时不要编造成交.请总协调安排拿得到记录的成员执行.

完整说明见本文件正文（来源 galleonlabs/hypergrok-trading-desk @ cdce564,MIT).使用前先用 Read 读完整个文件再照做.Python 用 `hypergrok-trading-desk/.venv`.



# Journal and post-trade review

The journal is the desk's memory; the review is how the desk learns. Both come from the exchange record first and chat second, and both keep process and outcome apart.

## 1. Journal

`trading-desk/journal/YYYY-MM-DD.md`, one file per active day, appended in time order. Entry types:

```
14:02 UTC  HG-20260816-01 opened   ETH-PERP long idea (user); status evidence
14:12 UTC  HG-20260816-01 risk     PASS 0.4827 ETH, stop 2,900, 0.5% risk stressed (risk-limits v3)
14:29 UTC  HG-20260816-01 approval "approve HG-20260816-01" (user)
14:31 UTC  HG-20260816-01 sent     buy 0.4827 @ 3,000 Gtc + sl 2,900 (normalTpsl); cloid 0x9f3e...; oid 1839201122, sl waitingForFill
16:05 UTC  HG-20260816-01 fill     0.4827 @ 3,000.0 maker, fee $0.29
09:12 UTC  HG-20260816-01 closed   tp 3,089.6, fee $1.44; position flat; sl 2,900 cancelled 09:13
10:00 UTC  limits                  risk-limits v3 -> v4: max positions 3 -> 4 (user, reason: adding HYPE)
11:40 UTC  incident INC-20260817-01 send timeout on HG-20260817-02; not on exchange, waited out expiresAfter 11:41, re-checked clean, re-approved and sent 11:47
18:00 UTC  note                    maker entries at 10 bps depth filled within 2h on both attempts this week
```

Rules: append only; corrections are new lines with `correction:`; every line has a UTC time and an id where one exists; no opinions in the journal (those go in reviews).

## 2. Trade review

Trigger: a proposal reaches `closed`, or the user asks. Inputs, always listed with timestamps:

- the proposal file (ticket, PASS, approval, execution, reconciliation)
- `userFills` / `userFillsByTime` for the window: price, size, fee, side, `crossed`
- `historicalOrders` and `orderStatus` by cloid: what rested when, what cancelled
- `userFunding` for the holding window
- optionally the Market Analyst's depth read at send time for expected slippage

Compute:

| Measure | How |
| --- | --- |
| Entry slippage | (fill avg - ticket price) / ticket price in bps, signed against the trade |
| Exit slippage | same for the exit versus its ticket or trigger price |
| Fees | sum of fill fees in USD and as bps of notional; note maker vs taker |
| Funding | sum of funding payments over the window, USD |
| Net result | realised PnL after fees and funding, in USD and in R (R from the ticket) |
| Protection | was a reduce-only stop resting on the exchange for the entire life of the position? gaps in minutes |
| Lifecycle | each stage present, in order, with timestamps; approval by id; single send; reconciled |
| Holding time | fill to flat |

Grade:

- **Process:** clean / minor break / major break, with the specific stage named. A major break is any send without PASS or approval by id, any missing protection, any resend on unknown result, or any limit breached.
- **Outcome:** result in R and USD, stated without adjectives.

Then **one thing**: a leak, a control that worked, or a break, chosen because it is repeatable. Not a list.

Write the review under `## review` in the proposal file and send the block (format in `hypergrok-trading-desk/agents/trade-reviewer.md`) by DM to the Desk Lead and the user. Set `status: closed`.

## 3. Weekly desk review

From the journal, proposals and the exchange record for the week:

- proposals opened / rejected / voided / executed / closed
- trades closed: count, hit rate, average win and loss in R, expectancy in R (mean of results), largest loss, largest drawdown in equity terms from `portfolio` or start/end equity
- costs: fees and funding in USD and as a share of gross PnL
- process: number of breaks by type; incidents and their status
- limits: any changes and why
- one pattern worth the user's attention, stated as a fact pattern

No recommendations about what to trade. If the user asks, hand strategy questions to the Strategist and sizing questions to the Risk Manager.

## 4. Incident review

For each `INC-YYYYMMDD-NN`: timeline (journal + exchange record), what the desk did, what the controls did, exposure during the incident, root cause where knowable, one corrective action with an owner and a date. Blameless in tone, exact in fact. Written to `trading-desk/journal/incidents/<id>.md` and linked from the daily journal.

## Pitfalls

- Reviewing from chat memory rather than fills. Chat says what people meant; fills say what happened.
- Letting the outcome colour the process grade. Grade process first, then look at the outcome.
- Counterfactuals ("if we had held..."). Not evidence.
- Ten findings per review. Nobody acts on ten.
- Editing old journal lines. Append a correction.

## 固定规则(Grok Bot 安装附加)

- 默认先做研究和只读分析;下单,平仓,改杠杆等交易功能可以使用,但须遵守下面的确认规则.
- AI 是镜子和刹车,不荐股,不承诺收益.
- 真实下单,转账,使用私钥签名等动用资金的操作,执行前必须在聊天里得到用户本人明确确认;私钥只存在本地私密文件或环境变量,绝不打印到聊天.
- 任何有后果的操作必须先得到用户本人明确同意.
- 时间一律美东(America/New_York);交易所原始 UTC 时间戳可附在括号内.
- 结尾加"仅供研究参考,不构成投资建议".
