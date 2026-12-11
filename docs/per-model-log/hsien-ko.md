# Hsien-Ko — re-export log

- **Status:** QUEUED for export (RAM gate). Source in hand, materials fix verified at file level.
- **Audit verdict (2026-12-09):** FAIL — 0/11 textured, 0 images in shipped GLB. Bare base OK, rig OK (158 + 126 joints in GLB). Shipped GLB `hsien-ko.glb`, 4,153,196 B, 13 meshes, 776 morph targets raw / **144 comparable** / 122 unique names (verify_glb.py counter — corrected 2026-12-10, GLB-19 lane: the 776 is the per-primitive sum; the comparable total is 144, the unique-name count is 122, matching the source 122/122).
- **GLB documentation (2026-12-10, GLB-19 lane — read from the file, pure Python):** disk file name is `hsien_ko.glb` (underscore). 4,153,196 B, SHA-256 `45d0280925fb798db2459a0381a26666cce3ee932a858d4a38d1bf5979dd041c` (matches EXPORT-REPORT 2026-12-08, so source counts there are "from record (SHA matched)"). Meshes 13: body `LeiLei_LeiLei_MESH` 122 morphs (flexes are mostly facial — JawDrop/Raise/Recede, eyelid, cheek, brow — but they live on the one body mesh, so the file does not distinguish face keys from body keys), `clamped1_blank_MESH` 22, eyes mesh, hair mesh, outfit meshes (Top, Pants, Front Skirt, Hat, Obi, Obi Ribbon, Shoes L/R, Ward Paper). Materials 11, 0/11 textured, 0 images. Skins 2 (`LeiLei_1_3_ARM` 158 + `LeiLei_Outfit_ARM` 126 = 284 distinct joints — two skeletons in one GLB). Animations 0. Bare base: YES geometrically — `Genitals` material (flat, untextured) + LeiLei body mesh under the separate outfit meshes. Hair mesh present (flat `Hair`); eyes mesh present with `Eyeball_L/R` + `Eyelash` materials, all flat.

## Source

- **Archive:** `PM04_Hsien-Ko.7z`, 40,216,218 B
- **SHA-256:** `0f85968e2614ae66772d2fd165075dadb8367cbf4f5a1fce703803281edc38bd` (matches manifest; reassembled from 2 split pieces in `full21-work/binaries-pieces/hsien-ko/`)
- **Extracted:** 136 files, 205,581,435 B at `refetch/reexport/work/extracted/hsien-ko/[PM04] Hsien-Ko/`
- **Contents:** 3 .mdl (`leilei_1_3`, `leilei_outfit`, `leilei_4_6` — the last is a skin variant, NOT imported), 3 .vvd, 9 .vtx, **51 .vtf textures + 67 .vmt materials** (Arms, Legs, Genitals, Hair, Eyeball, Eyelash, Fingernails, LeiLei diffuses + normals)
- **Source counts (previous lane, SourceIO import):** 146 shape keys (non-basis), 284 bones, 0 images — the 0 images IS the defect, textures were in the pack all along.

## Why the shipped file lost its materials (root cause, from the files)

The pack stores everything under `Usermod/Models/` and `Usermod/Materials/` (capital M). SourceIO expects a game root with lowercase `models/` + `materials/` siblings. On top of that the VMT paths say `models/ModelC/...` (lowercase `models`) while the disk has `Models/ModelC/...` (capital M) — a case mismatch on Linux. Result: the previous lane's import ran with `import_textures=True, discover_resources=True` and still got 0 images.

## What was fixed (source-side, in the work copy — NOT in the export step)

Normalized layout at `refetch/reexport/work/extracted/hsien-ko-layout/` (symlinks only, no files copied or renamed):
- `models` → `../hsien-ko/[PM04] Hsien-Ko/Usermod/Models`
- `materials` → `../hsien-ko/[PM04] Hsien-Ko/Usermod/Materials`
- Inside `Usermod/Materials/`: `models` → `Models` (fixes the `models/` vs `Models/` case gap)
- Inside `Usermod/`: `materials` → `Materials` (belt-and-braces in case SourceIO resolves the .mdl realpath instead of the symlinked path)

**Verification (scripted, no Blender):** every VMT `$basetexture` / `$bumpmap` reference resolves to a real .vtf in the normalized layout — **109/109 resolved, 0 missing** (13 of them only after normalizing `\\` backslashes to `/`, which SourceIO does itself). The 13 were Outfit_*/Eyelash refs with literal double backslashes in the VMT text; the files exist on disk.

## Export

- **Exporter:** Blender's own glTF 2.0 exporter (Khronos glTF-Blender-IO, ships inside Blender 5.2.0 LTS), LANE3 procedure — `refetch/reexport/sourceio_lane3.py` (SourceIO 6.1.0 import, then the LANE3 export: unmute every key, unhide everything, select all meshes + armatures, `export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`)
- **Settings:** hard-coded in the driver. No flag exists to turn morphs or morph normals off. The previous lane's `morph_normal=0` deviation is NOT repeated.
- **MDLs imported:** `models/ModelC/Characters/MvC/leilei_1_3.mdl` (primary body) + `models/ModelC/Characters/MvC/leilei_outfit.mdl` (outfit). `leilei_4_6.mdl` is a skin variant and is NOT imported.
- **Queue job:** `reexport-hsien-ko-export` (robust-stack job_queue, kind export) — runs under guard.sh, RAM ≥ 4,500 MB, one at a time.
- **Output:** `refetch/reexport/glb/hsien-ko.glb` + counts at `refetch/reexport/logs/hsien-ko_counts.json`
- **Status:** PENDING — RAM gate. Available RAM was ~700–900 MB at queue time (needs ≥ 4,500 MB). No Blender running; nothing killable locally.

## Verification (to fill after export)

- [ ] GLB read back with `export-lane/verify_glb.py`: per-mesh morph targets == source shape keys per mesh; joints == source bones; images > 0; textured materials present and countable
- [ ] Bright textured full-body front + 3/4 stills rendered (Blender 5.2.0, Workbench, light grey background) and LOOKED at — flat grey / no textures = FAILED, not fixed
- [ ] Bare-base verdict with evidence

## Kaggle queue status (2026-12-09 ~16:30 CST)

- **Status:** QUEUED FOR KAGGLE — Job 1 (export). Sources uploading to Muse links now
  (upload_reexport.py, 4 waves; manifest `refetch/reexport/reexport-manifest.json` when done).
- **Notebook:** `refetch/reexport/kaggle_reexport_queue.ipynb` (built by
  `build_kaggle_reexport.py` after the upload finishes; 15 cells, tested).
- **Brief:** `refetch/reexport/KAGGLE-REEXPORT-BRIEF.md`.
- **Expected:** GLB morphs == 146 source shape keys; joints == 284.
