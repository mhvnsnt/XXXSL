# GAME DISK GRAB LIST — ready to copy the moment a connection exists

Prepared 2026-12-09. The user gave the go on the game disk (Dec 9, 2026). The disk is
on his other computer. This machine cannot reach it yet (no drive mounted, Tailscale
not connected), so this list is the exact, complete grab set: when the connection
exists, copy these, hash them, land them in mhvnsnt/XXXSL on main, and the blocked
tests re-run the same session.

Disk check done 2026-12-09 before writing this list: full home-tree find by filename
for every file below. **None of them are on this machine.** (Update 2026-12-09: one item has since been fetched from the internet and landed — `UAL2_Standard.glb`, see its row in Priority 1. Everything else on this list is still outstanding.) What exists here is only
`.import` stubs, docs, and scripts that reference them (for example
`modules/fighter3d/assets/animations/UAL2_Standard.glb.import` exists; the GLB itself
does not). There are also **zero `.lua` files anywhere on this machine**.

Project paths below are relative to the Godot project root (`builds/siren_league_game/`
in the repo; `siren_league_game/` on the disk).

## Priority 1 — the fighter3d authored layer (exact files)

| File (project-relative) | Unblocks |
|---|---|
| `modules/fighter3d/scenes/title.tscn` | load_test failures; presentation/title flow |
| `modules/fighter3d/scenes/fight.tscn` | load_test failures; the fight scene itself |
| `modules/fighter3d/scenes/character_select.tscn` | load_test failures; character select flow |
| `modules/fighter3d/scenes/best_scores.tscn`, `controls.tscn`, `credits.tscn`, `loading_screen.tscn`, `main_menu.tscn`, `replays.tscn`, `stage_select.tscn`, `vs_screen.tscn` | Same test-referenced scene set; load_test |
| `modules/fighter3d/assets/animations/fight_anims.res` | load_test + moveset_test (fight animation resource every moveset reads) |
| `modules/fighter3d/assets/animations/UAL2_Standard.glb` | **LANDED 2026-12-09 — no longer a grab item.** Fetched from the internet instead (github.com/namelesssyf/soccer-box-game, unmodified copy of the Quaternius UAL 2 Standard pack, CC0 LICENSE.txt): 8,091,444 B, sha256 `8cee20ab1bc55130092447e810e26df22dd2803eccc54f52137a7d54d7ab88a8`, 43 animations. In the repo at `binaries-pieces/binaries-pieces/ual2-standard-glb/` (commit `11dc30a1884beea62ad2c67635a7ec7c79e51cf9`, reassembly from origin/main verified) and copied into the local project. moveset_test now passes "UAL2 shelf loaded [43 clips]". The rest of this row's original note stands for the remaining files: the claimed itch.io zip never landed a file on this machine; UAL1_Standard.glb here is a different file, not a substitute. |
| `modules/fighter3d/scripts/fighter/hit_flash.gdshader` | load_test; hit-flash shader referenced by fighter scripts |
| `modules/fighter3d/data/characters/laura.tres` | load_test; Laura's fighter3d character data |
| `modules/fighter3d/data/moves/jin/` — the whole folder, every `.tres` in it | moveset_test: all 52 failures trace to this missing move data |
| `modules/haymaker/scenes/main.tscn` (and any haymaker scene/binary files; only `.import` stubs are here) | load_test demo-scene checks |
| `modules/ragdoll_demo/demo.tscn`, `modules/ragdoll_demo/character.tscn` | load_test; ragdoll mesh-follow write-back proof |
| `addons/bounded_buoyancy/demo/demo.tscn`, `addons/bounded_buoyancy/demo/demo_waves.tscn` (the demo `.gd` scripts are here; the `.tscn` files are not) | load_test demo-scene checks |
| `scenes/golf_stub.tscn` | load_test |

Together these close: **load_test 13 remaining failures** (all traced to the missing
fighter3d layer), **moveset_test 52 failures** (all traced to the same gap), and the
**sim_test compile block** (sim_test cannot compile while the fighter3d layer it
references is absent). They also unblock the ragdoll mesh-follow verification in a
full game scene.

Safest single action on the disk: copy the **entire `modules/fighter3d/`,
`modules/haymaker/`, and `modules/ragdoll_demo/` folders**, plus
`addons/bounded_buoyancy/demo/` and `scenes/golf_stub.tscn`, wholesale. The authored
files are interleaved with stubs on this machine, and a wholesale folder copy cannot
miss one.

## Priority 2 — ALL FiveM Lua code (preservation-critical)

The full audit (2026-12-07) found **zero `.lua` files in the repo**, and the disk check
above confirms zero on this machine. The FiveM match code (board row: FiveM code 60%)
exists only on the game disk. Grab:

- **Every `.lua` file** in the FiveM server/resource folders on that disk — client
  scripts, server scripts, shared/config, and every `fxmanifest.lua` / `__resource.lua`.
- The **whole FiveM resource folders** they live in (not loose files only), so folder
  structure, manifests, and any streamed assets the resources reference come together.
- Any FiveM-related data files sitting with them (JSON/SQL/`.ymt`/MLO files in the same
  folders) — grab them in the same pass; sorting happens here, not on the disk.

Unblocks: the FiveM code row (60% toward 100 — the code can finally be audited,
versioned, and finished in the repo instead of living on one disk), and it is the
preservation copy: right now a single disk failure loses the match code entirely.

## Priority 3 — his `downloads/` folder (XXXSL-relevant contents)

Copy the contents of his `downloads/` folder that relate to XXXSL — model archives
and packs, morph packs (the "12 the Girls Morph Pack" is recorded as on his disk),
animation/asset packs, and any game-project backups. If size allows, copy the whole
folder; sorting and hash-checking against the repo happens here. Anything already in
the repo is identified by hash and skipped; anything new gets landed with a manifest.

## The moment a connection exists (standing steps, no further approval needed)

1. Copy Priority 1, then 2, then 3, to `~/workspace/xxxsl-recovery/game-disk-intake/`
   on this machine.
2. Hash every file (SHA-256) and write the intake manifest.
3. Land in mhvnsnt/XXXSL on `main`, one batch per priority, verified from
   `origin/main`; post each landing to `AGENT_COMMS.md`.
4. Re-run `load_test`, `moveset_test`, and `sim_test`; report exactly which failures
   clear and which remain, with evidence.
5. Nothing on the disk gets deleted; this is a copy, not a move.
