---
name: hg-hyperliquid-setup
description: >-
  Use when installing the Hyperliquid SDK, checking API connectivity, choosing
  testnet/mainnet, or provisioning/verifying/rotating a Hyperliquid API wallet.
---

> 来源:galleonlabs/hypergrok-trading-desk(MIT),原技能 `hyperliquid-setup`,提交 cdce564f65c99f11882017e5a80cd2a47b1bd34f(plugin 1.6.1),原文件 hypergrok-trading-desk/skills/hyperliquid-setup/SKILL.md.
> 其它原技能名按 `hg-<原名>` 对应本库同名技能.Python 用 hypergrok-trading-desk/.venv/bin/python(已装 hyperliquid-python-sdk 0.24.0).
> 环境变量:HYPERLIQUID_PRIVATE_KEY(签名用,**未配置**),HYPERLIQUID_ACCOUNT_ADDRESS(**未配置**),HYPERLIQUID_NETWORK(未设,默认 testnet).

## 运行前提(给其他 AI)

- 依赖与授权:配方第 1–3 节是网络说明,安装 SDK 和连通性检查,`/info` 不需要密钥.第 4 节配置或轮换 API 钱包,只在用户明确要求进入 testnet 或 mainnet 交易台时做.三个环境变量按本文件记载均未配置(截至原文中的 2026-10-23).写操作仍须用户当场确认.私钥不打印.
- 输入 / 输出 / 入口:先读本文件正文.已记录的解释器是 hypergrok venv(sdk 0.24.0).安装命令在配方第 2 节.
- 未知:其他环境可以按第 2 节安装 SDK,但是否已经安装,未知.
- 完整内容：见本文件正文（原草稿已并入）。缺失：hypergrok-trading-desk/.venv 与 trading-desk 不在本仓库。不得假定其他 AI 可访问该工作目录。
- 环境不符:请总协调安排具备网络的成员做检查.配置密钥仍要用户明确要求,不要自行生成或收集私钥.

Full instructions: 本文件正文 (from galleonlabs/hypergrok-trading-desk @ cdce564, MIT). Read that file in full with Read before acting, then follow it. Python runs with `hypergrok-trading-desk/.venv/bin/python` (hyperliquid-python-sdk 0.24.0 already installed). Needed env: `HYPERLIQUID_PRIVATE_KEY`, `HYPERLIQUID_ACCOUNT_ADDRESS`, `HYPERLIQUID_NETWORK` (defaults to testnet); none configured as of 2026-10-23.

Ground rules (win on conflict):
- Research and read-only analysis first; trading features may be used, but any real order, close, leverage change, transfer, or private-key signature needs the user's explicit confirmation in chat right before it runs.
- Private key only in a local private file or env var (`HYPERLIQUID_PRIVATE_KEY`); never print it.
- AI is a mirror and brake: no picks, no promised returns.
- Times in US Eastern. End analysis with "仅供研究参考,不构成投资建议".



# Hyperliquid setup

Sections 1-3 are read-only and safe to run at any time. Section 4 provisions a key and is done only when the user asks to move to a testnet or mainnet desk. Section 5 is the readiness check the Execution Trader runs before its first send.

## 1. Networks

| | Mainnet | Testnet |
| --- | --- | --- |
| REST | `https://api.hyperliquid.xyz` | `https://api.hyperliquid-testnet.xyz` |
| WebSocket | `wss://api.hyperliquid.xyz/ws` | `wss://api.hyperliquid-testnet.xyz/ws` |
| App | `https://app.hyperliquid.xyz` | `https://app.hyperliquid-testnet.xyz` |
| Faucet | - | `https://app.hyperliquid-testnet.xyz/drip` |

Reads (`/info`) need no key. Writes (`/exchange`) need a signing key and are signed differently per network, so a key and its network go together. The desk records the network in `trading-desk/desk.md` and in the environment.

Testnet is the default. Nothing on the desk selects mainnet unless `HYPERLIQUID_NETWORK=mainnet` is set on purpose.

## 2. Install

Python (used by most snippets on the desk):

```bash
python3 --version                                  # 3.9+ required, 3.11+ preferred
python3 -m pip install --user --upgrade "hyperliquid-python-sdk>=0.24,<1" \
  || python3 -m pip install --break-system-packages --upgrade "hyperliquid-python-sdk>=0.24,<1"
python3 -c "import hyperliquid, eth_account; print('ok', hyperliquid.__name__)"
```

