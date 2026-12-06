# 13 Separate Fonts — saved Dec 6, 2026

Per Marquis, Dec 6, 2026: "Save all those as separate fonts" — the 13 fonts
from the San Antonio Stars side-by-side comparison (`../font-comparison-sheet.png`).

**NONE of these is the San Antonio Stars font.** The Stars font is the custom
traced `../SanAntonioStars-Swash.ttf` (v3 redo in progress) — see `../font-pack.md`.
These 13 are saved as their own separate fonts, for other uses / reference only.
All 13 are SIL Open Font License 1.1 — free for commercial / game use.
Each font has its own folder with its TTF(s), `OFL.txt`, `METADATA.pb` and a `README.md`
with designer, license and source link.

Specimen sheet (all 13, "S.T.A.R.S." / "SAN ANTONIO STARS" in each font):
`separate-fonts-specimen.png`

| # | Font | Designer | License | File(s) | Glyphs | What it looks like |
|---|---|---|---|---|---|---|
| 1 | Rye | Nicole Fally | OFL 1.1 | Rye-Regular.ttf (179 KB) | 271 | Western / circus display — spurred, rough caps, tall and narrow |
| 2 | Ewert | Johan Kallas, Mihkel Virkus | OFL 1.1 | Ewert-Regular.ttf (69 KB) | 222 | Ornate circus / western display — patterned, decorated caps |
| 3 | Sancreek | Vernon Adams | OFL 1.1 | Sancreek-Regular.ttf (91 KB) | 417 | Western / saloon display — tall narrow spurred caps |
| 4 | Pirata One | Rodrigo Fuenzalida, Nicolas Massi | OFL 1.1 | PirataOne-Regular.ttf (55 KB) | 386 | Pirate / swash display — bold, swashy caps |
| 5 | Fascinate Inline | Astigmatic | OFL 1.1 | FascinateInline-Regular.ttf (58 KB) | 377 | Art Deco inline display — geometric, striped inline caps |
| 6 | Ribeye Marrow | Astigmatic | OFL 1.1 | RibeyeMarrow-Regular.ttf (83 KB) | 372 | Circus inline display — playful, striped inline caps |
| 7 | Cinzel Decorative | Natanael Gama | OFL 1.1 | CinzelDecorative-Black.ttf (61 KB), -Bold.ttf (61 KB), -Regular.ttf (59 KB) | 353 | Tall ornate swash caps, Roman style — closest in spirit to the Stars wordmark. Lowercase renders as small-cap swash forms |
| 8 | Lobster Two | Impallari Type | OFL 1.1 | LobsterTwo-Bold.ttf (235 KB), -Regular.ttf (248 KB) | 357 | Bold looping retro script — signage style, connected letters |
| 9 | Elsie Swash Caps | Alejandro Inler | OFL 1.1 | ElsieSwashCaps-Black.ttf (38 KB), -Regular.ttf (37 KB) | 282 | Elegant swash caps — fancy curled capitals; lowercase renders as small-cap swash forms |
| 10 | Playball | Robert Leuschke | OFL 1.1 | Playball-Regular.ttf (186 KB) | 785 | Looping baseball script — fancy connected script. **This is the Florida Fighters main font.** Also saved at `../../../florida-fighters/Playball-Regular.ttf` (Florida copy untouched) |
| 11 | Great Vibes | Robert Leuschke | OFL 1.1 | GreatVibes-Regular.ttf (447 KB) | 2025 | Flowing formal script — thin, calligraphic, elegant |
| 12 | Rouge Script | Sabrina Mariela Lopez | OFL 1.1 | RougeScript-Regular.ttf (46 KB) | 222 | Flowing brush script — thin, casual calligraphy |
| 13 | Sansita Swashed | Omnibus-Type (Pablo Cosgaya) | OFL 1.1 | SansitaSwashed-Black.ttf (187 KB), SansitaSwashed-Variable.ttf (234 KB), SansitaSwashed[wght].ttf (229 KB) | 1192 | Curvy swash script — italic feel, swash capitals. **NOT the Stars font** (Marquis, Dec 6, 2026). Saved as its own font. Also kept in `../sansita-separate/` |

## Verification

- Every TTF was downloaded fresh Dec 6, 2026 from `https://github.com/google/fonts`
  (`raw.githubusercontent.com/google/fonts/main/ofl/<font>/`) and verified as a real
  TrueType font with fontTools (name table, glyph count, cmap). All 13 verified OK.
- All 13 have full A-Z, a-z and 0-9 in their cmap (verified with fontTools).
- One fix found in this job: the earlier `candidates/CinzelDecorative-Black.ttf`
  was a 14-byte "404: Not Found" placeholder, not a font. The real
  CinzelDecorative-Black.ttf (62,692 bytes, 353 glyphs) was downloaded fresh
  and saved here. The other candidate files matched the fresh downloads
  byte-for-byte (md5), except CinzelDecorative-Regular, ElsieSwashCaps-Regular
  and LobsterTwo-Regular, which are extra weights included here as a bonus.
- Sansita's variable font in the repo is now `SansitaSwashed[wght].ttf`; the
  earlier instanced Black static and Variable files are also kept in its folder.

## Folder layout

```
separate-fonts/
  INDEX.md
  separate-fonts-specimen.png
  Rye/  Ewert/  Sancreek/  PirataOne/  FascinateInline/  RibeyeMarrow/
  CinzelDecorative/  LobsterTwo/  ElsieSwashCaps/  Playball/
  GreatVibes/  RougeScript/  SansitaSwashed/
```

Nothing written to GitHub.
