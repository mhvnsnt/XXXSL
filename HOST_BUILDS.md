# HOST BUILDS — One League, Many Hosts

Written 2026-12-03. Plain words.

**The idea in one line:** our league is not one game file. It is a set of
OUR data — the girls, the names, the stats, the teams, the logos — and
that data gets built **on top of host games, in place, through each
host's own front door.** Every host keeps its own game. We add our
league inside it the way that host is meant to be added to. Nothing is
ripped out of one game and stuffed into another.

Think of it like a real sports league: the league is the league. It can
play in different stadiums. The stadiums (hosts) provide the field, the
lights, the rules engine. The league brings the teams.

---

## The shared layer — what is OURS and travels everywhere

These are ours no matter which host we are in. They are plain data
files, not game files, so they can feed any host:

- **roster.csv / roster.json** — every girl: name, team, position,
  body type, status (146 roster rows today; 284 named girls tracked
  in MASTER_REGISTRY.md)
- **Names + nicknames** — INDIVIDUAL_NAMES.md, SIGNATURE_MOVES.md
- **Stats** — STATS_SYSTEM.md template (Mass, Power, Speed, Agility,
  Hands, Tackle, Grapple, Stamina + per-sport ratings); the numbers
  live in the roster data and each host reads them its own way
- **Team identity** — TEAM_IDENTITY.md: colors (home/away/alt), fonts,
  uniform designs, mascots, chants, venues
- **Logos** — logos/ folder, our own original art
- **The models themselves** — 180 owned girls on disk, from their own
  makers, with their own licenses. Each host gets them through that
  host's normal import door (see per-host sections)
- **The animation shelf** — Anderson Rohr mocap packs, the full CMU
  library (2,514 motions), retargeted per host

**Rule: the shared layer only ever grows in OUR folder. Hosts read
from it; hosts never own it.**

