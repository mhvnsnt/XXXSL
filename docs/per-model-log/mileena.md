# Mileena — re-export log

- **Status:** BLOCKED on inspection (RAM gate) — source in hand, texture-link fix not yet identified. Do NOT export until the material inspection is done.
- **Audit verdict (2026-12-09):** FAIL as-shipped — 5/13 textured in file but they don't display (flat grey in the render); hair/eyes flat. Bare base OK, rig OK (212 joints in GLB). Shipped GLB `mileena.glb`, 13,174,028 B, 12 meshes, 543 morph targets raw / **79 comparable** / 79 unique names (verify_glb.py counter — corrected 2026-12-10, GLB-19 lane: the 543 is the per-primitive sum; the comparable total is 79, matching the source).
- **GLB documentation (2026-12-10, GLB-19 lane — read from the file, pure Python):** `mileena.glb`, 13,174,028 B, SHA-256 `244f1250ab06f095516672f612f09af45611aca563de5f53f6e2ffdc967e5db6` (matches EXPORT-REPORT 2026-12-08, so source counts there are "from record (SHA matched)"). Meshes 12 (body 77 morphs, belt 1, mask 1 — no separate head mesh, so the file does not distinguish face keys from body keys). Materials 13, **0/13 with a baseColor texture** (the 5 "textured" materials reach their atlas via material-extension slots — see root-cause section below); **1 image, a 1×1 px 177-byte placeholder named `Image`**. Skins 1 (`Mileena_Rig`, 212 distinct joints). Animations 0. Bare base: YES geometrically — `MileenaX_body` + material `MileenaX_gen`, node `AnusControl`; untextured in this GLB. Hair mesh `27_hair1_0.1_16_16.002` (flat `MileenaX_hair`); eyes mesh `24_eyes_0.8_16_16.001` (flat `MileenaX_eyes`); lashes mesh flat. Outfit pieces: boots, belt, top, mask, armbands, gauntlets, sai (L/R).

## Source

- **Blend:** `refetch/exporter-proof/mileena_source.blend` (`MileenaMKX_v2.2.blend`), 170,644,732 B
- **SHA-256:** `9cdf5fd49464620fdcf562bf4e3db081528fc18429131317a6e3370400200432` (matches `landing-staging/mileena-pieces/manifest.json`; 9 split pieces + manifest already in the repo at `binaries-pieces/mileena-source/`, commit 912d6db4)
- **Source counts (previous lane, Blender 4.5.7):** 79 shape keys total — body 77, belt 1, mask 1 — of which **72 of the 77 body keys were muted in the source** (that is why the first export lost them); 212 bones; 13 meshes; 1 image in the shipped GLB.
- **LANE3 proof already done:** `refetch/exporter-proof/` — unmuting all keys + Blender's own exporter gives **79/79 morphs** (`mileena_morph_FIXED.glb`). The exporter works. The shipped GLB is still the old broken one.

## Why the shipped file renders flat grey (root cause, partial — inspection owed)

- The 5 textured materials reach their texture atlas via **material-extension slots** (a plain baseColor count reads 0/13). The body material's texture link is the suspect — the render proves the links don't display even though the file claims 5/13 textured.
- The proof export selected only 12 meshes; **5 viewport-hidden meshes were never exported** (`MileenaX_brows`, `MileenaX_eyes_cornea`, `MileenaX_hair2`, `MileenaX_mypanty`, `MileenaX_saiBack` — reported by the proof script's HIDDEN_CHECK). A complete re-export must unhide and include them.
- **Inspection owed before export:** open the source blend in Blender and dump every material's node tree + image links (script `refetch/reexport/mileena_inspect.py`, queue job `reexport-mileena-inspect`). That tells us exactly which link is broken so the fix can be made in an **export copy** of the blend — never in the export step, never by touching the source blend.

## What was fixed (source-side)

- Nothing yet. Fix goes into an export copy of the blend after inspection, then the standard exporter runs on it.

## Export

- **Exporter:** Blender's own glTF 2.0 exporter (Khronos glTF-Blender-IO, ships inside Blender 5.2.0 LTS), LANE3 procedure — `refetch/reexport/lane3_export.py` (open the blend as-is, unmute every key, unhide everything, select all meshes + armatures, `export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`)
- **Settings:** hard-coded in the driver. No flag exists to turn morphs or morph normals off.
- **Queue jobs:** `reexport-mileena-inspect` (queued; runs under guard.sh, RAM ≥ 4,500 MB). The export job itself gets enqueued only AFTER inspection identifies the fix.
- **Output (when exported):** `refetch/reexport/glb/mileena.glb` + counts at `refetch/reexport/logs/mileena_counts.json`
- **Status:** BLOCKED — inspection not run (RAM gate; available RAM was ~700–900 MB at queue time, needs ≥ 4,500 MB).

## Verification (to fill after export)

- [ ] GLB read back with `export-lane/verify_glb.py`: per-mesh morph targets == source shape keys per mesh (79 total: body 77 + belt 1 + mask 1); joints == 212; images present; textured materials present and countable; 17 meshes (12 + 5 previously hidden)
- [ ] Bright textured full-body front + 3/4 stills rendered (Blender 5.2.0, Workbench, light grey background) and LOOKED at — flat grey / no textures = FAILED, not fixed
- [ ] Bare-base verdict with evidence

## Kaggle queue status (2026-12-09 ~16:30 CST)

- **Status:** QUEUED FOR KAGGLE — Job 3 (inspect, read-only). Sources uploading to Muse
  links now (upload_reexport.py, 4 waves; manifest
  `refetch/reexport/reexport-manifest.json` when done).
- **Notebook:** `refetch/reexport/kaggle_reexport_queue.ipynb` (built by
  `build_kaggle_reexport.py` after the upload finishes; 15 cells, tested).
- **Brief:** `refetch/reexport/KAGGLE-REEXPORT-BRIEF.md`.
- **After inspect:** fix texture links in an export copy, then export via `lane3_export.py`
  (second Kaggle pass). Expected morphs == 79.
