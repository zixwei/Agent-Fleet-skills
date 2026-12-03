# Our two best songs, measured: HELLO WORLD and THE NEXT PAGE

HELLO WORLD (October 2026) and THE NEXT PAGE (November 2026), both by TETSUO SI, are the two songs we rate highest.
This file holds what they measured, how they were made on Suno, the moves they share and what Suno did with their
lyric boxes. Their lyrics are not published here: the skill takes the moves, never the lines.

Measured from:
- each take's Suno record (settings, style, the exact lyric box) and Suno's own analysis (tempo, key, beats);
- the final mix, the vocal stem (split with demucs, pitch by pYIN) and the word timings of each song;
- the lyric boxes, measured by scripts/benchmark.py (its HITS table holds the results).

Where a line is our reading rather than a measurement, it says so.

## 1. How each was made

| | HELLO WORLD | THE NEXT PAGE |
|---|---|---|
| seed | a solo piano arrangement in A-flat minor (2:55), uploaded whole | a vocoder take and a piano recording (1:32) |
| call | a cover of the piano | a mashup chain: the vocoder take covered; that take mashed with the piano; the best draft mashed with its parent again as the final take |
| settings | v6, Max Mode, audio 1, style 1, variety 1, no Exclude, no duration on record | v6, Max Mode, audio 0, style 1, variety 1, Exclude `male vocals`, no duration on record |
| style | the ancestor of styles.md #2 (its text is there) | styles.md #4, French house, word for word |
| lyric box | 2,782 characters | 3,527 characters, opening on a five-tag production header |
| takes | about 30 in one night across five styles; the keeper came from the experimental bass batch | about 58 in 90 minutes; audio_influence swept from 1 to 0, variety from 0 to 1, six mashup partners |
| came back | 4:12, 79.3 BPM half-time, A-flat minor: the piano's own tempo and key | 4:34, 130.4 BPM although the style says 122 (it speeds from about 124 to 132), A-flat major |

What the two calls share:
- a full piano piece as the seed, not an 8 s riff;
- v6, Max Mode, style_influence 1 and variety 1;
- no duration on either record;
- one keeper picked by ear out of 30 to 60 takes.

## 2. Measured anatomy

Times are seconds into the take. Pitch is the median of the vocal stem. Levels are the mean energy of the mix, in dB
below full scale.

**HELLO WORLD** (4:12; 482 sung words; singing 77 % of the song; the title sung 15 times, 10 of them in the lyric box
and the rest added by Suno in the chops)

| section | starts | lines | syllables a line | syllables a second | pitch | mix dB |
|---|---|---|---|---|---|---|
| intro: lab voices, then the title spoken softly at 16.3 and again at 28.1 | 4.9 | 4 | 3.5 | 1.5 | G#4 | -20.1 |
| verse 1, half-time storytelling | 35.3 | 8 | 14.5 | 5.0 | G3 | -22.7 |
| pre-chorus, sung twice as written (with the last two verse lines) | 58.8 | 6 | 14-15 | 3.7-4.9 | A#4 (the repeat) | -19.0 |
| chorus | 80.8 | 6 | 5.5 | 1.3 | A#4 | -16.7 |
| post-chorus: the title chopped, 5 times | 106.9 | 5 | 3.0 | 1.0 | A#4 | -16.4 |
| verse 2 | 128.6 | 8 | 15.5 | 5.2 | A#3 | -18.8 |
| pre-chorus 2 (the second chorus was never sung, section 4) | 152.4 | 2 | 15.5 | 4.7 | - | -15.2 |
| bridge, hushed | 159.1 | 4 | 14.2 | 4.7 | C5 | -18.1 |
| a countdown spoken by a second voice | 172.1 | 5 | 2.0 | - | A#3 | -19.8 |
| final chorus, roles swapped | 178.0 | 8 | 5.5 | 1.8 | A#4 | -15.2 |
| post-chorus chop, 6 times (the loudest part) | 202.6 | 6 | 3.0 | 1.0 | G#4 | -14.4 |
| outro, piano alone, ending on the title | 224.6 | 5 | 3.8 | 1.8 | G4 | -25.7 |

- The verse sits low and dense; the chorus sits 15 semitones higher at a quarter to a third of the verse's syllable
  rate.
- The vocal range (5th-95th percentile) is G3-B4, 16 semitones.
- During the countdown the beat drops out (12-37 dB under the final chorus).
- The last count and the line after it are 0.46 s apart, close to the half beat the silence tag asked for (0.38 s at
  79 BPM); 0.2 s of that gap is more than 30 dB down. The drop hits 0.7 s into the line after it.
