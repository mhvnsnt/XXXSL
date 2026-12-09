# XXXSL — Team Route Battle Completion Report

Date: 2026-12-07 · Project: `~/workspace/xxxsl-game/siren_league_game/` · Engine: Godot 4.7.2 (`~/workspace/tools/godot/`)
Scope: the boss's six Route Battle items. All six are DONE, with the named exceptions in §7 (none of them block Route Battle).

## 1. UAL1 fix + menu retest — DONE

- The local project had only the `.import` stub for `modules/fighter3d/assets/animations/UAL1_Standard.glb`; the hub script preloads it, so the preload failure killed the hub script and the roster label stuck on "Roster loading…".
- Copied the real binary from the clone (`~/workspace/xxxsl-git/builds/siren_league_game/modules/fighter3d/assets/animations/UAL1_Standard.glb`, 6,671,104 bytes). **SHA-256 identical on both sides: `1b7bf67866360665426bb99e4c71bd619f19b408453c24e30f0c3071601eee5c`.**
- `menu_flow_test`: baseline (broken) timed out at 300 s with 5 PASS / 1 FAIL → **after fix: 14 PASS / 0 FAIL, exit 0, ~3 s**. Roster label live: "Roster loaded: 146 girls - 9 teams - 103 stat lines".
- **UAL2, exactly where it blocks:** `UAL2_Standard.glb`'s binary is missing in BOTH the local project and the clone (only `.import` stubs exist; it is on no branch of main). It blocks only the fighter3d module: `modules/fighter3d/scripts/fighter/fighter_model.gd` (its `SOURCE_RIG` preload fails to compile) and the moveset test's "UAL2 shelf loaded" check (see §6). It does **not** touch the hub, team battle, or Route Battle in any way. Sibling gap in the same module: `modules/fighter3d/assets/animations/fight_anims.res` also does not exist anywhere, which zeroes the fighter3d fight library (moveset test, §6).

## 2. Player-driven match through the menus — DONE, proven by scripted playthrough

New proof harness (kept in the project as tests):
- `tests/menu_playthrough.gd` — SceneTree bootstrap: boots the game's real main scene (the hub) and adds a driver node to the root so it survives scene changes.
- `tests/menu_playthrough_driver.gd` — drives the exact player path with real input: mouse clicks pushed through the viewport at button centres (no fallback to signal emission was needed in the final run), `p1_*` input actions for steering/pressing during reps. Run under Xvfb: `xvfb-run godot --display-driver x11 --rendering-driver opengl3 --path . -s res://tests/menu_playthrough.gd`.

Path proven end-to-end, twice (two full runs, **14/14 checks PASS, failures=0** each): hub → TEAM ROUTE BATTLE → team-pick menu → SERIES side pick → match 1 played with injected player input (3–5 presses per run) → final panel → NEXT MATCH → match 2 → final panel → BACK TO HUB.

Screenshots (1280×720, in `siren_league_game/screenshots/`):
- `pt_hub.png` — hub with live roster label
- `pt_team_pick.png` — Route Battle menu: PLAY ×2, WATCH, SERIES ×2, roster-gate line, team ratings line
- `pt_lucia.png` — rep 1, Lucia body in frame (see §3)
- `pt_mid_match.png` — rep 3 mid-match, series score in HUD, rep log running
- `pt_final.png` — match 1 final panel with NEXT MATCH — SERIES 0-1
- `pt_series_match2.png` — series match 2 under way
- `pt_final2.png` — match 2 final panel (series decided 0-2)
- `pt_back_hub.png` — back at the hub

## 3. Real body in battle (Sk1p Lucia) — DONE, with one rig caveat named

