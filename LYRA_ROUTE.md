# THE LYRA / UNREAL ROUTE — Base #2 Next to FiveM

Checked against Epic's own pages (Unreal Engine FAQ, licensing page, Epic's Lyra
announcements) on 2026-12-03. Plain words throughout.

**One-line verdict: Lyra is legal to build on. Epic made it for exactly this —
take it, change it, and build your own game on top of it. For a free personal
project it costs $0 and Epic asks for nothing.**

---

## 1. What Lyra actually is

Lyra Starter Game is Epic's own free sample game for Unreal Engine 5. Epic built
it next to the engine itself to show the "right way" to start a new game, and
keeps updating it with each engine release.

What is inside it:

- A **complete small multiplayer game** (a team shooter with two modes: a team
  deathmatch map and a control-point map, plus a top-down arena mode). It is a
  working game, not a pile of parts.
- A **character + animation framework**: ready characters (the UE5 mannequins
  Manny and Quinn), movement, jumping, dashing, aiming, all animated and all
  working over the network.
- The **Gameplay Ability System (GAS)**: Epic's standard system for "powers" —
  anything a character does on a button press with rules, costs, and cooldowns.
  In Lyra it runs shooting, dashing, grenades, health and damage. For us, the
  same system runs catches, tackles, spins, jumps and signature moves.
- **Real network multiplayer from day one**: it runs standalone, as a listen
  server (one player's PC hosts), as a dedicated server, and cross-play through
  Epic Online Services. No netcode to invent.
- A **UI framework** (Common UI): menus, HUD, loading screens, settings,
  gamepad + keyboard + touch input, all layered the way Fortnite does it.
- A **modular plug-in system** ("Game Features" / "Experiences"): a game mode
  is a data package you load in or out. One project can hold many modes —
  which is how one Lyra project can hold Route Battle, then 3v3, then 5v5.
- **Teams are already in it**: the framework has team support built in
  (characters know which team they are on). We do not have to build teams
  from zero.

Honest catch: Lyra is a big, advanced project. Epic aims it at experienced
builders, its documentation is thin in places, and GAS is famously complex.
It saves us from inventing the frame of the game — it does not make the
game build itself.

## 2. The license — what we are allowed to do

From Epic's own FAQ and licensing pages:

- **Unreal Engine is free** for hobbyists and anyone making under $1 million
  USD a year. A personal project that is not sold costs **$0, forever**.
- If a game built on the engine is ever **sold** and passes $1 million in
  lifetime sales, Epic takes a 5% royalty on the part above $1 million. The
  first $1 million is always royalty-free. We are nowhere near that line.
- **Lyra itself is Epic's starter content.** Epic's own announcement says
  builders can fork it "for your own games and experiments." Modifying it,
  stripping the shooter parts out, and shipping a game built on its frame is
  the use Epic intends. Lyra's code is also posted on GitHub by Epic so
  builders can keep their forks up to date.
- The engine EULA covers the engine + Epic's examples/starter content. It does
  **not** cover stuff downloaded from Fab/the Marketplace — those carry their
  own licenses. (Our 180 models are ours from their own sources; importing
  them into a UE5 project is normal use of files we already own.)

**Bottom line: building our league on Lyra is safe and legal, the same way
building on FiveM is. No permission slip needed, no fee, no royalty at our
size.**

## 3. How you actually get it

| Step | What | Status |
|---|---|---|
| 1 | Epic Games account (free) | **ACCOUNT-NEEDED** — boss's account, his sign-in |
| 2 | Epic Games Launcher installed (Windows/Mac) | **ACCOUNT-NEEDED** — downloads only through the Launcher; there is no plain web download, and the Launcher does not exist for Linux, so this step lives on the boss's PC |
| 3 | Install Unreal Engine 5 (pick one version and stay on it — each engine version has its matching Lyra download) | **ACCOUNT-NEEDED** (via Launcher) |
| 4 | In the Launcher: Unreal Engine → Library / Fab Library → "Lyra Starter Game" → **Create Project** | **ACCOUNT-NEEDED** — free, a few clicks |
| 5 | (Optional) Lyra source code updates from GitHub | **GETTABLE** — Epic posts the code on GitHub, but viewing it needs the boss's GitHub account linked to his Epic account; the Launcher download already includes the full project, so this is a nice-to-have, not a must |

Size note: Epic does not print one fixed size — it changes per engine version
(the Launcher shows the real number before downloading). Plan for a large
download: the engine itself is tens of GB and Lyra adds several GB more.
This happens on the boss's PC, where GTA already lives — same machine, same
pattern as the FiveM test steps.

Nothing in this section can be pulled from this workspace machine: the
Launcher route is account + Windows/Mac only. Everything *around* it
(models, code patterns, docs) is already here.

## 4. What Lyra gives a sports game — and what it does not

**Lyra gives us (no building needed):**

- Players joining a match, teams, spawning, scoring plumbing — **HAVE** (in Lyra)
- Character movement + animation framework, network-ready — **HAVE** (in Lyra)
- GAS ability system → catches, tackles, spins, jumps, signature moves all
  become "abilities" with rules and cooldowns — **HAVE** (in Lyra)
- Menus, HUD, team-select style screens (Common UI) — **HAVE** (in Lyra); our
  presentation app already designed these screens, Lyra is where they live
  in-game on this route
- Modes as loadable packages ("Experiences") — Route Battle becomes one
  package, basketball another — **HAVE** (in Lyra)

**Lyra does NOT give us (we build these):**

- **A ball.** No ball physics, carrying, throwing, catching, fumbling. This is
  the biggest single build on this route — **BUILD**
- **Tackling / grappling.** Lyra has shooting and a dash; it has no tackle,
  no grab, no slam. Tackles = a GAS ability + animation + physics push,
  written by us — **BUILD**
- **Sports rules.** Downs, routes, reps, first-to-5 — all ours to write as a
  mode package — **BUILD**
- **Sports AI.** Lyra's bots play a shooter. Route-running and defending AI
  patterns come from studying GameplayFootball's public-domain code (already
  on disk in from_repos/) and writing our own version — **BUILD** (patterns
  **HAVE**)
