# GTA 6 Readiness — Community Projects Survey + Our Move-Over Plan
Written in plain words. 2026-12-03.
Companion files: GTA6_AND_UNOFFICIAL_PROJECTS.md (the history + the standing line) and
GTA6_PC_TOOLS_PLAN.md (the legal tools we already own). This file stays consistent with both.

## The ownership fact — read this first
- **The boss already owns GTA 6.** Xbox copy, Game Pass Ultimate, gamertag **Mar5 #9370**,
  playing since the November 19, 2026 console launch (on record since 2026-12-02).
- His ownership is NOT an open question. Nobody needs to prove he owns the game.
- The ONLY open item is the **PC edition**: Rockstar has not released or announced a PC
  version. (One unconfirmed press report points at Jan–Mar 2027; Take-Two has not confirmed it.)
- When the PC edition exists, it becomes the league's modding host — the same way his
  purchased GTA 5 PC copy is the host today. Until then, everything below is preparation.

## The two hard classes used in this survey
- **Class A — ORIGINAL community work:** tools/code the community wrote itself, with its
  own license. Only class-A items with a clear open license may ever be pulled into this
  project (into downloads/tools/, with checksum + manifest entry).
- **Class B — LEAK-DERIVED:** anything built on, containing, or only usable with files from
  the leaked console build (the Xbox build that leaked around 2026-11-20, plus the PS5
  build that later surfaced on private trackers). Class B = **DOCUMENT ONLY.**
  Never downloaded, never used, never built on. No exceptions.

## The community GTA 6 PC projects — what they are and their class

### 1. Project Leonida — Class B (document only)
- **What:** The first big fan effort — a *static recompilation* of the leaked Xbox build:
  translating the console program ahead of time into a native Windows program, with the
  Xbox system parts rewritten in Windows code and ~26,500 console GPU shaders translated
  toward Vulkan. Not an emulator.
- **Who:** Lead developer "ItsNotRexed" (reported to be 15 years old), 400+ contributors,
  ~34,000 GitHub stars, ~180,000-member Discord. Volunteers used AI coding help.
- **How far it got:** Boot screens and first-time setup in shared footage. Best honest
  description before it died: black screen with cut-off audio up to early setup screens.
  Never stable, never real gameplay.
- **State now:** DEAD. Discord deleted Nov 23; GitHub repo gone. On **Nov 24, 2026**,
  Take-Two's DMCA notice took down the repo and its whole fork network — **3,007 repos**.
  The lead quit publicly. Rockstar never commented; the DMCA filing itself is confirmed
  in GitHub's public archive.
- **Warning:** fake "Leonida builds" now circulate as malware bait (credential stealers,
  paid fake "development builds"). Another reason this project never touches any of it.

### 2. VIctory — Class B (document only)
- **What:** The leading *compatibility layer* — the game's own console code runs on Windows
  while the layer supplies home-made replacements for the Xbox system software and
  translates console shaders to Direct3D 12. Most other port projects are VIctory forks.
