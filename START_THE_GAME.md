# START THE GAME — every playable thing, in plain words

Updated 2026-12-04. This is the one page that says what you can actually
play right now, where it lives, and the exact steps to run it. If a line
below says a thing works, it was run and verified on this machine (or the
doc says plainly where it was verified). Nothing here is a promise about
a future build.

There are FOUR playable things today:

1. **The Godot game** (builds/siren_league_game/) — the main game. Team
   Route Battle, the fighting game, boxing, the hub with our girls in
   it, and the mascot fight.
2. **The Route Battle 3D web game** (artifact `route-battle-3d`) —
   Laura vs Karlach in the browser, joystick + full move buttons.
3. **The FiveM league pack** (builds/fivem_league_v1/ + the GAME DISK) —
   Route Battle inside GTA 5 / FiveM. The server is boot-tested on this
   machine; it starts for real the moment a free Cfx license key is
   pasted in (see below).
4. **GameplayFootball** (builds/gameplayfootball/) — a full SOCCER match
   that plays (the league's match brain; it is not American football).

---

## 1. THE GODOT GAME — the main game

**Where:** `builds/siren_league_game/` (one Godot 4.7 project).

**What you need:** Godot 4.7 (the .NET / mono build) and the .NET 9 SDK.
On this machine the engine is already installed at
`~/workspace/tools/godot/mono/Godot_v4.7-stable_mono_linux_x86_64/Godot_v4.7-stable_mono_linux.x86_64`.

**Steps:**
1. Open the `builds/siren_league_game/` folder as a project in Godot.
2. Let the editor finish importing (first import is slow — thousands of
   assets; it only happens once). Do NOT put any `.blend` file inside
   the project folders — it silently breaks headless imports.
3. Build the C# part once (the editor's Build button, or
   `dotnet build siren_league_game.csproj`).
4. Press Play. You land in the **league hub**: a field with our own
   girls standing in it (Laura, Malevola, Cammy idle in real animation
   clips) and doors into the modules.

