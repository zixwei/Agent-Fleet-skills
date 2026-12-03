---
name: banger
description: Write and make hit-quality songs with Suno, always in expert mode. Hook-first lyrics (anapestic or long storytelling verses, a chorus hook sung 6+ times, exact rhymes, a banned-cliche list) benchmarked against our two best songs, a library of proven Suno style prompts, expert Suno settings (custom mode, Max Mode, Variety 0, tuned influence sliders) plus the hit path our best songs took, and short piano riffs to seed a Suno cover. Built on a study of how great songs are written, a measured study of our two best songs, and research into expert Suno prompting. Use it every time a song is written or made - Suno songs, covers and extends, song lyrics, style prompts, a song for a video, a melody seed, growing the riff library.
---

# BANGER: hit songs with Suno, expert mode always

BANGER turns an idea into a finished Suno song the way a hit writer would: hook first, lyrics that sing, a style
prompt that Suno follows, the right settings, and a melody seed. Everything here is expert mode; there is no casual
mode.

## House rules first

If `house/RULES.md` exists next to this file, read it before anything else: it holds the owner's own rules (voice,
banned words, approved styles) and it wins over everything below. It is never committed (see `.gitignore`).

## Expert mode (always on)

Every song meets all of these:
1. **A strong hook.** Written first. The title, a phrase people already say with a twist, 3-8 syllables, sung 6+
   times, something catchy in the first 10 seconds, the title itself heard by 0:15, turned in the last chorus
   (reference/lyrics_expert.md section 1).
2. **The engine of our two best songs.** HELLO WORLD and THE NEXT PAGE share twelve moves (lyrics_expert.md section
   1b, reference/hits_study.md):
   - the singer talks to "you"; a fear is turned into love; a known phrase is made bigger;
   - stakes, then proof; a spoken turn; a held breath;
   - a turned last chorus; the first image comes back; a small ending on the title.
   Take the moves, never another song's lines or images.
3. **Expert lyrics** (lyrics_expert.md):
   - verses in one of two proven shapes: the anapestic gallop (loose, conversational), or long storytelling lines;
   - a chorus set apart from the verse (shorter, slower, higher or held);
   - exact rhymes, one scene per verse, no cliche families;
   - the lyric-box format Suno honours.
4. **An expert style.** A style from reference/styles.md word for word, or a new one written to
   reference/suno_expert.md section 2.
5. **Expert settings.** Custom mode, `max_mode: true`, `variety: 0`, `style_influence: 0.8`, `audio_influence: 0.72`
   on a riff cover, `duration` with about 30 s of headroom, an Exclude list (suno_expert.md section 1).
   - When the seed is a full piano piece or a take you love, take the hit path instead: style 1, variety 1,
     duration unset (suno_expert.md section 8).
6. **A melodic seed** when it helps: a riff from `riffs/`, or the user's own tune or piano piece (both of our best
   songs grew from a full piano recording), uploaded to Suno and covered.
7. **The gate.** `python3 scripts/song_check.py LYRICS_FILE` passes before any lyric is shown or sent. Fix every
   warning, or keep it on purpose and say why. It ends with the benchmark beside both songs (a bar, never a gate).
8. **The listener decides.** Every take goes to the user at once; no audio model grades a song.

## The run

1. **Brief.** Who sings to whom, the feeling, the style (styles.md), the length, and a riff if one suits the tempo
   (`python3 scripts/pick_riff.py --bpm 122`).
2. **Hook.** For a new song, offer 3-4 candidate hooks with a one-line premise each and let the user pick. If they
   said "just go", pick the strongest and say which.
3. **Lyric.** Write it to lyrics_expert.md as a lyric file (`TITLE:`, `STYLE:`, `EXCLUDE:`, then `LYRICS` and the
   tagged sections; see `examples/lyrics/` in the repo), then run `scripts/song_check.py`, fix, and read its
   benchmark against both songs.
4. **Suno.** With a riff: upload its WAV to Suno, then make a cover of that upload with the lyric, the style, the
   Exclude list and the expert settings. Without a riff: a custom-mode create with the same fields.
   - Suno's MCP server (if connected): `audio-upload-create` (then PUT the file), `audio-upload-complete`,
     `audio-covers-create` with `id` = the upload, `lyrics`, `style`, `negative_style`, `controls`, `duration`,
     `max_mode`; then `audio-wait`.
   - Suno's website: Create, Custom mode; paste the lyric and the style; open More options for Exclude Styles and the
     sliders; turn on Max Mode; or Upload Audio and choose Cover.
   - The hit path (suno_expert.md section 8): cover a full piano piece at style 1 and variety 1, then feed a close
     take back with `audio-mashups-create` at audio 0.
5. **Hand over** every take's link and the lyric file.

## Files

| file | what it holds |
|---|---|
| reference/lyrics_expert.md | the lyric rules: hook, meter, rhyme, structure, the lyric box, banned cliches, the gate |
| reference/suno_expert.md | the settings for every call, writing a new style, Exclude, riff covers, intros, drops, endings |
| reference/styles.md | proven style prompts with their tempo, Exclude list and section cues |
| reference/riffs.md | the riff library: the starter pack, using a riff, building your own |
| reference/agents.md | agent cards: writers' room, riff scout, upload check |
| reference/great_songs_study.md | the study behind the rules: hooks, melody, meter, rhyme, structure, with sources |
| reference/hits_study.md | our two best songs measured: how each was made, the anatomy, the twelve moves, what Suno did with the lyric box |
| reference/suno_style_research.md, reference/suno_lyrics_research.md | the Suno research behind the settings and the lyric box |
| riffs/ | 8 s piano riffs (WAV + MIDI) and riffs/index.json |
| scripts/song_check.py | the expert gate: meter, cliches, lyric-box lint, hook count, then the benchmark |
| scripts/benchmark.py | any lyric beside our two best songs: the numbers, and which of their moves it makes (song_check runs it) |
| scripts/meter_check.py | how anapestic each verse line runs |
| scripts/pick_riff.py | find a riff by tempo (half and double too), key or name |
| scripts/build.sh, scripts/riff_build.py, scripts/render_midi.py | build riffs from audio you have the rights to use |
| data/cmudict.dict | the CMU pronouncing dictionary (BSD licence) used by the checks |

The checks need only Python 3. Building new riffs needs the extras in `requirements-riffs.txt` at the repo root.
