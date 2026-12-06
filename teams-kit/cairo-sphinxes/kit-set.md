# Cairo Sphinxes — Kit Set

Team: **Cairo Sphinxes** (Cairo, Egypt — Ana Amari's team). Sphinx logos 1/2/3.
Folder: `~/workspace/xxxsl/teams-kit/cairo-sphinxes/`

## Colorway

- v1 (SUPERSEDED, kept in place): orange #F99E1A / white / dark grey only.
- **v2 (CURRENT, Dec 6, 2026): orange #F99E1A / white / dark grey STAYS, PLUS emerald green as 4th color, PLUS bright yellow / gold.** Fresh generations in the new colorway, not recolors of v1.
- Text on all pieces: "CAIRO SPHINXES" only. No extra text, no dates, no numbers.

## v2 files

| File | Size | Alpha | Alpha method / notes |
|---|---|---|---|
| `cairo-sphinxes-full-jersey-front-v2.webp` | 1920×1280 | `cairo-sphinxes-full-jersey-front-v2-alpha.png` 1168×1040 | Clean (u2net), 42.6% opaque |
| `cairo-sphinxes-crop-top-v2.webp` | 1920×1280 | `cairo-sphinxes-crop-top-v2-alpha.png` 807×898 | Clean (u2net), 29.2% opaque |
| `cairo-sphinxes-accessories-set-v2.webp` | 1920×1280 | `cairo-sphinxes-accessories-set-v2-alpha.png` 1417×954 | isnet-general-use + alpha ramp + sleeve rebuild (see note), 50.0% opaque |
| `cairo-sphinxes-themed-variant-v2.webp` | 1920×1280 | `cairo-sphinxes-themed-variant-v2-alpha.png` 913×994 | Clean (u2net), 31.0% opaque |

All alphas: rembg in `~/workspace/.venv-rembg` (Python API — the CLI extras are not installed in that venv), trimmed to content + 8px pad, no square crop. All visually checked on a checkerboard: edges clean, no white halo, text readable.

## Alpha note — accessories flat lay (white-on-white)

u2net dropped the white arm sleeves and both emerald wristbands entirely. isnet-general-use recovered the wristbands and the stripes, but the white sleeve fabric itself stayed invisible (white-on-white). Fix: each sleeve rebuilt as the convex hull of its own orange/green stripes (16 stripe components, split 8/8 by PCA across-axis), filled with full alpha and RGB restored from the source (rembg zeroes RGB where alpha=0), plus the standard alpha ramp (<30→0, 30–110→0–255) and a ghost-smudge cleanup in the sleeve box. Result: all items present — headband, wristbands, both striped arm sleeves, socks, belt, name patch. Full-colour `.webp` is unaffected and is the clean reference.

## v1 files (superseded, NOT deleted)

`cairo-sphinxes-full-jersey-front.webp` + `-alpha.png`, `cairo-sphinxes-crop-top.webp` + `-alpha.png`, `cairo-sphinxes-accessories-set.webp` + `-alpha.png`, `cairo-sphinxes-themed-variant.webp` + `-alpha.png` — old orange/white/dark-grey-only colorway.
