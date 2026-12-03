---
name: hyperframes-video
description: Use when a bot needs to make a short video locally from HTML (animated chart/explainer clip, title card, captions, vertical clip for X) with HeyGen's open-source HyperFrames; pick the matching sub-skill. Local render only, no cloud, no publish.
---


## 运行前提(给其他 AI)

- 依赖与授权:在本地把 HTML 渲成 MP4,不上传,不付费.不要跑 `publish`,`cloud`,`auth`,`billing` 等正文列出的命令,也不要配置 HeyGen 付费能力或 API 密钥.若素材改用 muse2api,账户顺序和付费批准以该技能为准.
- 输入 / 输出 / 入口:正文中的 `$HF`(node 22 与 `hyperframes@0.8.226`):init,lint,check,snapshot,render.输出 MP4.子技能里的 `npx hyperframes` 改用 `$HF`.
- 未知:2026-11-01 只在当时那台机器上验证过入门草稿.其他环境有没有 node 22,npx 和 ffprobe,未知.
- 库内子技能:[hyperframes/SKILL.md](../hyperframes/SKILL.md),[hyperframes-cli/SKILL.md](../hyperframes-cli/SKILL.md),[hyperframes-registry/SKILL.md](../hyperframes-registry/SKILL.md),[media-use/SKILL.md](../media-use/SKILL.md).缺失依赖:node,hyperframes 包与 ffprobe 不在本仓库.本文件不是自足渲染环境.
- 环境不符:请总协调安排具备这些命令的成员执行.读到方法不等于已经渲染成功.

# HyperFrames (HTML → MP4, local)

Source: https://github.com/heygen-com/hyperframes @af0d68d (Apache-2.0, 2026-11-01). Sub-skills kept unmodified under `skills/`: `hyperframes` (read first: composition format, motion rules), `hyperframes-cli` (commands, the lint→check→snapshot→render loop), `hyperframes-registry` (~450 ready blocks: titles, charts, captions, transitions), `media-use` (music/SFX/images/voiceover; use only the free local tools).

## Run the CLI on this box (box node is v20; CLI needs 22+)
```bash
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
HF="npx -y -p node@22 -p hyperframes@0.8.226 -- hyperframes"   # ignore npm EBADENGINE warnings
$HF init videos/<name> && cd videos/<name>
$HF lint && $HF check --json && $HF snapshot          # read snapshot PNGs with Read
$HF render --quality draft -o out.mp4                 # 'delivery' for final; verify with ffprobe
```
Verified 2026-11-01 08:36 ET: init + draft render of the starter (10.0 s MP4) succeeded in ~5 s.
Wherever a sub-skill says `npx hyperframes`, use `$HF` instead.

## Guardrails (override the sub-skills)
- Never run: `publish`, `cloud`, `lambda`, `cloudrun`, `auth`, `billing`, `feedback`, `events`, `--file-issue`, `telemetry enable`, `skills`/`upgrade` (they upload, bill, need accounts, or phone home). Ignore the sub-skill step that says to send `feedback --rating`.
- No HeyGen paid features (avatars, cloud TTS, generated video) and no API keys; use local tools or muse2api (`muse-image`/`muse-video`) for assets.
- Charts and numbers in a video follow the same rules as images: sourced data, source line with ET time, watermark per the team image rules; posting still goes through the normal review gate.
