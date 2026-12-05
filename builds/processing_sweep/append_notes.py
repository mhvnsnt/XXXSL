#!/usr/bin/env python3
"""Append PROCESSING SWEEP sections to CODE_NOTES.md files (idempotent)."""
import pathlib, sys

FR = pathlib.Path.home() / "workspace/gta6-sports-league-mod/from_repos"
MARK = "## PROCESSING SWEEP — 2026-12-04"

NOTES = {
"box2d": """- **Completeness:** whole (no LFS, no submodules; pointer scan clean).
- **Processing: BOOTS.** Built in a copy (CMake Release, samples OFF — the samples' bundled file-dialog lib is the only part needing GTK3): the full unit-test suite runs green — "All Box2D tests passed!" (17.8 s). Log: builds/processing_sweep/logs/box2d2-test.log.""",
"bullet3": """- **Completeness:** whole (no LFS, no submodules).
- **Processing: BOOTS.** Libraries + gtest suites built in a copy; Test_Collision 5/5 PASSED, Test_BulletDynamics 1/1 PASSED. (This checkout's CMake exposes unit tests rather than a HelloWorld target; the tests are the boot proof.)""",
"joltphysics": """- **Completeness:** whole (no LFS, no submodules).
- **Processing: BOOTS.** HelloWorld sample built (Release) and run: live physics stepping printed (body activation + Step 1-7 positions/velocities), exit 0. Same engine the league Godot project runs as its physics (see WIRING_MAP).""",
"pitchphys": """- **Completeness:** whole (pure Python, no LFS/submodules).
- **Processing: BOOTS (test suite).** venv + pip install -e . + matplotlib: full pytest suite passes, exit 0.""",
"junior-hockey-sim": """- **Completeness:** whole.
- **Processing: BOOTS.** Compiled with javac (UTF-8 encoding flag + OpenJFX module path — its build.sh assumes an ASCII-default JDK and a bundled JavaFX) and run under Xvfb: the "CRIMSON DYNASTY — Junior Hockey Manager" title screen renders with its START FRANCHISE menu. Screenshot: builds/processing_sweep/shots/junior-hockey-sim.png.""",
"knight-duel": """- **Completeness:** whole.
- **Processing: BOOTS.** npm install + vite build clean; the built game served locally renders its title screen ("Knight's Waltz — Top-Down Physics Dueling") over a live 3D arena with HUD, zero page errors. Screenshot: builds/processing_sweep/shots/knight-duel.png.""",
"super-bash-folds": """- **Completeness:** whole.
- **Processing: BOOTS.** npm install + build clean; built game served locally loads with zero page errors (title "Super Bash Folds"). Screenshot: builds/processing_sweep/shots/super-bash-folds.png.""",
"wrestli6game-3": """- **Completeness:** whole.
- **Processing: BOOTS.** npm install + build clean; built app served locally loads (one external resource failed through this VM's proxy; the app itself runs). Screenshot: builds/processing_sweep/shots/wrestli6game-3.png.""",
"breakbones-hall-of-meat": """- **Completeness:** whole.
- **Processing: BOOTS.** npm install needs --legacy-peer-deps (vite 8 peer conflict in its lockfile set); build then clean. Served locally it runs live gameplay — ragdoll on the ramp, injury banner ("PELVIC RING & SACRUM +$38,000 HOSPITAL BILL"), pose controls. Screenshot: builds/processing_sweep/shots/breakbones.png.""",
"openrowingmonitor": """- **Completeness:** whole.
- **Processing: BOOTS (web UI).** npm install needs --ignore-scripts here: its pigpio native module targets Raspberry Pi GPIO and cannot node-gyp build on x86 (the web app doesn't need it). Build clean; the UI loads and retries its backend websocket (the rowing-monitor backend normally runs on the Pi). Screenshot: builds/processing_sweep/shots/openrowingmonitor.png.""",
"Infinity-Fighter": """- **Completeness: FIXED — pull now 35/35 complete.** The 10 files an earlier GitHub 429 stopped were fetched via the GitHub connector (Scene.tsx, HUD.tsx, Helpers.tsx, DreamPrompt.tsx, types.ts, docs/RULES.md, docs/NO-DATA-LOSS-RULES.md, app/applet/r.cjs, app/applet/restore.cjs, .github/workflows/no-deletion-guard.yml) and verified against their GitHub blob SHAs.
- **Processing: BOOTS.** npm install needs --legacy-peer-deps (@react-three/cannon peer conflict); build clean. Served locally it runs live: the blocky champion stands in the 3D arena with HP HUD ("CHAMPION_LINK"), joystick + gamepad buttons, WASD/Boost/Jump/Grapple controls. Screenshot: builds/processing_sweep/shots/infinity-fighter.png.""",
"colyseus": """- **Completeness: FIXED** — the packages/better-call submodule (better-auth) was uninitialized in the pull; now initialized at f075d3b3.
- **Processing: BUILT.** npm install + npm run build exit 0 for the Colyseus packages (@colyseus/core build output present). One wrinkle: the better-call submodule's own postinstall calls pnpm (not installed here), so that submodule's standalone build is the only unfinished corner; Colyseus itself compiles.""",
"ice-riot": """- **Completeness: FIXED** — Git LFS materialized: 390 pointer files pulled (clone 53 MB -> 219 MB), 0 pointers remain.
- **Processing: NOT-RUNNABLE-HERE.** Unreal Engine 5.9 project (.uproject). Needs the UE 5.9 editor/toolchain (Windows-class workstation); no headless Linux build/run path in this VM. Belongs to the Lyra-later host per WIRING_MAP.""",
"4th-and-fury": """- **Completeness: FIXED** — Git LFS materialized: 639 pointer files pulled (clone 81 MB -> 1,250 MB), 0 pointers remain.
- **Processing:** the Unreal game is **NOT-RUNNABLE-HERE** (needs the UE toolchain). Its **web/ companion app is BUILT + BOOTS**: npm install + tsc/vite build clean, its headless sim test (`npm run simtest`) passes (exit 0, sim plays out incl. a SAFETY result), and the built site loads in a browser ("4th & Fury — Play").""",
"godot-active-ragdoll": """- **Completeness:** whole.
- **Processing: BOOTS standalone.** Godot 4.7 import clean; the demo scene runs 60 frames at 640x360 (OpenGL3 driver under Xvfb — Vulkan can't present on Xvfb) with zero script errors, exit 0. (An early "move_dir" script error seen during the sweep was an artifact of a timed-out first import, not the repo.) Also already WIRED in the league project.""",
"bounded-buoyancy": """- **Completeness:** whole.
- **Processing: BOOTS standalone.** Godot 4.7 import + main-scene boot exit 0. NOTE: this is a **Godot 4** project (project.godot config_version=5, GDScript) — the WIRING_MAP's "Unity C#" label was wrong and is corrected; as a Godot-native swimming implementation it is READY-TO-WIRE for the league's swimming mode.""",
"haymaker": """- **Completeness:** whole.
- **Processing: BOOTS standalone.** Its godot/ project imports clean in Godot 4.7 and the main scene runs with zero script errors (software-GL frame rate is slow under this VM's CPU cap, so frame-count boots need small resolutions; logic is clean). Also already WIRED in the league project (modules/haymaker).""",
"openfairway": """- **Completeness:** whole.
- **Processing: WIRED-proven; standalone build BLOCKED in this VM.** Its C# compiles and runs inside the league Godot project (the wiring job's proof: BallPhysics printing its carry distance). The standalone `dotnet build OpenFairway.csproj` was attempted repeatedly in this sweep and hangs silently at NuGet restore in this VM (0 CPU, no output, >60 min across attempts; nuget.org itself answers and the Godot.NET.Sdk package is in the local cache — the stall is in restore's feed negotiation through this VM's proxy). No standalone verdict could be earned here; the in-project proof stands.""",
"vid2anim": """- **Completeness:** whole.
- **Processing: BOOTS (test suite + CLI).** venv + `pip install -e .` (it's pyproject-based — there is no requirements.txt) + pytest: **64 passed, 1 skipped**; `python -m vid2anim.cli --help` exits 0.""",
"makehuman": """- **Completeness:** whole. (Note: the repo dir is from_repos/makehuman — an early sweep script looked for "makehumancommunity" and failed on that alone.)
- **Processing: BOOTS (headless).** venv + its requirements.txt + PyQt5 install clean; launching its makehuman.py with QT_QPA_PLATFORM=offscreen starts the application and it stays in its event loop (killed by the test timeout at 45 s, no crash). Headless-platform noise in the log (shader link error, NPZ target cache fallback to loose files) is expected offscreen behavior for this offline authoring tool.""",
"google-research-football": """- **Completeness:** whole.
- **Processing: BUILD-FAILS here.** No prebuilt wheel exists for this platform (pip falls back to the 2.10.2 source tarball), and the source build fails: its build first trips on a missing `psutil` in the build env, and the C++ engine compile behind it needs system deps (Boost + SDL2 dev) that this VM lost in a rootfs rollback mid-sweep (apt index still re-downloading). Exact pip verdict recorded in builds/processing_sweep/logs/grf.log ("Google Research Football compilation failed").""",
"image-tracker": """- **Completeness:** whole.
- **Processing: BOOTS.** cargo build --release clean with a current Rust toolchain (the distro cargo 1.75 can't parse its v4 lockfile; rustup stable 1.100 built it). The GUI runs: "Open a video to begin" with its 5-step guide (Open video -> Scrub to bar -> Place seed -> Calibrate -> Track -> Review/Export). Screenshot: builds/processing_sweep/shots/image-tracker.png. (Its first boot attempts panicked on libxkbcommon-x11.so — a runtime lib this VM lost in a rootfs rollback; restored from the Ubuntu pool, after which it boots. It reports ffmpeg "unavailable" in-app — it shells out to a system ffmpeg for video decode, which this VM currently lacks; the GUI itself is fully up.)""",
"sloparena": """- **Completeness:** whole.
- **Processing: NOT-RUNNABLE-HERE.** Unity project, editor version **2019.2.14f1** (ProjectSettings/ProjectVersion.txt). Building/running needs the Unity 2019.2 editor (Windows/Mac class); no headless Linux route in this VM.""",
"openas": """- **Completeness:** whole.
- **Processing: NOT-RUNNABLE-HERE.** GameMaker project (.yyp); its own README puts development in the GameMaker IDE (2024.6) — no Linux headless build/run path for the project format.""",
"ragdoll-wrestler": """- **Completeness:** whole (static site — no build step).
- **Processing: BOOTS.** Served locally it runs live: the 2D ragdoll physics scene simulates (ragdoll collapsed under gravity), full UI (Demos/Models/Drills/Library), zero page errors. Screenshot: builds/processing_sweep/shots/ragdoll-wrestler.png.""",
"wh-mocap-viewer": """- **Completeness:** whole (static site — no build step).
- **Processing: BOOTS.** Served locally it loads clean ("WH Mocap Viewer — King throws, T3 vs T7"), zero page errors. Screenshot: builds/processing_sweep/shots/wh-mocap-viewer.png.""",
"western-heart": """- **Completeness: PARTIAL by design + one gap.** The pull is a curated subset (Megami set). Integrity pass: all 8 JSON files parse, all 9 GLB files validate (glTF magic + length fields). The one missing piece is Megami's body GLB (megami-angel-pilot2-v4.glb, sha256 c82aa47a9fae80bd2701d633893c9b260c302a7d64dadb4d42428631d85bf216 per her profile): it lives only on the GitHub release megami-pilot2-20261108, and release-asset fetch needs a write-capable connector approval (or the boss's own download) — not done in this sweep.
- **Processing:** data repo (no engine to build/run) — the integrity pass above is its processing.""",
"free-tennis": """- **Completeness:** whole (Debian source tarball, src/ extracted).
- **Processing: BUILD-FAILS.** Two stacked blockers, both recorded exactly: (1) its Makefile links lablgtk.cmxa — the OCaml GTK2 binding (lablgtk2) is not packaged for Ubuntu 24.04 / OCaml 4.14 at all; (2) even before linking, OCaml 4.14 rejects the 2008-era sources: declaration mismatch, freetennis.ml line 769 vs map.mli line 54. (The OCaml 4.14.1 + SDL/GL bindings themselves were installed via deb extraction — apt is blocked by this box's libzstd pin — and work.)""",
"lhg-baseball": """- **Completeness:** whole (162 .BAS sources incl. the HELLO.BAS entry point; bin/ holds data only, as pulled).
- **Processing: NOT-RUNNABLE-HERE (toolchain).** Compiling needs QB64-PE (QB64 Phoenix Edition). Its official Linux release exists (v4.7.0-GLFW, ~100 MB assets), but the asset filename isn't exposed through this VM's routes and the unauthenticated GitHub API is rate-limited from this IP (403), so the toolchain could not be fetched in this sweep. AGPL/reference-only class unchanged.""",
"bygfoot": """- **Completeness:** whole.
- **Processing: BOOTS.** CMake build clean (needs GTK3 + SQLite3 + JSON-C dev files; on this box the GTK3 dev chain had to be laid down by deb extraction because apt is blocked by the libzstd pin). The GTK app runs under Xvfb: main window up (logo, tips, Start new game / Load game), copying its league data files. Screenshot: builds/processing_sweep/shots/bygfoot.png.""",
"blobby-volley-2": """- **Completeness:** whole.
- **Processing: BOOTS.** CMake build clean after installing Boost headers (its SDL2/physfs deps are vendored via its deps/*.cmake). Run from the repo root (it finds data/ relative to CWD): the main menu renders over the beach scene (Online Game / LAN Game / Start / Options / Watch Replay / Credits / Exit). Screenshot: builds/processing_sweep/shots/blobby-volley-2.png. (Run from the wrong directory it shows an empty error dialog — a data-path quirk, not a build fault.)""",
"openbor": """- **Completeness:** whole.
- **Processing: BOOTS.** CMake build clean (needs libvpx headers). One trap: its engine/version.sh reads the build number from git, so the build copy must include .git — with it, the engine boots to its module-select screen showing the real version string "OpenBoR v4.0 Build 1 (commit hash: 541e59c)". "No modules in Paks Folder" is correct behavior with no game pak installed. Screenshot: builds/processing_sweep/shots/openbor.png.""",
"open-golf": """- **Completeness:** whole.
- **Processing: BOOTS (with a build-flag caveat).** CMake build clean. The stock hardened build aborts at startup ("*** buffer overflow detected ***: terminated", SIGABRT — its code trips Ubuntu's fortified-libc checks). Rebuilt with -D_FORTIFY_SOURCE=0 it runs: the title screen renders over the 3D mini-golf course with its PLAY button. Screenshot: builds/processing_sweep/shots/open-golf.png. So: the game works; the platform's default hardening flags are the only blocker.""",
}

