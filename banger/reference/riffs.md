# The riff library

A riff is an 8-second piano phrase that carries a hook. Uploaded to Suno and covered with your lyric and style, it
gives the song a real melody to grow from instead of whatever Suno invents. Eight seconds is enough: a cover of an
8 s upload with `duration` set comes back as a full 3-minute song.

## The starter pack (`riffs/`)

Every riff is in the public domain or original, played on an organic grand piano, 8.0 s, 44.1 kHz stereo WAV, with its
MIDI beside it so it can be moved to another key or tempo.

| riff | source | BPM | key |
|---|---|---|---|
| ode_to_joy | Beethoven, Symphony No. 9 (1824) | 120 | D major |
| fur_elise | Beethoven (1810) | 200 (eighths) | A minor |
| gymnopedie_no1 | Satie (1888) | 92 | D major |
| canon_in_d | Pachelbel (c. 1680) | 120 | D major |
| mountain_king | Grieg, Peer Gynt (1875) | 132 | B minor |
| swan_lake | Tchaikovsky (1876) | 120 | B minor |
| greensleeves | traditional English | 170 | A minor |
| sakura | traditional Japanese | 112 | A minor |
| amazing_grace | traditional hymn tune (1829) | 96 | G major |
| human_in_the_loop | original (AgenC Studios) | 116 | D major |
| f_minor_adagio | original (AgenC Studios) | 54 | F minor |

`riffs/index.json` lists them with title, source, tempo, key and paths. Find one with
`python3 scripts/pick_riff.py --bpm 120` (half and double tempo match too), `--key "D major"` or `--text swan`.

## Using a riff

1. Pick a riff whose tempo suits the style (styles.md gives each style's range).
2. Upload its WAV to Suno (website: Upload Audio; MCP: `audio-upload-create`, PUT the file, `audio-upload-complete`).
3. Cover that upload with your lyric, the style, the Exclude list and the expert settings (suno_expert.md section 1).
4. Suno's upload check refuses audio it recognises as an existing recording or song. Keep seeds short, and use riffs
   that are yours or in the public domain.

## Building your own riffs

`scripts/build.sh SONGS.json` turns songs into riffs: it finds the hook (from the title words in the lyrics, or the
loudest 8 s), transcribes the piano with Pop2Piano, keeps the 8 s around the hook, lifts the tune over the chords and
renders a WAV. Use audio you have the rights to use: your own songs and demos, licensed tracks, public-domain
recordings.

1. Install the extras: `pip install -r requirements-riffs.txt` (repo root). A GPU helps; the CPU works, slower.
2. Write a list: `[["my_slug", "/path/to/song.wav", [["title", "words"]]], ...]`. The second field is a local file or
   a URL; the third lists title words that find the hook (leave it empty for instrumentals).
3. Run `bash scripts/build.sh my_songs.json`. Work files go to `~/.cache/banger` (set `BANGER_WORK` to move them).
4. The WAVs render with `scripts/render_midi.py`: FluidSynth with the piano SoundFont in `BANGER_SF2` (any GM piano
   `.sf2`, for example the Salamander Grand Piano), else a plain built-in synth. Set `BANGER_RENDER` to use your own
   renderer (a command with `{midi}` and `{out}`).
5. Listen to every new riff: the hook finder can pick the wrong 8 s when the title is not sung in the hook.

Credits: the starter pack was rendered with the Salamander Grand Piano V3 by Alexander Holm (CC BY 3.0).
