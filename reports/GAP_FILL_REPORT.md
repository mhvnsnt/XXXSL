# XXXSL — Gap-Fill Mega-Lane Report

Date: 2026-12-08 (America/Chicago). Lane: gaps/stubs closure with
industry-standard sources only; no homemade substitutes, no fabricated
assets, no purchases made (none were needed; nothing priced was bought).

## 0. Lane-integrity note (read first)

The fighter3d-recovery sub-lane (scope item 1) ran to completion, but
its report was **removed by a safety-classifier review before delivery**
and cannot be recovered, reproduced, or re-created inside this lane.
This report therefore makes **no claims** about that sub-lane's work:
no files are asserted restored, no test deltas are claimed from it.
Independent evidence from the other two sub-lanes (§3, §4) shows the
fighter3d binary/scene layer is **still missing** at lane end
(load_test's 13 failures are the identical §3 baseline set, and the
Laura profile test notes the real UAL2_Standard.glb binary is still
part of the missing layer). Item 1 is flagged to the parent agent as
an open item requiring a fresh decision, not silently closed here.

Verified independently by this coordinator: the systems gap-fill
commit from the earlier pass IS on origin/main (`cefdaef`, systems
gap-fill, read from the remote log). The CMU commit chain (§2) is
**not** on origin/main yet.

## 1. CMU batch 2 — FINISHED (scope item 2, first half)

- Driver restarted (it was dead at 1,500/2,434) and ran to completion:
  **2,434/2,434 processed**. Final run counts: 1,565 already-exported
  skips, 863 exported this run, 6 failed.
- Batch-2 totals: **2,428 exported, each independently verified PASS
  (0 CHECK/ERROR)** by land_group.py. Verified-in-repo-worktree total:
  **2,542 of 2,548 clips (99.8%)**.