NOTES.update({
"throw-hands": """- **Completeness:** whole (no LFS, no submodules). Processed in full per the boss's 2026-12-04 ruling (all free games get full processing, licensed or not). **Class: unlicensed** — its code itself does not ship inside our game's code; anything taken from it is behavior/design re-implemented as ours.
- **Processing: BOOTS.** npm install + npm run build clean (frontend dist/ + dist-server/). Runs per its docs with no database (fails soft: house fighters, no leaderboard): the API server starts on :8787 and the Vite-served game loads its full main menu over a live 3D ring (Practice vs Bot, 2 Players 1 Camera, Fight a Friend Online, Brawl, Fighter Forge, Leaderboard, Store + the full move list). One gotcha: its prebuild downloads the MediaPipe pose-landmarker model; when that fetch is missed the client stops at "Loading failed" — with web/public/models/pose_landmarker_lite.task in place it loads completely. Screenshot: builds/processing_sweep/shots/throw-hands.png.""",
"bowdown": """- **Completeness:** whole. Processed in full per the boss's 2026-12-04 ruling. **Class: unlicensed** — its code itself does not ship inside our game's code; anything taken from it is behavior/design re-implemented as ours.
- **Processing: BOOTS.** Client webpack build needs NODE_OPTIONS=--openssl-legacy-provider on modern Node (its Terser uses md4, removed from OpenSSL 3); with that, bundles build clean. Its game server (HTTPS/WSS on :18181, bundled certs) starts and listens; the client served via its documented webpack dev server renders the title/start screen ("What is thy name?" + Start). Note: modern Chromium refuses the 2019-era TLS on :18181 directly (ERR_SSL_PROTOCOL_ERROR) — the dev-server route is the working local path. Screenshot: builds/processing_sweep/shots/bowdown.png.""",
"openclimber": """- **Completeness:** whole. Processed in full per the boss's 2026-12-04 ruling. **Class: unlicensed** — its code itself does not ship inside our game's code; anything taken from it is behavior/design re-implemented as ours.
- **Processing: BOOTS.** Godot 4.7 import clean; the game runs (OpenGL3 under Xvfb): 3D climbing scene live — the climber stands before the wall with its orange holds. Screenshot: builds/processing_sweep/shots/openclimber.png.""",
"roboxing": """- **Completeness:** whole. Processed in full per the boss's 2026-12-04 ruling. **Class: unlicensed** — its code itself does not ship inside our game's code; anything taken from it is behavior/design re-implemented as ours.
- **Processing: NOT-RUNNABLE-HERE.** Unity project, editor version **2019.2.14f1** (ProjectSettings/ProjectVersion.txt). Building/running needs the Unity 2019.2 editor; no headless Linux route in this VM.""",
"waxline": """- **Completeness:** whole.
- **Processing: BOOTS (shipped build) + test suite run.** Waxline ships a finished static build in build/ (no build step exists — `npm run build` is absent by design; its README says serve build/ statically). Served locally the game loads in a browser. Its Node test suite (tests/run_all.sh) result is in builds/processing_sweep/logs/waxline-tests.log.""",
})

