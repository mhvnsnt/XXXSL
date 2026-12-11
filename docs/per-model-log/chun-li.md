# Chun-Li — per-model log (COVERAGE-109 lane)

- **Status:** FILE IN HAND — archive unopened (no RAR extractor) + not counted (RAM gate). Documented by the COVERAGE-109 lane.
- **Team:** Fighting-Game Squad (rostered, approved #94).
- **Measured:** NOT MEASURED (no file in hand at measurement time; file landed Dec 9).

## Source

- **Maker:** SmutBase · Lacoux3D — "Chun Li Thick" (Street Fighter)
- **Project:** https://smutba.se/project/934c23d1-2d8e-4246-8b93-893e88b6e5e0/
- **File:** `smutbase-fetch/fetch-b/chun-li/Chun-Li_model.rar`
- **Size:** 202,913,920 B
- **SHA-256:** `259f9fa246ce4ab3f731a7a825a11a86b59dd2482056c052096f713e60ebcea8` — fetch lane status DOWNLOADED_VERIFIED (lane-b-report.json, Dec 9 ~22:14–23:01 UTC); re-hashed by this lane, MATCH.

## Contents

- **NOT LISTABLE — no RAR extractor on this machine** (no unrar / 7z / unar / bsdtar; same blocker as MEASUREMENTS-ALL-MODELS.md §7 #3). The archive has not been opened and its contents must not be assumed.
- Do not confuse with the old `Chunli_Summer.rar` in `~/workspace/browser_downloads/` (Nov 3) — a different variant, not the rostered file. The verified fetch above is the rostered Chun-Li.

## Counts

- **Not counted — archive unopened + guard refused.** `guard.sh` refused twice (free RAM 2,557 MB, then 1,775 MB; needs ≥ 4,500 MB; no Blender running). No Blender read was attempted, never forced.
- Shape keys / morphs, face keys, rig (bones), materials, images: all unknown until the archive is extracted and the guard passes.
- No GLB exists. No verify_glb read possible (nothing to read).

## Bare-base verdict

- **NOT VERIFIED** — archive never opened. Bare base must be proven on open, never assumed.

## What's missing

- A RAR extractor (or a re-fetch in an openable format) to list / extract the archive
- Blender count dump (shape keys incl. face keys separated, bones, images, materials)
- Bare-base check + bright full-body stills
- LANE3 GLB export + morph-match verification
- Repo staging (split ≤ 50 MB, binaries-pieces path) + landing

## Repo status

- **NOT STAGED, NOT LANDED.** No split pieces, no manifest in `landing-staging/`.
