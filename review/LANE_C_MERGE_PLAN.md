# LANE C MERGE PLAN — `lane-c-team-route-battle` → `main`
Analysis only, 2026-12-06. No merge performed. Read-only checks via the GitHub connector (`get_commit` for the commit's file list, `get_file_contents` with `ref` per path, tree walks).

## Verdict up front
**Clean merge expected. Zero conflicting files.** Lane C is 1 commit (`4a24aae`, 2026-12-06T04:24:51Z) on top of the Dec 5 base `3425570`. It changes 19 paths: 17 pure additions + 2 small purely-additive modifications. For both modified files, **main's current version is byte-identical to the base version** (verified by blob SHA and by direct diff), so a 3-way merge applies Lane C's changes with no conflict. None of the 17 added paths exist on main today (each probed individually at `main`: all MISSING).

Caveat on method: a recursive tree walk of `builds/siren_league_game` (1,959 entries at base) showed spurious "missing on main" results for ~166 unrelated files (directory-listing truncation in the connector). Every path that matters for this merge was therefore probed **individually** at base, lane, and main; spot-checks of walk-flagged files (phantom_camera plugin, backend/README) confirmed they are identical on main. Trust the per-path table below, not the bulk walk.

## 1. What the Lane C commit is
Commit `4a24aae7b12e6eebfe49379fe176e8628f7082ce`, parent = base `3425570`. Stats: **+452 / −0** (purely additive, no deletions anywhere).

Message summary (verbatim substance): "Lane C: player-driven Team Route Battle end to end through the hub — Proven with real mouse clicks (Xvfb + xdotool) and a player-driven harness: hub → TEAM ROUTE BATTLE → PLAY Alphas → 8-rep match → final panel → PLAY AGAIN → rematch → final → BACK TO HUB → hub. Human input decides reps… team_battle_test 0 failures; menu_flow_test 14/14."

It lands, in the **Godot project at `builds/siren_league_game/`** (project.godot identical on all three refs, SHA `deb2de917`):
- **Reconstructed scenes that were never committed** (repo held scripts/JSON/.import stubs only; zero .tscn/.glb on any branch): `league/hub/hub.tscn`, `league/team_battle/team_battle.tscn`, and test scenes.
- **Hub door**: `MODULE_SCENES["team_battle"]` + `_on_team_battle_pressed` in hub.gd. Without it Team Route Battle was unreachable from the hub.
- **Final-panel fix** in team_battle.gd `_show_final`: hides in-play HUD labels + girls' Label3D name labels so they don't print through the final text.
- **`UAL1_Standard.glb` restored** (Quaternius Universal Animation Library, CC0, 46 clips incl. Idle/Idle_Talking), reassembled from the repo's own `source_chunks/asset_packs` parts, SHA-256 verified per the commit message. hub.gd preloads it; without it hub.gd could not compile, `_ready` never ran, and every hub button was dead.
- **`.gitignore`** for Godot's generated caches (.godot/editor, .godot/imported, **/*.uid).
- **Proof screenshots** in `builds/siren_league_game/screenshots/`.
- Known gap (commit's own words, NOT fixed by Lane C): no girl GLB was ever committed, so bodies render as team-coloured discs + name labels. Real girls need the 15 wave GLBs into `models/`.

**What it is NOT**: it does not touch `builds/route_battle_3d/` (the separate Three.js/web Route Battle prototype — verified byte-identical across base, lane, and main, all 5 files). Lane C **complements** main: main's siren_league_game tree is the same project missing exactly these scenes/assets; Lane C completes the hub→battle loop inside it. It supersedes nothing on main.

## 2. File-by-file table
Base = `3425570`, Lane = `4a24aae`, Main = `e4bf4ba` (HEAD at analysis time).

| # | Path | Lane C change | On main today | Conflict risk |
|---|---|---|---|---|
| 1 | `.gitignore` (repo root) | added, +9 | does not exist (also absent at base) | NONE — new file |
| 2 | `builds/siren_league_game/league/hub/hub.gd` | modified, +4/−0 | **identical to base** (blob `378687a0b`) | NONE |
| 3 | `builds/siren_league_game/league/hub/hub.tscn` | added, +94 (3,069 B) | missing | NONE |
| 4 | `builds/siren_league_game/league/team_battle/team_battle.gd` | modified, +11/−0 | **identical to base** (blob `cbb47024e`) | NONE |
| 5 | `builds/siren_league_game/league/team_battle/team_battle.tscn` | added, +6 (183 B) | missing | NONE |
| 6 | `builds/siren_league_game/modules/fighter3d/assets/animations/UAL1_Standard.glb` | added, binary 6,671,104 B (blob `8ce67624b`) | missing (its `.glb.import` stub exists on main, SHA `d0b021623`, same as base) | NONE — but see merge-route note §3 |
| 7 | `builds/siren_league_game/screenshots/hub_menu.png` | added, 34,923 B | missing | NONE |
| 8 | `builds/siren_league_game/screenshots/player_drive_final.png` | added, 163,934 B | missing | NONE |
| 9 | `builds/siren_league_game/screenshots/player_drive_final.png.import` | added, +40 (970 B) | missing | NONE |
| 10 | `builds/siren_league_game/screenshots/team_battle_final.png` | added, 379,187 B | missing | NONE |
| 11 | `builds/siren_league_game/screenshots/team_battle_rep.png` | added, 195,258 B | missing | NONE |
| 12 | `builds/siren_league_game/tests/hub_capture.gd` | added, +29 | missing | NONE |
| 13 | `builds/siren_league_game/tests/hub_capture.tscn` | added, +6 | missing | NONE |
| 14 | `builds/siren_league_game/tests/menu_flow_test.gd` | added, +97 | missing | NONE |
| 15 | `builds/siren_league_game/tests/menu_flow_test.tscn` | added, +6 | missing | NONE |
| 16 | `builds/siren_league_game/tests/player_drive_test.gd` | added, +132 | missing | NONE |
| 17 | `builds/siren_league_game/tests/player_drive_test.tscn` | added, +6 | missing | NONE |
| 18 | `builds/siren_league_game/tests/team_battle_capture.tscn` | added, +6 | missing | NONE |
| 19 | `builds/siren_league_game/tests/team_battle_test.tscn` | added, +6 | missing | NONE |

### The two modifications, exact diffs (base → lane)
**hub.gd (+4/−0):**
- Line 6: `"team_battle": "res://league/team_battle/team_battle.tscn",` added to MODULE_SCENES.
- After line 121: `func _on_team_battle_pressed() -> void: _go("team_battle")` (+ blank lines).

**team_battle.gd (+11/−0)**, inside `_show_final` after line 687: comment block + loop hiding `_hud["score"/"rep"/"pairing"/"force"/"log"]` labels, hides `_hud["press"]` button, and hides attacker/defender Label3D name labels if present.

Main has not touched either file since the base (SHAs match base exactly), and main's ~30 commits since `3425570` were docs, images, ledgers, and the Dec 6 wiring docs — none in `builds/siren_league_game/league/` paths Lane C touches.

## 3. Merge plan
1. **Route**: real git merge (clone, `git merge lane-c-team-route-battle`, push), NOT the connector snapshot push. Reasons: (a) the connector is text-only and cannot carry `UAL1_Standard.glb` (6.7 MB binary) or the 4 screenshot PNGs; (b) a merge commit preserves Lane C's provenance and message. Per PUSH_BINARIES.md, binaries go by git/web upload — same session, nothing held back.
2. **Expected result**: fast, conflict-free 3-way merge. All 17 additions land as-is; hub.gd and team_battle.gd take the additive hunks above cleanly.
3. **`.gitignore` check before merging**: main has no root `.gitignore`; Lane C's version only ignores Godot caches (`.godot/…`, `**/*.uid`). Accept as-is. Confirm it does not ignore anything already tracked on main (tracked files are unaffected by .gitignore, so no risk to existing content).
4. **UAL1 .glb.import stub**: the stub already on main (`d0b021623`) matches the restored .glb's expected import; after merge, the first-run import (step 5.1) regenerates/validates it. If Godot rewrites the .import on first import, commit that change separately with a note, do not hand-edit it.
5. **Do NOT merge PR #1 / the CI branch as part of this** — unrelated, and its own body says do not merge.

## 4. Post-merge verification (from the commit's own proof + first-run note)
1. Fresh checkout of merged main → `godot --headless --path builds/siren_league_game --import` once (required before UAL1_Standard.glb loads; a plain scene run does not import on demand).
2. Run the landed test scenes: `tests/team_battle_test.tscn` (expect 0 failures), `tests/menu_flow_test.tscn` (expect 14/14), `tests/player_drive_test.tscn` / hub + battle capture scenes.
3. Manual/harness pass of the proven loop: hub → TEAM ROUTE BATTLE → PLAY → match → final panel (check HUD/name labels no longer print through) → PLAY AGAIN → BACK TO HUB.
4. Confirm the roster label no longer sticks on "Roster loading..." (the UAL1 preload compile fix) and hub buttons respond.
5. Compare rendered output against the 4 landed proof screenshots in `screenshots/`.
6. Confirm no `.godot/` cache or `*.uid` files got committed (the new .gitignore should prevent it).
7. Update GAME_STATUS_AND_PHASES.md / PROGRESS_TO_100.md: Godot Team Route Battle's "player-driven through the hub" item moves from branch-only to in-main; note the still-open gap (bodies are discs + name labels until the 15 wave girl GLBs land in `models/`).

## 5. Risks / open items
- **Binary size**: UAL1_Standard.glb is 6.67 MB — under GitHub's limits, no LFS configured or needed (consistent with PUSH_BINARIES.md's ~4.3 MB largest-file note; this one is bigger, still fine as a normal blob).
- **Branch hygiene after merge**: `lane-d/cmu-match-clips` sits at the bare base commit `3425570` with no unique work — it can be deleted without loss whenever branch cleanup happens (not part of this merge).
- **The discs-not-girls gap** is the known follow-on: Lane C makes the loop playable end-to-end, but with placeholder bodies until girl GLBs land.
