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
· OpenBOR (engine menu) · Open-Golf (title screen; needs fortify-off build
flags on this platform) · image-tracker (GUI) · MakeHuman (headless) ·
vid2anim (64 tests + CLI) · Colyseus (builds) · Knight's Waltz ·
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
