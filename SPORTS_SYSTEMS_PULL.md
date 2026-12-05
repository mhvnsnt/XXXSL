# SPORTS SYSTEMS PULL — the expansion sports, surveyed and pulled (2026-12-03)

The boss expanded the league: wrestling (pro + amateur), karate/fighting, track & field,
soccer, swimming, and other Olympic/contact sports — all physics-and-contact driven.
Standing rule applied: **build on finished systems first** — pull full files/code where
the license honestly allows, document closed-but-free routes, study the rest, and say
plainly where nothing clean exists.

**Method note:** every license below was verified from the repo's **own LICENSE file**
(read on disk after cloning, or read from the repo's own raw file) — never from a blog
or a search snippet. Classes: **PULL** (permissive license, code on disk in
`from_repos/` with a CODE_NOTES.md) · **FREE-CLOSED** (free to use as-is under its own
terms; get-it steps documented, nothing redistributed) · **STUDY-ONLY** (no usable
license or derived from commercial game code — documented, no code pulled) · **BUILD**
(nothing clean exists; what we build it from is named).

---

## Per-sport verdicts

### Wrestling — pro
| | |
|---|---|
| **Best base** | The boss's own repos + SLOPArena's grab system + Jolt ragdolls |
| **Class** | **PULL** (own code + MIT) for the base; the AKI grappling system is the design benchmark, **STUDY-ONLY** |
| **License** | Own code (no restriction); SLOPArena MIT; Jolt MIT |
| **What it gives us** | `wrestli6game-3` = the boss's wrestling data model (engine/data split, match flow). `ragdoll-wrestler` = his working ragdoll feel-lab (three.js + matter-js) for tuning throws and slams. SLOPArena's engine treats **grabs as a built-in primitive** next to hitboxes/knockback/hitstun — the closest open throw-timing implementation we own. Jolt supplies the bodies: powered ragdolls with per-limb mass for slams, suplexes, and pile-ups. |
| **Still BUILD** | The match itself: grapple state machine (lock-up → control → move → pin/sell) on Lyra GAS or the FiveM host, fed by mocap (CMU shelf + Rohr packs) and tuned in the ragdoll lab. **No open-source pro wrestling game exists** — the survey found only recompilations of commercial games (see Study-Only register), which we do not pull. |
| **Also queued** | The boss's PRIVATE repos — **Bannon** (his main wrestling game), **Infinity-Fighter**, **Brutal-Fist** — are PULL-class by ownership but can't be reached by plain git clone (private). Route: the connected GitHub connector. |

### Wrestling — amateur (folkstyle / freestyle / Greco)
| | |
|---|---|
| **Best base** | Nothing — in any license class, open or commercial |
| **Class** | **BUILD** |
| **What we'd build from** | Jolt constraint setups on the league skeleton: takedowns as directed ragdoll drives, pins as weld-style holds, rides as friction + control-point pressure; the STATS_SYSTEM rule already specced (Grapple must beat the runner's Mass or the move degrades) becomes the scoring heart. Mocap shelf for shot/sprawl/stand-up cycles; the boss's ragdoll lab for feel. |
| **Honest note** | Amateur wrestling is the emptiest lane in all of games — there is no base to buy, borrow, or study beyond real rulebooks. This is the one sport where hand-building is the whole job, and it's also the purest physics-contact showcase in the expansion. |

