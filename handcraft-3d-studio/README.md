# Handcraft 3D Studio

通用 **3D 手工微缩视觉创作工坊** Agent Skill（基于开源项目 [xikhar/papercraft](https://github.com/xikhar/papercraft) 扩展）。

用浏览器里的 Three.js 与手工材质工艺，一次搭建 3D 微缩舞台，即可直接派生 **交互式 3D 场景 / 滚动长卷网页、多页 3D 立体有声绘本、16:9 / 9:16 宣传片（MP4）、以及高清海报与小红书 3:4 套图**。

---

## 三大内置手工材质工艺

开工前会自动展示三套同构图工艺标杆样图供选择：

| 工艺 ID | 风格名称 | 视觉特征与动效 | 标杆样图 |
| --- | --- | --- | --- |
| `cardstock` | **水彩卡纸**（默认） | 温暖宣纸水彩 + 5px 暖白手剪边 + 3D 铰链折立 | ![水彩卡纸](./references/samples/craft-0-watercolor-cardstock.jpg) |
| `papercut` | **镂空纸雕** | 0px 锐利激光镂空 + 暖琥珀光影灯箱 + 真透光投影 | ![镂空纸雕](./references/samples/craft-1-papercut-lightbox.jpg) |
| `clay` | **黏土毛毡** | 软陶体积感与指纹质感 + 羊毛毡草地 + 12fps 定格动画 | ![黏土毛毡](./references/samples/craft-2-clay-felt-diorama.jpg) |

---

## 核心扩展能力

- **四种交付形态一键复用**：
  - **Mode A**：交互式 3D 微缩展台 / 多章节垂直滚动长卷网页
  - **Mode B**：多页 3D 立体有声绘本（含音字同步高亮与自动翻页）
  - **Mode C**：16:9 横屏 / 9:16 竖屏电影级宣传片（本地 Chrome 逐帧渲染 + FFmpeg 合成，不走 AI 视频模型抽卡）
  - **Mode D**：高清海报与小红书 3:4 多图套图
- **双模式单件贴图管线（全客户端开箱即用）**：
  - **AI 生图增强模式**：在自带生图工具的环境（如 Cursor 或配置了生图 MCP）自动生成品红底精灵图集并精抠质检；
  - **100% 纯代码模式**：在无生图工具的环境（如原生 Claude Code、Codex、DeepSeek harness）自动切换至内置 `craft-artist.js` 纯代码手工绘制引擎（含三大工艺专属画法），无需额外 API 也能跑通。
- **七套联动色彩主题**：宣纸古韵、青绿山水、水墨江南、星夜奇幻、樱粉绘本、敦煌壁画、北欧森林。
- **内置中文配音与免费配乐工作流**：
  - 配音支持免费免 Key 的 `edge-tts`（附带离线 4 音色网页试听器 `references/samples/voices/audition.html`）与拟人感更强的 `Fish Audio`；
  - 宣传片自动抓取 Pixabay 免版权无 Content ID 音乐，先出 10 秒 3 首试听对比片再渲染全片。

---

## 安装方式

### 方式一：通过 CLI 一键安装（推荐）

把下面命令发给你的 Agent，或在终端直接执行：

```bash
npx skills add lampooo/handcraft-3d-studio
```

### 方式二：手动安装

```bash
git clone https://github.com/lampooo/handcraft-3d-studio.git ~/.agents/skills/handcraft-3d-studio
```

- **Cursor / Codex**：放入 `~/.agents/skills/handcraft-3d-studio/`（确保打开这一层即可看到 `SKILL.md`），新开对话即可使用；
- **Claude Code**：放入 `~/.claude/skills/handcraft-3d-studio/`，重启会话生效。

### 本地环境依赖

- Python [`uv`](https://docs.astral.sh/uv/)（用于运行自动抠图、配音、BGM 抓取和逐帧录屏脚本）
- 本机安装 Google Chrome 浏览器（用于 Playwright WebGL 截图与视频逐帧渲染）
- 如需渲染视频，本机需安装 `ffmpeg`

---

## 快速上手

新开对话后输入 `/handcraft-3d-studio` 加你的主题即可：

```text
/handcraft-3d-studio 帮我做一个中国历史十三朝变迁的 3D 滚动长卷
```

```text
/handcraft-3d-studio 帮我做一个《孟母三迁》3D 立体有声绘本
```

```text
/handcraft-3d-studio 用黏土毛毡定格动画风格，做一条 40 秒《萤火虫为什么会发光》科普视频
```

完成后在生成项目的目录下启动本地静态服务预览（请勿直接双击 `index.html`）：

```bash
python3 -m http.server 8765
```

浏览器访问 `http://127.0.0.1:8765` 即可预览交互效果。

---

## 致谢与协议

- 3D 纸艺底座思路与 `templates/core/lib/` 核心纸艺模块源自开源项目 [xikhar/papercraft](https://github.com/xikhar/papercraft)。
- 本项目采用 [MIT License](./LICENSE) 开源。
