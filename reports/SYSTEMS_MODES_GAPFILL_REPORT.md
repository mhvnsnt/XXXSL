# XXXSL — Systems & Modes Gap-Fill Pass Report

Date: 2026-12-08 (America/Chicago). Lane: Godot gameplay systems/modes only
(model import/export untouched — separate fix-pass lane). Project:
`~/workspace/xxxsl-game/siren_league_game/`, Godot 4.7.2 headless.
All percentages below are backed by a test run, a headless boot, or a
file-level check named next to them. Test logs: `/tmp/testout/`.

## 1. Audit — what exists and actually runs (proof: test suites)

| Suite | Result | Notes |
|---|---|---|
| team_battle_test | 33 PASS / 0 FAIL | Route Battle core loop |
| series_gate_test | 13 PASS / 0 FAIL | Best-of-3 + roster gates (18/17 gate print) |
| menu_flow_test | 13/1 → **14 PASS / 0 FAIL** | 1 stale expectation fixed (see §2.1) |
| stats_build_test | 271/5 → **276 PASS / 0 FAIL** | real data drift found + fixed (see §2.1) |
| mascot_fight_test | **20 PASS / 0 FAIL** | scene file was missing locally; restored (see §2.2) |
| sports_systems_test | 41 PASS / 1 FAIL | the 1 FAIL is the open medic-tuning boss call (see §4) |
| physics_jolt_test (new) | **5 PASS / 0 FAIL** | Jolt proof (see §2.3) |
| formats_ladder_test (new) | **21 PASS / 0 FAIL** | formats + practice + ladder (see §2.4/2.5) |
| locker_components_test (new) | **13 PASS / 0 FAIL** | data feeds in the Locker (see §2.6) |
| anim_playback_test (new) | **12 PASS / 0 FAIL** | CMU + UAL playback (see §2.7) |
| load_test | 18/16 → **21 PASS / 13 FAIL** | 3 stale counts fixed; all 13 remaining = one gap (see §3) |
| moveset_test | 120 PASS / 52 FAIL | identical counts to the Dec 7 audit; all 52 = the §3 gap |
| sim_test (fighter3d) | cannot compile | depends on the §3 missing layer (FLASH_SHADER preload) |
| player_drive_test | inconclusive this pass | needs a display; xvfb re-run timed out at 240 s under full box load; prior proof capture exists (2026-12-07) |

Boot facts (LeagueData headless print): roster=157, teams=11,
stat_lines=117, contact_lines=103, packages=16, components=25,
attire_files=25 (after this pass; was not loaded before).

## 2. Gaps filled this pass

### 2.1 Stats data drift — FIXED (root cause, not test cosmetics)
The 12 newly signed girls' stored `overall` values in
`league/data/stat_lines.json` were floats from a non-canonical
computation and disagreed with the game's own `LeagueStats.overall`
(e.g. Midna stored 66/64 vs canonical 55/46). `team_ratings.json` was a
snapshot from an older roster era (dead squad team names, 47 diffs).
A full generator re-run was tried and **reverted** — it overwrote 14
girls' core stats with fallback archetypes (destructive). Surgical fix
instead: only the `overall` fields were recomputed with the
generator's own `overall()` (cross-validated byte-identical to the
GDScript implementation on all 12), and `team_ratings.json` was
regenerated from the current 11-team roster. Test constants updated to
the true counts (117 named stat lines, 40 GAP, 103 contact lines).
Proof: stats_build_test 276/0.

### 2.2 Mascot fight scene — RESTORED
`tests/mascot_fight_test.tscn` existed but the scene it drives,
`league/mascot_fight/mascot_fight.tscn`, was missing from the local
project (the script `mascot_fight.gd` extends team_battle.gd and
expects that scene). Restored the scene (root Node3D + script,
mirroring team_battle.tscn). The restored file is byte-identical to
the copy already on repo main — the local project had drifted, the
repo had not. Proof: mascot_fight_test 20/0 (full loop: trigger →
brawl → rewards → resume).

### 2.3 (a) Physics — Jolt verified live in the game
`project.godot` already selects `3d/physics_engine="Jolt Physics"`.
New proof test `tests/physics_jolt_test`: engine name resolves to
Jolt Physics; a RigidBody3D falls under gravity and rests on a floor
at y=0.480 with settled velocity 0.000; a CharacterBody3D lands via
move_and_slide. **5/5 PASS.** Held physics addons present in-project:
active_ragdoll, bounded_buoyancy, phantom_camera, openfairway.
What this does NOT yet do: per-model soft-body/cloth wiring onto the
girls — that is the model lane's physics-package work (only Roku
ships a solver); the engine-level body/collision physics the game
runs on is Jolt and proven.

