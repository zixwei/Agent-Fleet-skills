# Page map: AI Media Agent

URL: `https://ai9app.io/ai-media-agent`. Language versions put a prefix before the path, for example `https://ai9app.io/zh-TW/ai-media-agent`. The page title is **AI Media Agent** (zh-TW **AI 媒體助理**).

A public explainer of the tool is at `/ai-media-agent/intro`. The **Tutorial** button (zh-TW **教學**) at the top right runs a guided tour of the real controls. If you are unsure what a control does, the tour is a safe way to find out, because it spends no credits.

## Layout, top to bottom

```
┌──────────────────────────────────────────────────────────────┐
│ Feed of results (newest at the bottom, just above chatbox)   │
│   each result: media + action buttons + model name + More info│
├──────────────────────────────────────────────────────────────┤
│ CHATBOX (dark rounded card)                                   │
│  Top row:  [Agent type ▾] [AI Agent Mode ◯]   … [History] [⊕ New chat] [Save] [Saved chats] │
│  Workflow pill tabs (Image / Video / Voice)                   │
│  Upload slots / reference thumbnails                          │
│  Prompt box                                                   │
│  Toolbar: [Skill] [Upload] [Model & Settings] [More] …  [≈ N credits] [Send ➤] │
├──────────────────────────────────────────────────────────────┤
│ Effects slider, featured gallery, template banner (below)    │
└──────────────────────────────────────────────────────────────┘
```

## Stable selectors

These attributes do not change with the language. Use them when your browser tool can query the DOM, for example `[data-tour="generate"]`.

| `data-tour` | Control |
|---|---|
| `agent-type` | Agent-type button. Its menu opens on **hover** |
| `agent-mode` | Wrapper of the **AI Agent Mode** switch. **Keep it off** |
| `image-workflow` | AI Image pill tabs (Standard / Interactive Edit) |
| `video-workflow` | AI Video pill tabs |
| `upload` | AI Image upload button. It opens a menu: Upload from computer / Upload from My Stuff |
| `model` | AI Image **Model & Settings** button |
| `video-model` | AI Video model and settings button |
| `more-functions` | **More** menu button |
| `skill` | Skill chip, which rewrites the prompt with a saved prompt skill |
| `prompt` | Prompt textarea (absent in Video Edit until the prompt is revealed) |
| `avatar-upload` | AI Avatar character-image upload |
| `avatar-settings` | AI Avatar settings button |
| `voice-settings` | AI Voice settings button |
| `generate` | Send button (aria-label "Send prompt" / 「送出提示」) |

## Labels, English and zh-TW

### Top row
| English | 繁體中文 | Notes |
|---|---|---|
| AI Image / AI Video / AI Avatar / AI Voice | AI 圖像 / AI 影片 / AI 虛擬人 / AI 配音 | Agent-type menu items |
| Presentation / Motion Graphic Video | (same in menu) | Open Build Studio. **Out of scope** |
| AI Agent Mode | AI Agent/代理模式 | **Must stay off** (grey switch, knob left) |
| History | 歷史記錄 | Past generations and their status |
| New chat | 開新對話 | Shown once the feed has results. It asks whether to save first |
| Tutorial | 教學 | Guided tour |

### Workflow tabs
| English | 繁體中文 |
|---|---|
| Standard · Interactive Edit (image) | 標準 · 互動編修 |
| Reference · Standard · Start / End · Motion · Edit · Upscale (video) | 參考 · 標準 · 首尾幀 · 動作 · 編修 · 放大 |
| Speech · Video audio · Stems · Translate (voice) | 語音 · 影片配音 · 音軌分離 · 影片翻譯 |
| MiniMax Speech / Seed Audio 1.5 (voice engine, Speech tab only) | MiniMax 語音 / Seed Audio 1.5 |

### Toolbar and slots
| English | 繁體中文 |
|---|---|
| Upload | 上傳 |
| Upload from computer / Upload from My Stuff | 從電腦上傳 / 從「我的素材」上傳 |
| Model & Settings | 模型與設定 |
| More | 更多功能 |
| Templates | 範本 |
| Saved prompts | 已存提示詞 |
| Photography Studio | 攝影工作室 |
| 3D Angle | 3D 視角 |
| Pose Studio | 姿勢工作室 |
| Start frame / End frame | 首幀 / 尾幀 |
| Reference settings | 參考圖設定 |
| Reference images / Reference Videos / Reference Audio | 參考圖像 / 參考影片 / 參考音訊 |
| + Add image / + Add video / + Add audio | + 加入圖像 / + 加入影片 / + 加入音訊 |
| Upload clip (up to 60s) (Upscale) | 上傳片段（最長 60 秒） |
| Char img / Audio (Avatar) | 角色圖 / 音檔 |
| Avatar setup / Avatar Studio | 虛擬人設定 / 虛擬人工作室 |
| Voice settings | 語音設定 |
| Add the video to voice (Video audio) | 加入要配音的影片 |
| Add reference voices (optional) | 加入參考聲音（選填） |
| Add audio or a video (Stems) | 加入音訊或影片 |
| Translate into | 翻譯成 |

### Model & Settings dialog (AI Image)
**AI Model** (AI 模型) · **Aspect Ratio** (畫面比例) · **Image Count** (圖像數量) · **Resolution** (解析度) · **Apply Settings** (套用設定). Changes do not take effect until you click Apply Settings.

### Result actions (on each feed item)
| English | 繁體中文 | What it does |
|---|---|---|
| Download / Download Image | 下載 / 下載圖像 | Saves the file to the user's computer |
| Edit | 編輯 | Image: loads it back into the composer as a reference. Video/audio: opens a trim editor |
| Change Angle (3D) | 變更視角（3D） | Opens 3D Angle with this image |
| Generate Video from Image | 以圖像生成影片 | Switches to AI Video with this image attached |
| Upscale | 放大 | Sends a video to the Upscale workflow |
| Add filter | 加入濾鏡 | Free colour-filter picker for a video (preview, then apply, then download) |
| Import to Video Editor | 匯入影片編輯器 | Opens the Video Editor (a different tool, so ask first) |
| Regenerate | 重新生成 | Puts this result's original prompt, settings and references back in the composer. It does **not** send |
| Edit Prompt | 編輯提示詞 | Puts the prompt back in the box for changes |
| More info | 更多資訊 | Shows the full prompt and settings used |
| Sell on Marketplace | 上架市場賺點數 | Lists the result for sale. **Only if the user asks** |

### Dialogs you may meet
| Dialog | What to do |
|---|---|
| Generation progress ("Generating your creation…") | Wait. **Minimise** (最小化) hides it and the job keeps running. **Cancel** stops waiting |
| **High Credit Cost** (高點數消耗提醒), over 500 credits | Stop. Ask the user. Click **Confirm & Generate** (確認並生成) only with their yes, otherwise **Cancel** (取消) |
| **Insufficient Credits** (點數不足) | Stop. Tell the user the required and current amounts. Do not click "Buy more credits" |
| Login notice | Ask the user to sign in themselves |
| "Open new chat" (save before new chat?) | Ask the user: "Save & start new" keeps the old chat and its media, "Start new without saving" drops it |