### Karate / fighting
| | |
|---|---|
| **Best base** | **Ikemen GO** (2D fight brain) + **SLOPArena** (3D fighter architecture) |
| **Class** | **PULL** — both on disk |
| **License** | MIT (both, verified from their own LICENSE files; SLOPArena character packages carry per-package attribution fields) |
| **What it gives us** | Ikemen GO: a complete fighting engine — state machines, frame data (startup/active/recovery), hitbox/hurtbox resolution, throws, supers, training mode, **rollback netcode**, Lua/ZSS mode scripting, 20 years of format knowledge. SLOPArena: a 3D fighter built the modern way — deterministic shared simulation, server-authoritative rollback, and **character packages as data files** (the pattern our per-girl files should copy). |
| **Still BUILD** | The 3D karate gameplay itself (Lyra GAS abilities driven by Ikemen-style frame data + our mocap), and the karate ruleset layer (points, kata/forms mode, kumite windows per the SEXY_SPORTS_STUDY's LFC fighting rules). |
| **FREE-CLOSED extras** | M.U.G.E.N 1.1 (Elecbyte freeware, non-commercial terms — superseded by Ikemen GO; listed for completeness). **Toribash** (free download, closed source): a physics martial-arts game where moves are made by contracting joints — the design reference for physics-first striking; play it, don't build on it. |

### Track & field / running
| | |
|---|---|
| **Best base** | OpenAS (event-structure reference only) |
| **Class** | **PULL** for the reference (GPL-3.0); the sport itself is **BUILD** |
| **License** | OpenAS: GPL-3.0 (verified) — copyleft, so reference-only for us |
| **What it gives us** | A checklist, not an engine: one small GameMaker athletics game's full loop (starts, timing, results). Its author calls the code "very buggy, very bad" — we port the checklist, never the code. |
| **Still BUILD** | Nearly everything: running = locomotion (Rohr + CMU run cycles on the league skeleton) + race rules/timing/false starts; hurdles, jumps, and throws = Jolt physics events; relay hand-offs as a Route-Battle-style timing duel. A ragdoll-runner party mode (Box2D/Jolt) follows QWOP's *idea* — QWOP itself is **not open source** (its own ecosystem states this plainly), so none of its files are used. |

### Soccer
| | |
|---|---|
| **Best base** | GameplayFootball (already held) + **Google Research Football** (new pull) |
| **Class** | **PULL** — covered, twice |
| **License** | GameplayFootball original: Unlicense. Google Research Football: **Apache-2.0** (verified from its LICENSE). |
| **What it gives us** | A maintained, modern build of the full 11v11 soccer engine (rules, fouls, set pieces, offside), a **scenario/drill system** (reusable as our drill-mode format for every sport), and an **agent-training harness** — the recipe for training CPU opponents in simulation. |
| **Still BUILD** | Presentation and roster wiring only — our shared layer (roster data, kits, girls, venues) on the FiveM/Lyra hosts. The soccer brain is done. |

### Swimming
| | |
|---|---|
| **Best base** | **Bounded Buoyancy** (the water layer) |
| **Class** | **PULL** for the water; the sport is **BUILD** |
| **License** | MIT (verified) |
| **What it gives us** | The hard part nobody gives away: believable float/settle/right-itself water physics (added-mass model, waves, currents, splashes), for Godot and Unity, with tested benchmark numbers to tune against. Per-limb buoyancy for a swimmer's body rides on this math. |
| **Still BUILD** | Swimming itself: stroke cycles (mocap shelf), per-limb drag, dive starts, turns, race rules, synchronized routines. No open-source swimming *game* exists in any license class. |
| **FREE-CLOSED extra** | Unreal's built-in **Water plugin** (ships with UE under Epic's terms) — the water surface/ocean side if the Lyra host carries swimming. |

### Basketball — gap check (already a league sport)
| | |
|---|---|
| **Verdict** | **Nothing new with a license.** The survey surfaced only 2D joke-physics toys and stats apps — no open basketball game worth a pull. |
| **Standing plan (unchanged)** | **BUILD** on the FiveM pack (our own Lua — already smoke-tested) + Lyra route; SLOPArena's package format and rollback design are the new references on the shelf. The paid FiveM resources (0R-Soccer, DC Basketball, HKN) stay on the DECISION list, untouched. |

### Football (American) — gap check (already a league sport)
| | |
|---|---|
| **Verdict** | **Nothing new with a license.** 4th & Fury remains STUDY-ONLY (already held); GameplayFootball is soccer, not this football. |
| **Standing plan (unchanged)** | **BUILD** — FiveM pack + Lyra; the Fury meter and late-hit window stay design imports (ideas are free; its code was never pulled). |

---

## Shared systems (the layers every sport uses)