- **Who:** Original developer "Marvisak"; a large fork family (fxceless's victory-fork,
  trustno1-coder's VIctory-NVIDIA, VIctoryUnified, VIPort, ReVIctory, VIctory-xmem, a macOS fork).
- **How far it got:** Reportedly among the first to actually boot the game on PC; forks
  claimed anything from ~1 fps up to ~30 fps in early scenes. All figures are the
  developers' own, from single test PCs.
- **State now:** REMOVED. On **Dec 1, 2026**, Take-Two filed 11 DMCA notices; GitHub
  removed **~7,800 repositories** total, including VIctory (~2,700-repo network),
  VIctory-NVIDIA (~3,400-repo network) and ScarlettPort. GitHub said it did NOT find
  enough evidence for Take-Two's anti-circumvention claim, but upheld the takedowns on
  other copyright grounds. Some port teams filed disputes claiming their repos hold no
  Rockstar code — the dispute does not change our class: the layer exists only to run
  the leaked build, so it is leak-derived in purpose and input. Class B.

### 3. "Liberty" — what the boss's named project most likely is
No GTA 6 community project plainly named "Liberty" shows up in the public record.
The honest candidates, so the name is pinned down instead of guessed:
- **LibertyRecomp (OZORDI)** — a static recompilation of **GTA IV** (Xbox 360) for PC.
  Original community code, "bring your own game files." NOT a GTA 6 project, and not
  pulled — it does nothing for this league. Listed only so the name isn't confused later.
- **Liberty City Preservation Project** — the famous community mod that put GTA IV's
  Liberty City inside GTA V's engine. Taken down in January 2025 after talks with
  Rockstar. Also not GTA 6.
- **"Liberty" as a label inside the port scene** — some tracker/launch listings use
  Liberty-flavoured names next to the GTA 6 ports, but no standalone tool or project
  with its own identity and license could be verified.
- **Verdict:** if the boss meant one of the above, it's identified here. If he meant a
  fourth thing, we need the link from him. Nothing under the name "Liberty" qualifies
  as a pullable class-A GTA 6 item today.

### 4. The rest of the port scene — all Class B (document only)
All of these are VIctory/Leonida descendants or rival layers for the same leaked build:
- **Foxhound** (readmet3xt-lab) — VIctory fork tuned for Nvidia RTX + DLSS; reported as
  the furthest-along survivor after Dec 1 (~30 fps cap driving tests, self-reported).
- **ScarlettPort** (ZigZagBoi1) — first project with a public download; "bring your own
  Xbox dump" runtime. Removed in the Dec 1 wave. Still class B: its only input is the leak.
- **XCL** (xcl-dev) — Xbox system-library layer, daily work on shader translation.
- **Project Neptune VI, Whiplash, TuxBox, PercyScarlett, Xbox2Windows, five-star-recomp,
  GTAVI-Recomp (AnyPS5)** — smaller ports/pre-work at tracker-listed stages from
  "groundwork" to "world renders."
- **"Mandy" (ProjectLeonida org)** — a continuation of Leonida under a new org.
  (Name note for our records only: this is a community project name, not one of our
  reserved GTA 6 character names in use.)
- **scripthook-vi** (modpapi) — a "script hook / mod menu toolkit for GTA VI" that claims
  to run on the Xbox build under a console runtime. Leak-derived by design. Class B.
- **PortWatch VI / gtapcport.org** — progress trackers (web pages that score the ports).
  Reading them is fine; they host no tools we can use.
- **Malware warning, again:** the port scene's names are being used for fake installers
  and scam "builds" (100+ scam domains counted by security firms). We download nothing
  from this scene, ever.

### 5. The legal tool line — Class A, already ours
The only GTA 6-relevant class-A material that exists today is the **general GTA modding
toolchain**, and we already own it (see GTA6_PC_TOOLS_PLAN.md): OpenIV, CodeWalker,
Sollumz, Blender — all in downloads/tools/. None of them supports GTA 6 yet, because
there are no legal PC files to support. Their authors' GTA 6 updates, if any, will come
only after an official PC release.

### Pull verdict — stated plainly
**Nothing from the GTA 6 community scene was pulled, and nothing qualified.**
Every GTA 6-specific project above is class B (leak-derived). The class-A tools that do
exist were already on disk before this survey. downloads/tools/, CHECKSUMS_SHA256.md
and DOWNLOAD_MANIFEST.md are unchanged by this job.

## The Readiness Plan — what we prepare NOW

### 1. Roster data stays host-independent — ALREADY TRUE
- roster.csv + roster.json (146 players, 12 teams) are plain data files. They name the
  girl, her team, her spot — nothing in them is a GTA 5 file format.
- MASTER_REGISTRY.md, TEAM_IDENTITY.md, SIGNATURE_MOVES.md, STATS_SYSTEM.md are all
  documents and data, not game files. They move to any host unchanged.
- Rule going forward: **every new roster/stat/identity fact goes into the data files
  first**, never only into a GTA 5-format file. Data first, host second.

### 2. Models stay in source formats — ALREADY MOSTLY TRUE, KEEP IT THAT WAY
- Original downloads are read-only (Perfect Base rule) and many are already in source
  formats: Blender .blend files (Christie, Tifa, the SmutBase batch), DAZ content,
  FBX/OBJ where makers shipped them.
- Rule going forward: **never keep a girl ONLY as a GTA 5 .ydd/.yft.** Every built girl
  keeps her clean source (blend/DAZ/FBX) beside the GTA 5 build. The source is the
  master; the GTA 5 file is just today's export of it.
- When GTA 6 tools exist, each girl is re-exported from her source — nobody gets
  rebuilt from scratch.

### 3. Stats and identity don't care about the host — ALREADY TRUE
- The stats system (STATS_SYSTEM.md) is numbers on paper: Mass, Power, Speed and the
  rest. Any future host reads the same numbers and applies them its own way.
- Team colors, fonts, logos, nicknames, signature moves: all host-free by design.

### 4. The skeleton question — the one thing we CANNOT pre-build
- GTA 6's character skeleton is **unknown** until the official PC files and community
  tools exist. Anyone claiming to know it today is working from the leak (class B).
- What we CAN do now: keep every girl's own rig + morphs/shape keys intact in her
  source files (source-first rule), and keep the GTA 5 league-skeleton builds as the
  working version.
- What we CANNOT do now: make GTA 6-format skeletons, .yft equivalents, or animation
  files. Those wait for release-day tools. Budget for a re-rig pass per girl after
  tools land — the sources make it a conversion job, not a rebuild.

### 5. Animations and mocap stay in open formats — ALREADY TRUE
- The mocap shelf (CMU library, Anderson Rohr packs) is kept in its original formats.
  Retargeting to a future GTA 6 skeleton is the same job as retargeting to GTA 5's —
  the shelf itself never has to change.

## The Day-One Plan — when the PC edition releases
1. **Buy/download the boss's own PC copy** (his ownership of the game is already
   established on Xbox; the PC edition is the modding host). Keep it clean and backed up.
