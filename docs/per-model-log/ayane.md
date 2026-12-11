# Ayane — per-model log (COVERAGE-109 lane)

- **Status:** FILE IN HAND — not counted yet (RAM gate). Documented by the COVERAGE-109 lane.
- **Team:** Dead or Alive Squad (rostered, approved #78).
- **Measured:** NOT MEASURED (no file in hand at measurement time; file landed Dec 9).

## Source

- **Maker:** SmutBase · Chrissy-Tee — "[Dead or Alive] Ayane", DOAVV Ayane Custom
- **Project:** https://smutba.se/project/3c403666-b57c-40a8-b85d-8792131fb2d4/
- **File:** `smutbase-fetch/fetch-a/ayane/Ayane_model.blend`
- **Size:** 458,368,316 B
- **SHA-256:** `e63019684a3dafa4c0c430f565519fbe6e321e3c32cf1ad22430fa7c30c2af99` — fetch lane status DOWNLOADED_VERIFIED (lane-b-report.json, Dec 9 ~22:14–23:05 UTC); re-hashed by this lane, MATCH.
- **Header:** zstd-compressed Blender file (magic `28 b5 2f fd`) — written by a newer Blender; needs Blender 4.x+ to open. Same compression as the Tifa and Kasumi blends.

## Contents

- Single `.blend` file. No separate textures archive in the fetch (jobs-a.json lists only the blend) — textures are presumably packed in the blend, UNPROVEN until the file is opened.
- Contents beyond that are unknown: the blend has never been opened on this machine.

## Counts

- **Not counted — guard refused.** `guard.sh` refused twice (free RAM 2,557 MB, then 1,775 MB; needs ≥ 4,500 MB; no Blender running). No Blender read was attempted, never forced.
- Shape keys / morphs, face keys, rig (bones), materials, images: all unknown until the guard passes.
- No GLB exists. No verify_glb read possible (nothing to read).

## Bare-base verdict

- **NOT VERIFIED** — file never opened. Bare base must be proven on open, never assumed.

## What's missing

- Blender count dump (shape keys incl. face keys separated, bones, images, materials)
- Bare-base check + bright full-body stills
- LANE3 GLB export + morph-match verification
- Repo staging (split ≤ 50 MB, binaries-pieces path) + landing

## Repo status

- **NOT STAGED, NOT LANDED.** No split pieces, no manifest in `landing-staging/`.
