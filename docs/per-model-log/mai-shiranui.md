# Mai Shiranui — per-model log (COVERAGE-109 lane)

- **Status:** FILE IN HAND — not counted yet (RAM gate). Documented by the COVERAGE-109 lane.
- **Team:** Fighting-Game Squad (rostered, approved #97). 2 formats, 1 girl — this log covers the SmutBase Blender build; the DOA5 ped (GTA5-Mods) is a separate file, not in hand.
- **Measured:** NOT MEASURED (no file in hand at measurement time; files landed Dec 9).

## Source

- **Maker:** SmutBase — "Mai Shiranui (SF6)"
- **Project:** https://smutba.se/project/927d7110-c101-46e3-baf0-f37ca655ab66/
- **Model file:** `smutbase-fetch/fetch-b/mai-shiranui/Mai-Shiranui-Blender_model.7z`
  - **Size:** 141,542,662 B
  - **SHA-256:** `41b0923a631847810cfee36a1128a12dbcb309a1742bc2eacd09a6d12d3ba697` — fetch lane status DOWNLOADED_VERIFIED (lane-b-report.json, Dec 9 ~22:14–23:01 UTC); re-hashed by this lane, MATCH.
- **Textures file:** `smutbase-fetch/fetch-b/mai-shiranui/Mai-Shiranui-Blender_textures.7z`
  - **Size:** 440,915,714 B
  - **SHA-256:** `7286fd5a8160441a1dcdc367f33f928685374add535f1de0493f8c20203c9951` — DOWNLOADED_VERIFIED; re-hashed by this lane, MATCH.

## Contents (archive listings — no extraction to disk)

- **Model 7z: 1 file.** `Mai Shiranui.blend`, 174,756,695 B uncompressed. (Listed with py7zr 1.1.4, installed into `xxxsl-work/venv` for this listing only.) The blend header was not read — py7zr 1.1.4 has no in-memory read path and the archive was not extracted to disk.
- **Textures 7z: 100 files, 1,232,255,207 B uncompressed, all under `textures/`.** By extension: 46 jpg, 23 tga, 21 png, 8 tif, 1 exr (+1 entry with no extension). Notables: `mai face mask makeup.png`, `esf028_001_01_ClothA/B` sets (ALBD / NRRC / CMASK / DMGMASK), `DisplG3Fem_UVs_V 7_Body/Face/Limbs` (Genesis 3 Female base), `Arms_N.png`, `Legs_N.png`, `mai torso D.png` / `mai torso N.png`, `ballroom_4k.exr`.

## Counts

- **Not counted — guard refused.** `guard.sh` refused twice (free RAM 2,557 MB, then 1,775 MB; needs ≥ 4,500 MB; no Blender running). The blend sits inside an archive and was not extracted. No Blender read was attempted, never forced.
- Shape keys / morphs, face keys, rig (bones), materials, images: all unknown until the guard passes.
- No GLB exists. No verify_glb read possible (nothing to read).

## Bare-base verdict

- **NOT VERIFIED** — blend never opened. Bare base must be proven on open, never assumed. (The textures set includes body maps — `mai torso D/N`, `Arms_N`, `Legs_N` — which is consistent with a bare body existing, but that is NOT proof until the blend is opened.)

## What's missing

- Blender count dump (shape keys incl. face keys separated, bones, images, materials)
- Bare-base check + bright full-body stills
- LANE3 GLB export + morph-match verification
- Repo staging (split ≤ 50 MB, binaries-pieces path) + landing

## Repo status

- **NOT STAGED, NOT LANDED.** No split pieces, no manifest in `landing-staging/`.