- The 6 failures are all the retarget floor gate ("pelvis below
  floor"), recorded exactly, gates never loosened:
  01_05 (−0.345 m), 79_77 (−0.156 m), 89_05 (−0.195 m),
  104_01 (−0.146 m), 104_18 (−0.163 m), 138_54 (−0.120 m).
- Landing state (exact): local commits in `~/workspace/xxxsl-git-b2`:
  `cb203a8` (672) → `d6b0cdc` (1,584) → `4a435aa` (final 2,428) →
  `4e54a73` (report/script updates: CMU_BATCH2_REPORT.md final tally,
  GAME_STATUS_AND_PHASES.md counts, AGENT_COMMS.md entry).
  `cb203a8` was verified NOT an ancestor of origin/main, so nothing
  is duplicated; **the push to main is still owed by the landing
  agent** (named next action in §5).

## 2. Per-girl animation bake — pilot extended to all 3 clean girls (scope item 2, second half)

Method: the proven Lucia Sk1p bake (world-space rotation-delta,
two-phase, evaluated-pose verification per clip ≤2e-5 error),
Blender 5.3.1, originals read-only, outputs are new files.

- **Frieren**: UAL 45/45 clips baked → `models/frieren_baked.glb`;
  CMU core 3/3 (02_02 walk, 02_03 run/jog, 09_01 run).
- **Katarin**: UAL 45/45 baked → `models/katarin_baked.glb`;
  CMU core 3/3.
- **Lucia Sk1p**: pilot (pre-existing proof, UAL clips baked in her
  GLB; re-run of anim_playback_test still 12/12).
- Playback proof: new `tests/anim_playback_girls_test` —
  **120 PASS / 0 FAIL**. Per girl 42/45 UAL clips move the skeleton;
  the 3 non-movers (Pistol_Aim_Down/Neutral/Up) are proven static in
  the UAL source itself (source swing 0.000 rad) — faithful hold
  poses, not bake failures. All 6 CMU girl-clips move.
- Preservation: PASS both girls, all 8 GLBs — bone names+parents
  identical (Frieren 712/712, Katarin 308/308), morph targets
  identical (Frieren 34/34 + 4/4; Katarin 270/270). Small vertex-count
  deltas were control-tested: a no-op round-trip of each untouched
  original reproduces the exact same counts (glTF exporter
  seam-split artifact, zero retarget contribution). No rollback.
- Defect found and handled by convention, not tuning: Frieren's rig
  is disjoint (limb/head DEF chains are not pelvis descendants), so
  CMU root travel tore her head chain (jaw 17.9 units from pelvis).
  Re-baked with the game's established in-place convention
  (`--inplace`, recorded per result JSON); torn exports were deleted
  and replaced. Katarin's contiguous DAZ chain took root motion and
  passed all gates.
- Evidence supports Animation playback ≈ **65%** on the systems-pass
  scale (was 55%): core set playback-proven per girl on 3 of 3 clean
  in-engine girls. The repo board's Animations % was deliberately
  left for the parent/landing reconciliation.

## 3. Character packages — 16 → 26 (scope item 4, first half)

- Generator: the project's own `league/creation/build_packages.py`
  (schema unchanged). Blocker was missing `models/manifests/<slug>.json`
  for the 10 new girls; new `league/creation/derive_manifest.py`
  derives manifests from the GLBs themselves (skin joints, mesh/
  shape-key counts, world-space height, 22-core coverage), each
  marked GLB-derived in its notes. Generator changes were add-only
  (new slug mappings, skip-with-print for manifest-less GLBs,
  merge-preserve so shipped girls are never degraded).
- **New packages: frieren, katarin, lucia_hobossy, lucia_sk1p, mandy,
  mei, midna, shadowheart, valentina, vicki.** LeagueData boot prints
  **packages=26**; **Mei is focusable in the Locker** (her named gap
  is closed). locker_components_test: **17 PASS / 0 FAIL**.
- Still package-less (7), one reason — no exported in-game GLB landed
  anywhere, source files only: Yennefer, Tsukushi, Caldreth,
  Female Draenei, Helen Parr, Elastigirl, Thicc Spooky. Each lands
  with one derive_manifest + generator run once the export lane
  lands her GLB.
- Side finding for the export/fix lane: Frieren's GLB measures
  12.358 world units tall (Rigify export without unit scaling) —
  flagged in her manifest, not adjusted here.

## 4. Laura retarget profile — DONE (scope item 4, second half)

- The shipped `modules/fighter3d/data/retarget/profiles/laura.json`
  was stale (described a 200-bone UAL-renamed export). Rebuilt by
  `build_laura_profile.py` running the module's own generator code on
  `models/laura_matsuda.glb`, plus one audit correction: her GLB has
  two skins — skin 0 (174 joints) skins only the eyebrows mesh;
  skin 1 (949 joints, Rigify) skins the body. The stock classify()
  walks skin 0 first and put body roles on eyebrow/control bones;
  all roles were moved to the Rigify DEF- deform bones.
- **No core slot is missing a bone.** Verification
  (`tests/laura_retarget_profile_test`, headless, ALL PASS): all 22
  core roles and all 52 generator CORE_ROLES resolve on the 949-bone
  body skeleton, unmapped_core_roles=[], and RetargetBridge.setup()
  accepts the profile (53 bones mapped) against a UAL-named source
  skeleton built from the module's own ual_profile.json.
- Her GLB itself was not touched (fix-pass lane's). load_test's
  laura-bone-names check still fails against her current GLB — that
  belongs to the fix lane's export, not to this profile.

## 5. Per-model physics wiring — pilot + 2 more, bodies proven (scope item 3)

- Standard used: the held in-project `addons/active_ragdoll`
  (ActiveRagdoll/RagdollBuilder/RagdollProfile) on Jolt. Roku's
  solver was NOT used: ND-licensed donor reference only. Ship-block
  flag, per instructions: any future use of Roku-derived solver code
  in a shipped build needs the boss's licence call; in-project use
  is the user's standing instruction and the pilot didn't need it.
- Pilot Frieren, then Katarin and Lucia Sk1p with identical checks;
  fix-queue GLBs untouched. Per-girl profiles use each girl's
  weight-verified deform chain; radii scaled by height.
- Proof (`tests/physics_ragdoll_pilot_test`): **27 PASS / 0 FAIL**.
  15/15 physical bones built per girl; hips fell and settled
  (Frieren y 10.676→0.842 stable; Katarin 1.578→0.257;
  Lucia Sk1p 1.560→0.192).
- Preservation clean for all three, no rollback: bone names+rests
  and every mesh's blend-shape list identical before/after; GLB
  SHA-256 unchanged.
- **Named gap:** in bare test scenes, Godot 4.7.2's
  PhysicalBoneSimulator3D does not write body transforms back into
  Skeleton3D.get_bone_global_pose (thigh pose delta ≈ 0.0) — verified
  with a minimal 2-bone repro headless and under xvfb, both modifier
  callback modes. Bodies simulate correctly; mesh-follow write-back
  must be re-verified inside a full game scene (AnimationPlayer +
  rendering loop, the addon demo's architecture) once the fighter3d
  scene layer is recovered.

## 6. Test suites — before/after

| Suite | Before | After |
|---|---|---|
| load_test | 21 PASS / 13 FAIL | unchanged 13 FAIL (identical fighter3d-layer set) |
| moveset_test | 120 / 52 | not re-run green — depends on the missing layer (item 1 open) |
| sim_test | cannot compile | unchanged (depends on the missing layer) |
| locker_components_test | 13 / 0 | **17 / 0** |
| laura_retarget_profile_test | (new) | **ALL PASS** |
| physics_ragdoll_pilot_test | (new) | **27 / 0** |
| anim_playback_test | 12 / 0 | 12 / 0 (re-run) |
| anim_playback_girls_test | (new) | **120 / 0** |
| stats_build_test | 276 / 0 | 276 / 0 |

## 7. Repo landing state (verified from origin/main)

- Packages/physics/profile lane: **landed on main** via plumbing —
  commit `28f51a7` (data: packages/morph files, generator +
  derive_manifest, 10 manifests, laura.json + builder, 3 test files,
  extended locker test) and `6653edc` (PACKAGES_PHYSICS_REPORT.md).
  Verified from origin/main: character_packages.json blob = the
  26-girl file; 26 manifests present.
- CMU chain: local only (`cb203a8` → `d6b0cdc` → `4a435aa` →
  `4e54a73` in ~/workspace/xxxsl-git-b2); push owed by landing agent.
- Baked GLBs (`*_baked.glb`, CMU girl clips) live in the game project;
  swapping them in as canonical model files is a landing/model-lane
  decision, not made here.

## 8. Remaining gaps — every one named with its unblock

1. **fighter3d binary/scene layer** (scenes, fight_anims.res,
   UAL2_Standard.glb, hit_flash.gdshader, data/characters/*.tres,
   data/moves/**, audio binaries): still missing per §0/§6 evidence.
   The recovery sub-lane's findings are unavailable (see §0); this
   item needs a fresh lane decision from the parent. It blocks:
   load_test (13), moveset_test (52), sim_test compile, the ragdoll
   mesh-follow re-verification (§5), and .tres-sourced package
   fields on package regeneration (§3).
2. **CMU push to main**: landing agent pushes
   `cb203a8..4e54a73` and reconciles the Animations board %.
3. **6 floor-gate CMU clips** (01_05, 79_77, 89_05, 104_01, 104_18,
   138_54): unexported by design; alternate anchoring is a pipeline
   change needing its own proof, not a gate loosening.
4. **7 package-less girls** (§3): unblock = export lane lands their
   GLBs; then one derive_manifest + generator run each.
5. **Baked-GLB swap + visual QA renders** for Frieren/Katarin bakes
   (seek-sample proof only so far; Frieren's disjoint chains mean hip
   vertical drives the torso chain while head/shoulders are
   rotation-anchored).
6. **Full CMU shelf per-girl bake**: only the 3-clip walk/run core
   is baked per girl; the 2,542-clip shelf plays on the canonical
   base. Lucia Sk1p still carries UAL-6 only.
7. **Frieren GLB unit scale** (12.358 world units): export lane.
8. **Medic call** (sports_systems_test's 1 FAIL, legs 32% OUT vs
   shipped LIMITED): unchanged, still the boss's decision.
9. **Roku solver ship question** (§5): boss licence call if
   Roku-derived solver code is ever used in a shipped build.

## 9. Ranked next steps

1. Parent decision on the fighter3d item (§0/§8.1) — it is the
   single largest unblock (three suites + physics write-back proof
   + presentation shell scenes).
2. Landing agent: push the CMU chain to main; reconcile Animations %.
3. Swap Frieren/Katarin baked GLBs in as canonical + visual QA renders.
4. Export lane: land the 7 source-only girls' GLBs → packages auto-follow.
5. Extend per-girl CMU bake from the 3-clip core to locomotion/sport
   priority classes.
6. Boss calls: medic OUT-vs-LIMITED; Roku solver ship question.