Optional TypeScript (if the user prefers TS or wants the WebSocket client from `@nktkas/hyperliquid`):

```bash
node --version                                      # 22.12+ required by @nktkas/hyperliquid (ESM-only)
mkdir -p trading-desk/ts && cd trading-desk/ts
[ -f package.json ] || npm init -y >/dev/null
npm pkg set type=module >/dev/null                  # so .js files can use import and top-level await
npm i @nktkas/hyperliquid viem
node -e "import('@nktkas/hyperliquid').then(m=>console.log('ok', Object.keys(m).length))"
```

`curl` and `jq` are enough for every read in `hg-hyperliquid-market-data` and `hg-hyperliquid-account`; install `jq` if missing.

## 3. Connectivity check (no key)

```bash
for base in https://api.hyperliquid.xyz https://api.hyperliquid-testnet.xyz; do
  printf '%s -> ' "$base"
  curl -sS -m 10 -X POST "$base/info" -H 'Content-Type: application/json' \
    -d '{"type":"allMids"}' | jq -r 'if type=="object" then "ok, \(length) mids, BTC \(.BTC)" else "unexpected: \(.)" end'
done
```

Both lines should read `ok`. Record the time and result in the desk record. If one network fails, the desk is not blind on the other; say which.

## 4. API wallet (only when the user asks to trade)

Before creating or provisioning any key, verify and record native out-of-band approval coverage for the actual SDK, script and HTTP send paths, per `hg-desk-operating-model` and `hypergrok-trading-desk/SETUP.md` section 7. If it cannot be verified, continue research without a key. An existing key or chat approval does not remove this prerequisite.

