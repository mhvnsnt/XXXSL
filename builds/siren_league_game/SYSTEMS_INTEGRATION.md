# SYSTEMS INTEGRATION — every pulled game: in? working? what we use from it

Boss's order, 2026-12-04: get everything from 3d-fighter and ALL the other
pulled games 100% pulled in AND WORKING in our game; the characters that
came with those games go to the BACK END as creator/reference material and
choosable test extras; OUR girls' models use those games' fighting styles,
animations, movements, and sports systems.

This is the per-game ledger for that order. `WIRING_MAP.md` is the wiring
detail; the 2026-12-04 processing sweep (per-repo `CODE_NOTES.md` +
`builds/processing_sweep/`) is the standalone proof base — not redone here.
Back-end registry: `backend/stock_characters_backend.json` (35 stock
characters, all `role: "reference"`, none in the league roster).
Animation bridge: `league/ANIMATION_MAPPING.md`.

Status words — **WIRED**: runs inside this Godot project, proof named.
**INTEGRATED**: its data/logic is in use by this project or a sibling host.
**STANDALONE-PROVEN**: 100% in (complete clone) and builds/boots on its own
stack; in this host it is a design/data reference with the reason named.
**PC-ROUTE**: cannot run in this VM at all; the boss's-PC route is written
below instead of forcing it.

---

## The ready-made base rule (boss's standing rule, applied)

No hand-built menus, windows, submenus, layouts, HUDs, HUD/UI art, or game
art. Everything visual in the base comes from the pulled sources, mixed
into the one Godot project; hand-building is only for gaps no source
covers, and every gap is named. This integration pass itself built **no**
menus, HUDs, or art — its new files are data registries, vendored source
addons, tests, and docs.

**UI/art provenance in the base today:**

