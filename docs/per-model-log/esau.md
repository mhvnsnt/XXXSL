# Female Dark Esau — re-export log

- **Status:** QUEUED for export (RAM gate). Source in hand, materials fix verified at file level.
- **Audit verdict (2026-12-09):** FAIL — 0/3 textured, 0 images in shipped GLB. Bare base OK, rig OK (86 + 36 joints in GLB — she is NOT rig-less; the showcase inventory's "rig-less" label was wrong, the facing failure was a render-script bug). Shipped GLB `esau.glb`, 5,837,060 B, 3 meshes, 172 morph targets raw / **114 comparable** / 60 unique names (verify_glb.py counter — corrected 2026-12-10, GLB-19 lane: the 172 is the per-primitive sum; the comparable total is 114, the unique-name count is 60, matching the source 60/60).
- **GLB documentation (2026-12-10, GLB-19 lane — read from the file, pure Python):** 5,837,060 B, SHA-256 `151a30c2d9acffd495f71558ad621d05a3db0e266d985a640d33c1c3bf7489b9` (matches EXPORT-REPORT 2026-12-08, so source counts there are "from record (SHA matched)"). Meshes 3: body `Female Dark Esau_Body` 54 morphs, `clamped1_blank_MESH` 58 morphs, hair 2 morphs. Morph names include face keys (Mouth Closed/BJ/Smile/Frown/O, Jaw) and body keys (Boob Size, Butt Size, Thigh Definition, Pussy Open/Close, Inflate/Preg) — all on the body mesh, so the file does not distinguish face keys from body keys. Materials 3 (`Body`, `Eye`, `Hair`), 0/3 textured, 0 images. Skins 2 (`FemDEsau_ARM` 86 + `FemDEsauHair_ARM` 36 = 122 distinct joints). Animations 0. Bare base: YES geometrically — body mesh + Pussy/Boob/Butt morphs + nodes `DEF_Clit`, `DEF_Butt.L/R`, `DEF_Tail.*`; untextured in this GLB. Hair mesh present (flat `Hair`, 29 `DEF-Hair.*` nodes); no separate eye mesh (`Eye` material flat).

## Source

- **Archive:** `FemDarkEsau_SFM.7z`, 3,963,299 B
- **SHA-256:** `8bbd76efeda644e65ea56b213744e52163dae9f9fd6c7b7dba9ac392a43b8fd1` (matches manifest; single piece)
- **Extracted:** 18 files, 41,893,810 B at `refetch/reexport/work/extracted/esau/FemDarkEsau/`
- **Contents:** 3 .mdl (`femdesau`, `femdesauhair`, `femdesaucomptail` — the last is a tail variant, NOT imported), 3 .vvd, 3 .vtx, **6 .vtf (Body, BodyN, Eyes, EyesN, Hair, HairN) + 3 .vmt (Body, Eye, Hair)**
- **Source counts (previous lane, SourceIO import):** 117 shape keys (non-basis), 122 bones, 0 images — the 0 images IS the defect, textures were in the pack all along.

## Why the shipped file lost its materials (root cause, from the files)

The VMTs reference `$basetexture "models/voidwillow/BoInsfw/Body"` (capital I in `BoInsfw`) but the on-disk directory is `Boinsfw` (lowercase i), and the models dir is `boinsfw` (all lowercase). On case-sensitive Linux the lookup fails, so SourceIO imported the meshes with no textures even though `import_textures=True, discover_resources=True` was set.

## What was fixed (source-side, in the work copy — NOT in the export step)

Normalized layout at `refetch/reexport/work/extracted/esau-layout/` (symlinks only, no files copied or renamed):
- `models` → `../esau/FemDarkEsau/models`
- `materials` → `../esau/FemDarkEsau/materials`
- Inside `materials/models/voidwillow/`: `BoInsfw` → `Boinsfw` (fixes the capital-I case gap)

**Verification (scripted, no Blender):** every VMT `$basetexture` / `$bumpmap` reference resolves to a real .vtf in the normalized layout — **6/6 resolved, 0 missing**.

## Export

- **Exporter:** Blender's own glTF 2.0 exporter (Khronos glTF-Blender-IO, ships inside Blender 5.2.0 LTS), LANE3 procedure — `refetch/reexport/sourceio_lane3.py` (SourceIO 6.1.0 import, then the LANE3 export: unmute every key, unhide everything, select all meshes + armatures, `export_morph=True`, `export_morph_normal=True`, `export_skins=True`, `export_def_bones=True`, `export_apply=False`)
- **Settings:** hard-coded in the driver. No flag exists to turn morphs or morph normals off. The previous lane's `morph_normal=0` deviation is NOT repeated.
- **MDLs imported:** `models/voidwillow/boinsfw/femdesau.mdl` (body) + `models/voidwillow/boinsfw/femdesauhair.mdl` (hair). `femdesaucomptail.mdl` is a tail variant and is NOT imported.
- **Queue job:** `reexport-esau-export` (robust-stack job_queue, kind export) — runs under guard.sh, RAM ≥ 4,500 MB, one at a time.
- **Output:** `refetch/reexport/glb/esau.glb` + counts at `refetch/reexport/logs/esau_counts.json`
- **Status:** PENDING — RAM gate. Available RAM was ~700–900 MB at queue time (needs ≥ 4,500 MB). No Blender running; nothing killable locally.

## Verification (to fill after export)

- [ ] GLB read back with `export-lane/verify_glb.py`: per-mesh morph targets == source shape keys per mesh; joints == source bones; images > 0; textured materials present and countable
- [ ] Bright textured full-body front + 3/4 stills rendered (Blender 5.2.0, Workbench, light grey background) and LOOKED at — flat grey / no textures = FAILED, not fixed
- [ ] Bare-base verdict with evidence

## Kaggle queue status (2026-12-09 ~16:30 CST)

- **Status:** QUEUED FOR KAGGLE — Job 2 (export). Sources uploading to Muse links now
  (upload_reexport.py, 4 waves; manifest `refetch/reexport/reexport-manifest.json` when done).
- **Notebook:** `refetch/reexport/kaggle_reexport_queue.ipynb` (built by
  `build_kaggle_reexport.py` after the upload finishes; 15 cells, tested).
- **Brief:** `refetch/reexport/KAGGLE-REEXPORT-BRIEF.md`.
- **Expected:** GLB morphs == 117 source shape keys; joints == 122.
