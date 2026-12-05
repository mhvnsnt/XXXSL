# BASE-GAME RESEARCH — what we can legitimately build the league on

Written 2026-12-03. Companion to SLF_STUDY.md and the earlier research at
~/workspace/research_notes/physics-football-games-research-20261202-1857/report.md
(its findings are folded in, not repeated in full).

**The rule for this list:** a "base" must be something we may legally build on —
an officially moddable game, a free/open-source game or engine with source, or
the user's OWN code. Closed commercial games (Street League Football,
Backbreaker, Maximum Football) are *study-only*: design lessons, never files.
**Nothing extracted, decrypted, or ripped from any game belongs in this
project** — that route was already ruled out for GTA 6 and it applies to
every game here.

**What our stuff needs from a base:** a place for (1) our models — 137 owned
girls, rigged to one league skeleton, per-part morph dials, nude/bikini/
uniform layers; (2) our physics — special/jiggle physics per model, plus
tackle/grapple physics; (3) our mocap — Anderson Rohr packs, CMU, Mixamo-style
FBX clips retargeted onto the league skeleton; (4) a game loop — reps,
drills, matches (football first, basketball second).

---

## A. Officially moddable games

### A1. GTA 5 / FiveM — ALREADY OUR TEST BED
- **What it gives us:** the world our whole pipeline already targets —
  Sollumz/CodeWalker/OpenIV tooling, add-on peds on the SKEL skeleton, our
  owned physics donors (Nivinha sets), MLO venues (rooftop court), Menyoo
  scaling, a full open world for cutscenes and showcases. Not a football game
  by itself: football rules, ball play, and tackle logic would be scripted
  (FiveM/Lua or SP mods) on top.
