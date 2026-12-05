# CHIMERA BUILD — one league, many hosts, built on top in place

Written 2026-12-03. This is the build architecture for the whole project:
the boss's Chimera — one league living inside several games at once.

**The shape, in plain words:** the league itself is OURS — the roster data,
the girls, the names, the stats, the kits, the moves. That shared layer
travels. Each host game is a *stadium* the league plays in, and we enter
every stadium through that host's own front door: its mod folders, its
official modding system, its creation tools. The host game stays whole and
intact underneath; everything of ours sits on top of it as add-ons. Nothing
is extracted out of any game, and nothing is ported between games — what
travels is our own data and our own models, poured into each host in the
format that host reads.

Statuses used below (same as FULL_BUILD_AUDIT.md): **HAVE** = on disk ·
**GETTABLE** = a specific free/open thing exists, not yet pulled ·
**BUILD** = we make it from owned assets · **DECISION** = waiting on the
boss (paid items are DECISION/PAID — list-only, never bought without his
go-ahead) · **PC-STEP** = only doable on the boss's PC / his accounts.

---

## LAYER A — THE HOSTS (built on top of, in place)

### A1. GTA 5 / FiveM — THE MAIN STADIUM

The league's home. Real multiplayer matches happen here and nowhere else
until Lyra grows up.

- **What the host gives us:** the open world, the courts/streets, real
  networked multiplayer (FiveM servers), the ped system every one of our
  GTA-format models already fits, and a scripting system (Lua resources +
  NUI menus) that our own mode code runs in.
- **The doors we use (all standard modding routes):** add-on peds
  (add-only, never replacing stock — ADD_NOT_REPLACE_RULE.md), component-
  slot clothing, MLO map add-ons (the Rooftop Eclipse Tower court is
  already on disk), custom animation clips (.ycd) shipped in our own
  CustomAnims container, and FiveM resources written by us.
- **Server stack:** FiveM server build 38435 + txAdmin 8.1.2 bundled —
  **HAVE** (downloads/tools/). oxmysql (the save/database bridge, MIT) —
  **HAVE**. Menyoo (spawn/test tool) — **HAVE**. FiveM client — the boss
  installs it on his PC (**PC-STEP**); a machine to host the server —
  **PC-STEP** (his PC or a spare box, his call).

### A2. Cyberpunk 2077 — THE SHOWCASE STADIUM

Night City as a second stadium — for looks, photos, and single-player
wandering with the league girls in a completely different world.

- **HONEST LIMIT, up front: Cyberpunk 2077 has NO multiplayer.** No
  matches, no league games, no servers here — ever. This host is a
  showcase/photo/single-player stadium only: the girls in the world, in
  their kits, for renders, photo mode, and showing the league off. The
  actual sport is played on FiveM (and later Lyra).