**What is inside, and what each piece does:**
- **Team Route Battle** (`league/team_battle/`) — the league's first
  team mode: Atlanta Alphas vs HellHounds, the real Match 1 lineups
  (18 girls a side), girls rotate every 2 reps, first team to 5 points
  wins. A stop scores a point for the defense (that is Street League
  Football's documented rule). Overtime is sudden-death jump balls; a
  draw is called after 5. Tackles and slams are judged by the same
  league_contact math as the FiveM pack (Tackle vs Break-tackle, then
  Grapple vs Mass; distance and closing-speed bands; a press from
  behind 120° is a whiff). You can play either side's girl each rep, or
  let the AI play both. Proven AI-vs-AI result on file: HellHounds 5,
  Alphas 1 (seed 42).
- **The fighting game** (3d-fighter, fully integrated) — 8 stock
  fighters plus **Laura Matsuda as a real roster fighter**. She fights
  for real: combos, rope bounce, the works (proof screenshot in
  `builds/siren_league_game/screenshots/laura_fight_proof.png`). The 8
  stock fighters are registered as back-end reference fighters (sparring
  partners / test extras) — they are NOT league girls and never appear
  on a league roster.
- **Boxing** (Haymaker module) and the **contact lab** (active-ragdoll
  demo) and a **golf physics stub** (OpenFairway) — doors in the hub.
- **Mascot fight** — during a match either side can trigger its mascot
  to run on and fight the other mascot; the match pauses, one mascot
  wins, the match resumes. Built on the fighter module; the Mythics'
  pumpkin-head and the HellHounds' skeleton dog are the first two
  fighters (simple 3D stand-ins shaped so the official mascot models
  swap in later). Rules and study: `MASCOT_FIGHT_SYSTEM.md`.
- **The girls in the game:** 15 Match 1 girls are exported as real 3D
  models with animation — Tifa, Laura, Bayonetta, Menat, Master Raven,
  Marisa (Alphas); Karlach, Mileena, Malevola, Lilith, Hsien-Ko, Thrud,
  Female Dark Esau, Day of the Dead Baker (HellHounds); Cammy
  (Fighting squad). Each has a completeness manifest in
  `builds/siren_league_game/models/manifests/` saying exactly what her
  source shipped and what the export carries. 22 Match 1 slots are NOT
  in yet, each with a named reason in `models/MODEL_NOTES.md` (4 too big
  for this machine's memory, 1 corrupt source archive, 1 unrigged, 16
  with no Blender-ready source on disk).

**Check it without playing (headless tests):**
```
godot --headless --path builds/siren_league_game res://tests/load_test.tscn        # 31 checks
godot --headless --path builds/siren_league_game res://tests/team_battle_test.tscn # team mode
godot --headless --path builds/siren_league_game res://tests/mascot_fight_test.tscn
```
Notes for this machine only (a normal machine can ignore both):
the editor's first open builds the `.godot` import cache — that cache
is currently absent here, and the home disk quota is full, so headless
test re-runs on THIS box stall until the quota is freed and one editor
import has run. The tests above passed in the builders' own verified
runs (load test 31/31; team-battle and mascot-fight AI-vs-AI proofs on
file with screenshots). Also, Godot must be started with its data
folders pointed at /tmp (`XDG_DATA_HOME=/tmp/xdg_data
XDG_CONFIG_HOME=/tmp/xdg_config` in front of the command) and with
`~/.dotnet` on the PATH, or it cannot load its .NET runtime or write
its log.

---

## 2. ROUTE BATTLE 3D — the browser game

**Where:** the `route-battle-3d` web artifact (open it from the
Library/sidebar), built from `builds/route_battle_3d/`.

**What it is:** Laura (runner) vs Karlach (defender), their real 3D
models, one-on-one Route Battle: 8 reps, first to 5. On-screen
**joystick** (not a D-pad) plus the full move set — runner: SPRINT,
JUKE, SPIN, HURDLE, DIVE, STIFF-ARM; defender: WRAP, DIVE TACKLE, LIFT
SLAM (with the grapple window). Hit force shows on the HUD. Same
league_contact judging math as everywhere else.

**Steps:** open the artifact and play. No install.

---

## 3. THE FIVEM PACK — Route Battle inside GTA 5

**Where:** `builds/fivem_league_v1/` and the assembled
`builds/GAME_DISK/` (server + server-data + resources + Rosa's ped pack
+ all 12 teams' kits).

**What works today:**
- **league_core** — loads the roster, 12-team pick screen (NUI), real
  venue coordinates, HellHounds + Atlanta Alphas identities wired.
- **league_routebattle** — the full Route Battle state machine, plus the
  TeamMode extension (Match 1 team rotation; off by default). Headless
  logic test: 21 of 21 pass (`lua5.4 builds/fivem_league_v1/tests/test_routebattle_team.lua`).
- **league_contact** — tackles/slams judged server-side from the roster
  stats. Logic tests 9 of 9.
- **Rosa** is the one girl with a real add-on ped pack so far
  (`builds/rosa_ped/`, verified file by file). The other girls' Godot
  models are NOT FiveM peds — no fake entries were made.
- **The server boots on this Linux machine** (official Linux FXServer
  build 38435, staged in `builds/GAME_DISK/server-linux/`): it scans and
  finds all 10 resources and stops only at the license-key step.

**The one missing piece:** a free **Cfx license key** from
keymaster.fivem.net (needs a signed-in browser session on the Cfx
account). Paste it into `server.cfg` where the placeholder sits, start
the server, then in FiveM press F8 and connect to `localhost:30120`,
and use `/rbjoin` (both players) then `/rbstart`. Full walkthrough:
`builds/fivem_league_v1/INSTALL.md` and `builds/GAME_DISK/START_HERE.md`.

**Open call for the boss (scoring):** in the FiveM version, points are
only awarded on a score, so with 4 attacking reps per girl, first-to-5
can never be reached in regulation. Street League Football's documented
rule gives every rep a point (a stop = a defense point) — the Godot
team mode already plays that way. Flipping the FiveM pack to match is
the boss's call; it has not been flipped.

---

## 4. GAMEPLAYFOOTBALL — a full soccer match

**Where:** `builds/gameplayfootball/`. **This is SOCCER** (association
football), not American football — it is in the league as the match
brain (positioning, passing, AI), per the soccer/American split.

**Steps:** follow `builds/gameplayfootball/BUILD_AND_RUN.md` (the built
game lives in its `run/` folder). A full match plays
(kickoff and open-play screenshots are filed in the folder's `media/`). Known
quirk on THIS machine only: the virtual graphics driver makes the final
screen blit black — the match renders fine underneath and shows
normally on any real graphics card.

---

## WHAT IS NOT PLAYABLE YET (named, not hidden)

- **3v3 football and 5v5 basketball modes** — designed (DC Basketball's
  public feature list is the pattern) but not built yet. Route Battle
  1v1 and team Route Battle are the playable football modes today.
- **The ball/catch system** (the 7-yard catch rule plugs into it) — not
  built yet; Route Battle reps are catch-free by design right now.
- **FiveM in-game visuals for any girl except Rosa** — ped packs for the
  other girls are a build step still to do (Rosa's pack also still
  needs her stock head mesh, which only exists inside the boss's own
  GTA 5 install — see `builds/rosa_ped/PC_STEPS.md`).
- **Swimming** — the Bounded Buoyancy system is wired-ready, not yet a
  playable mode.
- **Career/save mode** — the franchise-sim donor (junior-hockey-sim) is
  studied and booting; not yet wired into the game.

## THE SHORT VERSION

Open the Godot project and press Play — hub, team Route Battle, the
fighter with Laura in it, and the mascot fight are all live today. Open
the `route-battle-3d` artifact for the quick browser version. The FiveM
server is one free license key away from booting the league inside
GTA 5.
