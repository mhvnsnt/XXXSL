# Eirie cuts CLEAN redo (Dec 17 00:04 CST rejection)

Staged durably `~/workspace/xxxsl-eirie-cuts-clean/`, no repo push
(parent lands one batch). Rejected build `~/workspace/xxxsl-eirie-cuts/`
not landed, superseded by this.

## Why the rejected one was ugly
Face-centroid selection on her 18k-vert body = staircase edges, hole,
white butt patch (hide materials copied by surface index; index shifted
when a slot emptied), blobby straps, fuller cups. Video flashed cuts.

## Clean method (Pond standard)
Pond shell method on a 2x simple-subdivided body (400,808 verts /
392,832 faces, shape preserved): region faces on her own morphed
surface, boundary smoothed 10 iterations + reprojected to surface at
5mm clearance, exact body weights, solidify 3mm fabric thickness,
smooth shading, clean Principled materials. Straps are surface ribbons
(Catmull-Rom centers, smoothed, solidified) with stable-bone weights.
Body-hide = body minus garment region, original material NAMES kept;
creator equip now maps her own materials BY NAME (white patch root fix).
Full-coverage cut saved exactly as-is, labeled
**DEFAULT BASE FIT — FULL-COVERAGE CUT (saved as-is)**, first in slots;
sexy loose/glitch variant kept labeled after it. Registry merged:
Dani/Lilith items + unions preserved from fix-list registry.

Cuts: Pond sparse triangle + high-V thong (pink), micro triangle +
tie-side cheeky (red), bandeau + tanga (teal), halter scoop + G-string
(purple), teardrop + Brazilian (gold). Sparse cups, areola peeking at
cup edge on Pond cut. Bottoms flush pelvic floor, no hanging space
except under-strip dangle named below.

## Proof (eye-checked front/close/side/back every cut)
Godot 4.7.2 in-engine, SDF contact on, VERIFY stance 0.002 pass both
runs. 27 captures `captures/cut-*-{front,close,side,back}.png` +
walk/pull/release. Video `videos/eirie-cuts-clean-proof.mp4`, `videos/eirie-full-coverage-fixed.mp4` 38.8s
SLOW: each cut held front/close/side/back several seconds, then Pond
walk + cloth pull/release (strain 0.110, broken=false).
Gate: 2298 frames, walk_viol=0, idle_viol=40 settle, single run.

## Defect fix round (parent eye-check FAIL, Dec 17)
Root cause: body-hide holes were larger than the straps covering
them, so dark interior showed as fragments/triangles under cups,
waist and back. Fix: sparse cuts no longer hide body under garment
(hide files = full body, socks region only in socks union; shell
clearance 6mm, exact weights, no skin poke in proof). Underband and
waist straps are now shell bands of her own surface (flush by
construction, no hoop stand-off, no side-strap loops); front/back
panels raised so no anatomy tabs; under-strip narrowed/tucked.
Re-shot single run: VERIFY stance 0.002 pass, SDF on, gate 2298
frames walk_viol=0 idle_viol=40 settle, cloth strain 0.116
broken=false, 27 captures + slow video 746 frames @20fps.
Eye-checked: no dark fragments/holes/dangle; straps flush
front/side; back waist band sits thin in the waist crease
(overexposed in capture, no dark triangles).

## Full-coverage invisible-body fix (user Dec 17 08:49 CST)
Root cause: full-coverage hide bands were larger than the garment
(top: all torso-dominant faces z 1.185-1.475; bottom: all
pelvis-dominant z 0.885-1.165), deleting visible midriff, armpits,
back waist and under-hem body. Fix, same as sparse cuts: no body
hidden under the garment (hide = full body; exact weights +
clearance, no skin poke in proof), socks region only in socks
unions. Code patched in fit_eirie_cuts_clean.py; hide GLBs replaced
with full-body/socks-union hides. Re-shot slow segment
videos/eirie-full-coverage-fixed.mp4 (front/close/side/back held,
walk, cloth pull/release strain 0.136 broken=false), VERIFY stance
0.002 pass, SDF on, gate 648 frames walk_viol=0 idle_viol=32 settle.
Eye-checked: body visible everywhere garment does not cover, no
invisible/clipped body front/side/back/walk/pull. Sparse cuts
unchanged.

## Honest defects (eye-checked, not hidden)
- Tiny tip tab at front panel point (under-strip end, close range).
- Back waist band reads as a thin dashed line in the crease.
- Nipple sits at Pond cup outer edge (sparse peek, borderline).
- Garments dense (9k-25k verts/piece from subdivision): SDF/cloth
  proof slow; decimate shell interior before roster scale.
- Full-coverage saved cut keeps its original jagged hem (saved as-is
  per order, labeled what it is).

## Parent one-batch landing paths
- `league/creation/creator_fit_equip.gd` -> `builds/siren_league_game/league/creation/creator_fit_equip.gd` (overwrite; material-by-name hide fix)
- `creator_fit_registry.json` -> `builds/siren_league_game/league/creation/creator_fit_registry.json` (overwrite; Dani/Lilith preserved)
- `models/eirie_*.glb` -> `builds/siren_league_game/models/`
- `code/fit_eirie_cuts_clean.py`, `cuts_fit_report.json`, `creator_fit_registry.json`, `shoot_cuts.gd`, `shoot_cuts2.gd`, `shoot_full.gd`, `captures/*.png`, `videos/eirie-cuts-clean-proof.mp4`, `videos/eirie-full-coverage-fixed.mp4`, `EIRIE_CUTS_CLEAN_REPORT.md`, `MANIFEST.sha256` -> `reports/xxxsl-eirie-cuts-clean/...`
- Do not land `proof/`, `frames/`, `frames2/`, logs, `code/fit_eirie_cuts_clean_v1_parametric.py` (failed parametric attempt, kept local only).
Hashes: `MANIFEST.sha256`.
