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

## FINAL TALLY — DRIVER DONE (2026-12-08, restarted run)

- Driver restarted 2026-12-08 ~20:19 CST after the earlier process
  died at 1,500/2,434; it ran to completion the same evening:
  **DRIVER DONE: 2,434/2,434 processed** — final run counts
  {skip: 1,565 (already exported), failed: 6, exported: 863}.
- **Batch-2 totals: 2,428 exported + independently verified PASS
  (`verify_glb.py`, 0 CHECK/ERROR), 6 failed.**
- The 6 failures are all the driver's own pelvis-below-floor sanity
  gate, recorded exactly, gates NOT loosened, nothing fake-fixed:
  `01_05` (min z −0.345 m), `79_77` (−0.156 m), `89_05` (−0.195 m),
  `104_01` (−0.146 m), `104_18` (−0.163 m), `138_54` (−0.120 m).
- **Combined verified total: 114 (batch 1) + 2,428 (batch 2) =
  2,542 of 2,548 (99.8%)**, each batch-2 clip with a SHA-256 row in
  `animations/cmu-batch2/manifest.json`.
- Landing state: all 2,428 batch-2 GLBs are committed in the
  dedicated worktree `~/workspace/xxxsl-git-b2` (final landing commit
  `4a435aa`, on top of `d6b0cdc` and `cb203a8`). Push to origin/main
  is owned by the landing agent; at last check `cb203a8` was not yet
  an ancestor of the local origin/main ref.
- Per-girl bake of the core clip set (UAL 45 + CMU walk/run core)
  onto Frieren and Katarin, with in-engine seek-sample playback
  proof per girl, is tracked in PER_GIRL_BAKE_REPORT.md.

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
