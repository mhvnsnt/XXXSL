# Breast Implants Genesis 9 — ALL variants on Eirie (Fix lane B, Dec 17 2026)

Every implant variant from the MTT_IO G9 pack transferred onto Eirie herself
(Genesis 8 pilot, `tpl_body_eirie=1`, `tpl_face_nanami=1`, red hair tint +
blue iris in proof), as its own blendshape dial, shot in-engine (Godot,
siren_league_game project, opengl3) front + side at 1.0, eye-checked.
No G9 body substituted; no existing dial/bone stripped (71 → 78 body dials,
280 nodes / 3 skins unchanged, original 71 dial names verified identical prefix).

## Exact pack dials (from DSF modifier id + channel label)

Pack: `small/renderhub-breast-implants-g9/MTT_IO G9 IMPLANTS/My Library/data/Daz 3D/Genesis 9/Base/Morphs/MTT_IO/G9 IMPLANTS/BREAST IMPLANT 00..06.dsf`
(gzip DSFs, vertex_count 25182 = Genesis 9). Presets
`People/Genesis 9/Shapes/MTT_IO/Implants/00.duf..06.duf` each set one variant
on and the rest off.

| GLB dial (= channel label) | Source modifier id | Channel min/max | Source deltas | Source max delta | On Eirie max delta | Apex z after (base 21.9cm) | Mapping err mean/p95/max cm |
|---|---|---|---|---|---|---|---|
| BREAST IMPLANT 00 | BREAST IMPLANT 00 | 0 / 1 | 1864 | 6.68cm | 7.02cm | 28.1cm | 2.92 / 5.70 / 7.39 |
| BREAST IMPLANT 01 | BREAST IMPLANT 01 | 0 / 1 | 1304 | 6.81cm | 7.13cm | 28.3cm | 2.93 / 5.64 / 7.39 |
| BREAST IMPLANT 02 | BREAST IMPLANT 02 | 0 / 1 | 1409 | 8.12cm | 8.47cm | 29.8cm | 3.02 / 5.68 / 7.02 |
| BREAST IMPLANT 03 | BREAST IMPLANT 03 | 0 / 1 | 1224 | 8.57cm | 8.78cm | 30.1cm | 2.95 / 5.77 / 7.85 |
| BREAST IMPLANT 04 | BREAST IMPLANT 04 | 0 / 1 | 1437 | 9.40cm | 9.75cm | 31.0cm | 2.98 / 6.00 / 7.99 |
| BREAST IMPLANT 05 | BREAST IMPLANT 05 | 0 / 1 | 4809 | 16.54cm | 17.01cm | 38.3cm | 3.03 / 6.24 / 11.57 |
| BREAST IMPLANT 06 | **IMPLANTS** (id mismatch in pack; label + file + preset all say BREAST IMPLANT 06) | 0 / 1 | 4477 | 9.88cm | 9.92cm | 31.6cm | 3.30 / 6.25 / 9.58 |

Pack quirks, as files define them:
- 06's modifier id is `IMPLANTS`, not `BREAST IMPLANT 06` (that's why the G9
  morphlib dial is named `IMPLANTS`). Preset 06.duf sets
  `BREAST IMPLANT 06=1, IMPLANTS=0` — mismatched against its own DSF id.
  On Eirie the dial is named by its exact channel label `BREAST IMPLANT 06`
  so the 00–06 series is uniform; source id recorded in `implant_dials.json`.
- Preset 05.duf sets 05 to **0.9310345**, not 1.0 (all other presets use 1.0).
  Pictures here show 05 at 1.0 as ordered; at preset value it is ~7% less.
- There is no separate 8th "IMPLANTS" variant: IMPLANTS is 06's id. Total
  distinct variants = 7 (00–06). `ATB Brests Implants` in the G9 morphlib is
  a different pack (Art Theory), not part of this pack, not shown.

## Transfer method

