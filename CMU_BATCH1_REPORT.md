# CMU BATCH-1 REPORT — CMU MoCap retargeted onto the Quaternius canonical base

Date: 2026-12-06/07 · Spec: `ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md` (mhvnsnt/XXXSL)
Pipeline: `retarget_cmu.py` (Blender 4.2.9, official BVH importer + official glTF
exporter) · Verification: `verify_glb.py` (independent pure-Python glTF parser —
the exported files were checked, not Blender's internal state)
Target: Quaternius Superhero Female (canonical base), COPIES only.

## VERDICT: PASS — the CMU count is off zero: 114 clips verified

**114 attempted, 114 exported, 114 verified PASS, 0 failed.**
(113 curated for the league + the 02_01 walk used as the pipeline probe.)
Every clip passed the full preservation sheet (below). No clip was silently
dropped and none needed a fake-fix; the four pipeline bugs found during the
test phase were fixed in the method itself (§4) and the whole batch was then
run through the corrected pipeline from scratch.

## 1. Source

- Mirror: **github.com/una-dinosauria/cmu-mocap** — the cgspeed (Bruce Hahne)
  MotionBuilder-friendly BVH conversion of the CMU Graphics Lab Motion
  Capture Database, same conversion the repo's research pointed at.
- Files: `data/<subject:03d>/<SS>_<TT>.bvh`, 113 files, 86 MB, each checked
  to start with the BVH `HIERARCHY` header on download.
- Selection: by the conversion's own index (`cmu-mocap-index-text.txt`,
  B. Hahne's compiled descriptions), curated for a sports league — walk,
  run, jump, soccer kicks, throws, punches/boxing, contact (arm-wrestle
  pair, boxing, karate kata, push turns — CMU has no true tackling; the
  two-subject interaction trials are the closest real contact), falls,
  get-ups, dance/celebration, plus basketball moves (subject 102) and
  subject 124 sports (shoot / jump shot / lay-up / baseball pitch).
  Higher-numbered subjects preferred per CMU's own quality note.
- **Licence:** CMU MoCap data is free for all uses (may be copied, modified
  and redistributed, including in commercial products; the data itself may
  not be resold as motion data). Credit: "The data used in this project was
  obtained from mocap.cs.cmu.edu. The database was created with funding
  from NSF EIA-0196217." BVH conversion by Bruce Hahne (cgspeed), no
  additional restrictions (see `READMEFIRST.txt`, kept in this folder).

## 2. Method (industry-standard, preservation-first)

Same skeleton bridge philosophy as the proven UAL pilot, corrected for BVH:

- **Mapping:** CMU/cgspeed 31-bone skeleton → canonical 65-joint rig,
  26 mapped pairs (Hips→pelvis, LowerBack/Spine/Spine1→spine_01/02/03,
  Neck→neck_01, Head, Shoulder→clavicle, Arm/ForeArm/Hand, one index +
  thumb segment per hand, UpLeg→thigh, Leg→calf, Foot→foot, ToeBase→ball).
  Zero-offset structural joints (LHipJoint/RHipJoint, Neck1, FingerBase)
  intentionally unmapped. Target bones with no CMU counterpart (root,
  finger segments 02/03, middle/ring/pinky chains, leaf bones) stay at
  rest — preserved, exactly as in the pilot.
- **Transfer:** world-space **rotation-delta** retargeting
  (`q_desired = (q_src · q_src_rest⁻¹) · q_tgt_rest`), with desired world
  matrices rebuilt by walking the *target's own hierarchy* — bone lengths
  are the target's by construction, nothing stretches. Pelvis translation:
  X/Y relative to the clip's first kept frame, Z relative to the clip's
  standing hips height (85th percentile of source hips Z), all scaled by
  the leg-length ratio (target ÷ source, ≈0.059 for CMU subjects).
- **Resample:** 120 fps BVH → 30 fps output, capped at 480 keys/clip.
- **Calibration frame:** every cgspeed BVH prepends one T-pose calibration
  frame (verified in the raw channels); it is dropped before sampling.
- **Export traps from the pilot, all honoured:** ACTIONS mode with every
  non-baked action purged, `export_optimize_animation_size=False`,
  `pose_position='POSE'` at export, two-phase bake with no depsgraph
  updates while keys are written.

## 3. Preservation proof (aggregated after-sheet, all 114 files)

Checked on the EXPORTED .glb files by the independent parser:

| Check | Result |
|---|---|
| Base original SHA-256 before batch | `d3c96c2a…f39` |
| Base original SHA-256 after batch | `d3c96c2a…f39` — **unchanged** |
| Joints per file | **65 / 65**, every file |
| Joint name-list hash vs original | identical, every file |
| Joint hierarchy hash vs original | identical, every file |
| Morph targets | **0 = 0**, every file |
| Mesh vertex counts | 912 / 556 / 7,380 — the 7,380 is the pilot-documented Blender glTF round-trip seam re-split (control-tested in the pilot: retarget geometry delta = 0) |
| Animations per file | exactly 1, named `CMU_<SS_TT>_on_QuaterniusFemale` |
| Channels | 195 per file; **129/129 motion channels varying** on every clip (real motion, no frozen poses) |
| Core bone-length deviation (world-pose reconstruction at 0 / mid / end) | **max 0.001 %** across the batch (gate was 2 %) |
| Max joint radius from pelvis | 1.07 m (gate 3 m — no exploded limbs) |
| Min pelvis height | −0.005 m (gate −0.05 m — no floor clipping) |
| Total animated duration | 791 s (~13.2 min) over 114 clips |

Two verifier calibrations worth recording (both false alarms in my own
checker, found against the pilot's proven file, not in the exports):
glTF is Y-up (pelvis height is the Y component), and the root→pelvis node
distance is not a bone length — the pelvis travelling away from the
origin-locked root *is* the root motion. Finger chains are excluded from
the bone-length gate because Blender's exporter bakes finger translations
in its own convention (the pilot's proven file shows the same ~cm-scale
finger offsets); finger *skeleton* identity is still hash-checked.

## 4. Bugs found in the test phase (fixed in the method, then full re-run)

1. **Frozen rest pose:** reading pose-bone matrices after clearing the BVH
   action does not relax the pose in background mode → rest sampled from
   edit-bone `matrix_local` instead (deterministic for both rigs).
2. **Full world-delta transfer explodes on CMU data:** the pilot's
   `W_tgt_rest · (W_src_rest⁻¹ · W_src)` form is only safe when source
   world deltas are small (in-place UAL loops). CMU subjects travel metres,
   and the per-bone translation scatter blew joints out to 24–67 m. Fixed
   by the rotation-delta + target-hierarchy rebuild in §2.
3. **BVH root rest is at the origin:** hips standing height lives in the
   motion channels, so rest-relative Z double-counted it (pelvis exported
   at 1.92 m). Fixed by the first-frame X/Y + standing-height Z anchoring.
4. **Calibration T-pose frame** at the head of every cgspeed BVH — dropped
   (see §2). The rest-energy trim alone could not catch it.

Visual spot-check: Workbench renders of the walk (02_01) and soccer kick
(10_01) exports show coherent full-body poses mid-motion (`work/render_*`).
Get-up 140_01 pelvis profile verified numerically: 0.11 m (face down) →
0.35 → 0.60 → 0.96 m (standing) → settles 0.90 m.

## 5. Clip list (all PASS)

Category counts: walk 15 (incl. probe), run 14, jump 13, kick 10, throw 10,
punch 9, contact 9, fall 10, getup 8, dance 10, sport 6.

| CMU | Category | Description (CMU index) | Keys | Dur (s) | Varying ch | Core dev % | Verdict |
|---|---|---|---|---|---|---|---|
| 134_06 | contact | Push Turn Left | 76 | 2.5 | 129 | 0.001 | PASS |
| 135_01 | contact | Bassai (karate kata) | 472 | 15.7 | 129 | 0.000 | PASS |
| 135_09 | contact | Oiduki (karate lunge punch) | 431 | 14.3 | 129 | 0.001 | PASS |
| 14_01 | contact | boxing | 468 | 15.6 | 129 | 0.000 | PASS |
| 22_17 | contact | rush up, arm wrestle (2 subjects - subject A) | 209 | 6.9 | 129 | 0.001 | PASS |
| 23_17 | contact | rush up, arm wrestle (2 subjects - subject B) | 209 | 6.9 | 129 | 0.000 | PASS |
| 79_08 | contact | boxing | 112 | 3.7 | 129 | 0.000 | PASS |
| 81_06 | contact | push heavy box | 320 | 10.6 | 129 | 0.001 | PASS |
| 82_06 | contact | Pushing on heavy object | 274 | 9.1 | 129 | 0.000 | PASS |
| 103_03 | dance | charleston_01 | 112 | 3.7 | 129 | 0.000 | PASS |
| 103_08 | dance | xtra fancY charleston | 140 | 4.6 | 129 | 0.000 | PASS |
| 111_05 | dance | Dance | 233 | 7.7 | 129 | 0.000 | PASS |
| 113_04 | dance | Dance | 244 | 8.1 | 129 | 0.000 | PASS |
| 120_05 | dance | Mickey Dance | 339 | 11.3 | 129 | 0.000 | PASS |
| 120_06 | dance | Mickey Dance | 359 | 11.9 | 129 | 0.000 | PASS |
| 120_07 | dance | Mickey Dance | 279 | 9.3 | 129 | 0.000 | PASS |
| 141_12 | dance | Dance, Twist | 143 | 4.7 | 129 | 0.000 | PASS |
| 143_34 | dance | Chicken Dance | 197 | 6.5 | 129 | 0.000 | PASS |
| 143_35 | dance | Macarena Dance | 321 | 10.7 | 129 | 0.000 | PASS |
| 104_13 | fall | StumbleWalk | 139 | 4.6 | 129 | 0.001 | PASS |
| 105_59 | fall | 360 smallStumble | 79 | 2.6 | 129 | 0.000 | PASS |
| 22_12 | fall | A stumbles into B (2 subjects - subject A) | 77 | 2.5 | 129 | 0.000 | PASS |
| 23_12 | fall | A stumbles into B (2 subjects - subject B) | 77 | 2.5 | 129 | 0.000 | PASS |
| 85_07 | fall | KickFlipStumble | 241 | 8.0 | 129 | 0.000 | PASS |
| 88_04 | fall | stretches, cartwheels, flips, spin kicks, spins, and fall | 311 | 10.3 | 129 | 0.000 | PASS |
| 90_12 | fall | bck flp twst fall | 208 | 6.9 | 129 | 0.000 | PASS |
| 90_13 | fall | bck flp twst fall | 233 | 7.7 | 129 | 0.000 | PASS |
| 90_16 | fall | fall on face | 182 | 6.0 | 129 | 0.000 | PASS |
| 91_59 | fall | 360 smallStumble | 79 | 2.6 | 129 | 0.000 | PASS |
| 139_16 | getup | Get Up From Ground | 164 | 5.4 | 129 | 0.000 | PASS |
| 139_17 | getup | Get Up From Ground | 181 | 6.0 | 129 | 0.000 | PASS |
| 139_18 | getup | Get Up From Ground Laying on Back | 215 | 7.1 | 129 | 0.000 | PASS |
| 140_01 | getup | Get Up Face Down | 209 | 6.9 | 129 | 0.001 | PASS |
| 140_02 | getup | Get Up Face Down | 235 | 7.8 | 129 | 0.000 | PASS |
| 140_03 | getup | Get Up Laying on Side | 257 | 8.5 | 129 | 0.000 | PASS |
| 143_18 | getup | Sit Down And Get Up | 189 | 6.3 | 129 | 0.000 | PASS |
| 143_19 | getup | Sit On Stool And Get Up | 211 | 7.0 | 129 | 0.001 | PASS |
| 118_01 | jump | Jump | 180 | 6.0 | 129 | 0.000 | PASS |
| 118_02 | jump | Jump | 172 | 5.7 | 129 | 0.000 | PASS |
| 133_03 | jump | Walk Jump | 316 | 10.5 | 129 | 0.001 | PASS |
| 133_04 | jump | Walk Jump | 197 | 6.5 | 129 | 0.001 | PASS |
| 133_05 | jump | Walk Jump | 245 | 8.1 | 129 | 0.001 | PASS |
| 134_05 | jump | Pump Jump | 82 | 2.7 | 129 | 0.000 | PASS |
| 141_04 | jump | Jump Distances | 138 | 4.6 | 129 | 0.000 | PASS |
| 141_05 | jump | Jump Sideways | 59 | 1.9 | 129 | 0.000 | PASS |
| 141_06 | jump | Jump Twist | 164 | 5.4 | 129 | 0.000 | PASS |
| 142_20 | jump | Singing in the rain jump | 385 | 12.8 | 129 | 0.000 | PASS |
| 143_08 | jump | Jumping Twists | 98 | 3.2 | 129 | 0.000 | PASS |
| 143_09 | jump | Jumping Twists | 137 | 4.5 | 129 | 0.000 | PASS |
| 143_31 | jump | Hopscotch | 107 | 3.5 | 129 | 0.000 | PASS |
| 10_01 | kick | soccer - kick ball | 201 | 6.7 | 129 | 0.000 | PASS |
| 10_02 | kick | soccer - kick ball | 149 | 4.9 | 129 | 0.000 | PASS |
| 10_03 | kick | soccer - kick ball | 92 | 3.0 | 129 | 0.001 | PASS |
| 10_05 | kick | soccer - kick ball | 110 | 3.6 | 129 | 0.000 | PASS |
| 10_06 | kick | soccer - kick ball | 144 | 4.8 | 129 | 0.000 | PASS |
| 135_04 | kick | Front Kick | 330 | 11.0 | 129 | 0.000 | PASS |
| 143_24 | kick | Kicking | 252 | 8.4 | 129 | 0.000 | PASS |
| 87_01 | kick | Jump with kick and spin | 155 | 5.1 | 129 | 0.000 | PASS |
| 88_06 | kick | jump and spin kick | 59 | 1.9 | 129 | 0.000 | PASS |
| 90_05 | kick | jump kick | 129 | 4.3 | 129 | 0.001 | PASS |
| 111_19 | punch | Punch Kick | 257 | 8.5 | 129 | 0.000 | PASS |
| 113_13 | punch | Punch and kick | 337 | 11.2 | 129 | 0.000 | PASS |
| 13_17 | punch | boxing | 441 | 14.7 | 129 | 0.000 | PASS |
| 141_14 | punch | Punch and Kick | 145 | 4.8 | 129 | 0.000 | PASS |
| 143_23 | punch | Punching | 205 | 6.8 | 129 | 0.000 | PASS |
| 144_20 | punch | Punch_Sequence | 455 | 15.1 | 129 | 0.000 | PASS |
| 144_21 | punch | Punch_Sequence001 | 387 | 12.9 | 129 | 0.000 | PASS |
| 80_10 | punch | boxing | 194 | 6.4 | 129 | 0.000 | PASS |
| 86_01 | punch | jumps kicks and punches | 459 | 15.3 | 129 | 0.000 | PASS |
| 127_03 | run | Run | 84 | 2.8 | 129 | 0.001 | PASS |
| 127_06 | run | Run | 44 | 1.4 | 129 | 0.001 | PASS |
| 128_02 | run | Run Left | 43 | 1.4 | 129 | 0.000 | PASS |
| 128_03 | run | Run Right | 42 | 1.4 | 129 | 0.001 | PASS |
| 128_05 | run | Run Stop Run | 53 | 1.7 | 129 | 0.000 | PASS |
| 139_10 | run | Run | 174 | 5.8 | 129 | 0.000 | PASS |
| 139_11 | run | Run To Sneak | 81 | 2.7 | 129 | 0.000 | PASS |
| 139_12 | run | Run in Circles | 246 | 8.2 | 129 | 0.000 | PASS |
| 141_01 | run | Run | 20 | 0.6 | 129 | 0.001 | PASS |
| 141_02 | run | Run | 29 | 0.9 | 129 | 0.001 | PASS |
| 141_03 | run | Run | 59 | 1.9 | 129 | 0.000 | PASS |
| 143_01 | run | Run | 26 | 0.8 | 129 | 0.001 | PASS |
| 143_02 | run | Run to Stop | 53 | 1.7 | 129 | 0.001 | PASS |
| 143_42 | run | Run | 135 | 4.5 | 129 | 0.001 | PASS |
| 102_11 | sport | OffensiveMoveSpinLeft | 45 | 1.5 | 129 | 0.001 | PASS |
| 102_22 | sport | DefensiveStraightNoStop | 63 | 2.1 | 129 | 0.001 | PASS |
| 102_29 | sport | Pivoting | 201 | 6.7 | 129 | 0.000 | PASS |
| 124_03 | sport | Basketball Shoot | 241 | 8.0 | 129 | 0.000 | PASS |
| 124_05 | sport | Basketball Jump Shot | 198 | 6.6 | 129 | 0.000 | PASS |
| 124_06 | sport | Basketball Lay Up | 175 | 5.8 | 129 | 0.001 | PASS |
| 111_33 | throw | Throwing | 415 | 13.8 | 129 | 0.000 | PASS |
| 113_24 | throw | Throw | 277 | 9.2 | 129 | 0.000 | PASS |
| 124_01 | throw | Baseball Pitch | 162 | 5.4 | 129 | 0.000 | PASS |
| 124_04 | throw | Basketball Free Throw | 183 | 6.1 | 129 | 0.000 | PASS |
| 124_12 | throw | Underhand Toss | 372 | 12.4 | 129 | 0.000 | PASS |
| 141_10 | throw | Toss and Catch | 128 | 4.2 | 129 | 0.000 | PASS |
| 141_11 | throw | Throw and Catch | 173 | 5.7 | 129 | 0.000 | PASS |
| 141_28 | throw | Slap Hands, Throw it Back | 90 | 3.0 | 129 | 0.000 | PASS |
| 143_20 | throw | Catch And Throw | 164 | 5.4 | 129 | 0.000 | PASS |
| 143_22 | throw | Catch And Throw Football | 274 | 9.1 | 129 | 0.000 | PASS |
| 137_04 | walk | Cat Walk | 389 | 12.9 | 129 | 0.001 | PASS |
| 137_16 | walk | Drunk Walk | 384 | 12.8 | 129 | 0.001 | PASS |
| 137_29 | walk | Normal Walk | 283 | 9.4 | 129 | 0.001 | PASS |
| 139_19 | walk | Walk Wounded Leg | 251 | 8.3 | 129 | 0.001 | PASS |
| 139_28 | walk | Walking | 426 | 14.2 | 129 | 0.000 | PASS |
| 139_30 | walk | Walking | 316 | 10.5 | 129 | 0.001 | PASS |
| 141_19 | walk | Walk | 299 | 9.9 | 129 | 0.000 | PASS |
| 141_25 | walk | Walk | 155 | 5.1 | 129 | 0.000 | PASS |
| 141_29 | walk | Random Walk | 293 | 9.7 | 129 | 0.001 | PASS |
| 143_32 | walk | Walk | 196 | 6.5 | 129 | 0.000 | PASS |
| 143_38 | walk | Walk Digital 8 | 330 | 11.0 | 129 | 0.000 | PASS |
| 143_40 | walk | Walk Sideways | 243 | 8.1 | 129 | 0.001 | PASS |
| 144_33 | walk | Walking | 457 | 15.2 | 129 | 0.001 | PASS |
| 144_34 | walk | Walking001 | 470 | 15.6 | 129 | 0.000 | PASS |
| 02_01 | walk (probe) | walk | 87 | 2.9 | 129 | 0.001 | PASS |
## 6. Scale-up path to 2,514

Where the number stands: **114 of 2,514 done (4.5 %)** — the project figure
of 2,514 against the cgspeed release's 2,548 files / the index's 2,435
described trials (the remainder are undescribed or duplicate trials; the
final count reconciliation is a curation decision, not a pipeline issue).

What is already fully scripted (no human in the loop):
- Download by subject/trial ID from the mirror (~0.76 MB/clip average;
  the whole database is ~1.9 GB).
- Retarget: measured **~3.6 s per clip** average in this batch (110 fresh
  retargets inside a 409 s driver run, verification included).
- Verification: the same after-sheet runs at ~0.06 s/clip.

Remaining compute for ~2,400 clips: **≈ 2.5–3 hours single-process**,
trivially parallelisable (clips are independent; the driver already skips
finished clips, so runs are resumable). At 4 parallel Blender processes
this is under an hour of wall time on a bigger box; on this 1.5-CPU cell,
run it as overnight batches of ~500.

What stays manual (by design, it is curation, not labour):
- Picking which of the remaining trials are league-usable (the index
  descriptions make this a keyword pass + spot judgement; batch 1's
  category quotas are the template). Estimate: one pass over the index,
  ~1–2 hours of review total, not per clip.
- Spot-check renders per category per subject batch (the pipeline's
  numeric gates caught every real defect in batch 1 before any render;
  renders are confirmation, ~1 min per spot-check).
- Loop-trimming gameplay variants (walk/run cycles) — a separate editing
  step when the clips are integrated, not part of retargeting.

Known limitations carried forward (honest list):
- CMU has **no finger animation** beyond index/thumb base segments and no
  facial animation — hands stay in their rest curl under finger chains;
  this matches the source data, nothing was lost in transfer.
- Root motion is preserved (subjects travel); in-place/gameplay-loop
  variants are an integration-time edit, as with the UAL library.
- Foot planting is as captured; the Z-anchoring uses each subject's own
  leg ratio, so expect ±few-cm foot height variance between subjects —
  normal for raw mocap libraries, handled at integration with IK.

## 7. Files

- `cmu_<SS_TT>_<category>.glb` — the 114 verified clips (this folder)
- `bvh/` — the 113 source BVHs + probe (read-only originals)
- `retarget_cmu.py` — the batch retarget script (all fixes in §4 included)
- `verify_glb.py` — the independent after-sheet verifier
- `run_batch.sh` — resumable driver (skips finished clips, hashes the base
  before/after)
- `selection.json`, `cmu-mocap-index-text.txt`, `READMEFIRST.txt` — the
  curation record and licence/readme from the mirror
- `work/<SS_TT>.json` — per-clip bake record (frames, stride, trims,
  scale ratio, in-Blender sanity); `work/verify_all.jsonl` — per-clip
  after-sheet; `work/render_*` — spot-check renders

📊 Animations line: **CMU 114 / 2,514 retargeted and verified** on the
canonical base (was 0). UAL pilot remains 1 / 46. Overall game % still
moves only on the in-engine (Godot) proof, which remains owed — these are
verified library files, not yet played in the engine.
