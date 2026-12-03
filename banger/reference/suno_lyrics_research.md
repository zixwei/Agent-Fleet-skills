# Research: Suno lyric-box syntax and lyric craft (2026-12-02)

One research agent, 187 tool calls over Suno help and release notes, community guides and songwriting teachers.
Evidence tags: OFFICIAL (Suno says so), TESTED (results shown), ANECDOTAL. Reddit was blocked to the agent, so
r/SunoAI findings come through guides that cite them. The rules the skill applies are in lyrics_expert.md.


**OFFICIAL** = Suno says so. **TESTED** = results or worked examples shown (sample noted). **ANECDOTAL** = no results shown. Suno documents little lyric syntax; no controlled tag test is public. Reddit was blocked; r/SunoAI findings come via guides citing threads.

## 1. The lyric box

**What Suno documents**
- The web lyrics editor (July 2026) offers section labels (Verse, Outro), a "Lyricist" trained on your lyrics, plain-language line edits and rhymes for a highlighted word. [note](https://suno.com/release-notes/lyrics-improvements-on-web) OFFICIAL
- Only official bracket tip found: [female vocals] in lyrics plus "male vocals" in Exclude (2024); Custom mode also has Vocal Gender. [note](https://suno.com/release-notes/exclude-styles), [help](https://help.suno.com/en/articles/10153473) OFFICIAL
- Editing displayed lyrics doesn't change the singing; Replace Section or a v6 line edit regenerates audio. [notes](https://suno.com/release-notes?products=music-model), [Song Editor](https://help.suno.com/en/articles/6141505) OFFICIAL

**Section tags**
- Consensus set (any may be ignored): Intro, Verse 1/2, Pre-Chorus, Chorus, Post-Chorus, Hook, Bridge, Breakdown, Build, Drop, Break, Interlude, Instrumental, Solo, Final Chorus, Outro, Fade Out, End. [Pastebin v6](https://pastebin.com/ZFsx2ZAt), [Crosley](https://blakecrosley.com/guides/suno-ai-music-generation) ANECDOTAL
- In 81,000 Suno songs (2024), verse and chorus tags dominate; users often name the instrument in the tag ("guitar solo"). [Casini et al.](https://arxiv.org/html/2509.11824) TESTED (corpus)
- Use Bridge and Outro once and Build at most once. Pre-Chorus gets sung. [field guide](https://github.com/mttkllr/suno-field-guide) ANECDOTAL
- Bare [Intro] is unreliable (v4.5+ may build an instrumental from the verse or chorus melody); [Short Instrumental Intro] is fragile. [HowToPromptSuno](https://howtopromptsuno.com/making-music/song-structure-tags), [field guide](https://github.com/mttkllr/suno-field-guide), [Pastebin](https://pastebin.com/ZFsx2ZAt) ANECDOTAL
- Number verses (an unnumbered [Verse] can reuse one melody); identical chorus text brings its melody back. [Undetectr](https://undetectr.com/blog/write-lyrics-for-suno-ai), [Crosley](https://blakecrosley.com/guides/suno-ai-music-generation) ANECDOTAL
- A tag only names a section; it can't make weak writing act like a chorus or ending. [Jack Righteous](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/why-your-suno-v6-meta-tags-arent-working), [field guide](https://github.com/mttkllr/suno-field-guide) ANECDOTAL

**Inline cues**
- Label, then at most two cues (voice, arrangement), bracketed separately or after a colon: [Verse 2: half-time, close-miked]. Pipes and commas behaved alike in one report. [Pastebin](https://pastebin.com/ZFsx2ZAt), [Crosley](https://blakecrosley.com/guides/suno-ai-music-generation) ANECDOTAL
- Long cue chains get ignored or sung; confusion reportedly starts around five or six. [Casini et al.](https://arxiv.org/html/2509.11824) (citing suno.wiki), [niller2005](https://niller2005.github.io/suno/guide/meta-tags.html), [Pastebin](https://pastebin.com/ZFsx2ZAt) ANECDOTAL
- Write what you want: "no piano" keeps the piano, so use Exclude. [Pastebin](https://pastebin.com/ZFsx2ZAt) ANECDOTAL; [Exclude](https://help.suno.com/en/articles/3161921) OFFICIAL

**Vocal delivery**
- Cue delivery per section: one v6 track honoured a bridge-only "whispered" cue. [HookGenius v6](https://hookgenius.app/learn/suno-v6-guide/) TESTED (one track)
- Extreme-vocal tags in the lyric box are often ignored; put them in Style. "Soft" can turn into whispering. Effects like vocoder persist until a cue ends them. [field guide](https://github.com/mttkllr/suno-field-guide), [Pastebin](https://pastebin.com/ZFsx2ZAt) ANECDOTAL

**Instrumental passages**
- Name instrument, job and length, with no lyrics under the tag: [Guitar Solo: 8 bars, lead melody]. A bare [Instrumental] or [Solo] may last a bar, or about a second. [Pastebin](https://pastebin.com/ZFsx2ZAt), [field guide](https://github.com/mttkllr/suno-field-guide), [HookGenius](https://hookgenius.app/learn/fix-suno-structure/) ANECDOTAL
- Fully instrumental: the Instrumental toggle ([help](https://help.suno.com/en/articles/3197377), OFFICIAL); if vocals leak, add [Instrumental] and exclude vocals ([Crosley](https://blakecrosley.com/guides/suno-ai-music-generation), [HowToPromptSuno](https://howtopromptsuno.com/style-lyrics/how-do-i-make-instrumental), ANECDOTAL).

**Endings**
- Songs tend to end only after a full verse-chorus cycle. [HowToPromptSuno](https://howtopromptsuno.com/common-problems/how-do-i-end-the-song) ANECDOTAL
- [End] alone after the last lyric (fails more after an overlong final section); [Fade Out] fades instead. Claimed 85-90% success, no data. [field guide](https://github.com/mttkllr/suno-field-guide), [niller2005](https://niller2005.github.io/suno/guide/meta-tags.html) ANECDOTAL
- Song Editor crop and fades are the deterministic fallback. [Song Editor](https://help.suno.com/en/articles/6141505) OFFICIAL

**Repeats, invented lines, hooks**
- Write every repeat out: "(x2)" is unreliable, and a hook written once may never return. [HookGenius](https://hookgenius.app/learn/suno-lyrics-formatting/), [Jack Righteous](https://jackrighteous.com/en-gb/blogs/music-creation-process-guide/why-ai-music-ignores-lyrics) ANECDOTAL
- Stray singing or looping comes from an empty lyric box, very short lyrics, or lyric-like (quoted, poetic, ALL-CAPS) text in Style. [field guide](https://github.com/mttkllr/suno-field-guide), [Undetectr](https://undetectr.com/blog/write-lyrics-for-suno-ai) ANECDOTAL
- Over-dense lyrics get rushed or lose later sections; cut setup lines rather than add tags. [Jack Righteous](https://jackrighteous.com/en-gb/blogs/music-creation-process-guide/why-ai-music-ignores-lyrics) ANECDOTAL

**Backing vocals and ad-libs**
- Parentheses are sung as backing vocal, echo or call-and-response; use one or two per line. Instructions in parentheses get sung too, sometimes as gang vocals. [Pastebin](https://pastebin.com/ZFsx2ZAt), [field guide](https://github.com/mttkllr/suno-field-guide) ANECDOTAL

**Punctuation, spelling, numbers**
- A repeated vowel or final letter holds the note ("nooow"). Letters separated by spaces or hyphens are sung one at a time. [TechZnap demo](https://readray.ai/en/notes/suno-ai-20251031/8-suno-ai-tricks-pro-music) TESTED (audio demo)
- Commas breathe, full stops reset, ellipses hesitate, "!" pushes; hyphen runs speed rap but smear if overused. [field guide](https://github.com/mttkllr/suno-field-guide), [Pastebin](https://pastebin.com/ZFsx2ZAt), [Undetectr](https://undetectr.com/blog/write-lyrics-for-suno-ai) ANECDOTAL
- "-er" endings can be swallowed, and one user avoids "-s" on stressed notes; respell only failing words. Count-ins mutate; chord names get sung. [Pastebin](https://pastebin.com/ZFsx2ZAt), [Undetectr](https://undetectr.com/blog/write-lyrics-for-suno-ai) ANECDOTAL

**Length**
- v6 takes 5,000 lyric characters (from the composer's counter). Section length follows line count. [HookGenius v6](https://hookgenius.app/learn/suno-v6-guide/) TESTED; [Apipass](https://apipass.dev/blogs/suno-v5-common-issues-and-solutions) ANECDOTAL
- v6 runs up to 8 minutes; Max Mode is advised over two minutes and for consistent vocals. [length](https://help.suno.com/en/articles/13924929), [v6 FAQ](https://help.suno.com/en/articles/13924481) OFFICIAL Long songs reportedly still degrade near the end. [Undetectr](https://undetectr.com/blog/write-lyrics-for-suno-ai) ANECDOTAL

## 2. Craft

- Stressed syllables go on strong beats (1 and 3 in 4/4). Content words carry stress, function words don't, and stress on a weak beat sounds hurried. [Pattison](https://patpattison.com/language-and-songwriting), [Perfect Match](https://www.patpattison.com/perfect-match) TESTED (worked examples)
- Lyric phrase breaks should fall with melodic ones; if a thought crosses, repeat a bridging word. [Pattison](https://www.patpattison.com/lyric-and-melodic-phrases) TESTED (worked)
- Matching stress counts and predictable rhyme feel settled (chorus); mismatched counts or unresolved rhyme push forward (verse, pre-chorus). Conviction lines start on the downbeat, longing lines late in the bar. [Pattison](https://www.patpattison.com/structure-creates-expectations), [phrasing](https://www.patpattison.com/art-of-phrasing) TESTED (worked)
- Rhyme scheme sets motion: aabb halts, abab flows, xxaa delays arrival, abba floats. [Pattison](https://www.patpattison.com/copy-of-pov-verse-development) TESTED (worked)
- Rhyme strength, strongest first: perfect, family, additive/subtractive, assonance, consonance. Looser rhyme suits unresolved feelings; rhyme the stressed syllable; forced rhymes breed clichés. [iZotope](https://www.izotope.com/en/learn/5-types-of-rhymes-you-can-use-in-your-song), [Pattison Q&A](https://americansongwriter.com/q-and-a-on-rhyme-with-pat-pattison/) TESTED (worked)
- Multisyllabic rhymes (two-plus matching syllables) drive rap ([Wikipedia](https://en.wikipedia.org/wiki/Multisyllabic_rhymes)), but syllable-packed lines get rushed on Suno. [Jack Righteous](https://jackrighteous.com/en-gb/blogs/music-creation-process-guide/why-ai-music-ignores-lyrics) ANECDOTAL
- Put the title in the chorus's first or last line, or both. [Pattison](https://patpattison.com/developing-verse-ideas) TESTED (worked)
- Murphy's UK Top 10: title at about 54 s (8 s intros), "you" by about 18 s, every song ending cold. Top-10 intros shrank from 20+ s to about 5 s. [Murphy/NSAI](https://www.nashvillesongwriters.com/node/344), [Ohio State](https://news.osu.edu/has-music-streaming-killed-the-instrumental-intro/) TESTED (chart data)
- Verses concrete, each a new angle; the chorus general enough to absorb every verse, so it means more each pass (the turn). [Pattison](https://patpattison.com/developing-verse-ideas) TESTED (worked)
- The bridge shifts viewpoint, time or speaker. AI tells: sections at one emotional temperature, heavy repetition, extra commas, overused parenthetical counterpoint, unbalanced verses, few rhymes. [dev.to](https://dev.to/manoranjan_xuseen/why-every-ai-lyrics-generator-writes-the-same-chorus-5557), [Labrak et al.](https://arxiv.org/html/2406.15231v2) (study annotators) ANECDOTAL
- One central metaphor; concrete, sensory, unglamorous detail; set up a cliché, then turn it. [field guide](https://github.com/mttkllr/suno-field-guide), [Jack Righteous](https://jackrighteous.com/blogs/music-creation-process-guide/avoiding-ai-cliches-in-lyrics-keep-your-songwriting-fresh-and-original) ANECDOTAL

## 3. v6 compared with v5

- Pre-v6 models are retired; v6 is precise, v6-wild less predictable, v6-mini free. [v6 FAQ](https://help.suno.com/en/articles/13924481) OFFICIAL
- New: change one word, line or section in plain language, keeping the rest. [v6 note](https://suno.com/release-notes/introducing-v6) OFFICIAL Early users say edits sometimes shift the arrangement. [Undetectr](https://undetectr.com/blog/write-lyrics-for-suno-ai) ANECDOTAL
- Variety adjusts style prompts (0 keeps full control); at Normal, the stored lyric stayed exactly as pasted across 30 takes. [v6 FAQ](https://help.suno.com/en/articles/13924481) OFFICIAL; [HookGenius v6](https://hookgenius.app/learn/suno-v6-guide/) TESTED
- On identical songs, v6 followed arrangement cues slightly more than v5.5 (8 vs 7 of 10), added breaks v5.5 skipped, and stacked R&B backing vocals more cleanly. [AI Musicpreneur](https://www.aimusicpreneur.com/ai-tools-news/suno-v6-vs-suno-v5-5-comparison/) TESTED (about 24 files)
- One lyric ran 3:08 and 3:16 on v6 vs 2:42 and 2:47 on v5.5. [HookGenius v6](https://hookgenius.app/learn/suno-v6-guide/) TESTED (one comparison)
- The Duration slider was v5.5-only; I found no v6 length control documented. [note](https://suno.com/release-notes/duration-slider-on-web) OFFICIAL

## Contradictions

- **Ad-libs:** parentheses ([Pastebin](https://pastebin.com/ZFsx2ZAt); [Undetectr](https://undetectr.com/blog/write-lyrics-for-suno-ai), retracting brackets), inline brackets ([field guide](https://github.com/mttkllr/suno-field-guide)), or an "(ad-lib: ...)" line ([HookGenius](https://hookgenius.app/learn/suno-lyrics-formatting/)).
- **Directions in parentheses:** HookGenius advises "(whispered)"; Pastebin and Undetectr say it gets sung.
- **Blank lines:** field guide deletes them (read as pauses); HookGenius and [HowToPromptSuno](https://howtopromptsuno.com/making-music/song-structure-tags) separate sections with them.
- **Cue length:** two or three words or they get sung (Undetectr) vs full clauses work on v6 (Pastebin, contested).
- **Bare [Instrumental]:** "instant and obvious" break ([PromptMaster](https://dev.to/promptmaster/suno-metatags-the-structure-tricks-most-people-never-find-3cad)) vs a bar or two (field guide) vs about a second (Pastebin).
- **[End]:** 85-90% (field guide) vs "might" ([HowToPromptSuno](https://howtopromptsuno.com/common-problems/how-do-i-end-the-song)) vs can't rescue a purposeless ending ([Jack Righteous](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/why-your-suno-v6-meta-tags-arent-working)).
- **ALL CAPS:** reliable for one climax (field guide) vs avoid, sounds shouted ([HookGenius](https://hookgenius.app/learn/suno-custom-lyrics-guide/)) vs varies (Undetectr).
- **Repeats:** identical chorus text ([Crosley](https://blakecrosley.com/guides/suno-ai-music-generation)) vs one changed word per repeat ([HookGenius](https://hookgenius.app/learn/suno-lyrics-formatting/)).
- **v6 fidelity:** stopped adding unwritten ad-libs and verses (Undetectr, launch threads) vs rewrites lyrics ([Picassoia](https://blog.picassoia.com/suno-v6-vs-5-5-what-changed-and-is-it-better)).
- **Auto duration:** drifts to 6-7 minutes (Pastebin, one report) vs measured 2:30-3:41 ([AI Musicpreneur](https://www.aimusicpreneur.com/ai-tools-news/suno-v6-vs-suno-v5-5-comparison/)).
- **Your known rules:**
  - Guides target 6-10 syllables a line (field guide, [HookGenius](https://hookgenius.app/learn/suno-custom-lyrics-guide/); Undetectr: 6-8 for pop); [Jack Righteous](https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/optimize-suno-v6-custom-lyrics-prompt) says counts are no rule.
  - Undetectr and HookGenius put 3 minutes at 150-250 words (about 900-1,500 characters), under your 1,800-2,400 for 2:20; v6 ran one lyric about a sixth longer, so v5.5 calibrations may overshoot.
  - The cap is 5,000, so 3,000 is a target.
  - Hits title at about 54 s, so the ten-second hook can be a vocal or riff, not the title.

## Top 12 lyric rules an expert follows

1. Brackets hold instructions only: one label per section, two short cues at most; no instructions in parentheses. ANECDOTAL (consensus)
2. Number verses; write every chorus and hook out in full, identical where the melody should return. ANECDOTAL
3. Leave no sung section empty; give instrumental sections an instrument, a job and a bar count. ANECDOTAL
4. Title in the chorus's first or last line, reached fast after a short intro. TESTED (chart data)
5. Stressed syllables on strong beats; read each line aloud to a pulse. TESTED (worked)
6. Write the chorus as a chorus (short, word-light, repeated, settled lines); a tag won't. ANECDOTAL
7. Concrete verses from new angles, a general chorus that gains meaning, one changed line in a [Final Chorus]. TESTED (worked) + ANECDOTAL
8. Match rhyme strength to feeling; at most one stock rhyme pair. TESTED (worked) + ANECDOTAL
9. Ban whole cliché families; models swap in near-synonyms. ANECDOTAL ([dev.to](https://dev.to/manoranjan_xuseen/why-every-ai-lyrics-generator-writes-the-same-chorus-5557))
10. Punctuate for the singer: line breaks phrase, commas breathe, repeated vowels hold, caps mark one peak at most. TESTED (held notes) + ANECDOTAL
11. Spell as sung: respell only failures; space letters out only to spell them. TESTED (audio demo) + ANECDOTAL
12. End on a resolved written line plus [End]; repair tails with a v6 section edit or crop, not a re-roll. ANECDOTAL + OFFICIAL

## Cliché ban list

From the [field guide](https://github.com/mttkllr/suno-field-guide), [AudioCipher](https://www.audiocipher.com/post/ai-lyric-generator) (60,000 Suno vs 40,000 human lyrics), [dev.to](https://dev.to/manoranjan_xuseen/why-every-ai-lyrics-generator-writes-the-same-chorus-5557), [Jack Righteous](https://jackrighteous.com/blogs/music-creation-process-guide/avoiding-ai-cliches-in-lyrics-keep-your-songwriting-fresh-and-original) and the [Pattison Q&A](https://americansongwriter.com/q-and-a-on-rhyme-with-pat-pattison/).

**Words:** neon, neon lights, echoes, shadows, silhouettes, whispers, whispers of, embers, ashes, phoenix, flames, fire (as an image), dust, storms, crown, throne, kingdom, halo, wings, angels, ghosts, chains, mirrors, silence, endless, eternal, hollow, broken, shattered, fading, crimson, golden, empty, frozen, gentle, softly, laughter, destiny.

**Phrases:** ghost in the machine, rise from the ashes, against all odds, broken heart, lost in the darkness, my world fell apart, shattered my heart, broke my chains, spread my wings, rise above the storm, a new dawn, chasing dreams on an endless road, broken inside.

**Rhyme pairs:** fire/desire, heart/apart/start, night/light/fight/sight, tears/fears/years, love/dove/above.