Status tags used below: **HAVE** (on disk / done) · **GETTABLE** (free
or open, named source) · **DECISION** (waiting on the boss) ·
**PC-STEP** (only doable on the boss's PC, where the games live) ·
**BUILD** (we make it from what we have).

---

## Host 1 — GTA 5 / FiveM

**The front door:** GTA 5's normal modding route — OpenIV, CodeWalker,
Sollumz, add-on ped packs, MLO map packs, and FiveM resources (Lua
scripts + NUI menus). This is the host the whole project started on.

**What the host gives us (already working, no building):**
- A huge open world with cars, crowds, cameras, weather
- A full character/animation engine — the girls' skeleton (SKEL_*) is
  GTA's own female skeleton, taken from the boss's own
  mp_f_freemode_01
- FiveM multiplayer: a server other players can join, with a database
  (oxmysql — **HAVE**, landed in pull-in wave 1)
- The FiveM server files themselves — **HAVE** (official Cfx.re build
  + txAdmin, landed 2026-12-03)

**What we add, and the route for each piece:**

| Our piece | How it goes in | Status |
|---|---|---|
| The 180 girls | Each girl built as a NEW **add-on ped** (add-only rule — nobody stock is replaced), exported from Blender with Sollumz | Tools **HAVE**; per-girl work **BUILD** |
| Team kits / bikini / nude layers | GTA component slots on her ped (jbib = jersey, task = pads, prop = helmet) | Kit assets **HAVE** (jersey pack, cheer kits); per-girl fitting **BUILD** |
| Physics (jiggle/bounce) | Copied from the closest Nivinha donor of her body type (Bikerchic = clean one-file donor, 3 strengths; Janet = heavy donor) | **HAVE** |
| Animations (dribble, shot, dances, signatures) | Mocap (Rohr packs, CMU) retargeted onto the league skeleton, exported as .ycd clips; CustomAnims add-on is the container they ride in | Shelf **HAVE**; retargeting **BUILD** |
| Venues | MLO map packs — Rooftop Eclipse Tower court is on disk; more courts/stadiums as MLOs or props | First venue **HAVE** |
| Game modes (Route Battle, 3v3, 5v5…) | FiveM resources: Lua scripts + NUI menu screens; open FiveM sports resources (0R Soccer, HKN, DC Basketball) supply the lobby/team-pick shapes | Patterns **HAVE**; our mode code **BUILD** |
| Menus / team select | The presentation app (built, working) is the design; in game it becomes the FiveM NUI screens fed by roster.csv | App **HAVE**; NUI port **BUILD** |

**What stays ours:** everything in the shared layer. FiveM reads
roster.csv; the peds are built from our models; if FiveM vanished
tomorrow the league data would not lose a single girl.

**First playable thing on this host:** Rosa Delgado in the jersey, on
a court, dribbling + shooting (START_THE_GAME.md milestone), then
Route Battle 1v1 as the first real match mode.

---

## Host 2 — Football Simulator (Steam)

**The front door:** the game is officially moddable **by design** —
teams are plain files the game reads: **PNG** (logos/art), **CSV**
(team and player data), **TXT** (text/names). No tools, no extraction:
you put files in its mod folder and the game loads them. That is the
maker's own system.

**What the host gives us (already working):**
- A complete, playable American football game — physics tackles, ball,
  downs, full matches, out of the box
- A team/roster system that already understands colors, logos, and
  player ratings — because it was built to be edited

**What we add:**
- Our 12 teams as CSV data: team names, our colors, our player names,
  ratings converted from our stats template (Mass → size/strength,
  Throw → QB rating, and so on)
- Our logos as PNG files in its logo slots
- Our fonts/colors as its data fields allow

**What stays ours:** the CSVs are generated FROM roster.csv — the
master data never lives in the game. Re-generate the files any time
the roster changes.

**Honest limits:** the girls in this host are the game's own player
models wearing our data — our 180 models do **not** go into this host
(it has no model-import door). This host is where the league's
*football brain* gets tested fast: plays, ratings balance, season
structure — while the model-heavy hosts catch up.

**Status: DECISION** — the game is paid (Steam $19.99, seen $11.99).
Nothing is bought until the boss says buy. The CSV/PNG prep work can
be built ahead of the purchase from roster.csv — **BUILD**.

---

## Host 3 — Lyra / Unreal Engine 5

**The front door:** Lyra is Epic's own free starter game, given away
to be built on top of. You get it through the Epic Games Launcher
("Create Project") and build over it in place — strip the shooter
parts, keep the frame. Full detail: LYRA_ROUTE.md.

**What the host gives us (already working):**
- Real networked multiplayer from day one (listen server, dedicated
  server, Epic Online Services cross-play)
- A character + animation framework and the Gameplay Ability System —
  catches, tackles, spins, and signature moves become "abilities" with
  rules and cooldowns
- Teams built into the framework; modes as loadable "Experience"
  packages (Route Battle = one package, 3v3 = another, same project)
- Menus/HUD framework (Common UI) — where our presentation app's
  screens live in-game on this route
- Chaos physics in the engine; jiggle via KawaiiPhysics /
  MallangPhysics (MIT plug-ins) — **GETTABLE**

**What we add:**
- The girls: Blender → FBX export → UE5 import, copies only (Perfect
  Base rule); Rosa first — **BUILD**
- One shared UE5 skeleton; every girl retargeted onto it with UE5's IK
  Retargeter; per-part body dials ride as morph targets from each
  model's own sources — **BUILD**
- The sports layer Lyra does not have: the ball, tackling/grappling,
  sports rules, sports AI — written by us, with AI/rules patterns
  studied from GameplayFootball's public-domain code (on disk) —
  **BUILD**
- Mode packages in order: Route Battle 1v1 → 3v3 → 7v7 → basketball —
  **BUILD**

**What stays ours:** same shared layer. The roster data feeds the
UE5 menus the same way it feeds FiveM's.

**Status: ACCOUNT-NEEDED / PC-STEP** — the get-it step (Epic account →
Launcher → UE5 install → Lyra Create Project, tens of GB) happens on
the boss's PC. Everything around it (model prep, mode design) can be
done from here.

**Role:** Base #2 — the long-term home where the league is a real
standalone game, not a mod inside another game.

---

## Host 4 — In-game creation suites (WWE 2K and games like it)

**The front door:** the game's own built-in creator tools — the
create-a-wrestler / create-a-character screens the makers ship inside
the game for players to use.

**What the host gives us (already working):**
- A finished game with its own ring/arena, entrances, crowds, and
  match engine
- A creator deep enough to build a person's face, body, outfit, and
  entrance inside the game itself

**What we add:**
- League girls **rebuilt inside the game's own tools** — face/body
  sliders set to match our girls, our team colors on the outfits, our
  names on the name fields, signature-style moves picked from the
  game's own move lists
- League teams/factions set up with the game's own team tools

**What stays ours — and what does NOT travel:** the *designs* are
ours (names, colors, stats, who each girl is — all from the shared
layer). The built character **stays inside that game**: creation-suite
content lives in that game's save/online system, under that game's
rules. Nothing is taken out of the game, and nothing from other games
is taken in. Each host's suite gets its own in-place rebuild of the
same girl — same name, same look target, same colors.

**Status: PC-STEP** — creation happens in the game, on the boss's PC
(or console), by hand in the suite. Our side of the work is the spec
sheet per girl (face/body/color/name/move picks from the registry) —
**BUILD**.

---

## Host 5 — Steam Workshop games (general pattern)

**The front door:** Steam Workshop is Steam's built-in system for
player-made content. A game that supports it has an official upload
button and an official subscribe button. That is the whole flow:

1. A maker builds something with the game's own mod tools (or as
   plain data files, where the game reads them)