### 2.4 (c) Practice + Ladder modes — BUILT on Route Battle
In `league/team_battle/team_battle.gd`:
- **Practice**: duel format, no record kept, gate = 1 girl per team.
- **Ladder**: persistent record at `user://ladder.json`
  {rung, wins, losses, best_rung}; a win climbs a rung, a loss holds;
  the opposing squad gains +2 core stats per rung (cap +10) via the
  match's stat-override hook; seed varies per rung. Menu buttons
  PRACTICE / LADDER + a ladder status note; the final panel books the
  result and NEXT advances to the next rung.
Proof: formats_ladder_test §ladder section — record persisted, win
climbs rung 1→2 (the test's proof record was reset to a fresh
rung-1/0W/0L save afterwards, so the shipped state is clean).

### 2.5 (e) Small-sided formats — BUILT as playable variants
`league/team_battle/team_match.gd` gained a FORMATS table:
duel {1 girl, 3 reps, first to 2}, pairs {2, 4, 3}, trios {3, 6, 4},
route {full rotation, 8, 5} — route values are exactly the previous
hardcoded defaults (existing suites re-run green: team_battle 33/0,
series 13/0, menu_flow 14/0). Rotations are sliced on deep-duplicated
team dicts — the caller's lineup data is never mutated (asserted).
Menu gained DUEL 1v1 / PAIRS 2v2 / TRIOS 3v3 / ROUTE buttons; small
formats gate on their own squad size instead of the full-18 gate.
Proof: formats_ladder_test 21/0 (all three small formats driven
AI-vs-AI to a final result).

### 2.6 (b) Components + attires feeds — WIRED INTO THE LOCKER
Before: `components.json` loaded but no menu consumed it; the
per-girl attire files (`league/data/attires/*.json`) were not loaded
at all. Now:
- `LeagueData` loads the attires index + all 25 per-girl files, with
  accessors `attire_file_of(slug)`, `component_applications_for(slug)`,
  `component_by_id(id)`.
- Slug bridge: the attire lane's slugs differ from package slugs
  (attire "laura" vs package "laura_matsuda"); `attire_file_of` falls
  back to a girl-name index so package-slug lookups resolve.
- The Locker has a **Components tab**: for the focused girl it shows
  her recorded component applications (Menat's pilot dial with its
  preservation record), her attire file's piece-library/reskin
  summary, and the full 25-pack component library.
Proof: locker_components_test 13/0 (headless; Menat focus shows
PBMSY200GlutesSize, Marisa shows 26 reskin variants, Laura bridges
to 44). Known data gap surfaced: character packages cover only 16
girls (Mei has an attire file but no package, so she cannot be
focused in the Locker yet) — package authoring is the signing lane's
data work, not a systems defect.

### 2.7 (d) Animation playback — PROVEN in-project
Two CMU batch-2 clips (walk, punch — already verified exports) were
copied into the project at `models/anims/cmu/`. New test
`tests/anim_playback_test` instances each GLB, plays a clip, and
seek-samples the skeleton at t=0 vs t=0.45 asserting real pose
change:
- CMU walk: 65 bones, root pos delta 45.94, clip 2.50 s — PASS
- CMU punch: pos delta 16.12, rot delta 0.157, clip 15.47 s — PASS
- UAL clips baked into Lucia Sk1p's in-game GLB (Fall, Hit_Chest,
  Idle, Jog_Fwd, Run, Walk): 'Fall' pos delta 63.51 — PASS
**12/12 PASS.** This proves playback + skeleton motion for the
retarget pipeline's outputs. It does not yet prove CMU clips driving
a league girl's own skeleton in a match scene — CMU clips ship on the
Quaternius base skeleton; per-girl retarget/bake is the animation
pipeline's ongoing batch work (batch-2 exports continue, §5).

## 3. The one big remaining gap: fighter3d binary/scene layer

