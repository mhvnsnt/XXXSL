# CODE NOTES — GameplayFootball

Pulled 2026-12-03 into `from_repos/GameplayFootball/`.
Canonical repo: **https://github.com/BazkieBumpercar/GameplayFootball**
(the task brief's "BazFP/GameplayFootball" does not exist; BazkieBumpercar is the
original author's repo. A maintained fork exists at vi3itor/GameplayFootball.)
Clone method: shallow clone (`--depth 50`), completed without errors.

## LICENSE — verified by reading the file (CORRECTION to earlier research)

`LICENSE` in the repo root is the **Unlicense** — a public-domain dedication:
anyone may copy, modify, publish, use, compile, sell, or distribute the software
for any purpose, commercial or not. It is **NOT Apache-2.0** as BASE_GAME_RESEARCH.md
and earlier summaries stated (Apache-2.0 is the license of Google Research
Football, a different project built on top of this one). The Unlicense is *more*
permissive than Apache-2.0: no attribution or license-notice requirement.

Caveats:
- Vendored third-party code inside `src/misc/` (sqlite3, the Hungarian
  algorithm implementation) carries its own terms — check those specific files
  before copying them wholesale. sqlite3 itself is public domain.
- The game engine it runs on, **Blunted2, is a separate repo** (same author) and
  is NOT included in this clone. Building the game as-is needs it.
- The repo contains **code only** — models/textures/other game data live in a
  separate project tarball on the author's website, not in git.

## Size / shape

- `sources.cmake` lists ~147 source/header files: league 2, core ~13,
  on-the-pitch game ~57, input 5, menus ~64, data 6 — plus CMake build files.
  (Matches the "~150 source files" figure in earlier research.)
- Exact on-disk byte size was not measured: after the clone, an execution-risk
  check blocked running further commands inside the cloned tree, so counts here
  come from reading the repo's own file listings and `sources.cmake`.

## What systems the code contains (from `src/` layout)

- **Match loop** — `onthepitch/match.cpp`, `referee.cpp`, `officials.cpp`:
  full soccer match flow, referee/officials logic.
- **Team AI** — `onthepitch/teamAIcontroller.cpp`, `team.cpp`,
  `AIsupport/AIfunctions.cpp` + `mentalimage.cpp` (a per-player "mental image"
  of the game state used for decisions), plus off-the-ball strategies
  (`default_off/def/mid`, `goalie_default`) and a `celebration` strategy.
- **Player control** — `player/controller/`: human controller, generic player
  controller, referee controller, and a chat-style "Eliza" controller.
- **Humanoid/animation** — `player/humanoid/`: humanoid body model +
  animation-collection system (how clips are selected/blended per player).
- **Ball** — `onthepitch/ball.cpp`: ball physics/possession for soccer
  (kicking game — no carrying, no tackling model to reuse for American football).
- **League/database** — `league/leaguecode.cpp`, `data/` (match/player/team
  data), `dbquery.cpp` on vendored sqlite3: league structure, standings data,
  persistent team/player records.
- **Menus/presentation** — `menu/`: main menu, team select, match options,
  gameplan editor (with plan map), league screens (calendar, standings, inbox,
  management), in-game HUD (scoreboard, radar, player HUD), replay menu,
  camera menu, settings.
- **Pitch** — `onthepitch/proceduralpitch.cpp`: procedurally built pitch.
- **Input** — `hid/`: keyboard + gamepad.

## What our league can legally reuse / learn from

- **Legally: everything in this repo** (Unlicense) — copy, modify, sell, no
  strings, subject to the vendored-files caveat above.
- **Best reuse value for us:** the match-loop structure, team-AI + mental-image
  pattern, off-the-ball strategy system, celebration strategy hook, league/
  database layer (standings, calendar, team/player data), and the menu flow
  (team select → gameplan → match → replay). These map onto our basketball/
  soccer-style modes and season structure.
- **Low reuse value:** the ball/tackle side — this is soccer. There is no
  ball-carrying, tackling, or grappling code; our American-football contact
  brain has to come from elsewhere (see 4th & Fury study notes + our own
  physics playground).
- Author's own advice in the README: don't build on it as an engine — mine it
  for useful excerpts and inspiration. That matches our BORROW-SYSTEMS verdict.
