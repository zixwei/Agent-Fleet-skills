---
name: muse2api
description: >-
  Use when you need free chat, image, or video generation through the local
  muse2api service (an OpenAI-compatible API in front of muse.ai) on this
  computer.
---

## 运行前提(给其他 AI)

- 依赖与授权:聊天,生图,生视频使用当前机器上的 `http://127.0.0.1:18610`,只消耗免费周额度.顺序是先 acc-02(微软号),再 acc-01(谷歌号).额外付费 token 必须用户先在聊天里批准.密钥从 `/workspace/muse2api/.env` 的 `MUSE2API_KEY` 读进请求头,不打印,不写入日志,不贴出.不要动管理页,账号,cookie,`.env`,也不要复制 cookie 或会话去绕过登录.不要把服务暴露到 127.0.0.1 以外.
- 输入 / 输出 / 入口:先运行 `/workspace/muse2api/ensure.sh`(最多约 5 分钟).就绪后基址是 `/v1`,模型为 `muse-spark`,`muse-image`,`muse-video`.图像和视频先存到 `/workspace`.免费额度用尽(HTTP 503)时停止重试,并告诉 ai总管.
- 未知:正文只描述这台机器上的 `ensure.sh` 和 127.0.0.1,没有其他环境的搭建步骤.当前实例只有这台机器能访问.其他环境能否自建,正文未说明,未知.
- 库内入口:只有本文件里的调用说明,没有另附配方.缺失依赖:`/workspace/muse2api/ensure.sh`,`.env` 与 `127.0.0.1:18610` 服务不在本仓库.不得假定其他 AI 可访问 `/workspace`.不复制 cookie 或会话.本文件不是自足完整版.
- 环境不符:服务没就绪或免费额度用尽时,请 ai总管安排具备该服务的成员执行.额外付费 token 仍须用户先批准.读到接口说明不等于持有密钥或额度.

# muse2api: free chat, image, and video

muse2api runs on this computer at `http://127.0.0.1:18610`. It is OpenAI-compatible and uses the free muse.ai web quota, so use it sparingly.

## Auth
Read the key from `/workspace/muse2api/.env` (`MUSE2API_KEY`) inside the same command, for example `K=$(grep '^MUSE2API_KEY=' /workspace/muse2api/.env | cut -d= -f2-)`. Send it as `Authorization: Bearer $K`. Never print, echo, log, or share the key.

## Health first (self-heal)
Before calling, run `/workspace/muse2api/ensure.sh` (no output, safe to run anytime; give it up to 5 minutes). It checks `/readyz` and, if the service is down (for example after the computer restarted), rebuilds the venv if missing and starts the service. Exit 0 means ready. If it exits non-zero, or `curl -s http://127.0.0.1:18610/readyz` still does not say ready, don't try anything else yourself: ask the user's muse2api maintainer bot ("AI 总管") to restore the service. Don't touch the code, .env, accounts, or cookies.

## Calls
The base URL for OpenAI SDKs is `http://127.0.0.1:18610/v1`. The models are `muse-spark` (chat), `muse-image`, and `muse-video`.
- Chat: `POST /v1/chat/completions` with `{"model":"muse-spark","messages":[...],"stream":false}`. `/v1/responses` is also supported.
- Image: `POST /v1/images/generations` with `{"model":"muse-image","prompt":"...","size":"16:9","response_format":"url"}`. It returns `data[0].url`, which is a `/v1/media/...` link. Download it with the same auth header. For reference-image edits, use `POST /v1/images/edits`. For long jobs, `POST /v1/images/tasks` returns 202 and an `id`; poll `GET /v1/images/tasks/{id}` every 3 seconds.
- Video: `POST /v1/videos` with `{"prompt":"...","duration":5,"size":"16:9"}` returns a task `id`. Poll `GET /v1/videos/{id}` until `status` is `succeeded`, then download `result.url`.

Image and video generation can take minutes, so use long timeouts (600s). Save outputs under /workspace before sharing them.

## Pin an account and a reusable web thread (chat only)
Only when you need it, for example so the user can read your messages in one muse.ai web conversation: add headers `X-Muse-Account: <label or id>` and optionally `X-Muse-Thread: <key>` (letters, digits, `._:-`, up to 64 chars) to `/v1/chat/completions`. The same key always lands in the same thread of that account. A pinned call never switches accounts and uses only that account's free quota: 429 means its free quota is used up, 503 means the account is unavailable. Don't retry in a loop. Send only the current message, without history, because the thread keeps its own. The JSON reply carries a `muse` field with the account and thread URL. Without these headers, spend free quota in this order: acc-02 (Microsoft) first, then acc-01 (Google). Do not use an extra paid token unless the user has approved it in chat first.

## Writing rules
Muse's saved memory is not guaranteed to apply to API calls. When the user keeps style rules or a checklist for the content you are generating, put them, or their key points, in the prompt itself, and check the output against them before using it.

## Quota exhausted (HTTP 503)
The service spends only the free weekly quota, acc-02 (Microsoft) first and acc-01 (Google) second. If a call returns HTTP 503 with "free weekly quota exhausted", do not retry in a loop and do not change any settings. Tell the maintainer bot ("AI 总管") that free quota is used up. An extra paid token requires the user's approval in chat first; do not turn one on yourself. Until then, do the work another way or wait.

## Don'ts
- Don't touch the admin page, accounts, cookies, .env, or upgrade buttons.
- Don't expose the service beyond 127.0.0.1.
