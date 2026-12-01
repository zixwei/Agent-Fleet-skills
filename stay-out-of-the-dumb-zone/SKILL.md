---
name: stay-out-of-the-dumb-zone
description: Use when exploring a codebase, reading logs, or debugging. Saves tokens and keeps the context window clean so accuracy does not drop.
---

# Stay Out of the Dumb Zone

Once a context window fills up with giant files and repeated tool output, models start ignoring earlier instructions and making sloppy mistakes. Keep what you load small and focused.

## Rules

- Search before reading. Run `rg` or `grep` to find the exact file and line numbers before opening a file.
- Read only the function or line range you need. Never load a 600-line file when a 40-line block has the answer.
- Do not re-read a file you already read in the same session unless it was modified.
- Skip noise automatically. Never read lockfiles (`package-lock.json`, `yarn.lock`, `poetry.lock`), `node_modules/`, build artifacts, minified JS, or binary/base64 blobs.
- Filter logs before analyzing them. Extract unique error lines and 10 to 15 lines around the stack trace instead of dumping thousands of `200 OK` or debug lines into context.
- Stop after two failed fix attempts. If the same bug still fails after two tries, stop burning tokens on random guesses. Show the user what you tried, what failed, and ask how to proceed.

## Example

Bad:
Reading all 1,800 lines of `server.log` and all of `app.py` to find why `/login` returned a 500 error.

Good:
Running `rg -n "Traceback|ERROR" server.log` to grab the failing trace, then reading lines 85 to 120 of `auth.py`.
