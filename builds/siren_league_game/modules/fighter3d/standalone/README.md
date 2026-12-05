# Standalone project files (preserved, intentionally not at module root)

These two files are the upstream 3d-fighter repo's own standalone-project
configuration, copied byte-for-byte from `from_repos/3d-fighter/` so the
vendored module accounts for 100% of the source tree:

- `project.godot` — the game's own project file (name "3DFighter", main scene
  `scenes/title.tscn`, its five autoloads, the `p1_*`/`p2_*`/`pause` input
  map, physics layer names, Jolt physics).
- `export_presets.cfg` — the standalone Windows export preset
  (`build/windows/3DFighter.exe`).

**Why they live here and not at the module root:** a `project.godot` at
`modules/fighter3d/` would make Godot treat the module as a nested standalone
project, and every path inside it is written as `res://…` — wrong under the
parent project, where the game lives at `res://modules/fighter3d/…`.
Everything these files declare has already been absorbed into the parent
`builds/siren_league_game/project.godot` (the five autoloads registered with
module paths, the same input actions, the same physics layer names, Jolt as
the physics engine), and exports are run from the parent project.

If the game is ever lifted back out into a standalone project, copy these two
files back to the module root and rewrite the `res://modules/fighter3d/`
prefixes in the module's resources back to `res://`.
