# Second-girl fight proof — Laura Matsuda vs Karlach (2026-12-04)

**Question:** does the 3d-fighter hookup that made Laura fight generalize to the
other exported league girls?
**Answer: yes.** Karlach was put into the same system and a full AI-vs-AI bout
ran clean to a finish, twice, with the same result both times.

## The bout (headless, deterministic)

Runner: `tools/laura_karlach_bout.gd` (same manual-tick loop as
`tools/balance_sim.gd`; Hard AI both sides, seeds 4242 / 9001, ring stage).

```
BOUT_SETUP P1=Laura Matsuda health=1000 | P2=Karlach health=1070
BOUT_TICKS 5997 (100.0 s of sim)
BOUT_HITS laura=19 (blocked 34) karlach=39 (blocked 22)
BOUT_THROWS laura=0 karlach=2
BOUT_KNOCKDOWNS_SUFFERED laura=12 karlach=4
BOUT_FIRST_BLOOD Karlach
BOUT_ROUNDS laura=0 karlach=2
BOUT_WINNER Karlach (health left 703)
BOUT_RESULT OK   (exit code 0)
```

Karlach's bigger body told: more hits, the only throws, four times fewer
knockdowns suffered. Laura's 1000 health is her shipped number (bridge value
995 ≈ 1000); Karlach ran at the exact bridge value (below).

## Screenshots

`screenshots/laura_vs_karlach_01.png` … `_06.png`, taken with
`tests/laura_karlach_capture.tscn` (manual-tick capture: real-time demo
capture is too slow under this VM's software rendering, so the capture scene
ticks the fight by hand, 30 ticks per rendered frame, and grabs a frame every
600 ticks). Health at the grabs shows a real war: 856/984 → 577/873 →
567/501 → 287/325 → 88/126, then round 2 resets. On-screen HUD feedback in
the frames: "COUNTER", "2 HITS", "ROPE BOUNCE", "HURRICANE KICKS", super
meters charging.

## The per-girl recipe (what a hookup actually takes)

Karlach's fighter entry already existed; checked against Laura's, the full
recipe for any exported girl is:

1. **Her GLB in `models/`** — rigged on the shared UAL skeleton, with her
   texture files and a `<girl>_portrait.png` beside it.
2. **One CharacterData file** `data/characters/<girl>.tres`:
   - `model_scene` = her GLB, `portrait` = her portrait
   - `model_scale` to normalize her height (Karlach 0.927)
   - the shared archetype moveset (Karlach and Laura both carry the 18-move
     Jin set — moves are archetype templates, not per-girl files)
   - her fighter numbers, all derived from her league stat line
     (`league/data/stats.json`):
     - `max_health = 850 + Mass × 2.5` (Karlach: 850 + 88 × 2.5 = **1070**)
     - `weight = Mass / 60` (1.467), `power_rating = Power / 100` (0.92),
       `speed_rating = Speed / 100` (0.70), walk/dash speeds scaled off
       Speed, `throw_damage` off Power/Grapple (173)
3. **Nothing else.** `GameState` auto-loads every `.tres` in that folder into
   the roster; the fight scene and `AIController` do the rest.

One correction was needed: Karlach's file said `max_health = 1076`; the
bridge gives 1070, so it was set to 1070 before the bout.

## Defects found (named, not hidden)

1. **Appendage bones spike on screen (visual, both girls).** In every
   rendered frame, Laura's hair and Karlach's tail/horns stretch into long
   blades while bodies, arms and legs animate correctly. The UAL fight clips
   carry no tracks for the girls' extra appendage bones, and those bones take
   a bad pose under the shared-skeleton retarget. This is a pipeline-level
   fix (pin appendage bones to rest pose during fight clips, or give them
   idle tracks) — **not** a Karlach export failure, and it does not touch the
   fight itself: hits, throws, knockdowns, rounds and the KO all simulate
   correctly, as the bout log shows.
2. **Two scripts claimed the global class name `Crowd`** — the fighter's
   stage crowd (`scripts/stages/crowd.gd`) and the haymaker arena crowd. The
   class cache pointed at haymaker's, so the fighter's crowd script failed to
   parse, every stage scene failed to load with it, and the fight scene
   spawned **no fighters at all**. Fixed: the fighter's crowd is now
   `StageCrowd` (plus its one cast in `tests/sim_test.gd`).
3. **One benign error in the logs:** `audio.gd` sets `loop` on a music stream
   that is null because some audio imports are absent from this machine's
   `.godot` cache. Cosmetic only.

## Environment notes (so the next run doesn't re-learn them)

- This VM's `.godot` import cache was nearly empty. The missing imports for
  Laura, Karlach and the ring stage were rebuilt in a scratch project and
  copied in — editor imports of the 100 MB+ GLBs run out of memory on this
  6 GB box, so they were kept out of the import set (their roster entries
  fail soft and are skipped).
- When the home disk quota is full, Godot dies at startup because it cannot
  open its `user://` log file. Workaround used for every run here:
  `XDG_DATA_HOME=/tmp/xdg_data XDG_CACHE_HOME=/tmp/xdg_cache`.
- Rendered runs used the plain (non-mono) Godot 4.7 binary with
  `--rendering-driver opengl3` under Xvfb; the Vulkan driver crashes under
  this VM's software rendering (llvmpipe).
