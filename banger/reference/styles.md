# Style library

Style prompts that produced keepers in our sessions. Paste one word for word into Suno's style field. Each entry
gives the style text, the tempo to match a riff to, the Exclude list to send with it, and section cues that suit it
(at most two cues a tag: one for the voice, one for the arrangement). Add a style here once it has produced a song you
would release.

## 1. Cinematic Deep House (122 BPM)

```
Cinematic Deep House, futuristic immersive studio production, deep sub bass, warm pulsing synth arpeggios, atmospheric pads, tight four-on-the-floor groove, restrained 122 BPM feel, androgynous processed lead with deep female layered vocal fragments and chopped responses, sparse hypnotic lyrics, evolving tension, expansive emotional drops, dark-to-euphoric energy arc, polished modern mix, standalone anthem and promo-ready
```
- Exclude: `choir, rap`
- Riffs: 115-128 BPM sit best.
- Lyrics: sparse and hypnotic. Short hook lines repeated; 4-line verses; one- or two-word drop chops.
- Cues: `[Intro: the piano riff alone, sub bass rising]`, `[Pre-Chorus: tension rising, filter opening]`,
  `[Drop: chopped vocal fragments, dark to euphoric]`, `[Breakdown: close vocal, pads only]`.

## 2. Experimental bass (half-time, free tempo)

```
Experimental bass, heavy half-time pulse split by free-time noise passages; female voice with a wide range climbs into top notes, shifting from clipped, aggressively chopped loops to close, breathy phrases, with backing voices in call-and-response widening into a choir answering the final drop; fractured edits and abrupt cuts; processed electric bass drives against circuit-bent toy synth, ending in a hushed piano-only outro
```
- Exclude: none. The style asks for backing voices and a choir on the final drop; let the style make them and keep
  call-and-response lines out of the lyric.
- Riffs: any tempo.
- Lyrics: a short chopped phrase for the loops, close breathy verse lines, a hushed last line for the piano outro.
- Cues: `[Intro: clipped chopped vocal loop, circuit-bent toy synth]`, `[Drop: aggressively chopped loops, processed
  electric bass]`, `[Bridge: sudden silence]`, `[Outro: hushed piano only]`.
- HELLO WORLD, one of our two best songs (reference/hits_study.md), came from this style's ancestor, as stored on the
  take: "Experimental bass with a female voice shifting from clipped, aggressively chopped loops to close, breathy
  phrases, widening into a choir answering the final drop; fractured edits and abrupt cuts; heavy half-time pulse
  split by free-time noise passages; processed electric bass drives against circuit-bent toy synth, with a hushed
  piano-only outro".
  - It was a cover of a solo piano piece at audio 1, style 1, variety 1, Max Mode, with no Exclude.
  - It kept the piano's 79 BPM half-time.

## 3. Drum & Bass (174 BPM)

```
Drum & Bass, fast Jamaican ragga breakbeats, heavy sub-bass, rolling drums, chopped Amen break, high energy, atmospheric pads, 174 BPM Liquid DnB Neurofunk Jump-Up Darkstep Jungle Intelligent DnB Drumstep Ragga Jungle Techstep Minimal DnB Halftime DnB
```
- Exclude: `male vocals, rap, MC toasting, choir` for one melodic female lead ("ragga" otherwise invites an MC).
- Riffs: 80-90 BPM (sung half-time) or 160-180 BPM.
- Lyrics: melodic and sung over the half-time grid (87 BPM), so verse lines can run 12-14 syllables.
- Cues: `[Verse 1: melodic female vocal, liquid rolling drums]`, `[Pre-Chorus: snare roll building]`,
  `[Drop: vocal chops, ragga breakbeats]`, `[Chorus: full energy, chopped Amen break]`.

## 4. French house (122 BPM)

```
French house, low-pass filtering, sidechain compression, selective flanger and phaser; husky smoky female vocoder, wide-ranging with rising high notes, dry up-front lead and stacked hook harmonies; steady 122 BPM four-on-the-floor; sampled disco guitar, rhythm guitar, Rhodes, warm bass, punchy drums and glossy synths
```
- Exclude: `male vocals, choir, rap`
- Riffs: 115-128 BPM sit best.
- Lyrics: the anapestic verse at its best: conversational sentences, four beats a line. At 122 BPM a two-bar line
  holds at most 14 syllables.
- Cues: `[Intro: filtered disco guitar, low-pass opening]`, `[Verse 1: dry husky vocoder lead, Rhodes and bass]`,
  `[Pre-Chorus: stacked harmonies, filter sweeping up]`, `[Drop: vocoder chops, sidechained disco guitar]`,
  `[Breakdown: vocoder alone, flanger]`, `[Final Chorus: highest notes, filter fully open]`.
- THE NEXT PAGE, the other of our two best songs, used this text word for word, on a mashup at style 1, variety 1,
  audio 0, Max Mode.
  - Exclude was `male vocals` only.
  - A five-tag production header sat at the top of the lyric box.
  - Suno ran it at about 130 BPM (124 rising to 132), not 122, in A-flat major.

## 5. Power ballad (half-time)

```
Powerful full-voice lead, beginning hushed and close before opening into sustained solo vocals on the chorus; production rises from near-silence to a broad final peak; piano, swelling strings, deep bass, and restrained drums; slow, stately half-time pulse
```
- "sustained solo vocals on the chorus" rather than "chorus vocals", which Suno can read as a choir.
- Exclude: `choir, choral vocals, backing vocals`

## Settings that go with every style

- Cover of a riff: `audio_influence 0.72, style_influence 0.8, variety 0, max_mode true`, and `duration` with about
  30 s of headroom over what the lyric needs (suno_expert.md section 1). These gave full 3-minute songs from
  8-second riffs in our tests.
- Match a style to a riff by tempo first (the cover tends to keep the riff's tempo), then by mood.
- The hit path (suno_expert.md section 8): both of our best songs ran style_influence 1 and variety 1 with no
  duration on record, from a full piano recording. Use it when such a seed or a take you love exists.