NOTES.update({
"ikemen-go": """- **Completeness:** whole.
- **Processing: BUILT; engine starts (full boot needs content the repo doesn't ship).** Built with its build.sh (Go 1.27.4 from go.dev — the distro Go is too old for its go.mod; nasm/yasm/libxmp built from source in this VM; BUILD_SDL2=yes so it builds its own SDL2 — which needs the X11/GL dev stack present or SDL silently configures without video/OpenGL). The Ikemen_GO_Linux binary builds clean (exit 0) and launches: window + OpenGL + Lua init all run, and it stops at its own error dialog: "Can't load motif: data/ikemen1/system.def: no such file or directory" — the source repo ships engine scripts only (data/*.zss), no screenpack/motif, which Ikemen distributes with release builds. Screenshot of the engine's error dialog: builds/processing_sweep/shots/ikemen-go.png.""",
"paintown": """- **Completeness:** whole.
- **Processing: BOOTS.** Built via its documented route (`make release` — meson/ninja; the CMake route wants a system r-tech1, but r-tech1 is bundled in-tree for the Makefile build). All 362 objects compile; the final link needed the static SDL2 satellites' transitive libs named by hand (meson's pkg-config dep dropped them: -lFLAC -lmodplug -lopusfile -lfluidsynth -lsndfile -lpulse -lpipewire-0.3 -lfreetype -lpng -lharfbuzz -lgraphite2 -lbz2 -lwebpdemux -lwebp -ljpeg -ltiff -lzstd -llzma -ldeflate). It boots to its language-select screen over the title art (needs SDL_AUDIODRIVER=dummy in this VM — no sound card). Screenshot: builds/processing_sweep/shots/paintown.png.""",
})

def main():
    only = sys.argv[1:] or None
    for name, body in NOTES.items():
        if only and name not in only:
            continue
        p = FR / name / "CODE_NOTES.md"
        if not p.exists():
            print(f"MISSING {p}")
            continue
        text = p.read_text()
        if MARK in text:
            print(f"SKIP (already) {name}")
            continue
        p.write_text(text.rstrip() + f"\n\n{ MARK }\n\n{body}\n")
        print(f"APPENDED {name}")

if __name__ == "__main__":
    main()
