# Lyrics in expert mode

The rules every lyric follows, in order of authority: house/RULES.md if it exists, then the house rules (section 0);
then what our two best songs measured (section 1b, hits_study.md); then the hook, meter, rhyme and structure rules
from the study (great_songs_study.md) and the Suno research (suno_lyrics_research.md); then the lyric-box format.
`scripts/song_check.py LYRICS_FILE` runs every check before a lyric is shown or sent, then sets it beside both songs.

## 0. House rules (defaults; house/RULES.md wins)

- Catchy first, and it rhymes. Every couplet rhymes, the chorus too.
- One lead voice unless the brief asks for more. No chants, gang vocals, crowd shouts or call-and-response written
  into the lyrics; if a style asks for backing voices, the style does it, never the lyric.
- Feeling over plot: no lore terms, no stacked props, no jargon lists, no meme lists.
- Whole conversational sentences: a setup, then a punchline. No telegraphic fragments, no runs of "You ..." lines, no
  "And ... And ..." chains.
- Lyrics for everyone: leave out gendered or relationship-specific details unless the story needs them.
- Show a feeling in one image instead of stating it; stated reassurance ("it's okay, we made it") reads as cheese.
- Spell numbers and acronyms the way they are sung ("S I" for SI, "twenty twenty-six").
- A reference song gives the shape only (section order, word count, instrumental passages), never its title, images
  or subject.
- Cut filler lines. Reread for any echo of a reference and any line that sounds machine-written.

## 1. The hook (no song without one)

1. Write it first. When the song is new, offer 3-4 candidate hooks with a one-line premise each; when the user
   said go, pick the strongest and say which.
2. The title is the hook. It is a phrase people already say, with a twist ("Take your time / I've got all of it").
   Our two best songs: "Hello, world" and "Stay for the good part". The second was released as THE NEXT PAGE, yet we
   remember it by its hook: name the song after the hook.
