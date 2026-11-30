# Captions from a Persian voice

## Two sources, two jobs

- **Timing** from the transcript's word timestamps.
- **Spelling** from `script.txt`.

Automatic transcription of Persian gets the timing right and the spelling often wrong (in one test: «شیامی» for
«شیائومی», «بلی» for «ولی», «قفصه» for «قفسه», «روبات های» for «ربات‌های»). Align the script to the transcript word
by word and take each word's text from the script.

## When the voice differs from the script

A speaker or a voice take sometimes says other words than the script. Captions show **what is heard**: keep the spoken
words, spelled properly, and tell the owner which lines differ. Never caption words that are not heard.

## Words split by the transcript

Transcripts split «ربات‌ها» into «ربات» + «ها» and «برمی‌دارن» into parts. Join them into one caption word, start of
the first part to end of the last.

## Grouping

- 2 to 6 words on screen at a time, never across a sentence end.
- A group changes on a pause longer than about 0.35 s, or at a comma.
- The word being spoken in the accent colour, the rest in the text colour.
- Overlapping timestamps happen: clamp each word to start no earlier than the previous word's end.

## Place

Bottom centre by default, inside the safe area (for 16:9 keep 90 px from the bottom; for 9:16 keep clear of the
bottom 20 % where the app's buttons sit). Graphics never go under the captions.
