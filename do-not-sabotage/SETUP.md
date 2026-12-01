# DoNotSabotage: setup guide

Setup takes about 10 minutes. After that, whenever Claude Code is asked to research something, it hands the job to ChatGPT (Astra) or Gemini 4 Neon, checks the answer, and gives it back to you with sources.

**You need:**
- Claude Code on a Mac.
- **One** of these:
  - a ChatGPT plan that includes Codex. Which Astra version you get depends on your plan, and the skill uses the newest one your plan allows.
  - Google AI Pro or Ultra, for Gemini 4 Neon.

You don't need both. If you have both, the skill uses ChatGPT first.

> Heads up: your research question, and any files Claude points to, are sent to OpenAI or Google.

---

## Step 1: Connect ChatGPT (Codex CLI)

Codex CLI is OpenAI's free terminal app. It runs on your ChatGPT plan.

1. Open **Terminal** (press Cmd + Space, type "Terminal", press Enter).
2. Paste this and press Enter:

   ```bash
   curl -fsSL https://chatgpt.com/codex/install.sh | sh
   ```

   If you use Homebrew or npm, these work too: `brew install --cask codex` or `npm install -g @openai/codex`.
3. Close Terminal and open it again. Then type `codex` and press Enter.
4. Choose **Sign in with ChatGPT**, then finish signing in in the browser window that opens.
5. Back in Terminal, press Ctrl + C to quit Codex.
6. Check it worked:

   ```bash
   codex login status
   ```

   It should say **Logged in using ChatGPT**.

## Step 1 (alternative): Connect Gemini 4 Neon (Antigravity CLI)

Skip this step if you did the ChatGPT step.

Google retired Gemini CLI for personal Google accounts on 18 June 2026. Gemini 4 Neon now runs in Google's **Antigravity CLI**, which needs a **Google AI Pro or Ultra** plan.

1. In Terminal, paste this and press Enter:

   ```bash
   curl -fsSL https://antigravity.google/cli/install.sh | bash
   ```

2. Type `agy` and press Enter. Sign in with your Google account, then quit.
3. Check that Neon is on your plan:

   ```bash
   agy models
   ```

   Look for `gemini-4-neon-high` in the list.

*(These Gemini steps come from Google's official docs. They weren't tested on our Mac, so if a model name in `agy models` differs, use the one it shows.)*

## Step 2: Install the skill

In Terminal, paste this and press Enter:

```bash
curl -fsSL --create-dirs -o ~/.claude/skills/do-not-sabotage/SKILL.md https://novitckii.com/lib/do-not-sabotage/SKILL.md
```

That's the whole skill: one file in `~/.claude/skills/do-not-sabotage/`.

**Downloaded the zip instead?** Unzip it so you have a folder called `do-not-sabotage` in your Downloads, then paste:

```bash
mkdir -p ~/.claude/skills && cp -R ~/Downloads/do-not-sabotage ~/.claude/skills/
```

If you saved the folder somewhere else, change `~/Downloads/do-not-sabotage` to that path.

## Step 3: Check it's working

1. Quit Claude Code completely and open it again, so it loads the new skill.
2. Ask it something that needs research, for example:

   > Research what AI models Google released this month and compare them. Cite sources.

3. Watch the steps. Claude may ask permission to write a small prompt file and to run `codex ...` (or `agy ...`). Approve both. It can take 1 to 5 minutes, because the other model is searching the web.
4. The reply should have source links and end by saying which model did the research.

If Claude starts searching the web itself instead, type `/do-not-sabotage` and then your question. That runs the skill directly.

**Got lots of skills installed?** With many skills, Claude Code shortens the skill list to save space. It can drop this skill's description, and then the skill won't start by itself. Use `/do-not-sabotage your question` every time, or remove skills you don't use.

---

## Picking the model

| You want | The skill runs | Plan needed |
|---|---|---|
| ChatGPT **Astra** (newest) | `codex ... -m gpt-6.2-astra` | Depends on your ChatGPT plan |
| ChatGPT Astra (previous) | `codex ... -m gpt-6-astra` | Used automatically if the newest isn't on your plan |
| Your Codex default | `codex ...` with no `-m` | Any plan with Codex |
| **Gemini 4 Neon** | `agy ... --model gemini-4-neon-high` | Google AI Pro or Ultra |

For Neon, `-high` is the normal setting. `gemini-4-neon-xhigh` thinks longer, and `-medium` and `-low` are faster.

To change the model, open `~/.claude/skills/do-not-sabotage/SKILL.md` in any text editor and edit the model name in the command.

## If something goes wrong

- **"The 'gpt-6.2-astra' model is not supported when using Codex with a ChatGPT account"**: your plan doesn't include that model in Codex. The skill moves on to the previous Astra and then to your default by itself. You don't need to do anything.
- **"command not found: codex"** (or `agy`): close and reopen Terminal. If it still fails, do Step 1 again.
- **"authentication required"** (Gemini): type `agy`, sign in again, then quit.
- **It takes a few minutes**: that's normal. The other model is doing a real web search.
- **Claude says it can't find the skill**: check that the file exists at `~/.claude/skills/do-not-sabotage/SKILL.md`, then restart Claude Code.