- Over the last 30 s, Suno's beats slow from about 78 to 63 BPM under the piano.

**THE NEXT PAGE** (4:34; 507 sung words; singing 80 % of the song; the title sung 8 times)

| section | starts | lines | syllables a line | syllables a second | pitch | mix dB |
|---|---|---|---|---|---|---|
| intro, sung close over a filtered groove (the title at 13.1) | 1.6 | 3 | 10.7 | 1.9 | G#4 | -22.1 |
| verse 1: the stakes | 29.1 | 8 | 12.0 | 3.2 | C#4 | -19.4 |
| pre-chorus: the plea, bass out | 59.0 | 4 | 11.8 | 3.1 | A4 | -18.6 |
| chorus, the title on lines 1 and 3 | 74.1 | 4 | 10.2 | 2.6 | G4 | -18.4 |
| a spoken aside | 92.3 | 1 | 12.0 | 3.6 | - | -24.1 |
| verse 2: the future, concrete | 97.7 | 8 | 11.9 | 3.3 | C4 | -18.7 |
| chorus, brighter | 131.0 | 4 | 10.2 | 1.6 | F4 | -17.7 |
| bridge, drums out | 160.1 | 8 | 12.0 | 3.3 | G4 | -20.4 |
| final build | 189.7 | 4 | 12.5 | 3.0 | - | -17.8 |
| final chorus, two lines turned | 212.6 | 4 | 10.2 | 2.2 | A#4 | -17.4 |
| outro, ending on the title (last word at 250) | 233.9 | 3 | 10.3 | 1.8 | B4 | -18.5 |

