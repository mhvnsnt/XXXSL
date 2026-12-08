# CMU BATCH-2 REPORT — scale-up run (IN PROGRESS)

Date: 2026-12-08 · Spec: `ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md` ·
Pipeline: batch 1's `retarget_cmu.py` unchanged (Blender 4.2.9, official
BVH importer + glTF exporter, ACTIONS mode) · Verification:
`verify_glb.py` (independent pure-Python glTF parser) · Target:
Quaternius Superhero Female canonical base, copies only — base file
SHA-256 checked before/after, unchanged
(`d3c96c2af4423580cf8ebf07595a60f816c92280743a785e101acdfb943ebf39`).

Boss approval for processing the mirror content was given 2026-12-08
09:27 ("Approve processing the CMU mirror files") after the previous
run stopped at that gate.

## Source — the real count

- Mirror: **github.com/una-dinosauria/cmu-mocap** (cgspeed conversion),
  fetched as the codeload zip of `master` (1,157,149,223 B) after a
  runtime restart killed the first `git clone` attempt mid-download;
  the partial clone was discarded, nothing from it was used.
- **The mirror holds 2,548 BVH files** (`data/<subject>/<SS>_<TT>.bvh`).
  That is the real denominator. The project's older "2,514" figure is
  the official zip's .amc count and the index describes 2,435 trials;
  this run reports against the mirror's actual 2,548 files and does
  not pad.
- Batch 2 = 2,548 − 114 (batch 1) = **2,434 clips**, categorized from
  the CMU index with keyword rules validated against batch 1's own
  assignments (111/113 agreement; the 2 misses are batch 1's own
  boxing split between contact/punch). Category counts for batch 2:
  misc 1,176 · walk 635 · jump 182 · sport 156 · run 98 · dance 95 ·
  getup 25 · punch 18 · kick 16 · contact 14 · throw 14 · fall 5.
  113 mirror BVHs have no index description (categorized misc).
  Selection record: `animations/cmu-batch2/selection2.json`.

## Tally at this report (run still going)

- Attempted so far: 135 · **exported + verified PASS: 133** ·
  failed: 1 · in flight: 1.
- Failure: `01_05` (playground climb-under) — the driver's own sanity
  gate rejects it: pelvis below floor, min z −0.345 m. Recorded, not
  fake-fixed; the proven gates were not loosened for the scale-up.
- Landed on main so far: **133 batch-2 clips** (groups 1–3, commits
  `d0ca0b5`, `9825780`, plus the group-3 commit carrying this report),
  each with a SHA-256 row in `animations/cmu-batch2/manifest.json`.
- **Combined verified total on main: 114 (batch 1) + 133 (batch 2) =
  247 of 2,548 (9.7%).** GAME_STATUS_AND_PHASES.md Animations row
  updated to match; its % stays 30% — in-engine playback proof at
  scale is still owed and file counts alone do not move it.
- Remaining: ~2,300 clips. The driver is **still running** on this
  machine (log: `~/workspace/xxxsl-recovery/cmu-batch2/run_batch2.log`)
  at a contention-dependent rate (~2–6 clips/min observed with other
  lanes active on the box).

## How to continue (mechanical, resumable)

1. Driver (already running; if it ever dies, relaunch — it skips any
   clip whose `work/<SS_TT>.json` says `exported`):
   `cd ~/workspace/xxxsl-recovery/cmu-batch2 && python3 run_batch2.py`
2. Land a group (verifies every new output, copies PASS files only,
   rewrites the manifest):
   `python3 ~/workspace/xxxsl-recovery/cmu-batch2/land_group.py`
   then in the dedicated worktree `~/workspace/xxxsl-git-b2`:
   `git add animations/cmu-batch2 && git commit`, `git fetch origin`,
   `git rebase origin/main`, `git push origin HEAD:main`.
   (The worktree exists so the main clone's other-lane dirt is never
   staged. Never force-push.)
3. When the driver prints `DRIVER DONE`, land the final group,
   re-check the base hash, and update the counts in
   GAME_STATUS_AND_PHASES.md and this report.

## Honest limitations (carried from batch 1)

- CMU has no finger animation beyond index/thumb base segments and no
  facial animation — preserved as-is from the source.
- Root motion is preserved (subjects travel); in-place/gameplay-loop
  variants are an integration-time edit.
- Gate failures like `01_05` (deep floor work, climbs under
  equipment) are expected in the uncurated tail; each is recorded
  with its reason in `work/<SS_TT>.json`.
