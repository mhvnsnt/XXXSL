# Honoka — per-model log (COVERAGE-109 lane)

- **Status:** FILE IN HAND — not counted yet (RAM gate). Documented by the COVERAGE-109 lane.
- **Team:** Dead or Alive Squad (rostered, approved #83).
- **Measured:** NOT MEASURED (no file in hand at measurement time; file landed Dec 9).

## Source

- **Maker:** SmutBase · Mustard — "[Dead or Alive] Honoka"
- **Project:** https://smutba.se/project/fdf4b5e6-f1bf-4967-97ab-41a56a0d182b/
- **File:** `smutbase-fetch/fetch-a/honoka/Honoka_model.blend`
- **Size:** 242,308,836 B
- **SHA-256:** `f0e635c18d8a2bf76c1539c74bb212c8f23b46698b87eb751a5e98914651d57e` — fetch lane status DOWNLOADED_VERIFIED (lane-b-report.json, Dec 9 ~22:14–23:05 UTC); re-hashed by this lane, MATCH.
- **Header:** `BLENDER-v282`, uncompressed — a plain Blender 2.82-era file.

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