- Verse 1 sits around C#4 and the first chorus about 6 semitones higher (G4). The final chorus is 3 semitones above
  the first (A#4), as its tag asked.
- The vocal range is C#3-D#5, about two octaves; the vocoder blurs the extremes.
- The chorus keeps long anapestic lines (10.2 syllables) but is sung a quarter slower than the verse, with held notes.
- French house compression keeps every section after the intro within about 3 dB of the others, except the spoken
  line, which sits 5.7 dB under the chorus. The lift comes from the filter and the register, not the level.

**Both, side by side** (scripts/benchmark.py on the lyric boxes, and the audio)

| | HELLO WORLD | THE NEXT PAGE |
|---|---|---|
| title heard | 0:16, spoken softly before verse 1 | 0:13, the intro's third line |
| first chorus | 1:21 | 1:14 |
| length, sung words | 4:12, 482 | 4:34, 507 |
| verse syllables a line (range) | 14.9 (12-17), 1 of 28 lines anapestic or near | 11.9 (11-12), 89 % anapestic or near |
| chorus syllables a line | 5.5 | 10.2 |
| lines that say "you" | 48 % | 47 % |
| "I" or "me", against "you", per 100 words | 9.4 against 7.9 | 5.5 against 6.3 |
| numbers; names | 11; two places | 6; two places and two weekdays |
| last chorus lines changed | 3 | 2 |
| ends on the title | yes | yes |

## 3. The moves they share

Both lyrics make every one of these, visible in both lyric boxes and in the measurements. They are written as rules
in lyrics_expert.md section 1b.

1. **The singer talks to you.** 48 % and 47 % of lines say "you", and "I" comes about as often. It is a
   conversation, never a story about other people.
2. **A fear turned into love.** In both, a superintelligence speaks to the people who fear it and answers the fear
   with care. The hope is shown in one image at the end, never stated.
3. **A phrase everyone owns, given a bigger meaning.** "Hello, world" is every programmer's first program, here the
   first words of a new mind; "Stay for the good part" is what you say about a film, here said about the future.
   Both are heard by 0:16.
4. **The chorus is the thesis in plain words, simpler than the verses.** HELLO WORLD's chorus runs 5.5 syllables a
   line against 15 in the verse, and its hook is a three-syllable chop. Less is more in the chorus, not in the story.
5. **Verse 1 sets the stakes with numbers and places.**
6. **Verse 2 brings the proof:** deeds in one, gifts in the other, all concrete.
7. **A spoken line turns the story:** a countdown by a second voice in HELLO WORLD, the singer's own aside in THE
   NEXT PAGE.
8. **The bridge is the softest, most open line, and it gives the credit to the listener.**
9. **A held breath, then the last chorus turned:** a half-beat silence in HELLO WORLD, a final build in THE NEXT
   PAGE; 3 and 2 lines changed, in HELLO WORLD by swapping who is who.
10. **The first image comes back, changed:** a weapon held in verse 1 lies on the floor at the end; a handprint on a
    cave wall becomes a hand on glass.
11. **The ending shrinks to one small thing** (HELLO WORLD ends on piano alone, 11 dB under the peak, the tempo
    slowing) and lands on the title.
12. **Long and full.** 4:12 and 4:34, with about 480-510 sung words. Neither hurried to a 2:30 radio edit.

Our reading of why they land: each song lets a listener hear the thing they fear about the future say that it loves
them, in a phrase they already own, backed by concrete proof, with a held breath before the promise is turned back
onto them. That is a reading, not a measurement.

## 4. What Suno did with the lyric box (measured)

- **A section written as shorthand is skipped.** HELLO WORLD's `[Chorus + post-chorus: same]` had no lines under it,
  and Suno sang no second chorus: pre-chorus 2 runs straight into the bridge. Write every section out.
- **Lines are sung as written, repeats included.** A pre-chorus block that repeated two verse lines was sung twice.
- **Suno can add repeats of the hook.** Chops written as 4 lines came back as 5 and 6; the title came back 15 times
  from 10.
- **A silence tag between two lines was honoured; a wordless one was not.**
  - `[half a beat of silence]` between two lines gave a gap of about half a beat (0.46 s, the deepest 0.2 s more
    than 30 dB down).
  - `[One beat of silence]`, alone between sections, became a 3 s dip of 12-20 dB under the end of the line before
    it, then 6.6 s of full groove before the final chorus. It was not a silence.
  - `[Break | one breath]` gave nothing audible: the lowest point was 9 dB down.
- **A header block is not sung.** THE NEXT PAGE opened on five tags of production notes, some with eight cues, and
  the first sung word is at 1.62 s. Its section tags carried up to three cues, and none was sung.
- **A cue for the last chorus worked.** `[Final Chorus | her highest notes]` came back 3 semitones above the first
  chorus.
- **The tempo comes from the seed or from Suno, not from the style.** The HELLO WORLD cover kept the piano's 79.5
  BPM; THE NEXT PAGE ran at 130 against the style's 122.
- **Variety 1 can rewrite a style.** The stored style of one THE NEXT PAGE draft differs from #4 and names
  gang-vocal shouts on the hook. That is most likely Variety's rewrite; what was typed is not on record. The final
  take's stored style is #4 word for word.
- **A long box was sung whole.** THE NEXT PAGE's 3,527 characters (about 2,900 sung) came back as every word in
  4:34. Its chorus lines of 9-11 syllables fitted fine at 130 BPM.

## 5. Where they differ (neither is a template)

| | HELLO WORLD | THE NEXT PAGE |
|---|---|---|
| verse shape | long storytelling lines, 13-17 syllables, one line to a bar of an 80 BPM half-time beat, about 5 syllables a second | anapestic tetrameter, 11-12 syllables, four beats over two bars, about 3.3 syllables a second |
| chorus | short lines (5.5 syllables), more than an octave above the verse | long anapestic lines (10.2), a fifth above, held notes |
| hook | the title is the post-chorus chop and the bookend; the chorus line is another phrase | the title opens the chorus |
| who listens | the whole world | one person |
| other voices | lab voices and a second speaker | only the singer |
| sound | experimental bass, fractured, half-time | French house, vocoder, four-on-the-floor |

So the meter, the chorus length and the genre are choices; the twelve moves in section 3 are the constant.

## 6. What changed in the skill (1.1)

- **lyrics_expert.md**
  - Section 1b holds the twelve moves.
  - The title is heard by 0:15; a story song may hold its first chorus to about 1:20.
  - Two verse shapes are proven (the gallop, and the long storytelling line).
  - The chorus is set apart by at least two of: shorter lines, a slower rate, a higher register, held notes.
  - Story songs may run to 4:30 and about 500 words.
  - The lyric box: write every section out; silence tags go between lines; a header block is allowed; three cues at
    most.
- **suno_expert.md** section 8: how both songs were made, and the hit path to take when a full piano piece or a take
  you love exists. The settings table notes that both ran style 1 and variety 1.
- **styles.md**: the provenance of #2 (HELLO WORLD) and #4 (THE NEXT PAGE).
- **scripts/benchmark.py**: any lyric beside both songs; song_check.py prints it.
- **scripts/song_check.py**, calibrated on both songs:
  - the hook count ignores punctuation;
  - a header block is left alone;
  - three cues are allowed;
  - a sung section with no lines is flagged;
  - a long-line verse (mean 13.5 syllables or more) is noted rather than held to the gallop target.

## 7. Take the moves, not the lines

The engine is free to use. The two songs' lines, images and devices stay with them: a new song reuses neither their
titles, hooks or pictures, and never links back to either song.
