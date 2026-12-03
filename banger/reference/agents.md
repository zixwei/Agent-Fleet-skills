# Agent cards

Agents do the parts that are wide or mechanical. Lyrics stay one hand (the lead writer's) unless a writers' room is asked for. Give each agent its card and exact files, never the whole skill. Every workflow script carries
`// bounds: agents<=N rounds<=R` (at most 3 rounds, at most 2 workflows at once).

## Card 1: Suno upload check (one agent for a whole batch)

You check whether Suno's upload filter accepts each piano blip. Files: the WAV paths listed below. For each file:

1. Load the tools once with ToolSearch: `select:mcp__suno__audio-upload-create,mcp__suno__audio-upload-complete,mcp__suno__audio-wait`.
2. `audio-upload-create` with a neutral title `riff check <n>` (never the song's name).
3. Send the file: `curl -s -o /dev/null -w '%{http_code}' -T "<wav>" "<upload_url>"` (expect 200). The URL is a
   one-upload credential: don't print it in your final answer.
4. `audio-upload-complete` with the session id.
5. After every 12 completes, `audio-wait` with those ids and `until: complete`.
6. `status: complete` = passed (keep the id); `status: error` with "copyright restrictions" = refused; anything else =
   error (give the text).

Write the results as JSON to the results path given, `{slug: {"status": "passed|refused|error", "id": "...",
"error": "..."}}`, and return only a one-line count per status. Never generate songs, never download, never delete.

## Card 2: writers' room (when asked for)

Each writer gets: the brief (who sings to whom, the feeling), the style from styles.md, the riff's tempo, the rules in
lyrics_expert.md, and ONE hook candidate. Writer N writes a full lyric for its hook. A judge scores every draft against
the hook test and the checklist in lyrics_expert.md and returns the ranking with reasons; the lead merges the best
lines and runs `lyric_check.py` and `meter_check.py`. Writers never see each other's drafts.

## Card 3: riff scout (growing the library)

Find current songs with strong melodic hooks: the newest Billboard Hot 100 and Spotify global charts, plus dance,
K-pop, film and game themes. Return `[slug, "Artist Title official audio", [[title words]]]` rows for
`scripts/build.sh`, skipping songs already in riffs/index.json and songs whose hook is someone else's older melody.