Cross-topology morph transfer (`inject_implants_eirie.py`, regenerates GLB):
- Source surface: Genesis 9 neutral + Base Feminine body/head (the female
  chest the pack is authored for), implant deltas read straight from pack DSFs.
- Target surface: Eirie pilot base + tpl_body_eirie + tpl_face_nanami.
- Correspondence: per-axis affine chest-frame alignment of source into Eirie
  chest space (sx=1.20 breast-width, sy=1.077 height ratio anchored at
  delta-peak height → Eirie apex height, sz=1.475 back-plane→apex depth;
  Eirie apex z 21.9cm vs G9 female 11.7cm, so raw nearest-point would collapse),
  then k=12 Gaussian IDW (sigma 1.6cm) delta interpolation, distance fade
  6→10cm, 2× Laplacian smoothing (lambda 0.35), mirror-symmetry averaging.
- Delta magnitude scaled by uniform height ratio 1.077 only — pack cm truth,
  not inflated by Eirie's larger chest.
- Mapping error above = distance (cm, aligned chest space) from each Eirie
  vertex receiving >0.1cm delta to its nearest aligned source vertex.
  Mean ~3cm reflects how much bigger Eirie's torso is than G9 female; the
  interpolated field itself is smooth (see pictures).
- Dials are authored against her approved look (tpl dials at 1). With tpl
  dials off the implant delta still applies at the same chest location.

## Pictures (all eye-checked, caption = exact dial name)

Base: `eirie_base_no_implant_front.png`, `eirie_base_no_implant_side.png`.
Per variant: `eirie_breast_implant_0N_front.png` + `_side.png` (N=0..6),
upper-body framing, red hair, blue iris, recognisably Eirie in every shot.

Per-variant verdict (front + side checked individually):
- **00** — PASS. Lifted, rounder, fuller upper slope vs base; smooth, no
  spikes/holes/clipping.
- **01** — PASS. Similar lift to 00, slightly softer/lower apex; clean.
- **02** — PASS. Bigger and rounder than 00/01, clear side projection; clean.
- **03** — PASS. Most projected/pointed of 00–04, apex lower; clean, no tearing.
- **04** — PASS. Large, high, round; clean.
- **05** — PASS with named extreme: by far the biggest (pack delta 16.5cm,
  apex z 38.3cm). Front is huge but smooth and symmetric; side is very
  elongated with a stretched upper slope. No spikes/holes/clipping. This is
  the pack's own shape at 1.0 on an already large chest, not a transfer error;
  pack preset value 0.931 softens it slightly.
- **06** — PASS. Large, projected, fuller lower half; clean.
- Minor, all variants incl. base: slight faceting on the lower breast edge
  (pilot base-mesh density, present before implants), areola texture stretches
  as the surface grows (expected with morphs, worst on 05). Hair is a material
  tint of the pilot's blonde Toulouse texture (proof only; GLB materials
  untouched) — reads red, slightly saturated at the fringe.

## Files (~/workspace/genesis-fix-dec17/implants/)

- `inject_implants_eirie.py` — injector; regenerates the GLB from pilot + pack DSFs.
- `creator_pilot_eirie_implants_g9.glb` — 39,431,676 B, sha256
  c38b36f414fee0b9a31df8d8653cbcaaa48d7971fb7a9fe79baf72c00c28b550
  (kept local per quota; parent lands).
- `implant_dials.json` — dial list + alignment + per-variant stats/mapping error.
- `creator_slider_snippet.json` — 7 sliders, group "Breast Implants G9 on Eirie",
  matching `player_creator.json` body_sliders format (id/label/group/key/min/max),
  key = exact dial name. Append to body_sliders; pilot model path must point at
  the implants GLB for keys to resolve.
- `shoot_implants_eirie.gd` + `caption_pictures.py` — proof shoot + caption burn-in.
- 16 PNGs as above. `godot_shoot.log` — shoot log (16 SHOT err=0, PROOF DONE;
  autoload parse errors in log are pre-existing project noise, unrelated).

Not pushed to GitHub — parent lands.