| Layer | Source (not hand-built) |
|---|---|
| Menus, character select, VS screen, fight HUD, cutins, portraits | 3d-fighter's own UI (`modules/fighter3d/assets/ui/`, its scenes) |
| Boxing screens + HUD | Haymaker's own scenes/UI in its module |
| Stages / arenas | 3d-fighter's 8 stages (its own art); Kenney city-kit-roads (CC0) venue dressing in `assets/venue_kenney/` |
| Hub presentation | Data displays over LeagueData (roster/stats/mode doors) dressed with the Kenney kit — no drawn art |
| Character models + animation | Our girls' own source models (model wave); Quaternius UAL (CC0) clip shelf; stock characters keep their home modules' own art |
| Fonts | The project font library (pulled fonts — see the repo's FONT_LIBRARY); team wordmarks per the boss's own rulings (e.g. the HellHounds LA wordmark is the original jersey art) |
| Grapple/team systems | Our data/code on BJJGraph's structure + league_contact math — systems, not art |

**Named gaps (no pulled source covers them — hand-build allowed, not yet
built unless noted):**

- **Swimming race presentation** (start blocks, lane UI, results board):
  Bounded Buoyancy ships water/physics demos only — no race UI exists in
  any pull. When built, it reuses fighter/haymaker HUD parts first.
- **Team-vs-team wrapper screens** (Godot `league/team_battle/`): the
  wrapper logic is ours (code); its on-screen elements are assembled from
  the fighter module's HUD parts, not new art.
- **League data tables** (roster/stats displays): rendered from LeagueData
  — data presentation, no art assets to source.

---

## The fighting core

### 3d-fighter (MIT code / CC BY 4.0 assets) — WIRED, 100% in
- Completeness audited file-by-file by the earlier job: 0 unexplained
  missing; standalone config preserved under `modules/fighter3d/standalone/`.
- Working in-project: title, select, fights, rollback netcode + lobby
  code present. Proofs: `screenshots/charselect.png`, `fight_stock.png`,
  `fighter3d_select.png`, `laura_fight_proof.png`.
- What our game uses: the fight engine itself — its movesets are data
  (12 shared normals + archetype signatures + two-part supers) and its
  clips are UAL-track animations, so league girls with UAL bones fight in
  its styles (see ANIMATION_MAPPING.md).
- Stock characters → back end: 8 fighters in
  `modules/fighter3d/data/reference_roster.json` +
  `STOCK_FIGHTERS_REFERENCE.md` (archetype templates + test opponents).

### Haymaker (MIT) — WIRED
- In: `modules/haymaker/` + `Game` autoload. Proof: load test
  load+instantiate; standalone boot (sweep).
- What we use: boxing match structure — round flow and boss-pattern
  opponents (tell/impact/recover pattern books) as the boxing ladder's AI
  design.
- Stock characters → back end: 13 named boxers (Goldie Voltage, Nico
  "Nightshift" Navarro, Atlas "Undertow" Reed, Vera Velvet, Duke
  Doubletake, Sylvie "Slipstream" Sloane, Cassian "Saint" Sterling,
  Jaison "Black Tie" Mercer, Hunter "Redline" Mercer, Fruit Tycoon,
  Bruiser Baxter, Twitch, Anvil) registered in the central registry with
  their pattern-book purpose; playable as test opponents in the module.

### godot-active-ragdoll (MIT) — WIRED
- `addons/active_ragdoll/` + `modules/ragdoll_demo/`. Proof:
  `screenshots/ragdoll.png`. What we use: the contact/knockdown layer —
  procedural physical-bone motion that works on any rig, no clips needed.

### Super Bash Folds (MIT; fighter packs CC0) — DATA-WIRED (assessed)
- A browser/TypeScript platform fighter: its runtime cannot execute
  inside Godot, so the wireable layer is its data. Wired this pass:
  `modules/super_bash_folds/data/backend_roster.json` (all 14 stock
  fighters parsed from their own pack files) + its fighter-pack schema
  (`data/fighter.schema.json`) as the creator-format reference; both are
  parsed by the load test. Full assessment: its VENDORED_NOTES.md.
- Standalone proof: sweep (boots, zero page errors).
- What we use: grab/throw design vocabulary + the fighter-pack-as-data
  format (50 animation roles per fighter) for a future brawl side mode.
- Stock characters → back end: the 14 CC0 prototypes (KayKit Knight,
  Quaternius Ranger, George, Platformer, Wolf, Cactus, Yeti, RGS Stick,
  Dark Knight 2D, Knight Hero, Kenney Toon, RGS Prototype, Hormelz Melee,
  Hormelz Knight) — choosable-extra references, never league members.

### Ikemen GO (MIT) — STANDALONE-PROVEN (engine only)
- Builds and starts (sweep); ships no motif/screenpack and **no
  characters** — nothing to register. What we use: 2D fight-engine design
  reference (move parsing, round/state structure) for the fighter.

### OpenBOR (BSD-3) / Paintown (BSD-3) — STANDALONE-PROVEN (engines only)
- Both boot (sweep: OpenBOR engine menu, Paintown language select).
  Neither clone ships characters (OpenBOR: no paks; Paintown: no chars —
  third-party MUGEN characters are outside its license, never pulled).
- What we use: brawler/throw vocabulary and data-driven move formats as
  design reference for street-fight/brawl modes.

## Sports systems

### Bounded Buoyancy (MIT) — WIRED (this pass)
- The READY-TO-WIRE swimming candidate from the sweep, now vendored whole:
  `addons/bounded_buoyancy/` (full addon + demos) +
  `addons/bounded_buoyancy_native/` (native kernel, Linux/Windows
  binaries). What we use: the swimming mode's water layer — buoyancy with
  submerged added-mass in the inertia, so swimmers float at the right
  depth and right themselves.
- Proof: `modules/swimming/swim_test.tscn` — real physics, 4/4 PASS
  (floater settles y=-0.07, riser rises to y=0.30, sinker sinks);
  demo scenes load-checked in the load test. Module notes:
  `modules/swimming/README.md`. Still BUILD on top: stroke animation,
  per-limb drag, race rules.

### GameplayFootball + Blunted2 (Unlicense) — STANDALONE-PROVEN, INTEGRATED as design
- 100% in and a match plays (sibling job: built clean, two recorded
  matches, stills in `builds/gameplayfootball/media/`). It is a SOCCER
  game (per the boss's tagging rule) — its value here is the match brain:
  team AI, ball physics, league database structure. Runs standalone, not
  inside Godot (C++/own engine). No characters registered (squads are
  data rows in its own database).

### Google Research Football (Apache-2.0) — MAP-ONLY here
- Soccer AI/RL design reference. Build-fails in this VM (no wheel for the
  platform; source build needs Boost/SDL system deps) — named in its
  CODE_NOTES. PC-route: a Linux box with the documented deps, or its
  Docker image.

### OpenFairway (MIT) — WIRED
- Golf flight physics in-project (`addons/openfairway/` C# compiles 0
  errors; `scenes/golf_stub.tscn` prints a 77.9 m carry). Full course is
  the follow-up; its own GolfBall is vendored for it.

### Junior Hockey Sim (MIT) — STANDALONE-PROVEN
- Boots (title screen, sweep). What we use: franchise/career structure
  (season/playoffs/draft/trades/FA) as the career-mode design donor.
  Fictional generated teams — no characters registered.

### Bygfoot (GPL-2) — STANDALONE-PROVEN, reference only
- Boots (GTK app, sweep). Career-structure reference; copyleft — no code
  ported. Team/country data only, no characters.

### Blobby Volley 2 (GPL-2) — STANDALONE-PROVEN, reference only
- Boots (main menu, sweep). The only real open volleyball game — design
  reference for the volleyball lane; copyleft, no code ported.

### pitchphys (MIT) — STANDALONE-PROVEN
- Full pytest suite passes (sweep). Baseball pitch-physics reference data
  for the baseball lane.

### Knight's Waltz / knight-duel (GPL-3) — STANDALONE-PROVEN, reference only
- Boots (sweep). Physics sword-dueling = fencing-adjacent checklist;
  copyleft, no code ported. Two generic knights, no named characters.

### Waxline (MIT) — STANDALONE-PROVEN
- Ships a finished static build; loads in browser, Node tests all green
  (sweep). Skateboarding design reference (clean-room documented).

### Open Golf (MIT) — STANDALONE-PROVEN
- Boots (title screen, sweep; needs fortify-off build flags here). Golf
  in this host is covered by OpenFairway; this is the minigolf reference.

## Physics / engine layer

### Jolt (MIT) — INTEGRATED
- The project's physics engine (Godot's built-in Jolt = the pulled repo's
  engine). Sweep proof: its HelloWorld runs live physics steps.
### Bullet (zlib) — STANDALONE-PROVEN
- gtest suites pass (sweep). FiveM-side physics reference; this host runs
  Jolt.
### Box2D (MIT) — STANDALONE-PROVEN
- Full unit suite passes (sweep). 2D physics — reference only in a 3D host.

## Netplay / pipeline / tools

### Colyseus (MIT) — STANDALONE-PROVEN
- Monorepo builds (sweep; submodule completed this sweep). Netplay rooms/
  matchmaking design for the later netplay phase — a server stack, not a
  Godot plugin.
### vid2anim (MIT) — STANDALONE-PROVEN
- 64 tests pass + CLI (sweep). The video→BVH tool that feeds the mocap
  retarget pipeline (see ANIMATION_MAPPING.md).
### MediaPipe (Apache-2.0) — ON DISK (downloads/)
- Pose-landmarker bundles for the same pipeline. Offline tool, not a
  runtime module.
### MakeHuman (code AGPL-3.0, exports CC0) — STANDALONE-PROVEN
- Launches headless (sweep). Offline character-authoring pipeline tool.
### image-tracker (MIT) — STANDALONE-PROVEN
- Rust GUI boots (sweep). Weightlifting bar-path analysis — offline
  reference for the lifting lane.
### OpenRowingMonitor (GPL-3) — STANDALONE-PROVEN
- Web UI boots (sweep). Rowing telemetry — offline analysis reference.
### wh-mocap-viewer (boss's own) — INTEGRATED
- Boots clean (sweep). Its paired throw clips are the designated retarget
  source for paired slams (FiveM `league_contact` upgrade + Godot BVH
  route — see ANIMATION_MAPPING.md).
### CMU mocap library — ON DISK, INTEGRATED as shelf
- 2,514 .amc + 112 .asf in `downloads/`; feeds the same retarget pipeline.

## Study shelf (unlicensed — processed fully per the boss's ruling)

Per the boss's 2026-12-04 definition ("open source" = all free stuff,
licensed or not), the sweep processed all four in full. Their code does
not ship inside our game; what carries over is behavior/design,
re-implemented as ours (their class note, recorded in WIRING_MAP).

