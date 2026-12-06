# San Antonio Stars — Font Pack (REDONE AGAIN — v3, Dec 6, 2026)

Team: **San Antonio Stars** (San Antonio, Texas) — formerly Resident Evil Squad.
Captain: Jill Valentine.

Wordmark reference: `../san-antonio-stars-newcolorway-4-wordmark.webp`
— "S★T★A★R★S" in tall ornate embroidered swash script, big double
swirls / spirals on S, T, A, R, S, bright yellow fill, teal seafoam
outline, multicolor accent stars. Circus / vintage show / western swash,
NOT a normal italic script.

## v3 — what changed, and why (Marquis, Dec 6, 2026)

Marquis, replying to specimen v2: "The letters are not enough like
how I describe the original Stars letters that u have for Stars at
the top."

He was right. **Diagnosis of the v2 trace flaw:** v2 traced ONLY the
yellow fill of each letter. But the wordmark letters are yellow fill
PLUS a thick teal outline band around it — the full embroidered
letter is ~40% thicker than the yellow core alone. Tracing yellow
only made the letters thin and spindly, with the spirals flattened.
v2 also forced every letter's bottom to y=0, losing the wordmark's
common baseline (the first S's bottom spiral dips below the baseline;
the others don't).

**v3 fix (`/tmp/build_stars_font_v3.py`):**
- Yellow core per letter (largest component in a tight box, stars
  and sunburst rays excluded) is **dilated by 18 px** — exactly the
  teal outline band's width — to rebuild the FULL bold silhouette
  (yellow + teal), then opened 5x5 to cut thin sunburst-ray stubs.
- Potrace with gentler smoothing (alphamax 0.5, opttolerance 0.2,
  turdsize 30, max_err 1.0) so the spirals keep their curls; ALL
  curves kept (outer + spiral holes), not just the largest.
- Common baseline (image y=880) for all letters, no per-letter
  y-shift — S dips to yMin -52, like the original.
- Final S traced separately as `S.alt` (it is near-identical to the
  first S, slightly narrower — kept as an alternate glyph).
- Kern table added (12 pairs): S-T -90, T-A -110, A-R -90, R-S -70,
  and -40 to/from the star period — the wordmark's letters nestle
  together; the kern pairs are in the font for apps that apply
  kerning (Word, browsers, Godot text).
- **Side-by-side verdict:** `font-v3-side-by-side.png` renders
  "S.T.A.R.S" in v3 next to the original wordmark crop at the same
  letter height. A human looking at both sees the same letters:
  S with the big top curl and huge bottom spiral, T with the top
  bar curling at both ends and the stem curl, A tall and pointed
  with the left-leg curl and crossbar swirl, R with the bowl curl
  and swirling leg, final S. Thick, bold, same proportions.
- Honest limits, stated plainly: the font is a flat yellow fill
  with a teal stroke when rendered — it does NOT reproduce the
  double teal outline lines or the embroidery stitch texture of
  the AI wordmark. The A crossbar swirl merged slightly into the
  left leg in the dilation (it reads as one swash blob at small
  sizes). Traced S/T/A/R render slightly shorter than Cinzel
  capitals in mixed text (their visual height is ~640–690 units
  vs Cinzel's ~700) — they match each other, not the base font.

**File to use now: `SanAntonioStars-Swash-v3.ttf`** (359 glyphs,
UPM 1000, TrueType, verified with fontTools). v2
(`SanAntonioStars-Swash.ttf`) is kept for comparison — do NOT use
it for new work.

Team: **San Antonio Stars** (San Antonio, Texas) — formerly Resident Evil Squad.
Captain: Jill Valentine.

Wordmark reference: `../san-antonio-stars-newcolorway-4-wordmark.webp`
— "S★T★A★R★S" in tall ornate embroidered swash script, big double
swirls / spirals on S, T, A, R, S, bright yellow fill, teal seafoam
outline, multicolor accent stars. Circus / vintage show / western swash,
NOT a normal italic script.

## The correct font — San Antonio Stars Swash (custom traced)

**File to use: `SanAntonioStars-Swash.ttf`**

This is a CUSTOM font, built Dec 6, 2026 by tracing the actual
wordmark letters — not a found font.

- **S, T, A, R — traced directly from the wordmark image** with
  potrace (OpenCV yellow-fill segmentation, largest-component clean,
  frame curve dropped). Those four letters ARE the wordmark letters,
  with their double spirals / swirls, aligned to a common baseline.
- **All other capitals, lowercase, numbers and punctuation — Cinzel
  Decorative Bold** (Natanael Gama, SIL OFL 1.1, Google Fonts), the
  closest ornate swash capitals found in the side-by-side test (see
  below). Lowercase renders as small-cap swash forms in that font —
  that is how Cinzel Decorative is built, not a bug.
- **Stars, not dots — Marquis, Dec 6, 2026:** the periods in
  S★T★A★R★S are STARS, not round dots. So are the dots / circles in
  the font: period `.`, bullet `•`, middle dot `·`, `★` (U+2605),
  `☆` (U+2606), `✦` (U+2726) are all 5-point stars. The dots in
  `! ? : ; i j` and the degree / ellipsis dots were also rebuilt as
  small stars. Type `.` and you get a star. Type `★` and you get a star.
  - Exception, stated plainly: the letter **O** and the number **0**
    stay round — they are letters/numbers, not dots, and turning them
    into stars would make names and numbers unreadable.

## Why Sansita Swashed was rejected

Marquis, Dec 6, 2026: "That's nothing like the font from the images
or logos."

Sansita Swashed Black was the first pick. It is a curvy script with
swash capitals, but it is NOT the tall ornate embroidered swash script
of the wordmark — no double spirals, wrong letter shapes, wrong weight.
**Do NOT use Sansita Swashed as the San Antonio Stars font.**

Sansita was NOT deleted. Per Marquis, Dec 6, 2026, Sansita CAN be its
own font and saved — its files are kept, as their own separate font,
in `sansita-separate/` (see `sansita-separate/README.md`). Just not as
the Stars font.

## Side-by-side test — no real font matches

13 fonts were downloaded from Google Fonts and rendered as
"S.T.A.R.S." next to the wordmark, in `font-comparison-sheet.png`
(`candidates/` holds the TTFs):

Rye, Ewert, Sancreek, Pirata One, Fascinate Inline, Ribeye Marrow,
Cinzel Decorative Bold, Lobster Two Bold, Elsie Swash Caps Black,
Playball, Great Vibes, Rouge Script, Sansita Swashed Black (rejected).

**Verdict, by looking at both:** none of them is close to the
wordmark. The wordmark letters are AI-drawn embroidered lettering,
not a typeface.
- Closest in spirit: **Cinzel Decorative Bold** — tall ornate swash
  capitals, S / A / R with curls — which is why it is the base for
  the rest of the alphabet.
- Next: Lobster Two Bold (curvy, but italic-ish, no spirals),
  Elsie Swash Caps Black (swirls, but heavy blackletter).
- Rye / Sancreek / Ewert / Pirata One — western / circus / blackletter,
  not script. Playball — Florida Fighters' looping baseball script,
  no spiral capitals. Great Vibes / Rouge Script — thin connected
  scripts, no spiral capitals. Sansita — see rejection above.

That is why the pack is a custom traced font, not another found font.

## Files in this folder

| File | What it is |
|---|---|
| `SanAntonioStars-Swash-v3.ttf` | **Use this one.** v3 custom traced font, 359 glyphs, TrueType, UPM 1000. S/T/A/R/S re-traced at full fidelity (yellow core + teal band), common baseline, kern pairs, S.alt alternate. Rest Cinzel Decorative Bold, dots = stars. |
| `SanAntonioStars-Swash.ttf` | v2 — kept for comparison only. Thin-letter flaw (yellow-only trace). Do NOT use for new work. |
| `san-antonio-stars-font-specimen-v3.png` | Specimen sheet v3, rendered in the **real** v3 font, in Stars colors: yellow fill / teal outline on white, hot pastel neon pink edges, emerald green 4th color, multicolor stars. Top shows the original wordmark next to v3 "S.T.A.R.S". |
| `font-v3-side-by-side.png` | Fair side-by-side: v3 "S.T.A.R.S" vs the original wordmark crop at the same letter height. |
| `san-antonio-stars-font-specimen-v2.png` | Old v2 specimen — superseded. |
| `font-comparison-sheet.png` | Side-by-side test of all 13 candidate fonts vs. the wordmark. |
| `candidates/` | The 13 candidate TTFs downloaded for the test. |
| `sansita-separate/` | Sansita Swashed files, kept as their own separate font. NOT the Stars font. |
| `OFL.txt` | SIL Open Font License 1.1 — covers the Cinzel Decorative Bold base (OFL). The traced S/T/A/R letterforms are from Marquis's own wordmark logo. Do not sell the font file on its own. |
| `font-pack.md` | This file. |

Build scripts (not deliverables, for rebuilds): `/tmp/build_stars_font_v3.py`
— yellow-core largest component → dilate 18px (teal band) → open 5x5
→ potrace (alphamax 0.5) → fontTools (Cu2QuPen, max_err 1.0) →
common baseline → kern table → v2 font as base (Cinzel rest + star
dots). Venv: `~/workspace/.venv-fonttrace`. v2 script:
`/tmp/build_stars_font.py` (yellow-only trace — flawed, see v3 notes).

## Glyph coverage — verified with fontTools, not guessed

Total: **359 glyphs** in v3 (v2 had 358). Coverage re-verified with
fontTools for v3 — no characters missing from the test set
(A-Z, a-z, 0-9, ! ? . , ' " & - _ ( ) / : ; @ # $ % * + = < > [ ] { }
| \ ` ~ ^, • — – ‘ ’ “ ” ¡ ¿ © ® ™, accented Latin, ★ ☆ ✦).

| Group | Coverage |
|---|---|
| A–Z | YES — all 26 (S, T, A, R traced; rest Cinzel Decorative Bold) |
| a–z | YES — all 26 (small-cap swash forms in Cinzel Decorative) |
| 0–9 | YES — all 10 |
| ! ? . , ' " & - _ ( ) / | YES — all; `! ?` dots are stars, `.` is a star |
| : ; @ # $ % * + = | YES — all; `:` `;` dots are stars |
| < > [ ] { } \| \ ` ~ ^ | YES (from base font) |
| • — – ‘ ’ “ ” ¡ ¿ © ® ™ | YES; `•` is a star |
| ★ BLACK STAR (U+2605) | **YES — a star glyph, in the font** |
| ☆ WHITE STAR (U+2606), ✦ (U+2726) | **YES — star glyphs** |
| Accented Latin | YES (from base font) |

**Star rule, as Marquis directed:** type `.` / `•` / `·` / `★` and you
get a star, not a round dot. The dots in `! ? : ; i j` are stars too.
Draw multicolor accent stars as graphics for logos (pink, blue,
purple, red, green, one color per star) — the font gives you the
shape, the colors come from the design.

## Colors — San Antonio Stars

- White — MAIN
- Bright star-emoji yellow / gold — SECONDARY (wordmark fill)
- Teal seafoam blue-green — TERTIARY (wordmark outline / trim)
- Emerald green — 4TH color (Dec 6, 2026, Marquis)
- Hot pastel neon pink — accents around the edges
- Small accent stars — multicolored, different color per star
  (pink, blue, purple, red, green, etc.)

## How to use it

- **Jerseys:** type `S★T★A★R★S` (or `S.T.A.R.S.` — the periods render
  as stars anyway) in San Antonio Stars Swash, yellow fill, teal
  outline, on white. Player names (e.g. "Jill Valentine") in the same
  font, smaller. Numbers 0–9 in the same font.
- **Logos:** "SAN ANTONIO STARS" in this font for new wordmark text.
  The original embroidered wordmark image itself is a drawn logo —
  use the font for new text, do not expect it to be pixel-identical
  to the AI wordmark (the traced S/T/A/R are the closest match).
- **Game / Godot:** install `SanAntonioStars-Swash.ttf` for jerseys,
  menus, and HUD.
- **Do not use:** Sansita Swashed for San Antonio Stars (see above),
  Playball (that is Florida Fighters' font).

Nothing written to GitHub.
