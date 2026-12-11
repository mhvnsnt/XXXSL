# Christie — per-model log (COVERAGE-109 lane)

- **Status:** FILE IN HAND — not counted yet (RAM gate). Documented by the COVERAGE-109 lane.
- **Team:** Dead or Alive Squad (rostered, approved #86).
- **Measured:** NOT MEASURED. (At measurement time the download was a 26% partial, 114,487,296 B of ~437.78 MB — superseded. The complete file landed Dec 9.)

## Source

- **Maker:** SmutBase · Mustard — "[Dead or Alive] Christie"
- **Project:** https://smutba.se/project/6a9279bd-449b-484e-9c95-9ee7e1714dd0/
- **File:** `smutbase-fetch/fetch-c/christie/christie_v1.zip`
- **Size:** 459,046,251 B
- **SHA-256:** `95c0c766ae6e6a742791b77424f2741c7e42d8a4d5b9b12202f097dd32d4cd75` — fetch lane status DOWNLOADED_VERIFIED (fetch-c/christie-report.json, Dec 9 18:07–18:19 UTC, expected SHA match); re-hashed by this lane, MATCH.

## Contents (zip listing — no extraction to disk)

- **1 file.** `christie_v1.blend`, 1,005,286,188 B uncompressed, header `BLENDER-v281` (uncompressed). No separate textures archive — textures are presumably packed in the blend, UNPROVEN until the file is opened.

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