| Game | State | What we take |
|---|---|---|
| Throw Hands | BOOTS (full menu over live 3D ring, sweep) | 3D octagon MMA shape: webcam-body control + grappling design. Its bundled clips are Quaternius CC0 = the UAL set already wired. |
| OpenClimber | BOOTS (3D climbing scene, sweep) | Climbing movement design. |
| Bowdown | BOOTS (title + game server, sweep) | Multiplayer archery design. |
| Roboxing | PC-ROUTE (Unity 2019.2.14f1) | Boxing-with-robots design; needs the Unity editor (below). |

## NOT-RUNNABLE-HERE — PC routes (not forced)

| Game | Engine | Route on the boss's PC |
|---|---|---|
| SLOPArena | Unity **2019.2.14f1** | Install Unity Hub + the exact 2019.2.14f1 editor, open `from_repos/sloparena/`, let it import, press Play. Its grab-as-engine-primitive design is the platform-fighter reference until then. |
| Roboxing | Unity **2019.2.14f1** | Same editor install; open `from_repos/study_only/` Roboxing project and Play. |
| ice-riot | Unreal Engine **5.9** | Install Epic Launcher + UE 5.9, open the .uproject in `from_repos/ice-riot/`, build/Play. Long-term it belongs to the Lyra/UE host, not Godot. Its fight system (anger meter, drop-the-gloves) + one-shared-skeleton generation pipeline are documented design takeaways in its CODE_NOTES. |
| 4th & Fury (game) | Unreal | Same UE route. Its `web/` companion is already STANDALONE-PROVEN here (builds, sim test passes, boots in browser). STUDY-ONLY class: no license file in the repo. |
| OpenAS | GameMaker (IDE 2024.6) | Install GameMaker on PC, open the project, run. Here it is a track-event checklist only (GPL-3). |
| lhg-baseball | QB64-PE toolchain | Official QB64-PE v4.7.0-GLFW Linux release exists; fetch on PC (this VM's GitHub API route is rate-limited) and build per its README. AGPL — reference only regardless. |
| Free Tennis | OCaml (2008 sources) | Needs OCaml 4.14-compatible patches + lablgtk2 (unpackaged here). PC route: an OCaml 4.x + GTK2 dev environment, or accept the documented reference-only status (GPL-2). |
| Google Research Football | C++/Python | Linux with Boost/SDL dev packages (or its Docker image) per its README; RL environment, design reference only here. |

## Boss's own repos (not pulled-game stock)

Infinity-Fighter (pull completed 35/35 by the sweep; boots standalone —
live 3D arena), ragdoll-wrestler (boots), Wrestli6game-3 (boots),
breakbones-hall-of-meat (boots — live gameplay, injury system firing),
western-heart/Megami (character + physics DATA for the model pipeline;
her 59 MB body GLB still lives only on a GitHub release — fetch is a
boss-side download or write-capable approval, still owed). These are the
boss's own IP in their own stacks — design/data references here, and not
registered in the stock-character back end.

## Named but not pulled

- **UMA 3** (MIT) — create-a-player suite; clones died 3× in the pull
  waves; get-it steps in SPORTS_SYSTEMS_PULL.md (boss's PC clone or the
  free Asset Store package). Unity-based — MAP-ONLY here regardless.
- **KayKit packs** (CC0) — INCOMING: itch $0 claim needs the boss's email
  tap; on arrival they wire into `anim_shelf/kaykit/` (see
  ANIMATION_MAPPING.md).
- **ZenGM** — not open source by its own LICENSE; career-design reference
  only, no code on disk.
- **longtail-football** — boss-rejected as a game (trivia drive); dropped,
  not a deliverable. Only its field/route/throw structure informed the
  football design.
- **BJJGraph** — its position-graph STRUCTURE is already integrated as our
  own data (`league/grapple_graph.json`, load-tested). The repo itself
  was flagged by an execution-risk check during the sweep and its
  processing was held pending the boss's explicit go-ahead — that status
  is recorded in its CODE_NOTES, not papered over.

## Counts (honest)

- **WIRED in this project: 8** — 3d-fighter, haymaker, godot-active-
  ragdoll, openfairway, phantom_camera (dependency), Quaternius UAL,
  **Bounded Buoyancy (new)**, **Super Bash Folds data layer (new)**.
- **INTEGRATED: 5** — Jolt, BJJGraph structure, Kenney venue kit,
  wh-mocap-viewer, CMU mocap shelf.
- **STANDALONE-PROVEN: 20+** — every other processed pull boots/builds on
  its own stack per the sweep (list in WIRING_MAP's sweep addendum).
- **PC-ROUTE: 7** — SLOPArena, Roboxing, ice-riot, 4th & Fury game,
  OpenAS, lhg-baseball, Free Tennis (+ GRF build-deps).
- **INCOMING: 1** — KayKit.
- **Back-end stock characters registered: 35** (8 + 13 + 14), all
  role=reference; zero are league members.