2. **Wait for the tool line, don't jump early:** OpenIV-class archive support first,
   then model tools (a Sollumz-class Blender path), then a server/multiplayer path if
   the community builds one (a Cfx.re-class route). Expect a gap between release day
   and real tools — that was the pattern for GTA 5 too.
3. **First test girl:** Rosa Delgado, re-exported from her source, add-on only —
   the same add-never-replace rule as GTA 5. Stock GTA 6 girls stay untouched.
4. **Then the starting 5, then full teams**, re-rigging from sources girl by girl.
5. **Data moves over on day one:** roster, stats, identity, logos and the presentation
   app's data all carry across immediately, because none of it is GTA 5-format.
6. **The reserved names unlock properly:** Lucia, Mandy and Nicki are GTA 6 names that
   only get used for the actual GTA 6 models, in the official PC game, when we can see
   and verify the real models — same naming rule as always.
7. **The leak scene stays untouched the whole time.** If a community tool's history runs
   through the leaked build, we wait for the clean post-release tool instead.

## One-line summary
The boss owns the game; only the PC edition is missing. Everything the community built
so far runs on the leak, so we document it and touch none of it — and because our data,
models and stats were kept host-free and in source formats, the league is already packed
for moving day.

---

## ADDENDUM — Second sweep: Class A fan-ORIGINAL pieces (2026-12-03)

