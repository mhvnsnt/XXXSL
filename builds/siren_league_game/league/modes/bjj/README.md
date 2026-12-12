# BJJ mode (staging)

Match controller for the XXXSL BJJ mode, staged here because other lanes
are landing in `landing-clone/`. Nothing in the landing clone was edited.

## Files

| File | What |
|---|---|
| `bjj_mode.gd` | `BjjMode extends Node3D` match controller (Godot 4.7) |
| `bjj_mode.json` | Rules/clock/points/contest/stamina/camera config + generated GrappleMap `clip_lookup` |
| `check_bjj_mode.gd` | Headless check, 71 assertions, exit 0/1 |
| `build_clip_lookup.py` | Regenerates `clip_lookup` from worker-b's mapping result |
| `project.godot` | Minimal staging project so the check runs standalone; drop on landing |

Run the check:

```
~/workspace/xxxsl-work/godot/Godot_v4.7-stable_linux.x86_64 \
  --headless --path . --script res://check_bjj_mode.gd
```

Result 2026-12-11: **71/71 PASS, exit 0.** Includes the deterministic
seeded walk (seed 42): standing → double-leg takedown (2) → guard_top →
Torreando pass (3) → side_control → mount transition (4) → mount →
armbar locked → escape window expires → submission win, final 9–0.

## Built on existing parts (no scratch systems)

- Positions/transitions/submissions/contest rule: `league/grapple_graph.json`
  (14 positions / 70 transitions / 21 submissions), loaded at runtime,
  never duplicated. Contest = the graph's resolution rule: takedowns
  Grapple vs Mass, passes/submissions Grapple vs Grapple, escapes
  Agility vs Mass, counters Speed+Agility, `p = base_rate + 0.008·diff`
  plus stamina/limb modifiers, clamped 0.02–0.97.
- Rules shape: `combat-disciplines/MODES-MAP.md` §4 — mat, tap or points,
  one clock 300 s white → 600 s black, 18 anim families listed in config.
- Stats: LeagueStats core names. Stamina pool `Stamina*10` like
  `LeagueMedic`; inject a medic with `set_medic()` and exertions mirror
  through its `exert(id, "grapple")`.
- Limb states: `ANATOMY-INJURY-SYSTEM-2026-12-11.md` §3 — 13 parts,
  fresh → hurt → torn → broken_dislocated. Submission torque and measured
  contact impulses fill part damage; no dice-roll injuries.
- Clips: `combat-gaps-fix/worker-b/mapping-result.json` via
  `build_clip_lookup.py`.

One graph seam handled in glue: `guard_top`/`guard_bottom` are the same
physical guard written from two perspectives, so transition lookup unions
both nodes (top passes and bottom submissions are live at once; sweeps
flip top/bottom).

## Working now

- Match state machine over the graph with top/bottom/initiative roles,
  legal-move listing enriched with actor, probability, points preview,
  clip lookup.
- IBJJF-style points with 3 s stabilization: takedown 2, sweep 2,
  knee-on-belly 2, guard pass 3, mount 4, back control 4. Unstabilized
  scores and near attempts become advantages. Tiebreak: points →
  advantages → fewer penalties → referee decision (reported, not faked).
  4th penalty = DQ.
- Tap/submission finish beats any score; a won submission roll locks the
  hold and opens a 3 s escape window (`attempt_submission_escape()`,
  escape to scramble), window expiry = tap/stoppage.
- Clock by belt, stamina drain per transition type (actor + other),
  locked-hold drain, neutral recovery, out-of-bounds `reset_to_center()`.
- BJJ legality filter: graph slams excluded; heel hook gated by belt/gi.
- Camera director presets (standing/guard/side/mount/back/submission)
  for all 14 positions + `apply_camera(Camera3D, focus)`.
- GrappleMap clip lookup per transition: **49/70 pose-backed, 21
  clip_owed** (no example: 18 non-submission + Americana ×2 + straight
  ankle lock). `godot_clip_owed` is true for all 70 until retargeted
  clips land — a pose example is not a clip.

## Hook-only (honest)

- Physics: `transition_impulse` / `contact_impulse` / `submission_torque`
  signals + `register_hook()` payloads for the active-ragdoll/spring-bone
  layer. No ragdoll simulated here.
- Anatomy: local damage/state record + duck-typed `set_anatomy()` events
  (`apply_submission_torque`, `apply_contact_impulse`). Visuals, guarding
  behaviour, HUD body diagram belong to the anatomy lane.
- Animation: lookup + owed flags only; no clip playback. Camera blending
  is the scene's tween (`blend_seconds` in preset).
- Scene/UI/AI opponent/referee pick on a dead tie: not in this file.

## Landing

Copy `bjj_mode.gd` + `bjj_mode.json` to
`siren_league_game/league/modes/bjj/`, check to `tests/bjj_mode_test.gd`
(adjust the two paths: config `res://league/modes/bjj/bjj_mode.json`,
graph `res://league/grapple_graph.json`), drop `project.godot`.
`class_name BjjMode` registers on editor import in the game project; the
staging check preloads the script so it also runs without an import scan.

## Owed

- Retargeted Godot clips for all 70 transitions (21 need a GrappleMap
  example or hand-authored pose first; scramble node has no pose example).
- Scene wiring: mat, two models posed per position, HUD (score/clock/
  advantages), input/AI choosing from `legal_transitions()`.
- Ragdoll/spring-bone consumer for the impulse hooks; anatomy visuals.
- Tuning: contest coefficient, stamina prices, escape rate are first
  numbers, to tune in play (graph base_rates are already provisional).
