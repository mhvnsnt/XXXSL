# 3D Fighter (clintcan/3d-fighter)
- Source: https://github.com/clintcan/3d-fighter — depth-1 clone, ~25 MB
- License: **MIT** (code, verified from its LICENSE file); original assets **CC BY 4.0** (its LICENSE-ASSETS.md) — attribution required for the assets.
- What it is: a complete 3D one-on-one fighting game in Godot 4 — 5 fighters, 5 stages, Arcade / Versus / Training modes, rollback netcode with lobby + spectating.
- What it gives us: the first real **3D** fighting-game skeleton on the shelf (waves 1–2 fighting pulls were 2D engines). Round flow, versus/training structure, and a working rollback-netcode pattern in Godot — the reference for the league's 3D fighting mode and for how a small team structures a full fighter.
- Caveats: Godot host reference — systems and structure port, code does not drop into FiveM/Lyra as-is. Keep the CC BY attribution if any of its original assets are ever used.

## Completeness audit (2026-12-04, boss go-ahead run)

File-by-file diff of the source clone (`from_repos/3d-fighter`, `.git` excluded)
against this vendored module:

- **Paths:** 1,125 source files. 1,123 are present in the module at the same
  relative path. The module adds 1 file of our own (`data/characters/laura.tres`).
  The 2 remaining source files (`project.godot`, `export_presets.cfg`) are the
  standalone project's own config — preserved byte-for-byte under `standalone/`
  (see `standalone/README.md` for why they don't sit at the module root: the
  parent `project.godot` already absorbed their autoloads, input map, physics
  layers and Jolt setting, with module paths). **Zero files unaccounted for.**
- **Content:** of the 1,123 shared files, 570 are byte-identical to the source.
  The other 553 differ, and every difference is explained vendoring noise:
  - 235 files (`.tres` / `.gd` / `.tscn`): identical except `res://` resource
    paths rewritten to `res://modules/fighter3d/` so they resolve inside the
    parent project (verified by normalizing the prefix back and re-comparing).
  - 318 files (all `.import`): Godot import metadata. The `source_file=` path
    carries the same module prefix, and the hash suffix in the imported-file
    name (`res://.godot/imported/<name>-<hash>…`) is derived from that source
    path, so it changes with the move. Importer settings are unchanged in all
    318 (verified after normalizing prefix + hash). One file
    (`assets/audio/sfx/back_001.ogg.import`) also carries a regenerated `uid=`,
    assigned when the parent project imported it.
  **Zero unexplained content differences.**
- **Git LFS:** no LFS pointer stubs anywhere in the source clone or the module
  (full-tree grep for the LFS pointer header) — every binary is materialized
  content, so there was nothing to fetch.
- **Roster note:** the upstream README/notes say "5 fighters, 5 stages"; the
  shipped data actually carries **8 fighters** (Aelia, Brutus, Jin, Kenji, Lian,
  Mira, Rhea, Valka) and **8 stages**. The 8 stock fighters are registered as
  back-end reference fighters in `data/reference_roster.json`, with the full
  breakdown in `STOCK_FIGHTERS_REFERENCE.md`.
