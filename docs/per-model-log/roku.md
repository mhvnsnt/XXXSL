# Roku (God of Nothing) — per-model log (COVERAGE-109 lane)

- **Status:** FILE IN HAND — ⚠️ **ND LICENCE HOLD — MEASURE ONLY, NEVER LAND.** Documented by the COVERAGE-109 lane. **Do NOT land her GLB or sources, do NOT fetch anything more, until Jay says so.** (Approved list §B #106 + conflicts #1.)
- **Team:** — (signed free agent, first-21 extra, approved #106).
- **Measured:** YES — both files measured (MEASUREMENTS-ALL-MODELS.md §2, Batch C). Cabot v2.0: 6'7", bust 39.4, waist 20.5, hips 55.8, thigh 25.1, ~128 lb. Gifdoozer original: 5'9", bust 33.0, waist 18.2, hips 51.9, thigh 22.7, ~85 lb. **Both: NO bare base.**
- **Note:** TWO distinct files of the same character — Cabot v2.0 and the gifdoozer original. Never merge them. Roku appears NOWHERE in MASTER_REGISTRY.md (record gap).

## Source

- **Maker:** SmutBase · Cabot v2.0 + gifdoozer original
- **Base project:** https://smutba.se/project/22e11cea-6850-46b6-8f44-736f3ef7eb32/
- **Licence:** ND — ask Jay before landing anything.

### Cabot v2.0

- **Source blend:** NOT on disk as a whole file. 7 split pieces in the repo at `binaries-pieces/roku-cabot-v2/` — total 145,954,540 B, SHA-256 `2ca4b410a585bd711cb5fe022af33625e9ba622bc03b9059c3803774d3729a9e` (manifest `first21/roku-cabot-v2/manifest.json`). The blend WAS on disk when the export lane ran (export-lane/logs/roku-cabot-v2.log reads `first21/roku-cabot-v2/roku-cabot-v2.blend`); the whole file is gone now, only the manifest + repo pieces remain.
- **Exported GLB:** `first21-exported/roku-cabot-v2.glb`, 78,581,280 B, SHA-256 `a62c6af0d8d6c171f5a7d6e58f943d671a5616b0f279bc8408c0e707ece19199` (hashed by this lane).

### Gifdoozer original

- **Source blend:** `first21/roku-gifdoozer/Roku_V1_packed.blend`, 662,500,365 B, SHA-256 `e3b9195254d49a3283fbd5b0b0bb5402416aa0c4d4e97c2bd6bafb9e7d54346d` (hashed by this lane).
- **Exported GLB:** `first21-exported/roku-gifdoozer.glb`, 255,642,960 B, SHA-256 `a267f73de0d15aef95a6cbd9c5224a81700e6636007299d0d92191579b0e877b` (hashed by this lane).

## Counts — GLB reads by this lane (verify_glb.py, pure Python)

- **Cabot v2.0 GLB:** 17 meshes, 112 morph targets raw / **34 comparable**, 19 materials, 29 images, 30 textures, 14 skins, 2,345 joints, 0 animations. Full report: `refetch/per-model-log/roku-cabot-v2_verify.json`.
- **Gifdoozer GLB:** 25 meshes, 9,230 morph targets raw / **1,229 comparable**, 19 materials, 27 images, 32 textures, 4 skins, 391 joints, 0 animations. Full report: `refetch/per-model-log/roku-gifdoozer_verify.json`.

## Counts — source dumps (export-lane Blender 4.5.7, export-lane/roku-*-counts.json)

- **Cabot v2.0 source:** 96 objects, 73 meshes, **34 shape keys (non-basis), 0 muted**, 2,891 bones total (armatures incl. `rig` 633, `SK_Roku_v3_LOD0_Skeleton` 217, outfit skeletons 186 each), 57 images, 0 missing images, 873 unweighted verts.
- **Gifdoozer source:** 64 objects, 52 meshes, **1,229 shape keys (non-basis), 0 muted**, 719 bones total (`Roku` 600, braid armatures 44 each, front-hair 31), 80 images, 0 missing images, 1,627 unweighted verts.

## Morph-match verification (comparable total vs source shape keys)

- **Cabot v2.0: 34 == 34 — MATCH.** Export is morph-complete.
- **Gifdoozer: 1,229 == 1,229 — MATCH.** Export is morph-complete.
- Per-mesh detail: Cabot morphs live on `SK_Roku_v3_LOD0` (26) + `panttest3_LOD0` (8); everything else 0. Gifdoozer morphs live on `Roku Mesh.002` (1,143) + `Roku 9 Tear line` (54) + `Plane` (18) + small counts on accessories.

## Face keys (separated, from the source dumps)

- **Cabot v2.0: 8 face keys**, all on `SK_Roku_v3_LOD0`: `S_smile`, `S_cheeksfull`, `S_ulipup`, `S_dlipdown`, `S_lipcute`, `S_lipbite`, `S_lipsuck`, `S_cheeksuck`.
- **Gifdoozer: 204 face-ish keys**, full FACS set on `Roku 9 Tear line` — brow down/inner-up/outer-up, blink, eye-look (up/down/in/out), squint, eyelid open/close, cheek squint, nose sneer, plus FACSDetails HD2 variants.

## Contents (from the GLB reads + source dumps)

- **Cabot v2.0 GLB meshes are outfit pieces:** `BIKINI1_LOD0`, `bunnybra_v2_LOD0`, `bunnycorset_v3_LOD0`, `bunnyears_LOD0`, `bunnyskull_LOD0`, `bunnyUPPER_LOD0`, `sk_sailorskirt_v7_LOD0`, `sk_sailortop_v1_LOD0`, `sk_sailortopUPGRADE_LOD0`, `sk_shibari_v2_LOD0`, `panttest3_LOD0`, `SK_Roku_v3_LOD0` (body, 75,980 verts), `roku_tongue_LOD0.001`, shoulders. No bare-base body mesh is identifiable as a separate bare base — measurements record NO bare base.
- **Gifdoozer GLB meshes:** `Roku Mesh.002` (body, 37,019 verts, 1,143 keys — Genesis 9 base), `Roku 9 Tear line`, `Genesis9.003`, hair/braids (`H_BRAID1`, back hair), accessories (choker, earrings). No bare base (measurements).

## Bare-base verdict

- **NO BARE BASE — both files** (measurements Batch C, from the source blends). No bare-base body mesh in either export.

## What's missing

- Nothing countable is missing — both exports are verified morph-complete against their sources.
- Still owed: **Jay's call on the ND hold** before ANY landing of GLB or sources. Cabot whole-blend file is not on disk (repo pieces only) — reassembly from the repo pieces + SHA check if a whole file is ever needed.

## Repo status

- **NOT LANDED — ND HOLD.** Cabot source pieces are in the repo (`binaries-pieces/roku-cabot-v2/`); gifdoozer blend is NOT in the repo; NO GLB is landed. Nothing here is staged for landing. Do not stage or land until Jay says so.
