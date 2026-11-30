# Persian text in HyperFrames

Each rule below was learned from a render that came out wrong.

## Direction

- `lang="fa" dir="rtl"` on every element holding Persian, not only on `<html>`: compositions are often mounted inside
  containers that reset direction.
- Mixed lines: wrap English words, numbers with units and code in `<bdi>`. Without it, a line such as
  «با Claude Code ساختیم» can render with its parts in the wrong order.
- Captions centred: `text-align: center` is fine; for left/right alignment remember that in RTL `start` is the right.

## Font

```css
@font-face {
  font-family: "Vazirmatn";
  src: url("fonts/Vazirmatn-Variable.woff2") format("woff2");
  font-weight: 100 900;
}
```

- The path is relative to the composition and the file is in the project. The renderer runs a headless browser that
  does not see fonts installed only for the user.
- HyperFrames `check` fails with `font_family_without_font_face` if a family has no rule: give every family one.
- Other good Persian fonts: Shabnam, Sahel, Estedad, Lalezar (titles only). Check each font's licence.

## Joining

- `letter-spacing` must be `0` (or `normal`) on Persian. Even `0.02em` separates letters.
- Do not animate Persian word by word by splitting into letters: animate whole words. A `<span>` around part of a word
  breaks the join between the parts in some browsers. Highlight a whole word, never half of one.
- Gradient or clipped text: test one frame; some effects render each letter separately.

## Diacritics

Remove on screen: U+064B to U+065F (tanvin, fatha, damma, kasra, shadda, sukun and the rest), U+0670, and
U+0654 (the small hamza above, as in «خانهٔ»: write «خانه»). The script for the voice may keep them; that is where they
help pronunciation. Screen text is for reading.

```js
const clean = s => s.normalize("NFC").replace(/[ً-ٰٟٔ]/g, "");
```

## Half-space and spelling

- Keep ZWNJ (U+200C): «می‌گم», «ربات‌ها», «انسان‌نما». Without it «میگم» reads wrong and looks careless.
- Arabic letters that look the same: use Persian «ی» (U+06CC) and «ک» (U+06A9), not Arabic «ي» and «ك». Transcripts and
  copied text often bring the Arabic ones.

## Digits

Persian digits ۰۱۲۳۴۵۶۷۸۹ in prose and numbers on screen. Keep Latin digits inside product names and versions.
A counting-up number: format each frame's value with `toLocaleString("fa-IR")`.