- **Our girls.** Lyra ships mannequins. Our models come in through the model
  path in §5 — **BUILD**

## 5. The build plan — Lyra as Base #2

FiveM stays Base #1 (test bed, first playable match, per FULL_BUILD_AUDIT).
Lyra/UE5 is Base #2: the long-term home where the game is a real standalone
game, not a mod inside GTA. The two share everything that matters — roster
data, models, animations, stats — so work done for one is not wasted on
the other.

### Step 0 — Get the base (boss's PC)
Epic account → Launcher → UE5 → Create Lyra Project. — **ACCOUNT-NEEDED**

### Step 1 — The girls: Blender → UE5 model path
- Our 180 owned models are already on disk, mostly Blender files and standard
  formats (FBX/GLB among them) — **HAVE**
- Path per girl: open her copy in Blender (originals stay read-only, per the
  Perfect Base rule) → export FBX → import into the UE5 project → set her
  materials/textures. Blender and the export tools are already in our
  downloads/tools shelf — **HAVE** (tools), **BUILD** (the per-girl work)
- First girl through the pipe: Rosa, same as the FiveM route — **BUILD**

### Step 2 — The league skeleton, in UE5 words
- UE5 has a standard human skeleton (the one Manny/Quinn use). The league
  plan translates cleanly: **one shared UE5 skeleton, every girl retargeted
  onto it** — the same "one skeleton, many bodies" rule as our GTA plan, and
  the same pattern 4th & Fury uses.
- UE5 ships an animation **retargeting** system (IK Retargeter) built for
  exactly this: one animation set, many different bodies. Animations made
  once play on every girl whose body is mapped to the shared skeleton.
- Per-girl body differences (our per-part dials) ride on top as morph
  targets / scale settings, pulled from each model's own source files first,
  per the Morph Standard — **BUILD**

### Step 3 — Physics: Chaos + our jiggle approach
- UE5's built-in physics engine is **Chaos** — it handles bodies colliding,
  falling, and bouncing. It comes with the engine — **HAVE** (in engine)
- Soft-body jiggle is NOT Chaos's job. Our approach carries over: the jiggle
  shelf we already pulled (Wiggle-style bone physics) has Unreal cousins —
  the audit's physics hunt already found **KawaiiPhysics and MallangPhysics
  (MIT-licensed Unreal plug-ins)** for exactly this. They go on the pull-in
  list for this route — **GETTABLE**
- Mass matters, same as everywhere in this project: a girl's stats drive how
  hard she hits and how she falls. In UE5 that is numbers on her physics
  body + the tackle ability reading her Mass stat — **BUILD**

### Step 4 — First mode: Route Battle 1v1
Same first mode as the FiveM route, on purpose:
- One Lyra "Experience" package = Route Battle: 8 reps, swap every 2, first
  to 5 (SLF rules, already studied) — **BUILD**
- Needs: the ball (Step 4's big build), catch + tackle as GAS abilities,
  two girls on the shared skeleton, a small field map (a flat arena map is
  a day-one build in the editor, or a free Fab environment later) — **BUILD**
- Score/HUD: Common UI, fed by the same roster.csv data — **BUILD** (data
  **HAVE**)

### Step 5 — Grow it
3v3 → 7v7 iron-man → basketball mode, each as its own Experience package in
the same project. Presentation scenes (walkout, huddle, squad photo) are
staged scenes in the editor — the same spot-marker pattern the presentation
research found, just in UE5 instead of FiveM. — **BUILD**

## 6. What needs the boss, and what does not

| Needs the boss's Epic account / his PC | Can be done without it |
|---|---|
| Epic account + Launcher install | All model prep in Blender (copies, exports) |
| UE5 install (tens of GB) | Studying GameplayFootball patterns for AI/rules |
| Lyra "Create Project" download | Writing the mode design (Route Battle rules already set) |
| Optional: GitHub↔Epic link for Lyra source updates | KawaiiPhysics/MallangPhysics pull-in (public repos) |
| Playing/testing the built game | Roster/stats data (already done — roster.csv) |

## Sources (Epic's own pages)

- Unreal Engine FAQ (unrealengine.com/faq) — pricing, royalty, EULA basics
- Unreal Engine licensing page (unrealengine.com/license) — free under $1M,
  5% royalty only above $1M lifetime product revenue
- Epic Developer Community, "Lyra Starter Game Source Code Now on GitHub"
  (Feb 2023) — Epic: forks "for your own games and experiments"; content
  still comes from the Launcher
- Unreal Engine 5 page (unrealengine.com/unreal-engine-5) — Lyra described as
  Epic's free sample gameplay project / starting point for new games