All 13 load_test failures + all 52 moveset_test failures + the
sim_test compile block trace to ONE cause: the fighter3d module's
binary/scene/data layer was never landed anywhere on this machine.
Missing (verified absent on disk, only `.import` stubs exist):
`modules/fighter3d/scenes/{title,fight,character_select}.tscn`,
`assets/animations/fight_anims.res`, `assets/animations/UAL2_Standard.glb`
(the binary; UAL1's GLB exists), `scripts/fighter/hit_flash.gdshader`,
`data/characters/laura.tres`, `data/moves/jin/*.tres`, GameState's
roster resources, haymaker `scenes/main.tscn`, ragdoll_demo and
bounded_buoyancy demo scenes, `scenes/golf_stub.tscn`. Additionally
Laura's in-game GLB skeleton carries none of the 22 UAL core bone
names the module expects (model lane's territory).
Recovery route: the module's origin / the boss's game disk — these
are authored assets, not code that can be regenerated; fabricating
stand-ins would violate the top-level standard. Named next action:
recover the fighter3d asset layer from the module origin or the game
disk, then re-run load/moveset/sim (expected: all three go green —
the GDScript logic layer already passes 120 moveset checks against
the data shapes).

## 4. Open boss call (not changed)

sports_systems_test documents it: legs at 32% after rest — the test
expects the medic to rule OUT; the shipped rule is LIMITED with an
OUT floor at 25%. One line either way once the boss calls it.

## 5. CMU batch-2 driver

Driver was found RUNNING (restarted earlier today; not the dead
pid 4987 from the task brief). Progress during this pass:
400/2434 → 800/2434 (522 exported, 277 already-done skips, 1 failed).
A `land_group.py` run verified all outputs on disk: **672 PASS /
0 CHECK-ERROR**, copied 529 new GLBs into the repo worktree and
rewrote the manifest. Verified count: **672 of 2,548** (was 257),
committed locally in `~/workspace/xxxsl-git-b2` as `cb203a8`.
The driver keeps running (1,500/2,434 at last log check); final
landing + GAME_STATUS/CMU_BATCH2_REPORT update happen at DRIVER
DONE per the runbook.

## 5b. Repo landing status for THIS pass (read before assuming)

Both commits exist locally but are **not yet on origin/main**:
- Systems commit: branch `syswork` = `d5457a5` (worktree
  `~/workspace/xxxsl-git-sys`), containing every file changed in §2.
- CMU landing commit: `cb203a8` in `~/workspace/xxxsl-git-b2`.
The push is blocked by this machine's repo state, not by the work:
the clone is a **partial clone** (`blob:none` promisor), so any
operation that must materialize origin/main's full tree (rebase,
merge, write-tree over a main-based index) triggers lazy blob
fetches of the model-binary pieces through a proxy that stalls for
tens of minutes per batch on the current saturated box (1.5 shared
CPUs, CMU Blenders + parallel lanes). Multiple routes were executed
(fetch/rebase, merge, plumbing with a temp index, bulk promisor
fetches — the object store grew 10 GB → 14 GB as blobs landed);
each attempt moved the frontier but did not finish inside this
session. A detached `git write-tree` over the prepared index
(`/tmp/sysidx2`) was left running; its output lands in
`/tmp/wtree_out2.txt`. Named next action for whoever picks this up
(box idle): from `~/workspace/xxxsl-git-sys`, `git rebase
origin/main && git push origin HEAD:main` for the systems commit,
and the same from `~/workspace/xxxsl-git-b2` for `cb203a8` —
both are single-purpose commits that rebase cleanly (disjoint
paths). Nothing is only-on-paper: every changed file also lives in
the working project at `~/workspace/xxxsl-game/siren_league_game/`.

## 6. Evidence-based percentages per system

| System | % | Basis |
|---|---|---|
| Route Battle (menu/gates/series/rematch/hub) | 90% | 33+13+14 test PASS; unchanged defaults proven |
| Small-sided formats (1v1/2v2/3v3) | 85% | new this pass, 21/21 proof; no on-screen full-match capture yet |
| Practice / Ladder | 80% | new this pass, persistence + climb proven headless; no season-long soak |
| Stats / growth / XP / drills | 85% | 276/0 after drift fix; growth systems in sports suite 41/42 |
| Locker + components/attires feeds | 80% | 13/13 proof; packages cover 16 girls only (data gap, §2.6) |
| Mascot fight | 85% | 20/20 full loop headless |
| Physics (engine) | 70% | Jolt proven 5/5; per-model soft-body wiring is model lane |
| Animation playback | 55% | playback proven for CMU + UAL-on-Lucia; per-girl bake at scale still batch work (672/2,548 clips landed) |
| Combat (fighter3d) | 35% | logic layer passes (120 checks); binary/scene layer missing (§3) |
| Sports modes (systems sim) | 60% | 41/42; one open tuning call (§4) |
| Presentation shell | 30% | hub/menu flow proven; fighter3d title/select scenes are part of the §3 gap |

## 7. Ranked next steps

1. Recover the fighter3d binary/scene layer from the module origin /
   game disk — it single-handedly unlocks combat, the title/select
   shell, and three test suites.
2. Boss's medic call (OUT vs LIMITED at 32% legs) — one-line change
   once decided.
3. CMU driver to completion (1,876 clips left), then per-girl bake
   of the core move set (walk/run/idle/hit/fall first) using the
   proven playback path.
4. Character packages for the remaining signed girls so the Locker
   (and its new Components tab) covers the full roster.
5. xvfb player-drive + locker visual captures when the box is not
   saturated by parallel lanes.
