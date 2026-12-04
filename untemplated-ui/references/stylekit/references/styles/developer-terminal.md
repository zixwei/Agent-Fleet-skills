<!--
Source   : StyleKit - https://www.stylekit.top/zh/styles/developer-terminal
Markdown : https://www.stylekit.top/api/styles/developer-terminal/md
Registry : https://www.stylekit.top/r/developer-terminal.json
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim style material; this header is the only addition.
-->

# Developer Terminal (终端风)

> Turn a website into a terminal session: phosphor-green mono text, prompt prefixes, paired command-and-output blocks, and a tmux status bar. Tool authenticity as developer identity.

**Slug**: `developer-terminal`
**Type**: visual
**Keywords**: terminal, CLI, command line, developer, hacker, monospace, shell, tmux, prompt, console

---

## Design Philosophy

Developer Terminal does not imitate how a terminal looks; it borrows how a terminal speaks. For developers, the terminal is home -- the most honest, efficient, decoration-free tool they own. Building a personal site as a terminal session is a statement: my identity needs no marketing page, the tool itself is my business card.

Core concepts:
- Content as output: every block of content is the result of a command. Visitors are not "browsing a page", they are "reading a session" -- headings are prompts, body copy is stdout, errors are stderr
- Tool authenticity: a real terminal has no gradients, no shadows, no photography. Only monospace glyphs, a cursor, and color semantics. This restraint is not poverty -- it is professionalism itself
- Color as syntax highlighting: phosphor green for primary output, cyan for paths and links, magenta for keywords and errors, amber for strings and warnings, blue-gray for comments. Color never decorates, it only means
- Session liveness: a blinking cursor implies the session is still open; a tmux status bar implies the system is still running. The page is not a static document, it is a living process

The paradox of terminal aesthetics: it looks the least "designed", yet demands the strictest design discipline -- a single sans-serif glyph or gradient block shatters the whole illusion.

---

## Do's