### Character creation / custom teams — like the real sports games have
| System | Class | License | What it gives us |
|---|---|---|---|
| **MakeHuman** | **PULL — on disk** | Code AGPL-3.0; **exported characters CC0** (both verified from its own LICENSE.CODE.md / LICENSE.ASSETS.md) | The working body factory today: parametric humans (mass, muscle, proportions, face dials — the same ground as MORPH_STANDARD), exported as CC0 with zero license friction, then re-rigged to the league skeleton like any other girl. |
| **UMA 3** (Unity Multipurpose Avatar) | **PULL-class — license verified, clone pending** | **MIT** (verified firsthand from the repo's own LICENSE) | The in-engine creator: DNA sliders (blendshapes + bone scaling), shared clothing across avatars, texture atlases, runtime generation, multiplayer avatar packing — the closest open thing to a sports game's create-a-player suite. **Honest status:** three clone attempts (incl. a sparse pull) died in this connection's transfer window at ~0.5 GB+; the full tree is multi-GB. Get it on the boss's PC: `git clone https://github.com/umasteeringgroup/UMA.git`, or the free "UMA 3" package on the Unity Asset Store. |
| SLOPArena character packages | PULL — on disk | MIT | The data pattern: one package per fighter = identity file + gameplay file + cooked runtime. Our per-girl files (roster row + signatures) should mirror this split. |
| WWE 2K-style creation suites, Football Simulator team editor | FREE-CLOSED | Their games' own terms | Already routed in HOST_BUILDS.md: per-girl spec sheets from us, creation done inside each game's own tools on the boss's PC. |

### Physics engines
| Engine | Class | License | Role |
|---|---|---|---|
| **Jolt Physics** | **PULL — on disk** (~55 MB) | MIT | **Primary pick** for standalone hosts: rigid/soft bodies, vehicles, character controller, powered ragdolls; proven at game scale (Horizon Forbidden West); also Godot 4's Jolt option. Tackles, grapples, slams, swim bodies. |
| **Bullet (bullet3)** | **PULL — on disk** (~458 MB) | zlib (core; Extras/ThirdPartyLibs carry their own terms — noted in its LICENSE.txt) | The Blender-side engine: prototype tackles/jiggle against the actual girl meshes inside our existing Blender pipeline before anything reaches a host. |
| **Box2D** | **PULL — on disk** (~8 MB) | MIT | 2D modes and the cleanest teaching implementation of joints/constraints (pins, holds) for the grappling design team. |
| NVIDIA PhysX | Not pulled | Documented by NVIDIA as BSD-3-Clause — *not re-verified from its LICENSE file this run* | Available if a future host wants it; Jolt + Bullet already cover the need, and its repo is multi-GB. Verify in-repo before any future pull, per house method. |
| Chaos (Unreal) / GTA's physics | FREE-CLOSED | Epic / Rockstar terms | The in-host solvers for the Lyra and FiveM builds — used in place, never pulled out. |

### Animation / mocap
| System | Class | Notes |
|---|---|---|
| CMU mocap library | Already held | 2,514 clips on disk (pull-in wave 1). |
| Ikemen GO + SLOPArena | PULL — on disk | Not mocap — the **frame-data model** (startup/active/recovery, hitstop, hitstun) that turns raw clips into fighting moves. |
| Mixamo | FREE-CLOSED | Adobe's free library + auto-rigger; needs the boss's Adobe account (already a queued decision — no account created by this run). |
| Rokoko free mocap library | FREE-CLOSED | Email-form signup (already queued from the tools run). |
| Lyra animation framework + UE retargeting | FREE-CLOSED | Epic terms; already routed in LYRA_ROUTE.md. |

### Netcode
SLOPArena (server-authoritative rollback, MIT, on disk) and Ikemen GO (rollback, MIT, on disk) are the two references; Lyra's built-in replication covers the UE host; FiveM covers the current host. No new pull needed.

---

## STUDY-ONLY register (documented, no code pulled — and why)

- **4th & Fury** — no license file = all rights reserved. Already held as study-only; its design (Fury meter, late-hit window) informs ours as ideas.
- **WWE/AKI recompilation projects** (WWE 2K14 Recomp, WWE '13 Recomp, WWF WrestleMania 2000 Recompiled, Ultimate No Mercy) — these are rebuilt from **commercial game code/ROMs**. Whatever license their own glue code carries, the substance is a commercial game's code, so they sit outside this project's license rules: **not pulled, not built on.** The AKI grappling *design* (timing-based grapples, spirit meter) remains a benchmark we describe in our own words and re-implement from scratch.
- **Street League Football** — closed commercial game; feel benchmark + mode blueprint only (SLF_STUDY.md), unchanged.

## What actually landed in `from_repos/` this run (all depth-1 clones, read-only)

| Folder | Size | License (verified) | For |
|---|---|---|---|
| `sloparena/` | ~1.9 GB | MIT | Fighting architecture, grabs, character packages, rollback |
| `bullet3/` | ~458 MB | zlib | Blender-side physics prototyping |
| `openas/` | ~170 MB | GPL-3.0 | Track event-structure reference |
| `makehuman/` | ~158 MB | AGPL code / **CC0 output** | Character factory |
| `google-research-football/` | ~100 MB | Apache-2.0 | Soccer engine (maintained) + drills + AI training |
| `bounded-buoyancy/` | ~78 MB | MIT | Swimming's water layer |
| `joltphysics/` | ~55 MB | MIT | Primary physics engine |
| `ragdoll-wrestler/` | ~20 MB | Boss's own | Grappling feel lab |
| `ikemen-go/` | ~10 MB | MIT | Fighting engine + frame data + rollback |
| `box2d/` | ~8 MB | MIT | 2D modes, joint literacy |
| `wrestli6game-3/` | ~1.3 MB | Boss's own | Wrestling data model |
| `breakbones-hall-of-meat/` | ~0.5 MB | Boss's own | Wipeout-reel feature slot (scaffold) |

Each folder carries a `CODE_NOTES.md`: what it is, its verified license, what it gives us, and its caveats.
**Not landed:** UMA (MIT verified; clone defeated the transfer window three times — get-it steps in the creator section above) and the boss's private repos Bannon / Infinity-Fighter / Brutal-Fist (route: GitHub connector).

---

## SLF MEGA-PULL (2026-12-03, second wave) — Street League Football, ingredient by ingredient

The boss's order: pull everything open-source/free that makes SLF what it is, everything
else usable from the other open sports games, free alternatives for every closed piece —
aimed at a full game, with a playable visual demo (Part B, below). SLF itself stays
**STUDY-ONLY** (closed commercial game; feel benchmark + mode blueprint in SLF_STUDY.md).
Every license below verified from the repo's own LICENSE file after cloning.

| SLF ingredient | Covered by | Class / license | Status |
|---|---|---|---|
| Physics engine under the tackles | **Jolt** (held) + Bullet + Box2D (held) | PULL — MIT / zlib / MIT | On disk from wave 1. The free alternative to closed PhysX — PhysX itself is BSD-3 per NVIDIA but was not re-verified in-repo; Jolt already covers the need. |
| **Active ragdoll behaviour** (animated body that takes real hits, staggers, falls, gets up) | **godot-active-ragdoll** (DanilKhmyrov) — **NEW PULL**, ~16 MB | PULL — **MIT** (verified) | PuppetMaster-style muscles drive physical bones to the pose; hit-point knock-downs, protective falls, get-up. The missing active half of the ragdoll stack; pairs with the boss's `ragdoll-wrestler` lab. |
| Route Battle 1v1 reps (8 reps, first to 5) | Our own FiveM `league_routebattle` state machine (held) + **longtail-football** — **NEW PULL**, ~25 MB | PULL — **MIT** (verified; bundled Three.js MIT, VT323 font OFL) | Longtail is a real 3D **American** football field in the browser (routes, pass rush, throws, sacks, TD celebration) — the first licensed American-football implementation found; revises wave 1's "nothing new with a license" football verdict. Its contact is sack-only; the rep loop + field presentation are the takeaway. |
| Trick-stick moves incl. **Lift Slam** (animation supply) | CMU mocap library (held) + wh-mocap-viewer throw pairs (held) + **vid2anim** — **NEW PULL**, ~117 MB | PULL — **MIT** (verified; runtime pose models carry their own terms) | vid2anim is the free **retargeting** tool the shelf lacked (video→BVH, retarget to Mixamo/Rigify/UE/DAZ rigs, Blender add-on included) — the free alternative to paid Auto-Rig Pro and account-gated Rokoko retargeting. New slam clips can now be made from phone video. |
| Locker builds whose sliders change physics mass | MakeHuman (held, CC0 output) + UMA 3 (license verified MIT, clone still pending — boss's-PC get-it steps in the creator section above) | PULL / PULL-class | Covered. The mass rule itself is ours (STATS_SYSTEM: sliders → Mass → tackle outcomes). |
| Street fields / stadium + HUD + audio assets | **Kenney asset packs** (kenney.nl) — CC0 1.0 verified at the source (per-pack license field; City Kits for street surroundings, UI Pack, Interface/Impact audio) | FREE (CC0) — documented get-it route, not cloned | Same honest status as UMA: the all-packs GitHub mirror is multi-GB and per-pack zips come from kenney.nl directly. No pack was needed for the Part B demo (field/HUD drawn in code). Pull specific packs on demand when a host build needs them. |
| Mobile netplay | SLOPArena + Ikemen GO rollback (held) + **Colyseus** — **NEW PULL**, ~8.8 MB | PULL — **MIT** (verified) | Colyseus = authoritative rooms/matchmaking/state-sync for web+mobile — the free alternative to closed netplay stacks (Photon-style per-CCU pricing). The layer *around* the match; rollback references cover the match itself. |
| The game feel / mode design itself | SLF_STUDY.md (held) | STUDY-ONLY | Unchanged — ideas and mechanics are free to re-implement; SLF's code/art are never touched. |

**Remainder, named (not pulled this run):**
- **Atthree/ActiveRagdoll** (Unity 6 active-ragdoll package, listed MIT by its package page) — clone refused at its published GitHub URL (git demanded credentials = repo not publicly resolvable at that path). Not retried; the Godot pull above covers the same ingredient.
- **UMA 3** — still pending from wave 1 (clone died 3× in the transfer window; get-it steps stand).
- **Kenney packs** — get-it route documented above; pull per-pack when a build needs them.
- No GitHub 429 was hit this run; all clones were serial.

**Part B — the visual game:** a playable Route Battle demo (Atlanta Alphas' Rosa Delgado vs
HellHounds' Karlach, street field, 8 reps / first to 5, SLF-style scoreboard HUD,
mass×speed tackle contest with ragdoll-style fall, Lift Slam on the trick input) built as a
web artifact — **"Route Battle — Siren League prototype"**. It proves the loop visually with
the project's real teams/data; the production build still lands on the FiveM/Lyra hosts.

## The one-line summary per sport
- **Soccer: SOLVED** (two engines on disk). **Fighting/karate: SOLVED at the systems level** (two engines on disk; 3D gameplay is build-on-top). **Swimming: water SOLVED, strokes BUILD.** **Pro wrestling: base PULLED (his own repos + grabs + ragdolls), match BUILD.** **Track: BUILD** (locomotion + rules; one reference checklist pulled). **Amateur wrestling: BUILD from zero** — the emptiest lane in games, and the best physics showcase of the set. **Basketball/football: unchanged BUILD plans**, no new licensed base exists.

---

## WAVE 3 — COMBAT + OLYMPIC HUNT (2026-12-03, third wave)

The boss's order: every OTHER open-source or free combat/Olympic sport not yet held —
MMA, wrestling, grappling, boxing, fencing, and the full Olympic list. Every license
below verified from the repo's own LICENSE/COPYING file after cloning. Clones were
serial; **no GitHub 429 was hit this run.**

### Pulled this wave — permissive (code usable)

| Folder | Size | License (verified) | What it gives the full-game build |
|---|---|---|---|
| `3d-fighter/` | ~25 MB | **MIT** code; original assets CC BY 4.0 | A complete **3D** one-on-one fighter (Godot 4): 5 fighters, 5 stages, Arcade/Versus/Training, rollback netcode + lobby. First 3D fighting skeleton on the shelf. |
| `ice-riot/` | ~53 MB | **MIT** | Original arcade hockey (C++/UE 5.9): 3-on-3, skating/puck physics, rules, replay buffer — **plus a full fight system** (anger meter, drop-the-gloves, punches/jabs/grabs/uppercuts/blocks). All assets Blender-script-generated on one shared skeleton. Two sports in one pull. |
| `haymaker/` | ~457 MB | **MIT** | Godot boss-rush arcade **boxing** with a career ladder of original fighters — boxing match structure + progression donor. |
| `openbor/` | ~200 MB | **BSD-3-Clause** | OpenBOR beat-'em-up engine — throws/grapples/juggles as data modules; brawler + throw vocabulary donor. |
| `paintown/` | ~87 MB | **BSD-3-Clause** (its own LICENSE file — resolves the old GPL listing confusion) | 2D brawler + a second MUGEN-compatible engine next to Ikemen GO. |
| `super-bash-folds/` | ~97 MB | **MIT** | Browser platform fighter with grabs/throws; fighters as data packs. |
| `junior-hockey-sim/` | ~4.9 MB | **MIT** | Hockey franchise sim (season/playoffs/draft/trades/free agency) — the **career-system donor** whose logic can actually be ported. |
| `openfairway/` | ~162 MB | **MIT** | Golf ball physics library for Godot 4, built to sit on Jolt (held). |
| `open-golf/` | ~94 MB | **MIT** | Complete 3D minigolf game (C/sokol) — course format + putting feel. |
| `waxline/` | ~43 MB | **MIT** | Original skateboarding game (repo: steal-like-an-artist), documented clean-room; physics board + tricks, two parks. |
| `pitchphys/` | ~4.0 MB | **MIT** | Baseball pitch physics — gravity/drag/Magnus, presets, notebooks. |

### Pulled this wave — ⚠️ COPYLEFT, REFERENCE ONLY (OpenAS precedent: checklist/structure, no code ported)

| Folder | Size | License (verified) | Role |
|---|---|---|---|
| `blobby-volley-2/` | ~9.1 MB | **GPL-2.0-or-later** (media mixed) | The only real open **volleyball** game — rally/scoring/bot checklist for a beach-volleyball mode. |
| `bygfoot/` | ~21 MB | **GPL-2.0** | Soccer manager — career/league-system checklist (port the same systems from MIT junior-hockey-sim instead). |
| `knight-duel/` | ~11 MB | **GPL-3.0** | Physics sword-dueling (damage from contact-point velocity, stamina) — the fencing-adjacent checklist. |
| `lhg-baseball/` | ~151 MB | **AGPL-3.0** | Full baseball sim (author's own original DOS game, ported with his permission) — sim checklist beside MIT pitchphys. |

### Study-only this wave (documented, NO code on disk — clones removed after license check)

- **OpenClimber** (Forsidia/openclimber) — open-source 3D climbing game, Godot 4, procedural physics climbing on a custom primitive rig. **No license file anywhere in the repo = all rights reserved → study-only.** Clone deleted; design (animation-free procedural climbing) documented here only.
- **Bowdown** (jacklaplante/bowdown) — multiplayer archery survival. **No license found → study-only.** Clone deleted.
- **Roboxing** (tleichte/Roboxing) — Unity robot boxing. Only third-party plugin licenses inside (FMOD, XInputDotNet); **the game's own code is unlicensed → study-only.** Clone deleted.
- **Throw Hands** (AndrewYin04/throwhands) — webcam-body-controlled 3D fighting in an octagon, deterministic TS sim with grappling + cage work. **No license for its own code → study-only.** Clone deleted. Its real prize is third-party and CC0: it bundles **Quaternius Universal Animation Library 1 + 2** (CC0) — get those from Quaternius directly (below), never via this repo.
- **ZenGM** (zengm-games/zengm) — Basketball/Football/Baseball/Hockey GM sims; its own LICENSE.md says explicitly "This project is not open source" (view/run-locally terms only). **Study-only design reference for career mode; the games themselves are free to play (free-closed).**
- **BJJGraph** (diogoseca/bjjgraph) — BJJ as a position/transition state machine with authored success rates. Data is PolyForm Noncommercial, code license unverified → **study-only.** The position-graph model is the design takeaway for our grappling state machine.
- **FIZL0/opentennis** — code Apache-2.0/MIT but a from-scratch remaster that reads all data from the original commercial PS2 disc at runtime → remake class, study-only.
- **Open4DBoxing** (GPL-3.0) — reconstruction of the commercial 1991 4D Sports Boxing, needs the original game's files → study-only. **OpenOMF** — same remake class (One Must Fall 2097). **Boxing-CLI** (robolivice) — turn-based boxing sim, README says no license specified → study-only. **Fist First Fighting Engine** (jonathanneels) — custom terms with commercial-use conditions → free-closed reference.
- Recomp class (already excluded, confirmed again this wave): VPW2 decomp, NHL 14 recomp, Skate3Recomp/HOPE — commercial-game code, never pulled.

### Free-CLOSED references (named, no code on disk)

- **Quaternius Universal Animation Library 1 + 2** — CC0, 120+ / 130+ humanoid animations incl. combat combos, locomotion, swimming. Downloads ride itch.io session keys → **get-it route like Kenney**: pull the packs directly when a build needs them.
- **KayKit Character Animations** (Kay Lousberg) — CC0, 133 animations incl. melee. Same get-it class.
- **MediaPipe** (Apache-2.0) — pose estimation, the mocap-from-webcam enabler; multi-GB repo → documented, not cloned (same treatment as UMA).
- **MB-Lab** (AGPL-3.0) — Blender character creator; export licensing murky → reference only. **Momentum Mod** — free Source-engine movement (surf/bhop) reference. **Toribash** and **M.U.G.E.N** — already on the register from wave 1.

### Honest empty lanes (searched hard, nothing real exists)

- **MMA game** — nothing. Throw Hands' octagon webcam fighter (study-only) is the nearest miss.
- **BJJ / grappling game** — nothing playable. BJJGraph's state machine (study-only) is the only grappling-specific design artifact found.
- **Judo game** — nothing. **Pro wrestling** — still nothing beyond the boss's own repos + the excluded recomps.
- **Weightlifting game, gymnastics game, cycling game, rowing game** (only rowing-machine monitor apps), **surfing game** (only a for-sale HTML5 arcade source listing), **equestrian, handball, rugby, lacrosse, badminton, squash, dodgeball** — nothing with a usable license, most with nothing at all.
- **Tennis** — only a GPLv2 OCaml game (Free Tennis, SourceForge tarballs — documented, not cloned) and remake-class projects. **Table tennis** — nothing real.
- Bar-path / kiplab-style apps are weightlifting/gymnastics *analysis* tools, not games.

### Wave-3 verdicts per lane

- **Boxing: COVERED** (haymaker MIT pulled; structure + career). **Hockey: COVERED TWICE** (ice-riot play + fights, junior-hockey-sim franchise). **Fighting: DEEPENED** (3D Fighter adds the 3D skeleton; OpenBOR/Paintown/Super Bash Folds add throw/brawler depth). **Golf: COVERED** (physics + minigolf). **Skateboarding: COVERED** (waxline). **Baseball: physics PULLED, sim REFERENCE.** **Volleyball / fencing / soccer-career: REFERENCE checklists** (copyleft). **Climbing / archery / robot-boxing / octagon-fighting: STUDY-ONLY** (no license). **MMA, BJJ, judo, wrestling, weightlifting, gymnastics, cycling, rowing, surfing: BUILD lanes** — nothing to pull; they stand on Jolt + the grapple state machine + mocap we already hold.

---

## EMPTY-LANE RETRIEVAL (2026-12-03, follow-up to wave 3 — boss: "get all those")

The closest items for the empty lanes, retrieved and filed. **Execution-risk note:**
both git clones fired this run (Throw Hands, OpenClimber) returned tool results
that failed an execution-risk check. Those two folders are on disk but are
**quarantined**: nothing in them has been run, built, installed, or executed —
plain-text inspection only — and no further repo clones were fired after the
second flag. The remaining clone-class items below are **identified and
license-verified, pulls pending a go-ahead on cloning** (one decision covers
all of them).

### Filed on disk

- **Throw Hands** (AndrewYin04/throwhands) → `from_repos/study_only/throw-hands/` (~37 MB).
  **STUDY-ONLY** — no LICENSE file in the repo, author's code all rights reserved.
  Webcam-body-controlled 3D octagon fighter (deterministic TS sim; clinch/knees/
  Shoulder Throw grappling, guard meter, cage slams). Design reference for the
  MMA/grapple state machine only — never wired into any build. CODE_NOTES.md inside.
- **OpenClimber** (Forsidia/openclimber) → `from_repos/study_only/openclimber/` (~14 MB).
  **STUDY-ONLY** — no LICENSE file (README says "open-source" but ships no license =
  all rights reserved). Godot 4 procedural animation-free climbing. Design reference
  only — never wired into any build. CODE_NOTES.md inside.
- **MediaPipe 1.3.0** (Apache-2.0, verified from PyPI metadata) → `downloads/mediapipe/`.
  **USABLE.** Package route, monorepo NOT cloned: manylinux x86_64 + win_amd64 wheels
  and the Pose Landmarker lite/full/heavy .task bundles, downloaded as official
  release files (nothing installed or run). Checksums in downloads/CHECKSUMS_SHA256.md;
  details in downloads/mediapipe/CODE_NOTES.md.
- **Quaternius Universal Animation Library 1 — Standard** (CC0 1.0, verified from the
  zip's own License.txt) → `downloads/animations-cc0/Universal_Animation_Library_Standard.zip`
  (14,541,205 B, sha256 in downloads/CHECKSUMS_SHA256.md). Got via the Godot Asset
  Store's official Quaternius mirror (asset download 44) — no itch account needed.
  45+ humanoid clips (Godot GLB + Unity/Unreal FBX). Pro ($9.99+) / Source ($14.99+)
  tiers list-only in PAID_FINDS.md.

### Identified + license-verified — pull pending the clone go-ahead

- **Bowdown** (jacklaplante/bowdown) — multiplayer archery survival. Wave-3 verified:
  no license → **STUDY-ONLY** class, target shelf `from_repos/study_only/bowdown/`.
- **Roboxing** (tleichte/Roboxing) — Unity robot boxing. Wave-3 verified: only
  third-party plugin licenses inside (FMOD, XInputDotNet), own code unlicensed →
  **STUDY-ONLY** class, target shelf `from_repos/study_only/roboxing/`.
- **BJJGraph** (diogoseca/bjjgraph) — **REFERENCE** class. BJJ position/transition
  state machine with authored success rates. Terms recorded exactly as wave 3
  verified them: **data is PolyForm Noncommercial; code license unverified.**
  Target: `from_repos/bjjgraph/`.
- **Free Tennis** (GPLv2, OCaml, SourceForge tarballs) — **REFERENCE/copyleft** class,
  same as the other GPL pulls (structure only, no code ported). Target: `from_repos/free-tennis/`.
- **image-tracker** (amadeu01/image-tracker) — the principal **licensed** bar-path
  tracker: **MIT verified from its own LICENSE file** (this run), ~44 MB, Rust —
  bar path + velocity + rep metrics from a phone squat video. **REFERENCE (analysis
  tool, not a game)**, pull pending. Note: the most complete bar-path app,
  **Croway/barpath**, has **no license at all** (no LICENSE file; GitHub license
  field empty — verified this run) → unlicensed, study class, not pulled.
- **OpenRowingMonitor** (JaapvanEkris/OpenRowingMonitor) — **GPL-3.0 verified from
  its own LICENSE file** (this run) → **REFERENCE/copyleft** class (rowing-machine
  monitor tool, not a game), pull pending.

### The remaining six — PULLED (2026-12-03, boss approved)

All six landed, serially, each with CODE_NOTES.md (class on line 1):
**Bowdown** → `from_repos/study_only/bowdown/` (~534 MB, STUDY-ONLY, quarantined);
**Roboxing** → `from_repos/study_only/roboxing/` (~320 MB, STUDY-ONLY, quarantined);
**BJJGraph** → `from_repos/bjjgraph/` (~327 MB, REFERENCE — data PolyForm
Noncommercial, code license unverified); **Free Tennis** → `from_repos/free-tennis/`
(~14 MB, REFERENCE/copyleft GPLv2 — the SourceForge direct path 404s, so the
tarball is Debian's archived copy of the upstream 0.4.8 source, sha256 in its
CODE_NOTES.md, extracted under `src/`); **image-tracker** → `from_repos/image-tracker/`
(~87 MB, REFERENCE tool, MIT — its clone result was execution-risk flagged, so
nothing was built or run); **OpenRowingMonitor** → `from_repos/openrowingmonitor/`
(~13 MB, REFERENCE/copyleft GPL-3.0). Study-shelf quarantine discipline held
throughout: text inspection only, nothing executed.

### Blocked on the boss's itch action (exact step)

- **Quaternius Universal Animation Library 2 — Standard** (CC0, free, 17 MB) and
  **KayKit Character Animations — "Free 1.1"** (CC0, free, 14 MB): no official
  no-account mirror exists (Godot store carries only UAL 1; neither maker has a
  GitHub release). itch serves the free files only through its $0 claim flow,
  whose form requires an email. **Exact step:** open
  https://quaternius.itch.io/universal-animation-library-2 → Download Now →
  enter $0 → claim with an email → download "Universal Animation Library
  2[Standard].zip"; same at https://kaylousberg.itch.io/kaykit-character-animations
  → download "Free 1.1". Drop both zips in downloads/animations-cc0/ and they get
  checksummed + manifested. Paid tiers (UAL2 Source $14.99+, KayKit Source Files
  $7.49+) are list-only in PAID_FINDS.md.

### Surfing — list-only (zero-dollar rule)

- **Flipping Surf | HTML5 Arcade Surf Racing Game** (Tawajo, CodeCanyon) — **$5.00** —
  recorded in PAID_FINDS.md with its link. NOT bought. (Wave 3 named no specific
  listing; this is the current matching for-sale HTML5 surfing source. A second
  listing, Surf Rush at $39.00, is recorded beside it.)