3. 3-8 syllables, common words, open vowels on the long notes, starting on the downbeat (falling rhythm: DUM-da).
4. It sits in the chorus's first or last line (or both) and lands on a perfect rhyme.
5. It is sung 6 or more times in the song (half of 2024's #1s sang the title 6-10 times).
6. Something hooky arrives in the first 10 seconds: open on the hook line, or let the riff state it in the intro.
   The title itself is heard by about 0:15 (our two best songs: 0:13 and 0:16, before verse 1). The first chorus
   starts by about 0:45 in a dance song; a story song may hold it to about 1:20 while verse 1 sets the stakes (ours:
   1:14 and 1:21).
7. It chops: one or two words of it can carry a drop or a post-chorus on their own.
8. The last chorus turns it: one changed word or line that pays off what the first chorus set up ("You said when").
9. The test, all four: a stranger could sing it back after one listen; people already say it; the last chorus
   twists it; it chops.

## 1b. The engine of our two best songs

HELLO WORLD and THE NEXT PAGE (TETSUO SI, 2026) share these moves, measured in hits_study.md. Hold every song to
them; a song without a story (a party chant, a meme) takes what fits.

1. **The singer talks to you.** About half the lines say "you", and "I" comes about as often. It is a conversation,
   never a story about other people.
2. **A fear turned into love.** The thing people fear (in both songs, a superintelligence) answers with care. The
   hope is shown in one image, never stated.
3. **A phrase everyone owns, made bigger.** A programmer's first words, and what you say about a film, each said
   about the future. Both titles are heard by about 0:15, before verse 1.
4. **The chorus is the thesis in plain words, simpler than the verses.** Dense verses, a sparse chorus and hook:
   less is more in the chorus, never in the story.
5. **Verse 1 sets the stakes with numbers and places** (one song gives a bunker's depth and a desert state; the other
   a span of tens of thousands of years and a weekday).
6. **Verse 2 brings the proof:** concrete deeds or gifts (a city's water fixed overnight; food on every table).
7. **A spoken line turns the story** (a countdown by a second voice in one; the singer's own aside in the other).
8. **The bridge is the softest, most open line, and it gives the credit to the listener.**
9. **A held breath, then the last chorus turned on 1-3 lines,** often by swapping who is who.
10. **The first image comes back, changed** (a weapon held in verse 1 lies on the floor at the end; a handprint on a
    cave wall becomes a hand on glass).
11. **The ending shrinks to one small thing and lands on the title.**
12. **Room to tell it.** Both run past four minutes with about 500 sung words.

Take the moves, never another song's lines or images. `scripts/benchmark.py`, run by song_check, shows which moves a
draft makes, beside both songs.

## 2. Meter: a steady verse, a different chorus

Our best songs prove two verse shapes; pick by tempo and feel. The gallop is the default when nothing says otherwise:
the study's verdict is that anapestic tetrameter is the right default for verses in mid- and up-tempo 4/4 songs and
the wrong one for the whole song or the hook.

**The gallop** (THE NEXT PAGE, 89 % anapestic or near). Example verse line, four beats: "we were LIGHT on the ROOF
when the CI-ty went DARK"; loosened: "LIGHT on the ROOF when the CI-ty went DARK"; a chorus line: "DON'T let it END".
- Verses: four beats a line, about 11-13 syllables, two light syllables before each stress, loosened like speech
  (0-2 light syllables between beats, the first pickup sometimes dropped). Half-time feel: stresses on beats 1 and 3,
  one line fills two bars.
- The light slots carry real words ("we were", "in the"), never the same conjunction line after line. Sentences run
  across line ends and break inside lines. Almost never start a line with "And".
- Never keep the meter by mis-stressing a word: stressed syllables on the strong beats, content words stressed,
  function words light.
- Pre-chorus: keep the gallop but shorten the lines, or add an odd fifth line, so it leans forward.

**The long storytelling line** (HELLO WORLD, 1 of 28 verse lines anapestic):
- 13-17 syllables, one line to a bar of a half-time beat (80 BPM), about 5 syllables a second, sung low and close.
  The shape (not a line from the song): "We drove the whole night with the windows down and nothing left to say".
- Every line fills the same span; the story runs in whole sentences, one image a line.
- song_check notes it (verse mean 13.5 syllables or more) instead of holding it to the gallop target.

**Both:**
- **Chorus: set apart from the verse** by at least two of these: shorter lines, a slower syllable rate, a higher
  register, held notes on the title.
  - HELLO WORLD: 5.5-syllable lines at a quarter to a third of the verse's rate, 15 semitones up.
  - THE NEXT PAGE kept 10-syllable anapestic lines but sang them a quarter slower and 6 semitones up, with held
    notes (its chorus tag asked for them).
  - When chorus lines run past about three quarters of the verse's length, the chorus tag asks for held high notes.
  - A downbeat start (trochee or dactyl) and lots of air still help.
- `meter_check.py`: gallop verses should score 75 % or more anapestic or near. A chorus is not scored.
- Iambic (da-DUM) also suits conversational verses; triplet flow (three syllables a beat) is for rap verses only.

## 3. Rhyme

- Every couplet rhymes. The title lands on a perfect rhyme.
- Unsettled before the hook, settled on it: the pre-chorus can use slant rhyme, an odd line count or ABBA; the chorus
  uses perfect AABB or ABAB.
- A good slant rhyme keeps the vowel and swaps one close consonant (home/stone; m/n is the commonest swap).
- Spend internal and multisyllabic rhyme in the verses; give the hook one strong end rhyme.
- At most one stock rhyme pair per song: fire/desire, heart/apart/start, night/light/fight/sight, tears/fears/years,
  love/dove/above. A second can stay inside a concrete, new line: THE NEXT PAGE carries night/light and heart/apart,
  each inside an image of its own.

## 4. Structure and energy

- 2:30-3:30 for a dance song; a story song may run to about 4:30 (our best songs: 4:12 and 4:34). Three choruses,
  each bigger than the last; the last one twisted by a lyric flip or an overlay, never a key change.
- A held breath before the last chorus goes in as a silence tag between two lines. What Suno did with each form:
  - a `[half a beat of silence]` tag between two lines of a section gave a half-beat hole (HELLO WORLD);
  - a wordless `[One beat of silence]` section between sections became only a dip (THE NEXT PAGE);
  - a `[Break | one breath]` section did nothing audible.
- A busy verse and a simple chorus. Every verse keeps the same line shape (Suno reuses the verse melody).
- One scene per verse, each from a new angle; the chorus general enough to take in every verse, so it means more each
  time it comes back.
- The pre-chorus withdraws and climbs. In dance styles the build strips the kick and bass, then everything returns
  on the drop.
- A post-chorus or drop carries one or two words of the hook, chopped.
- The bridge shifts the viewpoint, the time or the speaker; the deep line goes where the music thins out. In both of
  our best songs it is the singer's softest, most open admission, and it hands the credit to the listener.

## 5. Lines and images

- Concrete, sensory, everyday detail; one central metaphor per song.
- Verse lines 10-13 syllables (12-14 over a 174 BPM half-time grid); hook lines 4-8. At 122 BPM a two-bar line holds
  at most 14 syllables.
- A 3-minute dance song: about 150-250 words. A story song can run to about 500: our best songs sang 482 and 507
  words, dense in the verses and sparse in the chorus. v6 sings the same lyric about a sixth longer than v5.5 did.
- The lyric field takes 5,000 characters. Aim under 3,000 for a dance song; THE NEXT PAGE's 3,527 (about 2,900
  sung) came back whole in 4:34.
- Numbers and names make it real: HELLO WORLD carries 11 numbers and two places, THE NEXT PAGE six numbers, two
  places and two weekdays.

## 6. The lyric box (Suno v6)

- Every section gets a tag on its own line: `[Verse 1: close vocal, filter opening]`. Number the verses.
- Two cues per tag, three at most: one for the voice, one for the arrangement. Longer chains get ignored or sung;
  THE NEXT PAGE's three-cue tags were not. Say what you want; things you don't want go in Exclude, never in a cue.
- A header block of production tags may open the box before the first sung line: THE NEXT PAGE opened on five (the
  genre and tempo, the arrangement, the narrator's role). None was sung, and song_check leaves a header alone.
- Write every chorus and hook out in full, identical wherever the melody should return; change only the last chorus.
  A section written as shorthand is skipped: HELLO WORLD's `[Chorus + post-chorus: same]` was never sung, so the
  song has two choruses. song_check flags a sung section with no lines.
- A silence goes between two lines inside a section, never as a wordless section of its own (section 4).
- Never put an instruction in parentheses: Suno sings parentheses (as backing vocals). Leave parentheses out unless
  you want a backing echo.
- An instrumental section names the instrument, its job and its length, with no words under it:
  `[Piano Solo: 8 bars, the riff]`.
- Delivery cues go only where they apply (a whispered bridge); a vocoder or effect cue stays on until another cue
  changes it. Extreme vocal sounds belong in the style.
- End on a resolved line, then `[End]` on its own line. A bad ending is fixed with a v6 section edit or a crop.
- Spell words as they are sung; respell only a word that fails. A repeated vowel holds a note ("nooow"); commas give
  breaths; capitals for one peak at most, usually none.

## 7. Banned cliché families

Ban the whole family; Suno and other models swap in near-synonyms. From a comparison of 60,000 Suno lyrics with
40,000 human ones and community guides:

neon, echoes, shadows, silhouettes, whispers, embers, ashes, phoenix, flames, fire as an image, dust, storms, crown,
throne, kingdom, halo, wings, angels, ghosts, chains, mirrors, silence, endless, eternal, hollow, broken, shattered,
fading, crimson, golden, empty, frozen, gentle, softly, laughter, destiny; "ghost in the machine", "rise from the
ashes", "against all odds", "broken heart", "lost in the darkness", "my world fell apart", "broke my chains", "spread
my wings", "rise above the storm", "a new dawn", "chasing dreams", "broken inside".

A banned word can stay only when it is literal and specific to the story (a real golden hour in a scene) and nobody
would hear it as filler. THE NEXT PAGE kept "dust" (literal, on Mars) and one "ghost" inside a simile we liked.

## 8. Before it is shown or sent

`python3 scripts/song_check.py LYRICS_FILE` runs, in one go:
- any extra checker named in the BANGER_EXTRA_CHECK environment variable (for example your own banned-word list);
- meter_check.py on the verses (a long-line verse gets a note instead);
- the cliché families above;
- the lyric-box lint (numbered verses, at most three cues a tag outside a header block, no sung section without lines,
  no parentheses, `[End]` at the close, the title sung 6+ times);
- benchmark.py: the lyric beside HELLO WORLD and THE NEXT PAGE, and which of their moves it makes (never a gate).
Fix every warning or keep it on purpose and say why.
