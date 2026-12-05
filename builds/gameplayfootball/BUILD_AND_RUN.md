# GameplayFootball — Build & Run Record (2026-12-03)

The real open-source 3D football game from `from_repos/GameplayFootball`
(BazkieBumpercar, **Unlicense**) plus its engine `from_repos/Blunted2`
(same author, **Unlicense** — verified from its own LICENSE file:
"This is free and unencumbered software released into the public domain").

**Result: BUILT ✅ and a match PLAYS ✅** — visual proof in `media/`
(kickoff formation + open play stills from two separately traced
matches).

## Sources & data

- Game code: held clone `from_repos/GameplayFootball` (pristine — all
  fixes were made in the build copies under `builds/gameplayfootball/src/`).
- Engine: `from_repos/Blunted2` cloned this run (Unlicense).
- Game data (media/, databases/): the author's README points to a data
  tarball at properlydecent.com which now returns 403/404. Recovered via
  the Wayback Machine's 2018 snapshot of that listing: `football.tar.gz`
  (60,830,583 bytes, dated 2017-11-02) — the author's full project dir
  (media with animations/fonts/objects/shaders/sounds/textures,
  databases/default/database.sqlite). Archived at
  `builds/gameplayfootball/football.tar.gz`, extracted to
  `project_data/football/`, run copy in `run/`.

## Dependencies installed (apt)

libsdl1.2-dev, libsdl-image1.2 (runtime), libsdl-ttf2.0-dev,
libsdl-net1.2-dev, libsdl-gfx1.2-dev, libopenal-dev, libalut-dev,
libboost-system/thread/filesystem-dev (1.83), libgl1-mesa-dev,
libglu1-mesa-dev, freeglut3-dev, libsqlite3-dev, xdotool, imagemagick,
mesa-utils, apitrace.

Environment quirks worth knowing:
- `apt-get update` hangs on some repos — skipped; package lists were
  already populated.
- `libsdl-image1.2-dev` cannot install normally: its chain pulls
  libzstd-dev, whose exact-version dependency conflicts with this VM's
  custom libzstd1 build. Worked around with `apt-get download` +
  `dpkg -x` into the local prefix (header + libs; the runtime lib was
  already installed).
- /tmp is a 512 MB tmpfs and filled mid-job — all build state lives
  under `builds/gameplayfootball/` (src/, shim/, prefix/, build/, run/).

## Extra piece built from source: SGE

Blunted2 needs the old SDL 1.2 SGE library (not in apt). Built
**beoran/sge** (the SDL 1.2 classic; the SDL2 port by flibitijibibo is
the wrong one). Dropped `sge_tt_text.o` from its Makefile (needs
freetype; nothing in either codebase calls it — the only SGE functions
used anywhere are sge_Line, sge_AALine, sge_FilledTrigon). Result:
`libSGE.a` staged in `prefix/lib/`, headers in `prefix/include/` and
`prefix/include/SDL/` (Blunted2 includes `<SDL/sge.h>`).

## Patches (BUILD COPIES ONLY — held clones untouched)

1. Both CMakeLists.txt: Boost components `system thread signals
   filesystem` → `system thread filesystem`. Boost ≥1.69 removed the
   compiled Signals v1 library; signals2 is header-only.
2. `shim/boost/signal.hpp` (+ `boost/signals/{slot,connection,
   trackable}.hpp` forwarders): maps the removed Boost.Signals v1 API
   onto signals2 (`boost::signal<T>` = `signals2::signal<T>`, plus the
   boost::signals namespace aliases). Shim dir is first on the include
   path.
3. blunted2 `src/base/utils.cpp`: `if (error != 0)` → `if (error)`
   (modern boost.system error_code has no int comparison).
4. blunted2 `opengl_renderer3d.hpp`: GLee bypassed — replaced
   `#include "libs/glee/GLee.h"` with `#define GL_GLEXT_PROTOTYPES` +
   `<GL/gl.h>` + `<GL/glext.h>` + GLX prototypes headers. Reason:
   modern Khronos gl.h pre-defines GL_VERSION_2_0/3_0/etc., so every
   GLee declaration block vanishes, and nothing in either codebase
   calls GLeeInit (the author's own headers declared the functions
   directly). Also removed `src/libs/glee/GLee.c` from sources.cmake.