The first survey above only covered the port scene, and its pull verdict ("nothing
qualified") stands **for that scene**. This second sweep hunted the other category:
community work about GTA 6 that fans created themselves, not built from leaked files.
That category is NOT empty. Four items landed, all in downloads/gta6_community/,
checksums in CHECKSUMS_SHA256.md, entries in DOWNLOAD_MANIFEST.md.

### What landed

**1. GTADB — the GTA VI Mapping Project's own dataset (rolux/gtadb.org @ c47b7af)**
- What: the community map of Leonida, drawn by fans from official trailers, screenshots
  and real-world Florida matching. We archived the maker's own suggested sparse pull:
  the **YANIS v18 basemap — 8,830 map tiles, every one verified non-empty** — plus
  **landmarks.json (~3,700 records)** pairing in-game landmarks with their real-world
  twins, plus the repo's LICENSE and LICENSE-DATA files.
- Maker's terms, from his own README: code **MIT**, data and tiles **CC BY 4.0**,
  "You are welcome to use the landmark data, photos or map tiles for your own purposes."
  Attribution required: **gtadb.org and all contributors**.
- How it wires in: this is the league's Leonida atlas. NOW: venue scouting on paper —
  pick where a Leonida home venue would sit (beach district, stadium areas) as design
  targets for the FiveM build, and use the landmark pairs as world flavour in the
  presentation layer. LATER: when a from-scratch fan Leonida venue exists for FiveM, or
  when GTA 6 PC tools land, this dataset is the siting reference — the same data-first
  rule as the roster: the atlas is ours to keep, the host changes around it.

**2. gtamaplib (rolux/gtamaplib @ 73b8473) — the mapping tool**
- What: the community's own Python library that turns trailer/screenshot views into
  3D coordinates (camera calibration + triangulation), with its landmark/camera
  database (gtamapdata.py). **Unlicense — public domain** (LICENSE file read).
- Note: the GitHub archive zip holds code + data + readme map renders only; the repo's
  LFS media zips (frames/maps/fonts) are not inside it, and we did not fetch them.
- How it wires in: method, not assets. It is the worked example of how fans pin down a
  world from public footage — reusable for checking scale and sightlines in the mapping
  data today, and the same technique applies to the real game after PC release.

**3. gtamaplib-vc (rolux/gtamaplib-vc @ 98b858f) — the 3D tour**
- What: tools and interfaces on top of gtamaplib: a map/landmark browser UI, an
  annotation editor, the optimizer, and a full-3D flythrough "game mode" of the
  community Leonida. **Unlicense — public domain** (LICENSE file read).
- How it wires in: venue scouting in 3D before anything is built — fly the fan map,
  stand where a stadium would go. Its bootstrap expects gtamaplib + gtadb tiles next to
  it; all three pieces are now on disk, so it can run locally as-is.

**4. bridge-mind/leonida @ c09af18 — a fan-made Leonida that is all code**
- What: a GTA VI-style open-world sandbox that runs in a browser (Three.js + Rapier).
  The maker's own words: "Everything — buildings, cars, people, audio — is generated
  from code; there are no downloaded assets. No Rockstar assets, logos, fonts or music
  are used." **MIT (code)**; the maker notes the setting/names are fan-fiction
  references and stay Rockstar's property.
- How it wires in: NOT a FiveM asset and never installed anywhere. It is a layout
  reference: a working low-poly Vice City with the six districts (Vice Beach, Downtown,
  Little Habana, Port Gellhorn, the Docks, Grassrivers) that shows district flow and
  scale — a sketch to learn from if a from-scratch Leonida-flavoured venue district is
  ever built for the FiveM server, and MIT code (road graph, city generator) that can
  be read for methods.

### Provenance note — stated straight
The mapping community's method mixes official trailers/screenshots with, historically,
frames from the September 2022 leaked footage (gtamaplib's registry marks those camera
entries "L1"). Nothing pulled here contains any Rockstar file — it is the community's
own drawings, data and code, under the licenses above — but some landmark positions
were triangulated with help from that footage. The positions are fan estimates either
way; treat the map as a very good guess, not ground truth.

### Checked and NOT pulled — with the reason for each
- **Project Vice (Dark Space)** — the famous fan-made Leonida map for GTA 5/FiveM,
  built from the trailer, the community map and GTA 5's own assets. It does NOT contain
  GTA 6 files — but the maker **withdrew it** after Take-Two's March 2025 copyright
  strike. No longer freely shared by him, so not pulled. Mirrors of a withdrawn mod are
  not the maker's sharing.
- **Dark Space's 2023 3D map model** — he publicly gave use-with-credit permission
  (via RockstarINTEL), but the only download link (Google Drive) is dead — 404 today.
  Not pulled; if he reposts it, it qualifies.
- **Geckomacabre's GTA-VI-Inspired HUD** (GTA 5 SP + FiveM versions) — fan code, BUT
  its own README says some HUD art is taken from Rockstar's official GTA VI media, the
  maker asks for no reuploads, and there is no open license. Not pulled. The same test
  fails the GTA 6 loading-screen packs: their slides are Rockstar's official art, not
  fan-original work.
- **Glowabl3's leaked-prototype map in FiveM** — built from the leaked 2014/15 dev
  material: Class B by definition. Also never released, and Cfx.re bans leaked assets
  on FiveM servers (suspension, then termination). Our server never touches it.
- **QBCore Store "VI Edition" packs and Vice-Forge "Leonida Drift" templates** —
  paid commercial products, not free community sharing. Not pulled.
- **STK10 "GTA VI Inspired World Expansion"** — a Los Santos dressing pack (custom
  signs/liveries, author says made from scratch) found on an aggregator repost with no
  license or terms. Not pulled.
- **fbritoferreira/gta6 "Open GTA 6 Map" and navanem/gta6-leonida-atlas** — more
  community map browsers built on the same GTADB dataset. Documented as alternates;
  not pulled (duplicates of the canonical GTADB pull above).
- **Deliberately left in the maker's repo:** gtadb's map/photos/6 (4,562 files — half
  of each pair is a community real-world photo under CC BY, the other half is in-game
  reference shots, which are Rockstar's imagery) and the other tilesets (YANIS v15,
  Dupz0r, the "day" set, combined overlays — 49,386 more tile files). Same licenses,
  same git-pull route, any time they are wanted.

### Category verdicts for this sweep
- (1) Trailer-analysis mapping work: **LANDED** — GTADB dataset + gtamaplib + gtamaplib-vc.
- (2) Fan-made Leonida map mods for GTA 5/FiveM: **EMPTY of clean pulls.** The one big
  example (Project Vice) was withdrawn by its maker; no other maker-hosted, free,
  clear-terms example was found.
- (3) GTA 6-inspired FiveM/GTA 5 content (HUD, loading screens, UI): **EMPTY of clean
  pulls.** What exists either contains Rockstar's official art, carries a no-reupload
  ask with no open license, or is a paid product.
- (4) Community tooling with a clear open license: **LANDED** — gtamaplib and
  gtamaplib-vc (Unlicense / public domain), gtadb site code (MIT).