- `league/team_battle/team_battle.gd`: the body cycle now starts with `res://models/lucia_sk1p.glb` (the Sk1p Lucia game GLB, wired as-is, no re-export), so the first stand-in slot of every pairing is her real body on her team-coloured disc, name label intact.
- Her GLB carries **no animations of its own** (0 AnimationPlayers) and her skeleton is MHX-named (339 bones). The UAL1 library's clips are Rigify-named, so the scene builds a **runtime-retargeted library**: clips Idle / Walk / Jog_Fwd / Hit_Chest are copied and their track paths rewritten onto her bones by an explicit name map (DEF- prefix strip + spine/neck/shoulder remaps; unmapped and root tracks dropped). She plays Idle in setup, Jog_Fwd while her rep runs. Playthrough checks confirm: "rep 1 attacker body is a real model (Lucia GLB)" PASS, "Lucia UAL retarget library built" PASS, and she is visibly in frame, upright, in `pt_lucia.png` / `pt_mid_match.png`.
- **Caveat 1 (fixed during this pass):** the first wiring mapped Rigify `DEF-hips` onto her MHX `hip` bone; the two rigs disagree on that bone's rest orientation by ~180°, and the screenshot showed her inverted (legs up, head at the disc). The hip track is now deliberately unmapped — her pelvis keeps its own rest orientation and the limbs animate under it. The corrected pose is what the final screenshots show.
- **Caveat 2 (not this task's to fix):** she renders untextured (white). That is the known missing Sk1p texture pack from the intake record, owned by the separate defect study. Wiring is as-is per orders.
- Only Lucia is a real body: the Laura Matsuda / Malevola / Cammy GLB binaries are absent from this local project (`.import` stubs only), so their slots stay disc + name label, exactly as before. Their binaries exist in the game exports pipeline, not in this project copy.

## 4. Series + rematch — DONE

Per MATCH_TYPES_AND_MODES.md (best-of series §2, roster gates §9), implemented in `team_battle.gd`:
- Menu gains **SERIES — Atlanta Alphas (Best of 3)** and **SERIES — Los Angeles HellHounds (Best of 3)**; first to 2 match wins takes the series.
- The old PLAY AGAIN button (a scene reload that dumped the player back at the menu and lost their side) is replaced by one advance button on the final panel: **REMATCH** (single play), **NEXT MATCH — SERIES a-b** (series live), **NEW SERIES** (series decided). The series score rides the in-match HUD ("SERIES 0-0 • …") and the final panel.
- **Roster-gate logic (§9) is computed live from LeagueData** at scene load: Alphas 18 / HellHounds 17 → full format OPEN (11+), series OPEN (5+), **season LOCKED (needs 18/18)** — the gate line is printed on the menu (visible in `pt_team_pick.png`) and the series buttons disable if the gate ever closes. The season lock is the gate working as designed, not a defect: HellHounds are one girl short.
- Proof: new `tests/series_gate_test.gd/.tscn` — **13 PASS / 0 FAIL**: gate counts [18, 17] read from the live roster, gate states correct, series point banks exactly once per match, advance button starts the next match with the series kept (and resets it when decided), single-play REMATCH restarts on the same side. The Xvfb playthrough (§2) exercised the same flow through the real menus: series went 0-1 → 0-2 across two played matches.

## 5. Hub integration — DONE (was already first-class; now verified)

`league/hub/hub.tscn` already carries TEAM ROUTE BATTLE as its first and largest button, wired in `hub.gd` to the team battle scene. What was broken was the hub itself (the UAL1 preload, §1). With that fixed, the playthrough proves the door both ways: hub → battle by clicking the button, and BACK TO HUB from the battle's final panel returning to a live hub (`pt_back_hub.png`).

## 6. Test suite — before / after

| Test | Before this pass | After | Notes |
|---|---|---|---|
| `team_battle_test` | 33 PASS / 0 FAIL | **33 PASS / 0 FAIL** | No regression. (Mid-pass it dipped to 23/10 from the stats seam in §8; fixed at the seam, back to 33/0.) |
| `menu_flow_test` | timeout, 5 PASS / 1 FAIL | **14 PASS / 0 FAIL** | The UAL1 fix (§1). |
| `series_gate_test` (new) | — | **13 PASS / 0 FAIL** | §4 proof. |
| `menu_playthrough` (new, Xvfb) | — | **14 checks PASS, 0 failures, 8 screenshots** | §2 proof, run twice. |
| `moveset_test` | (not run at baseline) | 120 PASS / 52 FAIL | All 52 failures are the pre-existing fighter3d gaps: `fight_anims.res` missing (fight library loads 0 clips), `UAL2_Standard.glb` binary missing (see §1), and the `jin` moveset `.tres` data absent. None are in Route Battle's path; the hub and battle never load that module's fight library. |
| `sports_systems_test` | (not run at baseline) | 41 PASS / 1 FAIL | The 1 FAIL is "legs at 32% after rest -> medic OUT" — LeagueMedic rest/recovery math, in the stats job's domain (§8), not Route Battle. |
| `stats_build_test` (stats job's own test) | — | 265 PASS, exit 0 | Included to show the sibling system's own suite is green after the §8 seam fixes. |
| `mascot_fight_test` | cannot run | cannot run | Its header names `tests/mascot_fight_test.tscn`; no such scene exists anywhere in the project (pre-existing). |
| `load_test` | cannot run | cannot run | Same: `tests/load_test.tscn` does not exist (pre-existing). |

Final clean sweep after all edits (fresh `--import`, exit 0): team_battle 33/0, menu_flow 14/0, series_gate 13/0.

## 7. What is still short of 100%, named

1. **UAL2_Standard.glb binary missing everywhere** (local project and clone/main): blocks only `fighter_model.gd` compilation and the moveset test's UAL2 check. Route Battle does not use it. Next action: recover the binary from wherever the fighter3d module was assembled and push it to main like UAL1.
2. **fight_anims.res + jin moveset data missing**: 52 moveset_test failures, all inside the fighter3d module. Same recovery route as (1).
3. **Lucia untextured in battle**: her Sk1p texture pack was never downloaded (intake record). Owned by the defect study / texture-pack pull, not by this wiring.
4. **Only one real body**: Laura/Malevola/Cammy GLBs are stubs in this project copy, so all non-Luc
...[truncated 1802 chars]