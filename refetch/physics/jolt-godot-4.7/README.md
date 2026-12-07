# Jolt Physics — the engine the league runs (Godot 4.7)

- **What this is:** Jolt Physics, the rigid-body physics engine built into
  Godot 4. The league's Godot project (`builds/siren_league_game/project.godot`,
  `config/features "4.7"`) runs on this exact version.
- **Version, read from the source itself:** Jolt **5.5.0**
  (`Jolt/Core/Core.h`: `JPH_VERSION_MAJOR 5`, `MINOR 5`, `PATCH 0`).
  SHA-256 of `Core.h`: `ac12ce5db4a7e4bda7b1baf5e6432cc24ce5da11525afd3ba28051f75dfd7ae6`
- **Source:** `https://github.com/godotengine/godot` — branch `4.7`, commit
  `c230cbeb6c3f4032055c7520db1747103157ebe1` (sparse checkout, only the two
  folders below; the rest of the Godot tree was NOT fetched).
- **Licence:** MIT (`thirdparty/jolt_physics/LICENSE`, SHA-256
  `800abe35d64ad9defd636ff1ee8c961e06f0ebca3ef8d10083e8aa0e8ef86ac3`).
- **What physics it covers:** all rigid-body physics in the Godot game —
  bodies, shapes, joints, ragdoll constraints, contacts. This is the engine
  under the league's active-ragdoll demo and every match.
- **Contents:**
  - `godot-4.7/thirdparty/jolt_physics/` — Jolt 5.5.0 source (432 files,
    4.7 MB) + Godot's 6 backport patches in `patches/`.
  - `godot-4.7/modules/jolt_physics/` — Godot's own Jolt glue code
    (92 files, 908 KB): the physics server, shapes, joints, spaces.
  - Total for the two folders: 524 files. The `.git` folder (3.6 MB) and a
    few Godot root files came along with the sparse clone; they are not
    physics files.
- **Verified:** version macro read from `Core.h`; file counts counted on
  disk; LICENSE present. Not compiled — fetching only, no build was run.
- **Not fetched:** the Godot 4.7 editor binary itself (not a physics file;
  the project already runs on it).