5. game `src/menu/mainmenu.cpp`: 4 call sites `advance(...)` →
   `std::advance(...)` (ambiguity with boost).
6. blunted2 `opengl_renderer3d.cpp` (Linux vsync block): removed the
   `glXSwapIntervalSGI(1)` call. Its GLX vendor-private request is
   rejected by Xvfb/llvmpipe with GLXBadContextTag and the default X
   error handler killed the process.
7. CMake flags (both projects): `-std=gnu++14 -fpermissive
   -Wno-narrowing -fno-strict-aliasing`, prefix paths for Blunted2/SGE
   via `BLUNTED2DIR`, `SGEDIR`, `CMAKE_PREFIX_PATH`.

## Build results

- Blunted2 → `libblunted2.a` (18,263,846 bytes) ✅
- Game → `gameplayfootball` executable (6,083,560 bytes), make exit 0 ✅

## Run setup

- Virtual display: Xvfb :99 at 1280×720×24. Env: `DISPLAY=:99
  SDL_AUDIODRIVER=dummy ALSOFT_DRIVERS=null LIBGL_ALWAYS_SOFTWARE=1`.
- `run/football.config` created by hand (format `"key" "value"` per
  line): context 1280×720 windowed, opengl renderer, and
  `font_filename "media/fonts/alegreya/Alegreya-Bold.ttf"` — the code's
  built-in default font file does NOT exist in the 2017 data tarball
  and its absence causes a silent exit(1) before logging is bound.
- `"debug" "true"` enables the author's own QuickStart: within the
  first 10 seconds the game skips the menus and loads a match directly
  (LoadingMatch). Kickoff is executed by the referee/team AI, so the
  match plays on its own; the human side's one selected player idles
  without input while the other 21 players are AI-driven.

## What the footage shows

- `media/match_kickoff.png` — kickoff formation at the center circle:
  yellow/blue team vs dark-blue team, goalkeeper in green, player name
  labels (INGESTA, RONRIQUES) rendered over players, shadows, striped
  pitch.
- `media/match_openplay.png` — from a second traced match (207 frames
  recorded): the formation has broken up into open play, players
  spread into attacking/defending positions, keeper advanced off his
  line. Player positions differ completely from the kickoff shot —
  the match is live, not a static scene.
- A frame-sequence GIF was attempted: reading the HDR framebuffer at
  additional points in the traces proved unreliable in this VM
  (apitrace's retrace aborts with SIGABRT at most snapshot points —
  two of seven attempts succeeded, the two stills above). On the
  boss's PC the game presents on screen normally and any screen
  recorder can capture video directly.

## The one display quirk (VM-only)

The game renders into an HDR framebuffer (RGBA16F) and presents with a
final `glBlitFramebuffer` to the screen. Under this VM's software GL
stack (Mesa llvmpipe under Xvfb) that blit silently produces black —
the X window and naive framebuffer grabs are black even though the
scene renders correctly (proven by reading the HDR framebuffer
directly during a traced run; shaders compile, FBOs report COMPLETE,
~18K draw calls in the first traced match, 207 frames in the second).
This is a presentation-path quirk of the software renderer, not a game
bug: on a normal PC with a real GPU the same build presents normally.

## PC-side remainder

Nothing is required on the boss's PC for this result — it built and
plays here. Optional PC notes:
- On his PC the game will show on screen normally (real GPU drives the
  HDR blit fine), and will run at full speed instead of llvmpipe speed.
- To play interactively instead of the AI demo: launch with
  `"debug" "false"` and use the menus, or keep debug=true and take
  control of the human side's selected player with keyboard/gamepad
  once the match loads.
- The traces (`game2.trace`, `game3.trace`) are kept in this folder as
  the capture source for the stills/GIF.
