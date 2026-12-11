# XXXSL attire options + fitting measurements — 2026-12-11

User order: save Genesis 9 outfits as attire options, default marked,
measure fitting of every part on each character so all parts fit all
characters, different attires and swappable parts.

## Default rule
**D0 bare body is the DEFAULT for every girl measured.** Sexy Pleated
Swimsuit, Trainee Outfit, London Streetwear and Kathy Tai Chi are
swappable attire options worn over D0; every piece toggles
independently. (Carolina Clothed sole clothed-default exception; none
of these girls.) Kathy Tai Chi saved as attire option but
selectable=false: materials only, zero geometry in zip, base outfit
not held.

## Saved where
- Game attire files (parent lands): `league/data/attires/adya_g9.json`,
  `gina_g9.json`, `yasmin_g9.json` + index entries (default_attire d0).
- Registry: `attire_fitting_registry.json` (outfits, characters,
  pieces, full 12x10 fit matrix), `body_measurements.json`,
  `piece_measurements.json`, `fit_matrix.json`.
- Scripts: `measure_fit.py`, `build_registry.py` (rerunnable).
- Captures: `captures/` — inspected Adya outfit captures (swimsuit,
  trainee, london), D0s, measurement + fit-matrix charts.

## Body measurements (m, morph defaults applied, arms excluded)
| Girl | Base | Height | Bust | Waist | Hips | Thigh | Foot |
|---|---|---|---|---|---|---|---|
| Adya | Genesis 9 | 1.692 | 0.948 | 0.624 | 0.932 | 0.416 | 0.221 |
| Gina (HXD) | Genesis 9 | 1.693 | 1.007 | 0.575 | 0.962 | 0.437 | 0.221 |
| Yasmin | Genesis 9 | 1.710 | 0.942 | 0.490 | 0.997 | 0.455 | 0.213 |
| Eirie | Genesis 8 | 1.821 | 1.071 | 0.804 | 1.632 | 0.858 | 0.236 |
| Arzu | Genesis 8 | 1.791 | 1.088 | 0.805 | 1.296 | 0.519 | 0.241 |
| Nanami | Genesis 8 | 1.791 | 1.032 | 0.615 | 1.059 | 0.460 | 0.238 |
| Anemi | Genesis 8 | 1.795 | 1.097 | 0.811 | 1.307 | 0.494 | 0.243 |
| Meena | Genesis 8 | 1.812 | 1.011 | 0.773 | 1.122 | 0.437 | 0.240 |
| Mukta | Genesis 8 | 1.793 | 0.999 | 0.715 | 1.020 | 0.476 | 0.241 |
| Gymbo Fantasy FBB | Genesis 8 | 1.891 | 1.377 | 0.935 | 1.314 | 0.964 | 0.314 |
| Gymbo Female Bodybuilder | Genesis 8 | 1.772 | 1.098 | 0.711 | 1.156 | 0.635 | 0.254 |
| Dani Vega | Genesis 8 (authored) | 1.777 | 0.996 | 0.625 | 1.051 | 0.460 | 0.236 |

## Fit verdicts (reference body Adya, pieces fitted on her)
- Adya: all 8 geometry pieces fitted, selectable now.
- Gina / Yasmin (same Genesis 9 base): ratios 0.96-1.09; footwear
  direct fit, clothing minor morph-delta transfer + re-skin to her rig.
- Genesis eight + Dani Vega (Genesis 8): cross-base morph-delta
  transfer + re-skin per body, ratios mostly 1.05-1.40.
- Extreme refits: Eirie (hips 1.75x, thigh 2.06x Adya), Gymbo Fantasy
  (bust 1.45x, thigh 2.31x, foot 1.42x), Arzu/Anemi hips ~1.40x.
  Delta transfer handles these; uniform scale alone never used.
- Every fit-matrix cell carries zone ratios, recommended starting
  scale XYZ, method and verdict, so the fitting lane can refit any
  piece onto any character from the registry alone.

## Next
1. Refit lane: Gina/Yasmin clothing delta transfer (small), then
   Genesis eight + Dani per registry order; clearance check
   0 verts inside body + inspected captures per girl/outfit.
2. Kathy Tai Chi base geometry pull, then fit like the others.
3. Reskin colourways per team on assignment; no-colour bases +
   decal/logo zones per piece-customization rule.