2. They upload it through the game's Workshop page
3. Other players subscribe; Steam downloads it into the game's mod
   folder; the game loads it like its own content

**What the host gives us:** distribution + loading, handled by Steam
itself, plus whatever the game itself gives (its engine, its modes).

**What we add:** only what that game's own tools allow — data packs
(like Host 2), model packs (where the game has a model importer),
maps, kits. Each Workshop game is checked on its own terms before
anything is built for it.

**What stays ours:** the shared layer, always. A Workshop upload is
an export FROM our data, never the master copy.

**Status: GETTABLE, case by case** — no Workshop host is picked yet.
When the boss names a Workshop game he owns, it gets the Host 2/Host 1
treatment: check its official door first, build only through that door.

---

## What NEVER happens, on any host

- No game files are extracted, decoded, or decrypted out of any host
- No models, code, or art move from one host into another
- A girl enters a host only through that host's own door: add-on pack,
  data files, importer, creation suite, or Workshop
- Our data (names, stats, logos, identity) is the only thing that
  travels — because it was never any game's property; it is ours

---

## Recommended order

**First playable match: Host 1 — GTA 5 / FiveM. Route Battle 1v1.**

Why this host first:

1. **Everything it needs is already here.** The server files, the
   database, Menyoo, the first venue, the physics donors, the jersey
   pack, the mocap shelf — all on disk today. No purchase, no account,
   no install wait stands in front of it.
2. **The girls are native here.** The league skeleton IS GTA's
   skeleton. Rosa needs zero re-rigging — she is the fastest possible
   path from files to a match (START_THE_GAME.md, steps 1–5).
3. **The presentation app was designed as its lobby.** Team select,
   depth charts, colorways — built and working, waiting to become the
   FiveM NUI screens.

**Then, in this order:**

2. **Host 2 — Football Simulator** (once the boss decides on the
   purchase): the league's full 11v11 football brain — plays, ratings,
   seasons — tested in a finished football game while FiveM modes are
   still growing. Cheap, fast, data-only.
3. **Host 3 — Lyra / UE5**: the long-term standalone home. Biggest
   build, biggest payoff; starts with the boss's Epic install on his
   PC and Rosa's FBX path.
4. **Hosts 4–5 — creation suites + Workshop games**: side stadiums.
   The league shows up in them girl-by-girl, in place, whenever the
   boss wants a presence there. No schedule pressure; the shared layer
   makes each one a spec-sheet job, not a rebuild.

**One league. Every host reads the same roster. The girls, names,
stats, and logos stay ours — the hosts just give them fields to play
on.**
