# XXXSL fit pipeline + cloth pull — landing pack (2026-12-16 12:27 CST)

Prepared because the two proofs shown at 12:18 and 12:22 CST are staged
locally only. Both subagent reports say "no repo push" / "Parent lands…".
User order 12:09 CST (message 5c65baac-be98-4b09-a512-0a0441e093d0):
"That needs to be logged and documented in a repo and done for every
piece every entire piece, every model, everything we do."
Assistant replied "Logged" — AGENTS.md/MEMORY.md carry the permanent
clothing-fit law, but the code/registry/GLBs below are NOT yet verified
on XXXSL origin/main. Do not claim landed until verified there.
Disk at prep: 57G free of 150G (63%); staged dirs 4.3M + 6.2M.

## Land in ONE batched push (no per-file approve taps)

From `~/workspace/xxxsl-fit-pipeline/`:
- FIT_PIPELINE_REPORT.md
- fit_pipeline.py  sha256 55ecdbfab418a5d6123a4a01a8fd603fd87c18cb55494bc84348ba2ca792eec3
- run_fits.py  sha256 c77b77eb9efa694c674b7a9254379b0ddd5ccb574a5e595f27d972858315c321
- creator_fit_registry.json  sha256 5827d06b957d7beb8dd07e9f98766909c9e8941b3cb8350bd8a2a8fc3b0bda64
- models/dani_knee_high_socks_fitted.glb  d4f2784ed628abd8f68c44a8413e79cf3d3d480fff12be8a37903275048e51d8
- models/eirie_knee_high_socks_fitted.glb  08f4481ee3948acf5bc83509df6cfd1f1dbc5984df9b8d6558a4c20fd35aa0e0
- models/eirie_thigh_high_stockings_fitted.glb  c0b831954c4a948bdba149cd7a917a0adbc323dfaa74e628eff90da9765463d5
- models/lilith_knee_high_socks_fitted.glb  86eb966ab134fa683bc3155955a11b2791f9c7528e50911e6409e8f2179d4d82
- models/*.cfg.json and models/*_fitted.fit.json (8 small files)
- captures/ (6 PNG) + videos/fit-pipeline-lineup.mp4  403594f1eafa9ee431887846da09e8e9f8fe6f39ba6eee902cf72c092f2e8486
- shoot_lineup.gd (proof script)

From `~/workspace/xxxsl-top-cloth-pull/`:
- TOP_CLOTH_PULL_REPORT.md
- league/systems/cloth_pull.gd  sha256 2d24a9cb06172bc16846c0d61d4e66c3fd0d081cff9a83314b468d6b44cde240
- captures/ (11 PNG) + videos/eirie-top-cloth-pull.mp4  54a9f2822dd4052deb9537de095d9e730d4b63ed0d94936672c15f1a4e8ba2ee
- shoot_cloth.gd (proof script)

## Do NOT land as duplicates
- Symlinked models (dani_anim, eirie_live_baked, lilith_anim,
  eirie_2k26_thea_fitted_glitch_sexy) — already live elsewhere.
- Copied league/ trees in both staging dirs are proof scaffolding.
  The ONLY real spawn_wiring change is one line in the cloth-pull copy:
  `if false:` (SDF skipped) -> `if true:` (SDF ON, user order Dec 16).
  Apply that one line to the game tree's spawn_wiring.gd; do not
  overwrite the whole file from staging without diffing origin/main.

## Wiring still owed after landing (from the reports, not hidden)
1. Creator slot equip wired in hub/match/creator (proof equips via
   spawn remap_gear only).
2. Body-hide at equip recorded in registry, not yet wired.
3. Torso garment specs (tops/bottoms) not yet run through fitter.
4. Cloth pull wired into creator/attire variants; hub/match re-check.
5. Known defect: at rest the glitch top cups sit largely inside/behind
   the breast (barely visible idle front) — needs body-hide swap or
   larger fitted cup clearance. Pull deform itself works.
6. Gates: fit lineup idle_viol=8/walk_viol=24 per girl (settle/toe-off);
   cloth idle_viol 8-88 under SDF load, walk_viol=0. Named, not hidden.
7. Per-girl fitter rows for full roster as girls are wired in.

## After landing
Verify on origin/main, post to AGENT_COMMS.md, then sweep verified
local staging copies off disk per the 2-minute disk law. Never delete
before origin verification.
