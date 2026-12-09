# XXXSL Game Bring-Up Report — 2026-12-06 (late session)

**Headline: models are IN the Godot game and rendered in-engine, with screenshots as proof. The pilot walk animation plays in-engine. Existing test scenes run: team_battle_test 33 PASS / 0 FAIL, menu_flow_test 5 PASS / 1 FAIL.**

---

## 1. Engine

- **Godot 4.7.2-stable** (official release, `Godot_v4.7.2-stable_linux.x86_64`) installed at `~/workspace/tools/godot/`. This matches the project's own feature tag (`config/features = "4.7", "Forward Plus"` in project.godot).
- Godot 4.5.1-stable was installed first and superseded the same session when the project's 4.7 tag was read; both binaries remain in `~/workspace/tools/godot/`, 4.7.2 is the one used for everything below.
- Headless work used `--headless` for import/tests and Xvfb + `--display-driver x11 --rendering-driver opengl3` (Compatibility renderer on Mesa llvmpipe) for screenshots, since `--headless` has no rendering device.

## 2. Project assembly (local)

- Project assembled at `~/workspace/xxxsl-game/siren_league_game/` from mhvnsnt/XXXSL `main`, path `builds/siren_league_game/`, fetched file-by-file through the GitHub connector: **3,426 files** on disk (text files byte-as-served; `.godot/` editor cache skipped, it regenerates).
- Only **2 files could not be fetched** through the connector:
  - `modules/fighter3d/assets/animations/UAL1_Standard.glb` — binary, connector returns no content. **This is the Lane-C-merge dependency** (Lane C restored this file from the repo's own source_chunks on the branch). The recovered UAL set on this machine is the per-clip AnimationLibrary_Godot_Standard glTF, not this assembled file, so it was NOT substituted under a false name.
  - `modules/fighter3d/dist/manual.html` — docs only, irrelevant to running the game.
- Consequence of the missing UAL binary (verified in-engine, §5): scripts that preload it (`modules/fighter3d/scripts/autoload/game_state.gd`, knock-on to `league/hub/hub.gd`) fail to parse. A few fighter3d SFX `.ogg` binaries are likewise absent from the repo (`.import` stubs only). These are repo-binary gaps, not local assembly errors: on `main`, `models/` and `modules/fighter3d/assets/` ship `.import` stubs whose source binaries were never committed.

## 3. Model exports (Blender official glTF exporter, on copies, sources untouched)

Sources: tonight's inspected intake packages in `~/workspace/xxxsl-recovery/intake-2026-12-06/`. Sk1p (Blender 3.6 file) exported with Blender 4.2.9; the four Blender-5.0 files with Blender 5.0.1 — in both cases the stock `io_scene_gltf2` exporter, morphs + skins on, animations off (intake files carry no actions), modifiers not applied (preserves shape keys). Export script: `~/workspace/xxxsl-game/export_model.py`; before-sheets: `~/workspace/xxxsl-game/before/*.before.json`.

### Preservation checklist (before → after; Basis key excluded from target counts)

| Model | Rig bones → GLB joints | Shape keys → morph targets | Verdict |
|---|---|---|---|
| **Lucia (Sk1p)** | Lucia 329 → 329 ✓ · Hair_Rig 8 → 9 (explained: exporter adds the armature root as a skin joint) | Body 120 → 119 ✓; all 8 keyed meshes exact (389 targets total) | **PASS** |
| **Mandy** | Female Rig 387 → 387 ✓ | Body 556 → 555 ✓; fatigues 63 ✓, teeth 87 ✓, eyes 3 ✓, cornea 2 ✓, glasses 2 ✓ | **PASS** with explained exclusions* |
| **Vicki** | Female Rig 387 → 387 ✓ | Body 557 → 556 ✓; all other keyed meshes exact | **PASS** with explained exclusions* |
| **Lucia (hobossy)** | Female Rig 765 → 765 ✓ | Body 556 → 555 ✓; 19 of 20 keyed meshes exact | **PASS** with explained exclusions* |
| **Valentina** | Valentina 579 → 579 ✓ | Body 635 → 634 ✓; keyed multiset identical [1,1,8,53,56,56,634] | **PASS** (104 unexported objects are all <500-vert MHX GZM gizmo/bone-shape widgets; all 10 real meshes ≥500 verts exported) |

\* Hobossy exclusions (same pattern ×3, verified per file): the stray `PC_020_A_AGT_HEAD_003` prop (36-bone armature + its `submesh_00_LOD_1_doubledd`, 3 morph targets) and the 11 `BoneShape_*` rig-widget meshes sit in an exporter-excluded collection and did not carry over. These are scene props/widgets, not character geometry: every character mesh, wardrobe piece, the main rig and every character morph target match exactly. No unexplained deltas.

Known export limits (format facts, not damage):
- **Particle hair does not cross glTF.** Mandy/Vicki render bald in-engine (their hair is particle systems on a scalp mesh). Lucia-hobossy's card-hair variants DID export (she has real hair geometry). Fix path: convert particle hair to mesh/cards at harvest time, or use her card-hair set as the donor.
- Packed textures: Mandy 53 images, Vicki 51, Lucia-hobossy 65 embedded and working. **Sk1p: 0 images** and **Valentina: 1 image** — their texture packs are separate downloads still pending (recorded MISSING-PENDING at intake), so both render untextured (white) for now. Geometry, rigs and morphs are complete.
- The hobossy source scenes carry a stray `Plane` prop; it exports and shows as a flat striped/white quad at the model's feet in the showcase shots. Cosmetic, removable at cleanup.
- GLB sizes are raw (see manifest): 170–350 MB for the hobossy/Valentina exports. A game-optimization pass (texture resize/recompress, mesh LODs) is owed before these are final shipping assets; they are correct, not yet lean.

### Export manifest (SHA-256, for the later git-route push)

| File (project `models/`) | Bytes | SHA-256 |
|---|---|---|
| lucia_sk1p.glb | 34,766,724 | `a6ee50810b7658aa334980c3d26da5fd3aee2a722223df443cc713315c73422a` |
| mandy.glb | 268,763,116 | `49161e945ba1864814ad7c6fda86ca26bca4a2070eab155b977ce4c504fa63a2` |
| vicki.glb | 302,047,052 | `e96c3d3d8c45aa581692c507d32a85c54c7c69696164681d8e57e183dfebd50c` |
| lucia_hobossy.glb | 363,169,384 | `35184b692adf0a8b438b74c13e22accfe5b7d80fa216e6cc5ffd4a91bba66a0e` |
| valentina.glb | 176,988,476 | `dff01f0ac45176eed96d8d98e11eaadf7e0f82867ddc8c09d3025717b153ad63` |
| pilot_female_walkloop.glb | 1,177,972 | `f04d112662f9419ca506e4f87af39d8bafabe1665af0bcd4fd0cf8f079c3ebad` |

Binaries were NOT pushed to GitHub (connector push is text-only). Per the standing NO BLOCKERS rule, the push route is the repo's own `source_chunks` precedent: base64 chunks under the per-file limit via real git, listed here so the push is mechanical when run.

## 4. In-engine proof (the part that was missing until tonight)

- `godot --headless --path . --import`: **all 6 GLBs imported** (`.godot/imported/*.scn` present for each). Import errors were only the pre-known missing-repo-binary items (§2).
- Showcase: `models/models_showcase.tscn` + `models_showcase.gd` (all six in a row, interactive) and `shoot_showcase.gd` (one-at-a-time screenshot runner) were added to the project root. Screenshots (1280×720, Compatibility renderer, Xvfb) in `siren_league_game/showcase_shots/`, each visually verified:
  - `lucia_sk1p.png` — full figure in rest pose, untextured (texture pack pending). ✓
  - `mandy.png` — fully textured (cropped top, denim shorts, knee gear, pink shoes, sunglasses); bald (particle hair, above); stray Plane prop at feet. ✓
  - `vicki.png` — fully textured (black top, pink shorts, boots, sunglasses); bald (particle hair). ✓
  - `lucia_hobossy.png` — fully textured **with card hair** (dark/green variant), shorts, boots; her scene Plane renders as a bright floor quad. ✓
  - `valentina.png` — figure in dress, rest pose, untextured (texture pack pending). ✓
  - `pilot_quaternius_walkloop.png` — Quaternius base **mid-stride**: the retargeted Walk_Loop (`UAL_Walk_Loop_on_QuaterniusFemale`) playing in-engine, captured 0.45 s into the loop. The intake models' MHX rigs differ from the Quaternius rig, so they are shown in rest pose this step, as scoped. ✓
- The intake girls are NOT yet wired into hub/team-battle gameplay (they render as showcase models; the battle scenes still use their disc stand-ins). Wiring a model into `team_battle` is the next step, not done here.

## 5. Existing test scenes (run headless, Godot 4.7.2)

- `tests/team_battle_test.tscn`: **33 PASS / 0 FAIL** (stat-driven battle outcomes/margins all pass; UAL-preload script errors appear in the log from dependent autoloads but do not fail the test).
- `tests/menu_flow_test.tscn`: **5 PASS / 1 FAIL** — hub.tscn loads, instantiates, RosterLabel present, TEAM ROUTE BATTLE button present and connected. FAIL: "roster label shows live counts" — label stays at "Roster loading…", consistent with the GameState/hub script parse failures from the missing UAL1 binary.
- Main scene boot (`--headless --quit-after 30`): engine boots and exits clean (exit 0); the hub's script chain is degraded until UAL1_Standard.glb lands (Lane C merge or an equivalent binary delivery).

Logs: `~/workspace/xxxsl-game/import.log`, `showcase_run.log`, `main_scene_run.log`, `test_team_battle_test.log`, `test_menu_flow_test.log`.

## 6. Blocked / owed, with the named next action for each

1. **UAL1_Standard.glb (+ UAL2) binary missing on main** → blocks GameState autoload, hub roster counts, fighter3d preloads. Next action: Lane C merge (boss tap pending) restores it from source_chunks; alternatively reassemble from chunks on main if they exist there and push via the git route.
2. **Texture packs for Sk1p Lucia + Valentina** (separate SmutBase downloads) → both render white until pulled, then re-export (geometry/rig already proven, re-export is mechanical).
3. **Particle hair (Mandy, Vicki, hobossy base head)** → convert to mesh cards at harvest; Lucia-hobossy's card hair is the in-set donor pattern.
4. **GLB size optimization pass** (textures + LODs) before shipping; current GLBs are correctness-first.
5. **Wire one model into team_battle** (replace a disc stand-in with lucia_sk1p), then the 1v1/practice match work the boss specified can be proven with real bodies.
6. **Push the binaries + showcase files to the repo** via the git/source_chunks route with the manifest in §3 (nothing here lives only on this machine once that runs).

## 7. Ranked suggestions

1. **Lane C merge first** — it unblocks the hub chain (GameState, roster counts) that two of tonight's three imperfect results trace back to, and it is already verified clean.
2. **Pull the two texture packs next** — smallest effort, turns two white renders into finished girls, and completes the FULL_PACKAGE record for the two highest-tier models.
3. **Wire Sk1p Lucia into team_battle as the first real body** — she is Tier A, complete layers, smallest GLB (35 MB), and her bone-driven face suits the battle scenes; one wired model converts the showcase proof into gameplay proof.
4. **Run the size-optimization pass before any repo binary push** — pushing 1.1 GB of raw GLBs through chunked base64 is wasteful when a texture/LOD pass will cut it several-fold; optimize, re-verify preservation, then push once.
