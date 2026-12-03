# Research: Suno style field and controls (2026-12-02)

One research agent, 179 tool calls over Suno help, release notes, the MCP tool schema, community tests and guides.
Evidence tags: OFFICIAL, TESTED, ANECDOTAL. Suno has no feature called "expert mode": expert mode is this skill's own
standard (SKILL.md). The rules the skill applies are in suno_expert.md.


**OFFICIAL** = Suno help, blog, release notes, or the tool schema of Suno's MCP server ("MCP schema"; https://suno.com/release-notes/suno-mcp-beta). **TESTED** = results, counts or takes shown. **ANECDOTAL** = experience only. Reddit via PullPush (no vote counts).

## 1. Style field

- Write descriptive prose: Suno says current models take rich, conversational prompts on mood, instruments, structure and texture. https://suno.com/llms.txt [OFFICIAL] Prose beat JSON-style blocks (style accuracy 7.9 vs 5.8 of 10; style words sung as lyrics 4% vs 36%; v5, n=50). https://suno-research.vercel.app/ [TESTED]
- No tested optimum length. Published v6 examples run 550-900 characters; nobody has shown that filling all 1,000 helps. https://hookgenius.app/learn/suno-style-prompt/ https://replayedstudio.com/blog/suno-v6-prompts-not-working/ [ANECDOTAL]
- Common v6 order: genre, groove and tempo, vocal, instruments with roles, arrangement and energy, production, ending clause. https://www.reddit.com/r/SunoAI/comments/1wcyryw/ [ANECDOTAL]
- One primary genre, each addition with a job; era and region make compound anchors (Nordic folktronica); if a fusion collapses into a stereotype, describe meter, rhythm and instrument roles instead. https://www.reddit.com/r/SunoAI/comments/1wfhxg5/ [ANECDOTAL] Suno built v6-wild for blending. https://help.suno.com/en/articles/13924801 [OFFICIAL] A four-word fusion style at Style Influence 40 matched a detailed one. https://moelueker.com/blog/suno-v6-vs-wild-vs-mini-150-song-test [TESTED, one song]
- Give instruments verbs and a rank (lead, support, texture; bass follows the kick), not a list. https://www.reddit.com/r/SunoAI/comments/1wfhxg5/ [ANECDOTAL]
- Pair a BPM with a feel word (Suno's glossary pairs tempo terms with genres). https://help.suno.com/en/articles/9010177 [OFFICIAL] Nobody has published tempo, key or meter accuracy; a key is reportedly usually kept, key changes are hit-or-miss, and one 74 BPM prompt read 130 in the editor. https://pastebin.com/RK06uiKL https://www.reddit.com/r/SunoAI/comments/1wdysw9/ [ANECDOTAL]
- Exact tempo and key live in Sounds loops and Studio (manual BPM and meter); the Song Editor shows tempo and the API analysis reports tempo, meter and key, so measure every take. https://suno.com/release-notes https://suno.com/llms.txt https://help.suno.com/en/articles/6141505 https://suno.com/release-notes/suno-mcp-beta [OFFICIAL]
- Set Vocal Gender and describe the voice in Style too. https://help.suno.com/en/articles/10153473 [OFFICIAL]
- In v6, single timbre words (alto, husky, raspy) gave near-identical singers; a whole-performer description (register, projection, grain, ornament) changed the singer, but delivery slid back to soft polish. https://www.reddit.com/r/SunoAI/comments/1wdatj7/ [TESTED, single-variable, no counts]
- Low registers get ignored (add a key and relative register words); "soft" turns breathy or buried; capitalised words are sung harder; effects (vocoder, filter, whisper) persist unless you say where they stop. https://pastebin.com/RK06uiKL https://www.reddit.com/r/SunoAI/comments/1wfhxg5/ [ANECDOTAL]
- Describe the mix physically: dry close-miked lead in front of the band, narrow stereo, open low-mids, clear highs, stable loudness. Verdicts and LUFS figures reportedly do nothing. https://www.reddit.com/r/SunoAI/comments/1wcyryw/ https://undetectr.com/blog/suno-v6-pro-production-prompts [ANECDOTAL]
- Keep room words (reverb, hall, arena, atmospheric) out of Style even negated; write dry, dead snare, raw board mix, and put room words in Exclude. Imagery tags (wind, crowd, applause) add room noise. https://www.reddit.com/r/SunoAI/comments/1wehjsz/ [ANECDOTAL, one song]
- v6 reportedly thins verses to save energy for choruses; state the arc (full band throughout, active verse drums). https://pastebin.com/RK06uiKL https://www.reddit.com/r/SunoAI/comments/1wcyryw/ [ANECDOTAL]
- Suno's lyric editor offers structure labels (Verse, Outro) to guide the song's flow. https://suno.com/release-notes/lyrics-improvements-on-web [OFFICIAL] No other official tag list found.
- Suno's magic wand stripped one user's directives and moved the BPM; invented tags and MAX MODE pseudo-parameters did nothing. https://www.reddit.com/r/SunoAI/comments/1wehjsz/ [ANECDOTAL]

## 2. Exclude

- Suno appends Exclude terms after your style with minus signs; the stored style stays byte-identical. https://hookgenius.app/learn/suno-v6-guide/ [TESTED] Cap: 1,000 characters. https://suno.com/release-notes/suno-mcp-beta [OFFICIAL, MCP schema]
- Type bare nouns (not "no X") and pair each with a positive description of what fills the gap; Exclude lowers odds, never guarantees. https://undetectr.com/blog/suno-v6-intro-outro-prompts [ANECDOTAL]
- Backfire: a Normal-Variety rewrite wrote a four-on-floor breakdown into the style despite a four-on-floor Exclude entry; hold Variety at 0. https://www.reddit.com/r/SunoAI/comments/1wdhq0g/ [TESTED, one example]

## 3. Controls

- Variety 0-4: Off (tags as written), Normal, High, Extra, Max (a radical departure). https://suno.com/release-notes/suno-mcp-beta [OFFICIAL, MCP schema] At Off the style stayed word for word on 52 of 54 takes; at Normal, the default seen, all 30 were rewritten; High added a lead violin and Extra (captioned "bold exploration") a Balkan modal pulse to a metal prompt. https://hookgenius.app/learn/suno-v6-guide/ https://www.reddit.com/r/SunoAI/comments/1wdhq0g/ [TESTED]
- Weirdness: Safe to Chaos, 50% normal. https://help.suno.com/en/articles/6141377 [OFFICIAL] One tester runs 30-50 on v6/mini, 60-75 on wild; 0 was stale, above 90 risks artifacts. https://moelueker.com/blog/suno-v6-vs-wild-vs-mini-150-song-test [ANECDOTAL]
- Style Influence: Loose to Strong. https://help.suno.com/en/articles/6141377 [OFFICIAL] Default seen: 50%. https://hookgenius.app/learn/suno-v6-guide/ [ANECDOTAL]
- Audio Influence is resemblance to your attached Voice, or to the source in cover, extend and mashup; without audio it does not exist. https://suno.com/release-notes/suno-mcp-beta [OFFICIAL, MCP schema] Set it fairly high for Voices. https://help.suno.com/en/articles/11362369 [OFFICIAL] At 25%, v6 pulled a clone away from the sample's timbre. https://www.aimusicpreneur.com/ai-tools-news/suno-v6-vs-suno-v5-5-comparison/ [TESTED]
- Max Mode buys consistency: Suno advises it for songs over two minutes, close covers, style transfer and steady vocals, not sketches. https://help.suno.com/en/articles/13924481 [OFFICIAL] It did not fix rushed vocals. https://www.reddit.com/r/SunoAI/comments/1wehjsz/ [TESTED, one song]
- Personalize (My Taste) is on by default and shapes style augmentation from your history. https://help.suno.com/en/articles/11362561 [OFFICIAL] Testers switch it off for baselines. https://www.reddit.com/r/SunoAI/comments/1wfhxg5/ [ANECDOTAL]
- Voices replaced Personas in Create; style Personas sit inside Voices. https://help.suno.com/en/articles/11362433 [OFFICIAL]
- Duration: up to 8 minutes; a set API duration is a hard cap by default, and a clip that hits it ends abruptly. https://help.suno.com/en/articles/13924929 https://suno.com/release-notes/suno-mcp-beta [OFFICIAL] At 4:00 and 70 BPM, singing ended at 3:15-3:25 whatever the word count or tags; the rest was filler. https://www.reddit.com/r/SunoAI/comments/1weybdv/ [TESTED, described] Auto runs 6-7 minutes and loops as quality falls; keep near 4. https://www.reddit.com/r/SunoAI/comments/1wfhxg5/ [ANECDOTAL]

## 4. Uploaded audio

- Cover keeps the melody and changes the style; Remaster keeps structure and lyrics and adjusts the mix. https://help.suno.com/en/articles/2872257 https://help.suno.com/en/articles/8105281 [OFFICIAL]
- API covers drop the lyrics unless you pass them; a lyric edit in more than 5 places re-sings the song as a cover. https://suno.com/release-notes/suno-mcp-beta [OFFICIAL, MCP schema]
- Extend continues from a chosen point (Get Whole Song joins it). Inspo applies a playlist's mood, tempo and instrumentation (3-5 songs) to a new composition. https://help.suno.com/en/articles/2409601 https://help.suno.com/en/articles/6882753 [OFFICIAL]
- v6 Simple mode picks Cover, Remix or Extend itself; Advanced lets you choose. https://help.suno.com/en/articles/13924481 [OFFICIAL]
- Upgrading an old song: v6, empty style box, Weirdness 20, Style 20, Audio 85; or v6-wild at 40/20/75 (same order) for closest adherence (it copies old artifacts too); Max on, Variety Normal, Personalize off. https://www.reddit.com/r/SunoAI/comments/1wc6wom/ [ANECDOTAL, 100+ settings claimed]
- MIDI input requires v6-wild. https://suno.com/release-notes/suno-mcp-beta [OFFICIAL, MCP schema]

## 5. Models, and "expert mode"

- v6: flagship, most control. v6-wild: experimental, genre-blending, strays further, meant to be refined in v6. v6-mini: fast, all plans. Older models are retired. https://help.suno.com/en/articles/13924737 https://suno.com/blog/introducing-v6 [OFFICIAL]
- v6 was trained from scratch on licensed and user data, so re-test old prompts. https://www.musicradar.com/music-tech/suno-has-rebuilt-its-ai-music-models-from-scratch-with-licensed-music [OFFICIAL, via MusicRadar]
- Same prompts, model swapped (~150 songs): v6 most complete; wild loose (opened with vocals when told not to) but inventive (an unplanned post-chorus drop), worth 3-4 takes; mini near v6 but flatter. https://moelueker.com/blog/suno-v6-vs-wild-vs-mini-150-song-test [TESTED]
- v6 beat v5.5 on 16 of 21 criteria across 7 genres; not blind. https://www.aimusicpreneur.com/ai-tools-news/suno-v6-vs-suno-v5-5-comparison/ [TESTED] v5 brought adjustable-strength remastering https://suno.com/release-notes [OFFICIAL]; one user finds v5 grittier and wider than v6. https://www.reddit.com/r/SunoAI/comments/1wcu8xp/ [ANECDOTAL]
- I found no "expert mode" in Suno's help, release notes, Studio 2.0 docs, llms.txt or MCP tools. Closest: Create's Advanced mode and the API's advanced-controls plan grant gating sliders, Exclude and Vocal Gender. https://suno.com/release-notes/suno-mcp-beta [OFFICIAL, absence]

## 6. Proven techniques

- Rushed v6 vocals: end every sung line with [Silence] (in choruses, each couplet), use mid-line commas but never line-end ones, and set Duration long (5:00 slowed a 4-minute song's vocal over 3 takes). Pacing words and [Half-time] did nothing. https://www.reddit.com/r/SunoAI/comments/1wehjsz/ [TESTED, one song]
- Intros: put the first lyric right under [Intro], or write [Instrumental Intro] and name its instruments in Style; undefined openings invite ad-lib noise. https://www.reddit.com/r/SunoAI/comments/1wcyryw/ [ANECDOTAL]
- Endings: final chorus, [Instrumental Outro], [End], plus a Style clause to finish every lyric before a short outro and hard stop. https://www.reddit.com/r/SunoAI/comments/1wcyryw/ [ANECDOTAL] Then Crop, Fade Out or Extend. https://help.suno.com/en/articles/6141505 [OFFICIAL]
- Drops: no v6-tested method. Tag [Build] and [Drop] with short directions: thin bass or drums first, then bring bass, drums and hook back together; size comes from contrast, not "louder". https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/mastering-build-drop-in-suno-ai-for-dynamic-tracks [ANECDOTAL]
- Drift: Variety 0, high Style Influence, Max on keepers, about 4 minutes. Late-song muffling and louder final drums recur; regenerate only that section. https://www.reddit.com/r/SunoAI/comments/1wc30j9/ [ANECDOTAL]
- Section changes: Song Editor Replace takes a prompt; v6 edits a named section from plain words. https://help.suno.com/en/articles/6141505 https://suno.com/blog/introducing-v6 [OFFICIAL] Tags become edit boundaries, so short sections allow finer repair. https://www.reddit.com/r/SunoAI/comments/1wdysw9/ [ANECDOTAL]
- Refine a wild take in v6 (Suno's advice) or cover it on v6-mini (one user's muffling fix: Weirdness 25, Style 80, Audio 75). https://suno.com/blog/introducing-v6 [OFFICIAL] https://www.reddit.com/r/SunoAI/comments/1wgkc8r/ [ANECDOTAL]
- Judge several takes: two takes of one generation differed more than a deliberate prompt edit. https://hookgenius.app/learn/suno-v6-vs-v55/ [TESTED, one case]

## Contradictions

1. Variety 0 keeps tags, yet two testers preferred "Bold" (likely Extra) or Max (1wehjsz, 1wcu8xp).
2. Weirdness 0: stale (Lueker) versus best for electronic on wild (1wcu8xp).
3. Max Mode: Suno promises consistency; users report worse sound and mid-song genre jumps (https://www.reddit.com/r/SunoAI/comments/1wcr9wr/).
4. Exclude: 1,000-character cap (MCP schema) versus "no cap" (1wehjsz); 2-3 terms (https://github.com/mttkllr/suno-field-guide) versus naming every variant (1wehjsz).
5. Negation in Style: the noun usually survives, yet one user had nine "no X" clauses work (pastebin RK06uiKL).
6. Spelled-out vowel sustains: the "most reliable" v6 long-note cue (https://popularaitools.ai/blog/suno-v6-vocal-prompts-expression-phrasing-2026) versus tested dead (1wehjsz).
7. [Silence]: one tester's best lever; another heard v6 sing the word (Replayed).
8. Prose beat tags on v5 (suno-research); a v6 tag list came out drier (1wehjsz).
9. Duration: 8 minutes (help), 360 s (MCP schema), a 5:00 UI clamp (1wehjsz).
10. Voices: the FAQ still names retired v5.5, yet a clone ran on v6 (AIMusicPreneur); one user says Personas no longer hold identity (1wehjsz).
11. A pre-v6 200-track test found emotion words beat technical ones and "crescendo" failed (field guide); v6 guides call feeling words weak; Suno recommends crescendo.
12. Tests favour v6 over v5.5; launch threads call it muffled and generic (https://www.musicradar.com/music-tech/im-cancelling-my-subscription-suno-users-slam-its-v6-update-as-muffled-generic-soulless-garbage).

## Top 12 rules an expert follows

1. Variety 0 when tags must survive; raise it only to explore. [OFFICIAL, TESTED]
2. Style says what the record is; lyrics say when things happen. [ANECDOTAL]
3. One lead genre, extras with jobs; blends on v6-wild. [OFFICIAL, ANECDOTAL]
4. Instruments by role and action; the singer as a whole performer. [TESTED, ANECDOTAL]
5. Positives in Style, bare nouns in Exclude, each paired with a positive. [TESTED, ANECDOTAL]
6. Describe the mix physically, never with verdicts or LUFS. [ANECDOTAL]
7. Style Influence 75-90 for detailed prompts, ~40 for sparse fusions. [TESTED, ANECDOTAL]
8. Set Duration by hand, about 4 minutes, with room for the vocal. [TESTED]
9. Define every intro and ending; fix tails in the editor. [ANECDOTAL, OFFICIAL]
10. Measure each take's tempo and key; never trust the prompt. [OFFICIAL]
11. Explore on wild or mini; finish on v6, Max Mode on keepers. [OFFICIAL, TESTED]
12. One variable at a time, several takes, repair sections, not whole songs. [TESTED, OFFICIAL]