- **The doors we use (its own official/standard routes):**
  - **REDmod** — CD Projekt Red's OWN official modding DLC for the game,
    free on Steam/GOG. It is delivered through the boss's game platform
    account, so it is **PC-STEP** — it is NOT downloaded from third-party
    sites, ever.
  - **Cyber Engine Tweaks (CET)** — the community's standard Lua scripting
    framework for Cyberpunk modding, free and open (GPL-3.0). **HAVE** —
    pulled 2026-12-03 from the official GitHub repo
    (maximegmd/CyberEngineTweaks, v1.38.1, downloads/tools/cet_1_38_1.zip,
    checksum filed). CET is the door our own small Lua mods (spawn a girl,
    swap an outfit, pose for a photo) walk through.
  - The rest of the standard framework stack the Cyberpunk scene builds
    on — RED4ext, redscript, ArchiveXL, TweakXL, Codeware — all free,
    all from their own official repos/Nexus pages: **GETTABLE** (named
    here, pulled when the Cyberpunk build actually starts; only CET was
    in this wave's pull order).
  - Models enter through the scene's standard Blender → WolvenKit route
    as .archive mods — per-girl **BUILD** work, copies only (Perfect Base
    rule applies here exactly as on FiveM).
- **The boss's own copy of the game** on his PC — **PC-STEP**.

### A3. Lyra / Unreal Engine 5 — THE STANDALONE FRAME

Not a host game — a starter frame Epic gives away to be built on top of
(full plan: LYRA_ROUTE.md). This is the long-term home the league can
fully own: same roster data, same models, our own everything.

- **What it gives us:** character/animation framework, the Gameplay
  Ability System (catches, tackles, spins, signatures become abilities),
  real networked multiplayer from day one, team support, menus/HUD, and
  modes as loadable "Experience" packages (Route Battle, 3v3, 5v5 in one
  project).
- **License:** free for a personal project, $0 forever at our size; Epic
  invites builders to fork Lyra for their own games (LYRA_ROUTE.md §2).
- **Getting it:** Epic account + Launcher on the boss's PC — **PC-STEP**
  (no web download exists). Everything after that step is ours to work on.

---

## LAYER B — THE SHARED LAYER (ours — this is what travels)

Everything in this layer is ours: our data, our models, our files. It is
written once and poured into every host in that host's format. This layer
is the actual league; the hosts are just where it plays.

| Piece | What it is | Status |
|---|---|---|
| roster.csv / roster.json | The roster table — 146 rows, 12 teams; the single source every menu, lobby, and stat sheet reads | **HAVE** |
| MASTER_REGISTRY.md | Every girl: our name, source site + maker, original name, nude status, layers. 180 OWNED / 55 in flight / 48 queued — 284 named girls tracked | **HAVE** |
| Names, nicknames, stats | INDIVIDUAL_NAMES.md, SIGNATURE_MOVES.md (nickname + dances per girl), STATS_SYSTEM.md template | **HAVE** (stat sheets themselves wait on the boss's 8 stats answers — **DECISION**) |
| Team identity | TEAM_IDENTITY.md — colors, home/away/alt colorways, free Google-Font pairs, mascots, chants, venues per team | **HAVE** (colors for 9 teams still PROPOSED — his pick finalizes them) |
| Logos | 4 of 12 generated (HellHounds, Cutters, Portland Goths, Jersey Cheerleaders) | **HAVE** ×4, **BUILD** ×8 |
| The models | 180 girls owned on disk (downloads/, checksummed + manifested), GTA peds + Blender originals + DAZ girls | **HAVE** (more **IN FLIGHT**: RenderHub queue, SmutBase direct-route batch, Sketchfab batch) |
| The mocap shelf | Anderson Rohr packs (Basketball/Crowd/Fitness on disk; Soccer + Talking in flight) + the FULL CMU library — 2,514 motion files, landed in wave 1 | **HAVE** |
| Physics donors | Nivinha set + Bikerchic (clean donor, 3 strengths) + Janet (heavy donor), extracted on copies in builds/gta_batch_1/physics_donors/ | **HAVE** |
| Code-pattern shelf | GameplayFootball — complete football-game code under the Unlicense (public domain): reusable. 4th & Fury — design study only (no license in its repo, so its code is NOT reused; its rules/ideas are facts, free to re-implement) | **HAVE** (from_repos/) |
| Tools | Blender + Sollumz + CodeWalker + OpenIV, Diffeomorphic + retargeter, the jiggle shelf (EXea/JiggleArmature/blender-jiggle-physics), mmd_tools, Piper TTS, CET (for the Cyberpunk host) | **HAVE** (downloads/tools/ + downloads/) |

---

## LAYER C — THE DESIGN LAYER (systems we studied, rebuilt as our own)

This layer is where the big sports games and the real sexy leagues live
in the project — as *designs*. One plain line, stated once: **this layer
is designs, rules, and facts from public study — never other games' files
or code.** How a celebration picker works is a fact; their animation
files are theirs. We rebuild every system below in our own code, on each
host, fed by our own mocap and our own models. (Full studies:
SPORTS_GAMES_STUDY.md, SEXY_SPORTS_STUDY.md, SLF_STUDY.md.)

| Studied system | Source of the design | How WE build it, per host |
|---|---|---|
| Celebration picker (flick to choose; showboat = risk/reward) | College Football 26's public design | FiveM: our Lua resource + the CustomAnims container. Lyra: a GAS ability wheel. Cyberpunk: CET pose/celebration menu for photos |
| Per-player signature packages (equipped moves) | Madden 26 / NBA 2K's public design | SIGNATURE_MOVES.md is the data; each host loads a girl's package from the shared layer |
| Endzone hotspot celebrations | Madden 26's public design | Spot markers on our fields/courts trigger that spot's move — same staged-scene pattern as TEAM_PRESENTATION.md |
| Team Builder data package (identity → colors/fonts → logos → uniforms → stadium → roster) | CFB 27 Team Builder's public design | Already our architecture: roster.csv + TEAM_IDENTITY.md + logos; the presentation app is our Team Builder screen |
| Physics-judged tackles (animation branching judged by weight/speed/angle) | Madden's published method | Our mass-from-body stats + retargeted mocap + donors; numbers judge, animations play — on FiveM and Lyra both |
| Style points → Gamebreaker meter; Clash meter + late hits | NFL Street / Blitz: The League's public design | Our own meter code per host; SLF's Lift Slam/Suplex are the grapple design target |
| Wear & Tear / fatigue | Madden 26's public design | **DECISION** — rides on the boss's stamina answer in the 8 stats decisions |
| LFL football package (7v7, 50-yard field, no punts/FGs, go for it on 4th, 1-pt from the 1 / 2-pt from the 3) | The real Legends Football League's rules | Our football mode rules on FiveM first; Lyra second |
| The uniform layer stack (base body → bikini → pads + clear-visor helmet → printed identity) | LFL/Legends-era kits, studied in SEXY_SPORTS_STUDY.md | Our component/piece build (UNIFORMS_AND_FIT.md Routes A/B/C) on FiveM; material/kit swaps on the other hosts |
| Fighting windows (grappling/slams allowed, face strikes limited, no weight classes) | Lingerie Fighting Championships' real rules | The fight rules inside our football/basketball modes |
| Route Battle 1v1 (8 reps, swap every 2, first to 5) | Street League Football's mode design (SLF_STUDY.md) | **The first playable mode** — FiveM first, Lyra second |

---

## LAYER D — BUILD ORDER PER HOST

### D1. FiveM (main stadium) — first playable match lives here

| Step | Work | Status |
|---|---|---|
| 0 | Server stack pulled (FiveM server + txAdmin, oxmysql, Menyoo, CMU library, jiggle shelf, Piper) | **HAVE** (waves 1 + Chimera wave) |
| 1 | Lock the league skeleton master from the boss's own mp_f_freemode_01.yft (Blender + Sollumz) | **BUILD** |
| 2 | Rosa's add-on ped pack (base + bikini + Basketball Jersey Pack 1.1 in her slots; jersey filename typo fixed on the copy) | **BUILD** |
| 3 | Rosa's physics (MP Female Breast Physics donor + Bikerchic method) | **BUILD** |
| 4 | Retarget Rohr dribble + jump shot → .ycd into the CustomAnims container | **BUILD** |
| 5 | First in-game test on the boss's PC (Menyoo + Rooftop MLO) = pipeline proven | **PC-STEP** |
| 6 | FiveM server up + lobby v1 (roster.csv + the presentation app as its face) | **BUILD** + **PC-STEP** (host machine) |
| 7 | **Route Battle 1v1** — our own Lua resource: ball carry, positional catch, mass-judged tackle trigger, NUI score, winner's signature celebration per rep. Needs Rosa + one opponent (Summer/Coral) | **BUILD** — the mode code is ours; see the paid-shortcut note below |
| 8 | Stats wired in (after the boss's 8 decisions), then 3v3 → basketball 5v5 → 7v7 | **BUILD** / **DECISION** (stats) |

**Paid shortcuts — checked 2026-12-03, all DECISION/PAID, NOT downloaded:**
the named FiveM sports scripts are store products, not free resources —
**0R-Soccer** (0resmon: €60 open-source / ~$14–20 escrow), **DC Basketball**
(DCCustomz: €43.63), **HKN Football Club** (€30 escrow / €60 open source).
A full sweep of GitHub found **no** genuinely free, license-carrying FiveM
basketball/soccer gameplay resource (only no-license snippets — no license
means all rights reserved, so they were not pulled). Until the boss says
buy, these three are *pattern references only* (their public feature lists
are already in the design layer) and our mode code in step 7 is written by
us, from the studies + GameplayFootball's public-domain patterns.

### D2. Cyberpunk 2077 (showcase stadium)

| Step | Work | Status |
|---|---|---|
| 1 | Cyber Engine Tweaks v1.38.1 pulled + filed | **HAVE** (downloads/tools/cet_1_38_1.zip) |
| 2 | REDmod (official free DLC) enabled through the boss's Steam/GOG | **PC-STEP** |
| 3 | Supporting framework stack (RED4ext, redscript, ArchiveXL, TweakXL, Codeware) — official repos/Nexus pages | **GETTABLE** |
| 4 | First girl in Night City (Rosa): Blender → WolvenKit → .archive mod, kit + bikini layers as appearance swaps, CET Lua for spawn/pose/photo | **BUILD** (copies only; showcase only — no matches on this host, no multiplayer exists) |
| 5 | Roll the rest of the roster through the same pipe, team kits as appearance sets | **BUILD** |

### D3. Lyra / UE5 (standalone frame)

| Step | Work | Status |
|---|---|---|
| 1 | Epic account + Launcher + UE5 + Lyra project created on the boss's PC | **PC-STEP** |
| 2 | Shared layer wired in: roster data as Lyra data tables; one shared UE5 skeleton, girls retargeted via IK Retargeter; per-part dials as morph targets from each model's own sources | **BUILD** |
| 3 | Physics: Chaos (in engine) + KawaiiPhysics/MallangPhysics plug-ins (MIT) | **GETTABLE** (plug-ins) / **BUILD** (setup) |
| 4 | Sports systems Lyra doesn't ship — ball, tackling/grappling, rules, sports AI — written by us; patterns from GameplayFootball's public-domain code + the design layer | **BUILD** |
| 5 | Route Battle as the first Experience package → 3v3 → 7v7 → basketball | **BUILD** |

### D4. Future stadium (noted, not scheduled)

**GTA 6 on PC** — does not exist yet (console-only launch, no PC date).
The day it ships, it becomes a host like GTA 5 is today: same shared
layer, poured in through whatever its official modding routes turn out
to be. The shared layer is deliberately host-shaped-data only, so the
move costs us a new Layer-D table — not a rebuild.

---

## The one-sentence version

**Our league (Layer B) plays in GTA 5/FiveM now, shows off in Cyberpunk,
grows up standalone on Lyra later — with the big games' and the real
leagues' systems (Layer C) rebuilt as our own code on every host, and
every host entered through its own front door.**