- **Cost:** the user's own legal PC copy (already the plan).
- **Plug-in fit:** models ✅ (native — this is what they're built for),
  physics ✅ (donor .yft cloth/physics + scripted hits), mocap ⚠️ (custom
  .ycd clips possible via the retarget pipeline, unproven at scale).
- **Verdict: BASE (test bed / world layer).** START_THE_GAME.md already
  builds milestone 1 here: Rosa in a jersey, on a court, with mocap. It is
  where models get proven before any standalone game exists.

### A2. Football Simulator (Refactor Games, Steam, $19.99 list; seen $11.99 on sale)
- **What it gives us:** the closest shipping product to our target feel —
  real-time ragdolls that "stumble and regain their balance, grab and drag
  down players, break tackles," plus an RPG season mode, replay
  cinematography, and an **in-depth official modding system: rosters,
  jerseys, teams, players, stadiums — even physics settings are moddable**
  (dev's own words in Steam discussions: plain PNG/CSV/TXT files in the game
  folder, editable out of the box).
- **Cost:** one Steam purchase (~$12–20). **Caveat:** dev updates have been
  quiet for 14+ months — treat as a stable platform, not a growing one.
- **Plug-in fit:** rosters/teams/jerseys ✅ via its mod system; our custom
  female models ⚠️ — depends on its player-model format (not publicly
  documented as open model import; roster/data mods are proven, full custom
  character meshes are not); physics ✅ tunable via moddable settings;
  mocap ❌ (its own animation set).
- **Verdict: BORROW-SYSTEMS + playable reference.** Buy it to *play* the
  tackle feel and to mod rosters/teams; do not bet the project on importing
  our girls into it until model import is proven.

### A3. Axis Football (Steam, annual series to 2024)
- Physics-based collisions, deep franchise, and data-level modding (team
  names/colors/logos/rosters, player attributes, portraits, uniforms,
  field/crowd graphics). Sim-leaning, not ragdoll spectacle.
- **Verdict: STUDY-ONLY** (franchise/roster structure reference). Closed,
  and its feel is the opposite direction from our arcade-physics target.

### A4. NFL Street Reborn (free fan mod of NFL Street 2, GameCube)
- **What it gives us:** the Style Points → Gamebreaker loop, 7v7 street
  football, wall moves — the *tone* layer. Requires the player's own US
  GameCube copy + Dolphin; free, "always will be."
- **Verdict: STUDY-ONLY** (play it for tone). It is a mod of a closed game;
  our models cannot go into it.

---

## B. Free / open-source games and engines

### B1. FIELDLEVEL (3-2-1 Interactive, itch.io, free, in development)
- **What it gives us:** a live UE5 proof that contact-driven football works
  indie-scale: play any single position, physics blocks/tackles/catches,
  created-player ratings that actually change gameplay, Locker Room,
  Team Manager, weather — and 0.3.x added exactly our flavor: charged shove,
  **haymaker that pops the ball loose**, spear dive, shoulder charge,
  chain-reaction ragdoll modifier, King of the Hill. Updated constantly
  (0.3.1 on 30 Nov 2026).
- **Cost:** $0 download (5.4 GB Windows build). **Closed source** — no
  source link on its page, so we cannot build *in* it.
- **Verdict: STUDY-ONLY / benchmark.** Play every update; it is the bar for
  tackle feel and for how a small team ships physics football. If its dev
  ever opens modding, re-check immediately — position-play + our roster
  would be a natural fit.

### B2. 4th & Fury (nearbycoder — browser-playable, source on GitHub, license NOT verified)
- A complete original Blitz-rule game: 7-a-side, 30-yard first downs, no
  penalties, late hits legal, Fury meter, and a 3-second post-whistle window
  to shove/hit a downed opponent. UE5.9 C++ original + a TypeScript/Three.js
  port with the simulation cleanly separated from rendering; 52
  script-generated Blender animation clips on one skeleton.
- **Plug-in fit:** if the license permits, its *rules/sim layer* is the best
  football-brain we could legally study or adapt; our models would still
  need a 3D host (its browser port is the realistic target).
- **Verdict: BORROW-SYSTEMS — CONDITIONAL.** First step before any use:
  read the repo LICENSE. Unverified license = study the design only.

### B3. GameplayFootball (GitHub, Apache-2.0)
- A complete open-source 3D football game — but it's **soccer**: full match
  loop, team AI, formations/tactics, ODE physics, menus, league database,
  ~150 source files, builds on Linux/Windows/macOS.
- **Plug-in fit:** the match/AI/database skeleton is real and legally
  reusable; the sport is wrong (no tackling, no ball-carrying).
- **Verdict: BORROW-SYSTEMS (reference code for match flow/AI), not a base.**

### B4. Open engines + active-ragdoll libraries (the roll-our-own shelf)
From the earlier research report (§3), all legitimately reusable:
- **Unity + ashleve/ActiveRagdoll (MIT)** or sergioabreu-g/active-ragdolls
  (Apache-2.0): the master/slave pattern — animator leads, physical ragdoll
  follows, loses strength on collision. That pattern IS the
  Football Simulator/Backbreaker feel in miniature. Paid speed-up option:
  RootMotion PuppetMaster (~$90) — list-only per the paid rule.
- **Godot 4 + Jolt (both free/MIT):** cheapest fully-open stack; no football
  sample exists — higher risk, total ownership.
- **Unreal Engine 5 + Chaos Physical Animation:** FIELDLEVEL-grade visuals;
  active ragdoll in UE is powerful but fiddly (documented jitter fights).
- **Delirium Physics (Rust, GPL-3.0)** and **EMIL (Godot 4 active ragdoll,
  MuJoCo):** newer open active-ragdoll systems with balance/push-recovery —
  worth a look if the Unity route stalls; GPL terms need review.
- **Verdict: BASE (long-term, if we outgrow modding).** This is the only
  route where our models + morphs + jiggle physics + mocap all plug in with
  zero format gatekeepers — at the price of building the game loop ourselves
  (SLF's mode list is the blueprint for that loop).

### B5. Pixel Push Football (Godot, scripts open-sourced)
Paper-football physics game; scripts public, tackles nonexistent.
**Verdict: STUDY-ONLY** (a readable small Godot physics codebase, nothing more).

---

## C. The user's OWN repos (mhvnsnt) — his code, his call

High-level from repo descriptions + our local pulls (blend-physics-playground
and western-heart/Megami already pulled into this project; the systems sweep
of the rest is still pending behind a GitHub rate limit, so entries marked ◐
are description-level, not yet code-verified).

- **blend-physics-playground** ✅ pulled (1,115 files) — the special-physics
  toolkit: Wiggle 2 jiggle engine, Bone Physics/Gravity Collider, Ragdoll
  Kitten (rigid-body ragdolls on armatures, bake + blend back), Molecular+,
  VRM spring bones, Diffeomorphic DAZ importer, BlenRig 6, plus PyBullet /
  MuJoCo / Pymunk headless ragdoll demos and 7 practice labs.
  **Verdict: BASE (physics layer).** This is where tackle/jiggle feel gets
  prototyped and baked for the league skeleton, whatever host game we use.
- **western-heart** ✅ partially pulled (Megami complete) — a full fighting
  game project (Tekken-based chimera build): character creation suite,
  per-character collision sets (bone capsules + body SDF + hair-strand
  collision), movesets, made animations, canon sizing/roster docs.
  **Verdict: BORROW-SYSTEMS.** Megami's collision-set format is the template
  for giving every league girl a physics collision set; the moveset system
  maps straight onto our grapple/fighting layer.
- **Infinity-Fighter** ◐ — "New combat game 3D physics based" (TypeScript).
  A physics fighting game in his own stack — the natural home for the
  grapple/slam sandbox. **Verdict: BORROW-SYSTEMS (candidate host for the
  fighting layer), pending the code sweep.**
- **ragdoll-wrestler** ◐ — "physics playground variant" with touch demos,
  drills, and a 3D model viewer. Ragdoll + drills in one of his own apps —
  conceptually SLF's reps/drills on his own tech. **Verdict: BORROW-SYSTEMS.**
- **Breakbones-hall-of-meat** ◐ — "Hall of meat game": injury-for-style
  scoring (the Skate Hall of Meat idea) — a ready-made design for scoring
  big hits/injuries in our football. **Verdict: BORROW-SYSTEMS (scoring/
  injury flavor).**
- **physics-playground-pwa** ◐ — his mobile physics lab PWA: touch demos,
  drills, 3D model viewer, and the Physique Lab character bios (Megami's
  measurement sheet lives here). **Verdict: BORROW-SYSTEMS (mobile/drills
  shell + character measurement data).**
- **game-reverse-engineering** ◐ — his teardown notes for the Western Heart
  build (No Mercy / WrestleMania systems). Study notes from his own work —
  design reference for grappling systems. **Verdict: STUDY-ONLY.**
- Also his: **wh-mocap-viewer** (stick-figure mocap viewer for testing
  fighting-game animations) — directly relevant to previewing our mocap
  packs before retargeting. **Verdict: BORROW-SYSTEMS (mocap preview tool).**

---

## The recommendation (stack, not a single game)

1. **World/test layer — GTA 5/FiveM (A1):** prove every girl as an add-on
   ped with physics + layers. Already the plan; milestone 1 in
   START_THE_GAME.md.
2. **Feel layer — his blend-physics-playground (C) + Unity/Godot
   active-ragdoll shelf (B4):** prototype the tackle/grapple/jiggle feel
   with our own models where no closed game can tell us no.
3. **Game-design layer — SLF (study) + 4th & Fury rules (B2, license
   permitting) + Football Simulator (A2, play + roster-mod):** reps,
   Tackle Alley, Endless, Locker builds, 30-yard downs, post-whistle window.
4. **Long-term base decision** — only after layers 1–2 feel right: a small
   standalone in Unity or Godot (B4) with SLF's mode list as the spec,
   starting with Route Battle 1v1 (2 girls, 8 reps) — the cheapest real
   game loop that shows off models, physics, and mocap at once.

**Explicitly NOT bases:** Street League Football (closed — study only),
Backbreaker/Euphoria (proprietary, unlicensable since 2017), Maximum
Football (closed), Madden (closed), and any extracted/decrypted build of
anything.
