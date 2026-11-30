# Notes become rules

## Asking for notes

After a render, ask for notes against a time: «زمان + چی اشکال داره». A general note («ریتمش خوب نیست») is answered with
a question: at which seconds?

## Applying a note

- Change only what the note names. Re-render. Do not «improve» other things on the way; if you think something else
  should change, ask.
- Because the video is code, find the element by its time and fix it there; do not rebuild the video.

## Saving a note as a rule

Append to `RULES.md` in the project (or in the channel's folder, if it holds several videos):

```markdown
## 2026-11-27
- Captions never use the accent colour for more than one word at a time. (Note on video 12 at 0:23: «همه‌ش طلایی شده».)
- A reaction GIF is used once per video, never repeated. (Note on video 12 at 0:07.)
```

Each rule: the date, the rule in one line, written as a general rule, and in brackets the note it came from.
Read `RULES.md` before every edit; it overrides `brand.md` and any skill.
