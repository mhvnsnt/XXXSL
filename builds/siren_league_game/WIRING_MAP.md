# WIRING MAP — XXXSL (Godot 4 project)

Project: `builds/siren_league_game/` — Godot **4.7** (mono build), physics = **Jolt**.
Boot scene: `league/hub/hub.tscn`. Data layer: `LeagueData` autoload
(`league/league_data.gd`) loads `league/data/roster.json` + `stats.json` at boot.

**Proof on disk** (`screenshots/` + `tests/load_test.gd`, 31/31 checks pass):
hub with our 3 models on the field · character select with Laura Matsuda in the
fighter roster · a live AI fight (Jin vs Brutus, timer running) · the active
ragdoll demo running · OpenFairway flight model printing a carry distance.

Status key — **WIRED**: runs inside this project (load/instantiate/runtime
proven). **INTEGRATED**: its data/logic is in use by the project or a sibling
host. **MAP-ONLY**: accounted for, with the concrete reason it is not code in
this host. **INCOMING**: retrieval had not landed when this pass closed.

---

## WIRED — runs in this project (8)

| Pull | Where | Proof |
|---|---|---|
| **3d-fighter** (MIT code / CC BY 4.0 assets) | `modules/fighter3d/` + its autoloads | Title, character select and fight scenes load + run. Screenshots: `charselect.png` (Laura in the roster grid), `fight_stock.png` (live AI fight). Its Git LFS binaries were materialized during vendoring (365 files); binary `.res` path bridge in `assets/COMPAT_BRIDGE.md`. |
| **haymaker** (MIT) | `modules/haymaker/` + `Game` autoload | Main scene loads + instantiates in the load test; boxing door on the hub. |
| **godot-active-ragdoll** (MIT) | `addons/active_ragdoll/` + `modules/ragdoll_demo/` | Demo scene runs in-project — screenshot `ragdoll.png` (puppets standing, demo UI live). This is the contact/ragdoll layer. |
| **openfairway** (MIT) | `addons/openfairway/` (C# physics) + `modules/openfairway/` (game) | C# compiles into the project assembly (0 errors). `scenes/golf_stub.tscn` runs the vendored `BallPhysics`: *"CARRY = 77.9 m (OpenFairway flight model)"*. One source `.blend` excluded from the vendored copy — see `modules/openfairway/VENDORED_NOTES.txt`. |
| **phantom_camera** (MIT) | `addons/phantom_camera/` | Vendored dependency addon for OpenFairway; loads with the project, its classes register. Not separately exercised. |
| **Quaternius Universal Animation Library** (CC0) | `anim_shelf/quaternius_ual/` | Load test loads the Godot GLB and counts **46 animations**. The shared animation shelf for every mode. |
| **Bounded Buoyancy** (MIT) | `addons/bounded_buoyancy/` + `addons/bounded_buoyancy_native/` + `modules/swimming/` | Wired 2026-12-04 (was READY-TO-WIRE). `modules/swimming/swim_test.tscn`: real-physics proof 4/4 — half-density body settles at the surface (y=-0.07), light body rises (y=0.30), dense body sinks. Demo scenes load-checked in the load test. The swimming mode's water layer. |
| **Super Bash Folds — data layer** (MIT code; packs CC0) | `modules/super_bash_folds/` | Wired 2026-12-04 at the data level (its runtime is browser/TypeScript and cannot execute in Godot — see its VENDORED_NOTES.md): all 14 stock fighters parsed into `data/backend_roster.json` + its fighter-pack schema vendored; both parsed by the load test. |

## INTEGRATED — data / logic in use (5)

| Pull | How |
|---|---|
| **Jolt Physics** (MIT) | The project's physics engine is set to Jolt in `project.godot` (Godot's built-in Jolt — the pulled `joltphysics` repo is the same engine's upstream source). All physics in every wired module runs on it. |
| **BJJGraph** (data: PolyForm Noncommercial; structure only) | `league/grapple_graph.json` — an 11-position / 28-transition grapple state machine modelled on BJJGraph's position-graph structure, written as our own data (standard BJJ position set, our provisional rates; NO BJJGraph data or code). Includes the league's Lift Slam / Suplex finishes with the Grapple-vs-Mass degrade rule from STATS_SYSTEM. Load-tested. |
| **Kenney city-kit-roads** (CC0) | `assets/venue_kenney/` — venue dressing GLBs imported into the project (shared `Textures/colormap.png` restored from `builds/venue_assets/`). Available to scenes; not yet placed in one. |
| **wh-mocap-viewer** (boss's own) | FiveM host: its paired thrower/victim throw clips (incl. suplexes) are the designated retarget source for `league_contact`'s paired-slam upgrade (documented in that resource's README). |
| **CMU mocap library** (public research data) | Animation data shelf on disk (`downloads/`, 2,514 .amc + 112 .asf) feeding the same retarget pipeline as the wh-mocap pairs — the source for per-girl signature finishers. |

## INCOMING (1)

| Pull | Intended level |
|---|---|
| **KayKit animation packs** (CC0) | Had not landed when this pass closed. Intended: **WIRED** into `anim_shelf/kaykit/` next to Quaternius, added to the load test on arrival (see `anim_shelf/README.md`). |

## MAP-ONLY — accounted for, not code in this host

### Different engine / language — design reference for this host
| Pull | Reason |
|---|---|
| GameplayFootball + Blunted2 (Unlicense) | C++ / own engine. Runs standalone under the sibling job, not inside Godot. Match-loop/AI patterns are the football design reference. |
| Google Research Football (Apache-2.0) | C++/Python RL environment — soccer AI design reference, not a Godot module. |
| Ikemen GO (MIT) | Go — 2D fight-engine brain; design reference for the fighter's systems. |
| SLOPArena (MIT) | Unity 2019.2.14f1 — 3D platform-fighter design reference (grabs as engine primitive). Not runnable in the sweep VM (needs the Unity editor). |
| ice-riot (MIT) | Unreal 5.9 — belongs to the Lyra-later host, not Godot. |
| Colyseus (MIT) | TypeScript netplay server — a server stack, not a Godot plugin; netplay is a later phase. |
| vid2anim (MIT) | Python offline pipeline (video → BVH) — a tool that FEEDS the animation shelf, not a runtime module. |
| MakeHuman (code AGPL-3.0, exports CC0) | Offline character-authoring tool — pipeline, not runtime. |
| Bounded Buoyancy (MIT) | **WIRED 2026-12-04** — moved to the WIRED table above. |
| Bullet / bullet3 (zlib) | C++ physics — this host's physics is Jolt (above); Bullet stays the FiveM-side reference. |
| Box2D (MIT) | 2D physics — this is a 3D host. |
| openbor (BSD-3) / paintown (BSD-3) | Own C engines — beat-'em-up design reference. |
| open-golf (MIT) | C/sokol stack — golf is covered here by OpenFairway. |
| waxline (MIT) | Skateboarding, different stack — design reference. |
| pitchphys (MIT) | Baseball pitch-physics reference data/code — design reference. |
| junior-hockey-sim (MIT) | Franchise/career-mode design donor — its career structure is the reference, not its code. |
| super-bash-folds (MIT) | **Data layer WIRED 2026-12-04** — see the WIRED table; its browser runtime stays standalone (design donor). |
| longtail-football (MIT) | Browser trivia-drive game. **Rejected by the boss as a game** (2026-12-03); only its field/route/throw structure informs the football design. Not a deliverable. |
| 4th & Fury | STUDY-ONLY — no license file in the repo; nothing ported. Sweep 2026-12-04: LFS materialized (639 files); the Unreal game is not runnable here, but its `web/` companion app builds, passes its headless sim test, and boots in a browser. |

### Copyleft — reference / checklist only, no code ported
| Pull | License |
|---|---|
| OpenAS (track) | GPL-3.0 — event checklist only. |
| blobby-volley-2 | GPL-2.0+ — design reference. |
| bygfoot | GPL-2.0 — career-structure reference. |
| knight-duel | GPL-3.0 — design reference. |
| lhg-baseball | AGPL-3.0 — design reference. |
| Free Tennis | GPL-2.0 (OCaml) — documented, reference only. |

### Study-only shelf (`from_repos/study_only/`) — unlicensed; behavior/design reference, their code does not ship in our game
Throw Hands · OpenClimber · Bowdown · Roboxing. Per the boss's 2026-12-04
ruling (his "open source" = all free stuff), the 2026-12-04 sweep processed
all four in full: Throw Hands, OpenClimber and Bowdown all build and boot
locally (screenshots in `builds/processing_sweep/shots/`); Roboxing is a
Unity 2019.2.14f1 project and needs the Unity editor. Anything taken from
them is behavior/design re-implemented as ours. (Throw Hands' bundled
animations are Quaternius CC0 — those come from Quaternius directly, already
WIRED above.)

### Analysis / pipeline tools — offline, not runtime modules
| Tool | Use |
|---|---|
| image-tracker (bar-path, Rust, MIT) | Weightlifting bar-path analysis — offline tooling reference for the lifting lane. |
| openrowingmonitor (MIT) | Rowing telemetry — offline analysis reference. |
| MediaPipe (`downloads/mediapipe/`, Apache-2.0) | Pose-landmarker models + wheels for the video→mocap pipeline (pairs with vid2anim later). |

### Boss's own repos — other stacks, design/data reference for this host
| Repo | Note |
|---|---|
| Infinity-Fighter (private) | Web/Three.js stack. Pull **complete (35/35)** since the 2026-12-04 sweep — the 10 files an earlier 429 stopped were fetched and SHA-verified; the game also builds and boots standalone (live 3D arena + HUD). Its physics core is a design reference here. |
| ragdoll-wrestler | Web stack — ragdoll-wrestling design reference. |
| Wrestli6game-3 | Web stack — wrestling design reference. |
| western-heart (Megami) | Character/physics DATA (collision set, parts, moveset) for the model pipeline — Blender-side assets, not a Godot module. |
| breakbones-hall-of-meat | Design reference (injury/impact presentation). |

### Named but not pulled
- **UMA 3** (MIT) — best create-a-player suite, but its clones died 3× during
  the pull waves and it is Unity-based; get-it steps are documented in
  SPORTS_SYSTEMS_PULL.md. Would be MAP-ONLY here regardless (Unity).
- **ZenGM** — not open source (its own LICENSE says so); career-design
  reference only, no code on disk.

---

## Counts (honest)

- **WIRED: 8** — 3d-fighter, haymaker, godot-active-ragdoll, openfairway,
  phantom_camera (dependency), Quaternius UAL, **Bounded Buoyancy**
  (2026-12-04), **Super Bash Folds data layer** (2026-12-04). Per-game
  integration ledger: `SYSTEMS_INTEGRATION.md`; back-end stock-character
  registry: `backend/stock_characters_backend.json` (35 characters, all
  role=reference); animation bridge: `league/ANIMATION_MAPPING.md`.
- **INTEGRATED: 5** — Jolt (engine), BJJGraph (grapple data), Kenney venue kit,
  wh-mocap-viewer (FiveM slam source), CMU mocap shelf.
- **INCOMING: 1** — KayKit.
- **MAP-ONLY: 31** — every other pull, each with its reason above.
- **Total accounted: 43 pulls/tools** — no pull left off this map.

## Known gaps (documented, not faked)

1. **Laura's fighter animation retarget** — **CLOSED by the model wave
   (commit e5eb263f)**: her export renames the Rigify core to UAL names
   (verified 22/22 literal in the shipped GLB by
   `tests/verify_ual_bones.py`) and she fights clip-driven
   (`screenshots/laura_fight_proof.png`). Successor gap, found by the same
   verification: 8 other wave girls (Tifa, Bayonetta, Lilith, Thrud,
   Master Raven, Cammy, Hsien-Ko, Mileena) carry only partial literal UAL
   coverage — their ARP/tweak deform bones kept source names
   (`pelvis.twk`, `DEF-spine.002`, …). The owed pass is an exporter
   rename-map extension + re-export; full table in
   `league/ANIMATION_MAPPING.md`.
2. **First-export material defects on the hub** — Laura's GLB includes a
   backdrop sheet mesh from her source scene; Cammy's GLB renders untextured
   white in this build. Models are in and recognizable; a clean re-export
   pass (character meshes only, verified materials) is follow-up work under
   the Perfect Base rule.
3. **Golf is a physics stub, not a course** — flight-only integration of
   OpenFairway's force model; bounce/rollout lives in OpenFairway's own
   GolfBall (vendored in `modules/openfairway/game/`) for the full course
   scene follow-up.
4. **Haymaker** is proven at load/instantiate level; it has no screenshot
   yet (the hub, fighter, ragdoll and golf captures were the priority set).
---

## PROCESSING SWEEP — 2026-12-04 (addendum)

Every pull was verified complete and processed standalone (build/run in a
copy; held clones untouched). Full per-repo records live in each repo's
CODE_NOTES.md; logs + screenshots in `builds/processing_sweep/`. Standalone
proofs do NOT change WIRED/INTEGRATED status — nothing was rewired into this
project by the sweep.

**Completeness fixes:** ice-riot LFS materialized (390 files, 53 MB ->
219 MB) · 4th-and-fury LFS materialized (639 files, 81 MB -> 1,250 MB) ·
colyseus submodule `packages/better-call` initialized · Infinity-Fighter
pull completed 35/35 (the 10 files an earlier GitHub 429 stopped, fetched
serially and SHA-verified). LFS pointer scans clean everywhere else.
western-heart's data validates (8/8 JSON, 9/9 GLB); its one gap is Megami's
body GLB, which lives only on a GitHub release (fetch needs a write-capable
connector approval — still owed). KayKit still INCOMING (not landed; the
zip in downloads/ is the Quaternius UAL, a different pack).

**Boots standalone (new proofs):** Jolt HelloWorld · Box2D full unit suite
("All tests passed") · Bullet gtest suites · pitchphys pytest · Junior
Hockey Sim (title screen) · Bygfoot (GTK app) · Blobby Volley 2 (main menu)
· OpenBOR (engine menu) · Paintown (language select; documented meson
build) · Open-Golf (title screen; needs fortify-off build
flags on this platform) · image-tracker (GUI) · MakeHuman (headless) ·
vid2anim (64 tests + CLI) · Colyseus (builds) · Ikemen GO (engine builds
and starts; full boot needs a motif/screenpack the source repo doesn't
ship) · Knight's Waltz ·
Super Bash Folds · Wrestli6game-3 · Breakbones (live gameplay) ·
Infinity-Fighter (live 3D arena) · OpenRowingMonitor (web UI) ·
ragdoll-wrestler · wh-mocap-viewer · Waxline (shipped build + all-GREEN
Node tests) · Throw Hands (full menu over live 3D ring) · Bowdown
(title screen + game server) · OpenClimber (3D climbing scene) ·
godot-active-ragdoll, bounded-buoyancy, haymaker (Godot standalones) ·
4th-and-Fury's web companion (build + headless sim test + browser boot).

**READY-TO-WIRE flags:** Bounded Buoyancy (Godot-native swimming — the
strongest new wiring candidate) · super-bash-folds (boots; already the
standing candidate for a later wiring pass).

**Honest failures / not-runnable-here:** ice-riot (Unreal 5.9) ·
4th-and-Fury game (Unreal) · SLOPArena + Roboxing (Unity 2019.2.14f1) ·
OpenAS (GameMaker IDE) · Free Tennis (2008 OCaml sources vs OCaml 4.14 +
its GTK2 binding lablgtk2 is unpackaged) · Google Research Football (no
wheel for this platform; source build needs Boost/SDL system deps) ·
lhg-baseball (needs the QB64-PE toolchain; official release exists but
couldn't be fetched through this VM's routes — GitHub API rate-limited) ·
OpenFairway standalone dotnet build (NuGet restore hangs in this VM; its
in-project compile proof above stands) · BJJGraph (processing HELD —
execution-risk flag; needs the boss's explicit go-ahead).
