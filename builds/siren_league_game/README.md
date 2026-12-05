# XXXSL — the unified Godot game

One Godot 4.7 project with the league's pulled systems wired into a single
game: a league hub (field + our own models + doors into every module), the
league roster/stats as a data layer, and the Godot-native pulls running as
real modules. Full accounting of every pull: **WIRING_MAP.md**.

## Run it

1. Install **Godot 4.7 (mono / .NET build)** and the **.NET 9 SDK**.
2. Open this folder as a project. Let the editor finish importing
   (first import is slow — thousands of assets; it only happens once).
   ⚠️ Do not add any `.blend` file to a scanned folder: it makes headless
   imports abort silently (see `modules/openfairway/VENDORED_NOTES.txt`).
3. Build the C# solution once (editor: Build button; or
   `dotnet build siren_league_game.csproj`). `nuget.config` points NuGet at
   the Godot editor's own local package folder for `Godot.NET.Sdk` — if your
   Godot is installed somewhere else, update that one path.
4. Play. The boot scene is the hub: **SIREN LEAGUE** panel shows the loaded
   roster (146 girls · 8 teams · 36 stat lines) and four doors —
   FIGHT (3d-fighter), BOXING (Haymaker), CONTACT LAB (active ragdoll),
   GOLF (OpenFairway physics stub).

## Verify it (headless)

```
godot --headless --path . res://tests/load_test.tscn   # 31 checks, exits 0
```

Screenshots from the verification run live in `screenshots/`
(hub, character select with Laura Matsuda, a live AI fight, the ragdoll
demo, the golf stub).

## Layout

- `league/` — the league layer: hub scene + `LeagueData` autoload +
  `data/roster.json|csv`, `data/stats.json`, `grapple_graph.json`
  (BJJGraph-modelled grapple state machine, our data).
- `modules/fighter3d/` — 3d-fighter (MIT/CC BY 4.0), vendored with LICENSE.
  Laura Matsuda is a roster character: `modules/fighter3d/data/characters/laura.tres`.
- `modules/haymaker/` — haymaker boxing (MIT), vendored with LICENSE.
- `modules/ragdoll_demo/` + `addons/active_ragdoll/` — godot-active-ragdoll (MIT).
- `modules/openfairway/` + `addons/openfairway/` + `addons/phantom_camera/` —
  OpenFairway golf (MIT): C# ball-physics library + game.
- `models/` — our girls exported from their own files (copies only;
  see `models/MODEL_NOTES.md` for rigs and the retarget gap).
- `anim_shelf/` — shared CC0 animation libraries (Quaternius UAL wired;
  KayKit incoming).
- `assets/` — Kenney CC0 venue kit + the compat bridge for 3d-fighter's
  binary resources (`assets/COMPAT_BRIDGE.md` — read before moving files).
- `scenes/golf_stub.tscn` — flight-only OpenFairway physics proof.
- `tests/` — load test + screenshot capture harness.

Physics engine: **Jolt** (set in project.godot). Rendering: Forward+.
