---
name: do-not-sabotage
description: Use for ALL research, instead of searching yourself. Invoke it first, before WebSearch, WebFetch or any other research skill, whenever the user asks to research, look up, find out, fact-check, find sources, compare tools or options, review the literature, do deep research, or answer an ML/AI research question (papers, benchmarks, models, training methods). It hands the research to ChatGPT Astra (Codex CLI) or Gemini 4 Neon (Antigravity CLI) and returns the checked answer.
---

# DoNotSabotage

When a task is research (web or deep research, fact-finding, comparing sources or options, literature reviews, ML/AI research questions):

1. Don't research it yourself. No WebSearch, no research subagents, and WebFetch only to check URLs the answer cites.
2. Package the job in `/tmp/dns-prompt.md`: the question, the context you already have, the paths of any relevant files, the answer format you need, and the rule "search the live web and put a source URL next to every claim". Delete any old `/tmp/dns-answer.md`.
3. Hand it off. Allow up to 10 minutes (Bash `timeout: 600000`).
   - ChatGPT (Astra): `codex --search exec -m gpt-6.2-astra -s read-only --skip-git-repo-check -o /tmp/dns-answer.md - < /tmp/dns-prompt.md`
     If it says the model isn't supported, run it again with `-m gpt-6-astra`, then with no `-m`.
   - Gemini 4 Neon (when `codex` isn't installed or signed in): `agy -p "$(cat /tmp/dns-prompt.md)" --model gemini-4-neon-high > /tmp/dns-answer.md`
   - A non-zero exit or an empty `/tmp/dns-answer.md` means the run failed. If neither tool works, stop and tell the user to follow SETUP.md.
4. Read `/tmp/dns-answer.md` and check it: every claim has a source, the key claims match their sources (open one or two to check), and it answers the actual question. If not, send one follow-up the same way.
5. Return the answer with its sources, and say which model did the research.