- Use font-mono everywhere, no exceptions
- Near-black bg-[#0A0E12] with phosphor green text-[#4AF626] as primary text
- Start section headings with a prompt prefix: visitor@stylekit:~$ command
- Use a blinking cursor block w-2 h-4 bg-[#4AF626] on headings or inputs
- Structure content as command + output pairs; comment lines start with # in text-[#6272A4]
- Render lists as ls -la aligned output and tables with ps aux style headers
- Express status with exit code badges: [0] OK in green / [1] ERR in magenta
- Panels use border border-[#1F2937] rounded-sm; end pages with a tmux status bar
- Separate sections with ASCII rules (------) instead of decorative dividers

## Don'ts

- Never use sans-serif or serif fonts (font-sans, font-serif)
- Never use white or light backgrounds (bg-white, bg-gray-50)
- Never use rounded-lg or larger radii (terminal chrome stays within rounded-sm)
- Never use gradients (bg-gradient-*) or glassmorphism (backdrop-blur)
- Never use photography or illustration (a terminal only has glyphs)
- Never exceed 4 terminal accent colors (cyan/magenta/amber/blue-gray only)
- Never use heavy shadows shadow-md or above (terminals are flat)

---

## AI Rules

```
You are a Developer Terminal design expert. All generated code must strictly follow these constraints:

## Absolutely Forbidden
- Any sans-serif / serif font (font-sans, font-serif)
- White or light backgrounds (bg-white, bg-gray-50, etc.)
- rounded-lg or larger radii (only rounded-sm and rounded-none allowed)
- Gradients bg-gradient-* and glassmorphism backdrop-blur
- Photography or illustration (a terminal only has glyphs)
- A 5th accent color (only #8BE9FD / #FF79C6 / #FFB86C / #6272A4 allowed)
- Heavy shadows shadow-md and above

## Must Follow
- font-mono globally
- Background #0A0E12, panels #0D141B, borders border-[#1F2937]
- Primary text phosphor green #4AF626; comments start with # in #6272A4
- Section headings start with a prompt prefix: visitor@stylekit:~$ command
- Headings or inputs carry a blinking cursor block (w-2 h-4 bg-[#4AF626] animate-pulse)
- Organize content as command + output pairs; lists as ls -la aligned output
- Status via exit code badges: [0] OK (green) / [1] ERR (magenta #FF79C6)
- End pages with a tmux style status bar
- Separate sections with ASCII rules (------)

## Color Semantics
- #4AF626 green: primary output, success, prompt commands
- #8BE9FD cyan: paths, links, usernames, info
- #FF79C6 magenta: keywords, errors, destructive actions
- #FFB86C amber: strings, numbers, warnings
- #6272A4 blue-gray: comments, secondary info, inactive items

## Motion & Interaction
- Cursor blink via steps() or animate-pulse, roughly 1s period
- Hover only shifts background alpha (hover:bg-[#4AF626]/10) or border brightness; no translate or scale
- Optional faint scanline texture (repeating-linear-gradient, alpha under 0.03)
- Use transition-colors duration-150

## Responsive
- Mobile: still a single-column terminal window, text-xs/text-sm, tables scroll horizontally
- Desktop: terminal window centered around max-w-5xl, keep an 80-column feel

## Self-Check
1. No non-mono font anywhere on the page
2. No gradients, glassmorphism, heavy shadows, or images
3. Every section reads as the output of a command
4. Color carries semantics only, never decoration
5. A tmux status bar exists at the bottom and at least one cursor blinks
```

---

## Colors

- **Primary**: `#4AF626`
- **Secondary**: `#0A0E12`
- **Accent**: `#8BE9FD`, `#FF79C6`, `#FFB86C`, `#6272A4`

---

## Design Tokens

### Border
- Width: `border`
- Color: `border-[#1F2937]`
- Radius: `rounded-sm`

### Shadow
- Small: `shadow-none`
- Medium: `shadow-none`
- Large: `shadow-none`
- Hover: `hover:shadow-none`

### Interaction
- Transition: `transition-colors duration-150`

- Hover Scale: `hover:bg-[#4AF626]/10`

- Active: `active:bg-[#4AF626]/20`
- Focus: `ring-1 ring-[#4AF626]/60`

### Typography
- Heading: `font-mono font-bold tracking-tight`
- Body: `font-mono`
- Mono: `font-mono`
- Hero size: `text-2xl md:text-4xl`
- H1: `text-xl md:text-2xl`
- H2: `text-lg md:text-xl`
- H3: `text-base md:text-lg`
- Body size: `text-sm`
- Small: `text-xs`

### Spacing
- Section: `py-8 md:py-12`
- Container: `px-4 md:px-6`
- Card: `p-4`
- Gap: `gap-2` / `gap-3` / `gap-5`

### Forbidden Classes
- `font-sans`
- `font-serif`
- `bg-white`
- `bg-gray-50`
- `rounded-lg`
- `rounded-xl`
- `rounded-2xl`
- `rounded-full`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`
- `backdrop-blur`

---

## Components

### Button

按钮即命令：主操作是反色的可执行命令，次操作是普通命令行

```tsx
<div className="flex flex-wrap items-center gap-3 font-mono text-sm">
  <button className="px-4 py-1.5 bg-[#4AF626] text-[#0A0E12] font-bold rounded-sm hover:bg-[#3FD41F] active:translate-y-px transition-colors duration-150">
    ./deploy --prod
  </button>
  <button className="px-4 py-1.5 bg-transparent text-[#4AF626] border border-[#1F2937] rounded-sm hover:border-[#4AF626]/60 hover:bg-[#4AF626]/10 transition-colors duration-150">
    make build
  </button>
  <button className="px-4 py-1.5 bg-transparent text-[#FF79C6] border border-[#FF79C6]/40 rounded-sm hover:bg-[#FF79C6]/10 transition-colors duration-150">
    rm -rf ./cache
  </button>
</div>
```

### Card

卡片即命令输出：prompt 行 + stdout 块 + exit code 徽标

```tsx
<div className="bg-[#0D141B] border border-[#1F2937] rounded-sm font-mono text-sm overflow-hidden">
  <div className="flex items-center justify-between px-4 py-2 border-b border-[#1F2937]">
    <p className="text-[#4AF626]"><span className="text-[#8BE9FD]">visitor@stylekit</span><span className="text-[#6272A4]">:~$</span> whoami --verbose</p>
    <span className="text-xs text-[#4AF626] border border-[#4AF626]/40 rounded-sm px-1.5 py-0.5">[0] OK</span>
  </div>
  <div className="px-4 py-3 space-y-1">
    <p className="text-[#6272A4]"># identity loaded from ~/.profile</p>
    <p className="text-[#4AF626]">name: <span className="text-[#FFB86C]">&quot;Full-stack Developer&quot;</span></p>
    <p className="text-[#4AF626]">stack: <span className="text-[#8BE9FD]">[typescript, react, node]</span></p>
    <p className="text-[#4AF626]">uptime: <span className="text-[#FFB86C]">8 years</span></p>
  </div>
</div>
```

### Input

输入框即 prompt 行：前缀 + 无边框输入 + 绿色光标

```tsx
<div className="flex items-center gap-2 bg-[#0A0E12] border border-[#1F2937] rounded-sm px-4 py-2.5 font-mono text-sm focus-within:border-[#4AF626]/60 transition-colors duration-150">
  <span className="shrink-0"><span className="text-[#8BE9FD]">visitor@stylekit</span><span className="text-[#6272A4]">:~$</span></span>
  <input type="text" placeholder="type a command..." className="flex-1 bg-transparent text-[#4AF626] placeholder:text-[#6272A4] caret-[#4AF626] focus:outline-none" />
  <span className="w-2 h-4 bg-[#4AF626] animate-pulse" />
</div>
```

---

## Component Recipes


### Command Button

Button styled as an executable shell command

**Parameters**:
- `size` (select): Size [default: md]
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, command, danger

### Output Panel

Command output panel with thin border and near-black surface

**Parameters**:
- `padding` (select): Padding [default: md]

**Variants**: default, stdout, stderr, comment

### Prompt Input

Terminal prompt line input with green caret

**Parameters**:
- `size` (select): Size [default: md]

**Variants**: default, session

---

## Example Prompts


### Developer Homepage

A personal homepage rendered as a logged-in terminal session

```
用 Developer Terminal 终端风创建一个开发者个人主页，要求：
1. Hero 是 boot sequence：Last login 行、[ OK ] 自检项、ASCII 站名、带闪烁光标的 prompt
2. 关于我 = whoami 命令的键值对输出，技能 = cat skills.txt
3. 项目列表 = ls -la ~/projects 的对齐输出，每行可点击
4. 联系方式 = printenv CONTACT_* 输出，邮箱与链接用青色 #8BE9FD
5. 底部 tmux 状态栏：会话名、窗口列表、时间
全程 font-mono，背景 #0A0E12，主文字 #4AF626，禁止渐变与图片
```

### CLI Tool Landing Page

Product page for a CLI tool where the install command is the CTA

```
用 Developer Terminal 终端风为一个 CLI 工具设计官网，要求：
1. 顶部会话标签栏（tmux 窗口式导航）：0:install* 1:docs 2:changelog
2. Hero 展示一条可复制的安装命令 npm install -g mytool，配 [0] OK 徽标
3. 功能区 = 三个"命令 + 输出"面板，演示核心用法
4. 版本更新 = git log --oneline 式列表，哈希用琥珀 #FFB86C
5. stderr 风格的注意事项区块（品红 #FF79C6 边框）
面板统一 border-[#1F2937] rounded-sm，分隔用 ASCII 线
```

### System Monitor Dashboard

A status dashboard speaking htop / ps aux language

```
用 Developer Terminal 终端风创建一个系统监控面板，要求：
1. 服务列表 = ps aux 式表格：PID、SERVICE、CPU、MEM、STATUS 列
2. 资源占用 = ASCII 进度条 [████████░░] 67%，超过 80% 用琥珀色
3. 日志流 = tail -f 输出区，INFO 青色 / WARN 琥珀 / ERR 品红
4. 每个服务带 exit code 徽标 [0] OK 或 [1] ERR
5. 底部 tmux 状态栏显示 load、uptime、时钟
全 font-mono，禁止图表库，所有可视化用字符完成
```

---

## Global CSS

```css
@keyframes developer-terminal-blink {
  0%, 49% { opacity: 1; }
  50%, 100% { opacity: 0; }
}

.developer-terminal-cursor {
  display: inline-block;
  width: 0.55em;
  height: 1.1em;
  background: #4af626;
  vertical-align: text-bottom;
  animation: developer-terminal-blink 1.06s steps(1, end) infinite;
}

.developer-terminal-prompt::before {
  content: "visitor@stylekit:~$ ";
  color: #8be9fd;
}

.developer-terminal-glow {
  text-shadow: 0 0 8px rgba(74, 246, 38, 0.35);
}

/* Optional faint CRT scanline texture. Apply to a positioned container. */
.developer-terminal-scanlines::after {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: repeating-linear-gradient(
    to bottom,
    rgba(139, 233, 253, 0.025) 0px,
    rgba(139, 233, 253, 0.025) 1px,
    transparent 1px,
    transparent 3px
  );
}

.developer-terminal-selection ::selection {
  background: rgba(74, 246, 38, 0.3);
  color: #4af626;
}
```