An **API wallet** (Hyperliquid also calls it an agent wallet) is a separate key the user authorises to sign trading actions for their account. It can place, modify and cancel orders and change leverage and margin; it cannot withdraw to Arbitrum, cannot send USDC or tokens to another wallet, and cannot approve other agents or builders (those need the main wallet's signature). It *can* still move funds inside the user's own account (perp to spot and across dexs via `agentSendAsset`, into sub-accounts and vaults, and it can spend USDC on `reserveRequestWeight`), all of which the desk forbids by rule. That is the only kind of key that ever reaches the desk computer.

Why: all of the user's Bots share one computer, so anything on it is readable by every Bot. A trade-only key bounds the damage; a seed phrase or main-wallet key would not.

### 4.1 The user creates it in the Hyperliquid app

Guide the user; do not do it for them (it involves their wallet):

1. Open the app for the chosen network (`https://app.hyperliquid.xyz` or `https://app.hyperliquid-testnet.xyz`), connect the main wallet, open the **API** page (`/API`, under **More** in the app's navigation).
2. Generate a new API wallet, give it a name such as `hypergrok-desk`, choose a validity period (a few months is sensible; it can be revoked at any time), and **Authorize**. The app shows the API wallet's private key once. The API wallet's address is shown next to it.
3. On testnet, fund the account from the faucet (`/drip`): it gives 1,000 mock USDC, but only to an address that has deposited on mainnet at some point (email/Privy logins get different addresses per network; export the mainnet wallet into a wallet extension and connect that to testnet). Testnet USDC is not real.

Never ask for the seed phrase or the main wallet's key. If the user offers it, decline and point back to this step.

### 4.2 The user provides the key through the secure secret store

Grok Bot has a secure secret card for exactly this. Ask the user to add a secret named `HYPERLIQUID_PRIVATE_KEY` with the API wallet's private key. Never ask them to paste it in chat and never write it to a file under 该工作目录.

If the desk's Grok Bot setup exposes secrets to the computer as environment variables, scripts read `HYPERLIQUID_PRIVATE_KEY` from the environment. If it does not, the fallback is a file the **user** creates while in control of the computer:

```bash
mkdir -p ~/.hyperliquid && chmod 700 ~/.hyperliquid
# the user pastes the key into this file themselves, then:
chmod 600 ~/.hyperliquid/api-wallet.key
```

Every signing snippet on the desk uses the same loader, which reads the environment first, then that file, and never prints the key:

```python
import os
def load_key():
    k = os.environ.get("HYPERLIQUID_PRIVATE_KEY")
    if not k:
        p = os.path.expanduser("~/.hyperliquid/api-wallet.key")
        if os.path.exists(p):
            k = open(p).read().strip()
    if not k:
        raise SystemExit("no API wallet key available - see hyperliquid-setup section 4")
    return k
```

### 4.3 Non-secret configuration

Set these for the desk computer's shell (for example in `~/.bashrc`, and mirror them in `desk.md`):

```bash
export HYPERLIQUID_NETWORK=testnet                 # or mainnet, deliberately
export HYPERLIQUID_ACCOUNT_ADDRESS=0xYourMainAccount   # the account the API wallet acts for, NOT the API wallet's address
```

The account address is public. Reads use it; the Execution Trader passes it as `account_address` when signing with the API wallet.

## 5. Readiness check (before the first send)

Run by the Execution Trader; read-only; proves the key belongs to the account on this network without sending anything.

```python
import os
import eth_account
from hyperliquid.info import Info
from hyperliquid.utils import constants

def load_key():
    k = os.environ.get("HYPERLIQUID_PRIVATE_KEY")
    if not k:
        p = os.path.expanduser("~/.hyperliquid/api-wallet.key")
        if os.path.exists(p):
            k = open(p).read().strip()
    if not k:
        raise SystemExit("no API wallet key available - see hyperliquid-setup section 4")
    return k

network = os.environ.get("HYPERLIQUID_NETWORK", "testnet")
base = constants.MAINNET_API_URL if network == "mainnet" else constants.TESTNET_API_URL
account = os.environ["HYPERLIQUID_ACCOUNT_ADDRESS"]
agent_addr = eth_account.Account.from_key(load_key()).address   # derived locally, key never printed

info = Info(base, skip_ws=True)
role = info.user_role(agent_addr)                       # {"role": "agent", "data": {"user": "0x..."}} when approved
agents = info.extra_agents(account)                     # named agents: [{"address","name","validUntil"}, ...]
listed = any(a["address"].lower() == agent_addr.lower() for a in agents)
acts_for_account = role.get("role") == "agent" and role.get("data", {}).get("user", "").lower() == account.lower()
approved = acts_for_account or listed                   # an unnamed agent is valid but may not appear in extraAgents
state = info.user_state(account)

print(f"network={network} account={account}")
print(f"api_wallet={agent_addr} role={role.get('role')} approved_for_account={approved}")
for a in agents:
    if a["address"].lower() == agent_addr.lower():
        print(f"valid_until_ms={a.get('validUntil')} name={a.get('name')}")
print(f"account_value={state['marginSummary']['accountValue']} positions={len(state['assetPositions'])}")
```

Ready means: `role=agent`, `approved_for_account=True`, `validUntil` in the future (when the agent is named and listed), and `account_value` is what the user expects on this network. Anything else: stop and report which line disagrees.

## 6. Rotation and revocation

- Revoke: the user removes the API wallet on the app's `/API` page. Sends from the desk fail immediately afterwards.
- Rotate: revoke, create a new API wallet (4.1), replace the secret (4.2), rerun the readiness check. Journal the time.
- Suspected misuse: revoke first, investigate second (`hg-desk-incident-response` playbook G).

## Pitfalls

- Using the API wallet's address as `HYPERLIQUID_ACCOUNT_ADDRESS`. Reads on the agent's address show an empty account; the account is the main wallet's address.
- Signing for mainnet with a testnet key or vice versa. The signature encodes the network; the exchange rejects the mismatch, but the desk should never get that far.
- Installing the SDK into a temporary environment that does not survive a computer refresh. Prefer `--user`; re-run section 2 if imports fail after a restart.
- `Info(...)` performs network calls on construction; pass `skip_ws=True` unless you want the WebSocket thread.
- Printing environment variables while debugging. Redact anything that could be the key.

## 固定规则(Grok Bot 安装附加)

- 默认先做研究和只读分析;下单,平仓,改杠杆等交易功能可以使用,但须遵守下面的确认规则.
- AI 是镜子和刹车,不荐股,不承诺收益.
- 真实下单,转账,使用私钥签名等动用资金的操作,执行前必须在聊天里得到用户本人明确确认;私钥只存在本地私密文件或环境变量,绝不打印到聊天.
- 任何有后果的操作必须先得到用户本人明确同意.
- 时间一律美东(America/New_York);交易所原始 UTC 时间戳可附在括号内.
- 结尾加"仅供研究参考,不构成投资建议".
