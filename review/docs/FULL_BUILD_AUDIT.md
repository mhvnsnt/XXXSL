# FULL BUILD AUDIT — everything needed for a 100% working, playable league

Written 2026-12-03. Read from the project's own records: START_THE_GAME.md,
BASE_GAME_RESEARCH.md, TEAM_PRESENTATION.md, PRESENTATION_BUILD.md,
UNIFORMS_AND_FIT.md, STATS_SYSTEM.md, TEAM_IDENTITY.md, SIGNATURE_MOVES.md,
SPORTS_GAMES_STUDY.md, FULL_ROSTER_COUNT.md, DOWNLOAD_MANIFEST.md,
RENDERHUB_QUEUE.md, from_repos/INDEX.md + MODEL_INVENTORY.md, and the
actual folders on disk (downloads/ = 237 entries, ~38 GB; renders/ ~30 GB).

Plain words. Every item in this audit carries exactly ONE status:

- **HAVE** — on disk right now (the file/thing is named).
- **IN FLIGHT** — a run already going has it (the run is named).
- **GETTABLE** — a specific free or open-source thing exists (named, with
  where it lives and its license). Not yet pulled.
- **BUILD** — we make it from owned assets (what it's made from is named).
- **DECISION** — waiting on the boss (the decision is named).
- **PC-STEP** — can only happen on the boss's PC, where GTA 5 runs.

**The honest headline:** the pile of assets is big and real — models,
mocap, physics donors, tools, kits, venues, logos, the roster table, the
stats template, the identity system. What does NOT exist yet is any
game-mode code: zero lines of FiveM/Lua, no server, nothing installed in
any game. The wiring order at the end is the road from this pile to a
first playable match.

---

## 1. GAME BASE + SERVER (FiveM)

| # | Item | Status | Notes |
|---|---|---|---|
| 1.1 | GTA 5 PC copy (the boss's own legal copy) | **HAVE** | The whole plan stands on it; every model targets it |
| 1.2 | FiveM client | **GETTABLE** | fivem.net — free download, the boss installs it on his PC |
| 1.3 | FiveM server files + txAdmin (server manager) | **GETTABLE** | Cfx.re (FiveM's own site) — free; txAdmin is the free, open server panel |
| 1.4 | A machine to host the server | **PC-STEP** | Runs on the boss's PC (or a spare box) — his call where it lives |
| 1.5 | oxmysql (the database plug-in FiveM saves through) | **GETTABLE** | GitHub: overextended/oxmysql — free, MIT license |
| 1.6 | Menyoo (spawn/test tool for the in-game checks) | **GETTABLE** | Free — GTA5-Mods / GitHub (Menyoo PC) |
| 1.7 | Football Simulator (borrow-systems reference: play its tackle feel, mod its rosters) | **DECISION** | Steam, ~$19.99 list — paid, list-only until the boss says buy. Nothing has been bought |
| 1.8 | Long-term standalone engine shelf (Unity or Godot 4 + Jolt, ashleve/ActiveRagdoll) | **GETTABLE** | Engines free; ActiveRagdoll on GitHub, MIT license. Only needed if we outgrow FiveM — later phase |

## 2. LEAGUE SKELETON + RIGGING

| # | Item | Status | Notes |
|---|---|---|---|
| 2.1 | League skeleton master file (SKEL_* from mp_f_freemode_01.yft) | **BUILD** | Made in Blender + Sollumz from the boss's own GTA files; every rig/retarget/physics copy measures against this one file. Step 1 of START_THE_GAME.md — not made yet |
| 2.2 | Sollumz 2.9.1 | **HAVE** | downloads/Sollumz-2.9.1.zip + set up in the renders pipeline |
| 2.3 | Blender 4.2.9 + 5.0.1 | **HAVE** | renders/blender-4.2.9-linux-x64 + the Windows/Blender setup |
| 2.4 | CodeWalker + OpenIV | **HAVE** | downloads/CodeWalker30_dev46.zip, downloads/OpenIV-4.1-ovisetup.exe |
| 2.5 | Diffeomorphic 5.3.0 + MHX + BVH/FBX retargeter | **HAVE** | Landed via the tools run (import_daz-version_5_3_0.zip); a vendored copy also sits in the playground tree |
| 2.6 | Rig tools (Mustard rig tools, Mokujinh/Julia rig tools, Assumi rig tools) | **HAVE** | downloads/Mustard-rig-tools.zip, Julia-RigTools.zip, Assumi_rig_tools_Mustard.zip |
| 2.7 | Re-rigging the ~50 Blender/DAZ girls onto the league skeleton | **BUILD** | Pipeline is proven girl-by-girl in renders; the SKEL re-rig itself starts once 2.1 exists. Stock GTA girls are already native |
| 2.8 | SFM → Blender conversion (Hsien-Ko, FemHawke, Aerith SFM, Ingrid, Nani, Nualia, Caldreth, Shesau) | **IN FLIGHT** | The render batch running now is converting these 8 from Source Filmmaker format |
| 2.9 | mmd_tools (imports MMD models WITH their physics) | **GETTABLE** | GitHub: powroupi/blender_mmd_tools — free, GPL. Needed for the MMD girls in the Cutters/Goths/Witches finds |
| 2.10 | Megami collision-set template (bone capsules + body SDF + hair-strand collision) | **HAVE** | from_repos/western-heart/megami/ — the worked example every girl's collision set copies |
| 2.11 | Megami's body GLB (59 MB — holds her 33 tattoo textures) | **GETTABLE** | The boss's own GitHub release `megami-pilot2-20261108` on mhvnsnt/western-heart. Blocked only by the GitHub rate limit (429) — pull when it clears |
| 2.12 | DAZ Studio (the DAZ app itself, for the G9 girls' native files) | **GETTABLE** | Free from DAZ 3D's own site. The one tool not yet in the tools pile |
| 2.13 | The boss's repo remainder (playground characters, Infinity-Fighter + systems sweep) | **GETTABLE** | His own GitHub repos (mhvnsnt) — target lists in from_repos/INDEX.md; same 429 pause as 2.11 |

## 3. PHYSICS

| # | Item | Status | Notes |
|---|---|---|---|
| 3.1 | Nivinha special-physics donor set (breast/butt/thigh bounce in the model files) | **HAVE** | Georgina, Maryann, MP Female Breast Physics 3.8, Thick 3.8, Spyactress, StripperLite, scdressy, Tourist 02, EastSA Liz, Beach 01 2026, Hooker 03 + more — all in downloads/ |
| 3.2 | Bikerchic physics donor — the clean one (ONE expressions file, 3 strengths: Low/Med/Hard) | **HAVE** | Extracted on copies in builds/gta_batch_1/physics_donors/ |
| 3.3 | Janet physics donor — the heavy one (skeleton + mesh + shared expression files) | **HAVE** | Same folder; handle with care — her shared files touch other peds |
| 3.4 | BlenRig 6 (rig/physics toolkit) | **HAVE** | Vendored in the playground tree on disk |
| 3.5 | Wiggle 2 addon file (wiggle_2_ultimate.py — the jiggle preview/tune tool) | **GETTABLE** | The boss's own blend-physics-playground repo — the local tree is partial (178 of ~1,115 files); this file is in the missing list, MODEL_INVENTORY.md §3. Pull when the 429 clears |
| 3.6 | Blender jiggle shelf (EXea Jiggle, JiggleArmature, blender-jiggle-physics) | **GETTABLE** | GitHub — free (MIT). The tools run errored before finishing these |
| 3.7 | Per-girl physics application (donor setup copied per body type: Slim/Athletic/Thick/Heavy) | **BUILD** | From 3.1–3.3 donors + Megami's collision format (2.10). Starts with Rosa (step 3 of the wiring order) |
| 3.8 | Tackle/grapple feel (active-ragdoll prototyping) | **BUILD** | Prototyped in the boss's blend-physics-playground + Megami collision sets; SLF's Lift Slam/Suplex are the design target (public study) |

## 4. ANIMATION (mocap + retargeting)

| # | Item | Status | Notes |
|---|---|---|---|
| 4.1 | Anderson Rohr Pack 09 — Basketball (23 clips: dribble, passes, blocks, layup, dunks, free throw, 3-pointer) | **HAVE** | Mocap_Pack_09_Basketball.zip (~154 MB) on disk |
| 4.2 | Anderson Rohr Pack 04 — Crowd Reactions (22 clips) | **HAVE** | Mocap_Pack_04_Crowd_Reactions.zip (~161 MB) on disk |
| 4.3 | Anderson Rohr Pack 06 — Fitness & Workout (22 clips) | **HAVE** | Mocap_Pack_06_Fitness_and_Workout.zip (~247 MB) on disk |
| 4.4 | Anderson Rohr Pack 05 — Soccer (21 clips, incl. referee cards + goal celebrations) | **IN FLIGHT** | Remainder run — check the Gumroad library first, $0 checkout if needed |
| 4.5 | Anderson Rohr Pack 03 — Talking & Interacting (17 clips) | **IN FLIGHT** | Same remainder run ($0 checkout + download) |
| 4.6 | CMU mocap — skeleton (.asf) files for subjects 06/13/86/124 | **HAVE** | Landed via the tools run. Partial: the motion files themselves are 4.7 |
| 4.7 | CMU mocap — the full motion library (.amc files, 2,600+ clips incl. basketball + fighting subjects) | **GETTABLE** | CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu) — free |
| 4.8 | Mixamo animation library access | **GETTABLE** | Free with an Adobe account — the account signup needs the boss's say-so; CMU + Rohr cover milestone 1 without it |
| 4.9 | The retarget pipeline run end-to-end (Rohr FBX / CMU BVH → league skeleton → GTA .ycd clips) | **BUILD** | Tools are HAVE (2.5); the pipeline has not been run yet. First run = Rosa's dribble + jump shot |
| 4.10 | CustomAnims add-on container (the box our own clips ship in) | **HAVE** | Landed in the GTA batch — an empty dlc shell today; 4.9 fills it |
| 4.11 | Signature moves registry (nickname, TD dance, celebration, jump, spin + 3 physics variations per girl) | **HAVE** | SIGNATURE_MOVES.md — written 2026-12-03, every move mapped to an owned pack |
| 4.12 | Walkout / huddle / bench clip pick list | **BUILD** | Picked from owned packs (4.1–4.3) + stock GTA idles; the pick list itself is unwritten |

## 5. MODELS

| # | Item | Status | Notes |
|---|---|---|---|
| 5.1 | Verified owned girls | **HAVE** | 137 girls at the last full count (FULL_ROSTER_COUNT.md: 89 nude YES, 47 nude after build, 1 unknown) |
| 5.2 | Today's landings (Gemma, itch.io 4, Free3D 4, Open3DLab/SFMLab 12, the GTA batch, Assumi + Female Draenei) | **HAVE** | Filed in downloads/ with SHA-256 checksums + manifest sections |
| 5.3 | Master registry recount (every girl named, source + original name documented, layers per girl) | **IN FLIGHT** | The registry job running now — settles the true total (running estimate ~160+) |
| 5.4 | RenderHub queue — 62 items left (girls, morph packs, the ITF Dev Kit, Gymbo) | **IN FLIGHT** | Daily auto-run (cron renderhub-daily-freebies), 5/day, all verified $0 |
| 5.5 | Direct-route SmutBase batch (Karlach, Lady Dimitrescu, Mileena, Zarya, Mei, Wonder Woman, Kainé, Ivy, Cipher, Juri, Morrigan, Junker Queen, Liliths, Yennefer, Millie, Frieren, both Midnas, Lara's missing bundle…) | **IN FLIGHT** | The curl direct-route run — the same method that landed Gemma |
| 5.6 | Sketchfab + CGTrader batch (~40 models: Mythics elves/aliens, HellHounds bench, Cutters/Goths/Witches Sketchfab girls, Sheeva, Urbosa, venues…) | **IN FLIGHT** | The run is waiting on the boss's Google sign-in tap for Sketchfab |
| 5.7 | Recovery batch (Juliet Starling ped, Law Enforcement Uniforms, Mai Shiranui Custom ped) | **IN FLIGHT** | The recovery run working alternate routes for the 3 GTA-batch misses |
| 5.8 | Dani Vega (named candidate — not owned, not queued) | **GETTABLE** | RenderHub, the fan-made model by Mr shub — check her page price first; if she's free she pulls, if paid she goes list-only |
| 5.9 | Momiji GTA ped (the Blender original is owned; the GTA ped's Mega link is dead) | **GETTABLE** | Mirror uploads on GTAinside / LibertyCity — same mod, other official mirrors |
| 5.10 | The 59 roster GAP slots | **IN FLIGHT** | Hunts + the runs above are aimed at them; the A-team's share fills by BUILDS (Fitness 01, Fitness 02, Tennis pass tryouts), not hunts |
| 5.11 | Nude renders of every YES girl (the show-the-models rule) | **IN FLIGHT** | Rolling batches — 17 gallery renders done, Batch waves + the SFM batch running; Chun-Li/Aerith/Eve wait on a bigger-RAM pass |
| 5.12 | Brazilian Mestizo Girl's base-ped question (her nude status follows the Mai Custom ped) | **IN FLIGHT** | The recovery run (5.7) is chasing that exact ped |

## 6. UNIFORMS + FITTING

| # | Item | Status | Notes |
|---|---|---|---|
| 6.1 | Basketball Jersey Pack 1.1 (the base basketball kit, MP-fitted) | **HAVE** | Filed in downloads/. One mesh filename has a typo (missing `^`) — fixed on the install copy, noted in builds/gta_batch_1/PACK_README.md |
| 6.2 | Base white kit fitted on Rosa (Route A — MP Female's own system) | **BUILD** | From 6.1; the kit half of milestone 1. Checked standing AND moving |
| 6.3 | Fit variants for the other 3 body types (Athletic-Buff / Curvy-Thick / Heavy-Fat) | **BUILD** | Route B Blender fitting (shrinkwrap + weight transfer), dials carried into the clothes. Brick's fit is the proof test |
| 6.4 | Football kit (jersey + shoulder pads + helmet as separate pieces) | **BUILD** | Route C: built as pieces from owned patterns + a helmet piece. No legit free female set exists — hunted more than once |
| 6.5 | A bought female football kit | **DECISION** | Paid options sit list-only in PAID_FINDS.md. Only if the boss decides 6.4 isn't enough |
| 6.6 | Per-team colorways (home / away / alternate texture copies + logo & number decals) | **BUILD** | Texture work on the fitted base kit. Cutters/Goths/Jersey can roll now (colors set); the other 9 teams wait on 7.6 |
| 6.7 | Cheer kits (Jazlyn13 — 26 colorways — + ViperCouture) | **HAVE** | Landed in the GTA batch, filed |
| 6.8 | Coach tracksuits (Adidas + Sports Tracksuit for MP Female) | **HAVE** | Landed, filed |
| 6.9 | Announcer/press kit (Weazel News Clothing Pack) | **HAVE** | Landed, filed |
| 6.10 | Medic kit (Female Paramedic FiveM MP) | **HAVE** | Landed, filed |
| 6.11 | Law-enforcement uniforms (police + emergency pack v2) | **IN FLIGHT** | Recovery run (5.7) — the LCPDFR download is CAPTCHA-blocked; alternate routes in play |
| 6.12 | Bikini layer pack for MP Female | **HAVE** | downloads/Bikini-Pack-MPFemale_bikinipackMpfemale1.0.zip — the middle layer of the uniform stack |

## 7. PRESENTATION (app, logos, fonts, menus)

| # | Item | Status | Notes |
|---|---|---|---|
| 7.1 | Roster table (roster.csv + roster.json — 146 rows, doubles as the hunt list) | **HAVE** | Project root |
| 7.2 | Presentation app (team select, depth charts, team pages — working, not a stub) | **IN FLIGHT** | Building now (the League Team Presentation app) |
| 7.3 | Logos — 4 of 12 teams (HellHounds, Cutters, Portland Goths, Jersey Cheerleaders) | **HAVE** | logos/ folder, generated badges |
| 7.4 | Logos — the other 8 teams | **BUILD** | Generated the same way; 2 wait on names/colors (7.6, 7.7) |
| 7.5 | Team fonts (wordmark + number font per team) | **GETTABLE** | TEAM_IDENTITY.md names a real free font set per team (Google Fonts, open license) — the font files themselves just need downloading from fonts.google.com |
| 7.6 | Team colors for the 9 open teams (A-team, HellHounds, Mythics, Salem Witches, Carolina + 4 franchise squads) | **DECISION** | The boss picks; franchise squads can take their games' signature colors. Blocks 6.6 + 7.4 for those teams |
| 7.7 | A-team name + Cutters city | **DECISION** | Boss picks (Cutters wants an alliteration: Cleveland/Cincinnati/Chicago offered) |
| 7.8 | Short names (3–4 letters) for all 12 teams | **DECISION** | Scoreboards and the roster table key off these; made with the logos |
| 7.9 | Jersey numbers for every girl | **BUILD** | Paperwork — assigned when the stat sheets fill (13.3); starters get the classic numbers first |
| 7.10 | Portrait/headshot set (one per girl, in kit, same camera) | **BUILD** | From the render pipeline (5.11); interim = crops of the 272 maker previews on disk |
| 7.11 | Minikit icons (small flat jersey pictures for menus) | **BUILD** | Falls out of the kit work (6.6) for free |
| 7.12 | Mascot art for the other 11 teams (Jersey's pink devil is set) | **BUILD** | Drawn/generated with the logos (7.4) |
| 7.13 | Jersey pink-devil 3D mascot model (for scenes) | **GETTABLE** | Sketchfab, CC-licensed cartoon-devil models, free — a search + license check, then pull |
| 7.14 | Formation spot layouts per venue (walkout line, huddle circle, photo rows, bench seats) | **BUILD** | Simple coordinate lists; drawn once the first venue is in hand and measured |

## 8. GAME MODES

| # | Item | Status | Notes |
|---|---|---|---|
| 8.1 | Route Battle 1v1 — the first playable mode (8 reps, swap every 2, first to 5) | **BUILD** | The spec is HAVE (SLF_STUDY.md, public); the FiveM/Lua code does not exist yet. This is the mode the wiring order ends at |
| 8.2 | Ball props + ball handling (a football/basketball that can be carried, thrown, caught) | **GETTABLE** | Free FiveM sports resources with working ball props exist on GitHub + the Cfx free forum — pull one as the ball layer instead of inventing it |
| 8.3 | 3v3 mode (four 3-minute quarters, running clock) | **BUILD** | Extends 8.1's resource — same reps/ball/scoring code, more girls |
| 8.4 | Basketball mode (possession, shooting, scoring, fouls-lite) | **BUILD** | Our own Lua; DC Basketball's public feature list is the pattern (saved teams, uniforms, leagues) |
| 8.5 | Drills modes (Tackle Alley, Endless — 3 strikes) | **BUILD** | Later modes from the SLF blueprint (SPORTS_GAMES_STUDY.md) |
| 8.6 | Full football (7v7 → 11v11) | **BUILD** | Long-term; grows out of 8.3 the way SLF's did |
| 8.7 | Lobby / team-pick overlay (NUI screen over the game) | **BUILD** | Pattern from 0R Soccer / HKN public feature lists; the presentation app (7.2) is its working prototype |
| 8.8 | 4th & Fury rules code (Blitz rules: 30-yard downs, Fury meter, late hits) | **GETTABLE** | GitHub (nearbycoder) — CONDITIONAL: read the repo LICENSE first; unverified license = study the design only |

## 9. VENUES

| # | Item | Status | Notes |
|---|---|---|---|
| 9.1 | Rooftop Eclipse Tower MLO (rooftop court, ready add-on pack) | **HAVE** | Filed (166 MB); pick the Enhanced or Legacy edition at install |
| 9.2 | Basketball stadiums + courts (Sketchfab: 4 venue models) | **IN FLIGHT** | Sketchfab run (5.6) |
| 9.3 | Football stadium (CGTrader, $0 listing) | **IN FLIGHT** | Same run |
| 9.4 | Venue dressing (team colors, banners, home-court look) | **BUILD** | Texture work on the landed venues, per home team |
| 9.5 | Home venue assignment (one home per team) | **DECISION** | One line per team in TEAMS.md once 9.2/9.3 land |

## 10. CROWD / FANS

| # | Item | Status | Notes |
|---|---|---|---|
| 10.1 | Fan/crowd models | **HAVE** | Stock GTA crowd + the B-stock girls (sorting rule: fixed-outfit girls are fans/crowd) + the K/DA pack and crowd packs already filed |
| 10.2 | Crowd reaction animations | **HAVE** | Anderson Rohr Pack 04 (4.2) for our staged showcases; in-GTA crowds use stock animations |
| 10.3 | Crowd audio (cheers, gasps, ambience) | **GETTABLE** | freesound.org — CC0 / CC-BY crowd recordings, free |

## 11. ANNOUNCER / COMMENTARY

| # | Item | Status | Notes |
|---|---|---|---|
| 11.1 | Announcer lines (one name-call + one hype line per girl, plus play calls) | **BUILD** | Writing, from the roster table's names. SLF's Boombox (1,000+ lines) is the public model |
| 11.2 | Announcer voice | **GETTABLE** | Piper TTS — GitHub (rhasspy/piper), free, MIT license, runs offline. Recorded human lines can replace it later |
| 11.3 | Entrance themes per team | **GETTABLE** | Pixabay Music / Free Music Archive — free-license tracks; TEAM_IDENTITY.md proposes a theme direction per team |

## 12. UI / HUD

| # | Item | Status | Notes |
|---|---|---|---|
| 12.1 | In-game scoreboard / HUD overlay (NUI) | **BUILD** | Fed by the roster table + the stats engine; dressed in team colors |
| 12.2 | In-game menus (team select, depth chart) | **BUILD** | The presentation app (7.2) is the prototype; these are its FiveM/NUI port |
| 12.3 | Replay / camera tools | **GETTABLE** | Free FiveM camera scripts on GitHub; GTA's own Rockstar Editor covers replays on the PC side |

## 13. STATS ENGINE

| # | Item | Status | Notes |
|---|---|---|---|
| 13.1 | Stat template + derivation rules (dials in → stats out; Rosa, Brick, Karlach worked) | **HAVE** | STATS_SYSTEM.md |
| 13.2 | The 8 open decisions (range, size weight, shown/hidden, growth, re-tune, skill source, stamina, shared/separate cores) | **DECISION** | STATS_SYSTEM.md Part 3 — the boss answers by number. Blocks 13.3, 7.9, and the rollups |
| 13.3 | Stat sheets for the other ~140 girls | **BUILD** | Filled from body type + dials by the template's rules, after 13.2 |
| 13.4 | Team ratings rollups (team overall + bars from the starters) | **BUILD** | A formula over 13.3, like 2K's lineup screen |
| 13.5 | Stats engine code (sheets → in-game: her Mass drives her ped's physics weight) | **BUILD** | Small Lua/JSON layer on FiveM; written with the modes (Section 8) |

## 14. SAVE / CAREER

| # | Item | Status | Notes |
|---|---|---|---|
| 14.1 | Save system (rosters, results, league standings in a database) | **BUILD** | On oxmysql (1.5) once the server exists; JSON files are the v1 fallback |
| 14.2 | Career / season mode design | **BUILD** | Blueprints are public: SLF's Run the Streets + Football Simulator's season mode (SPORTS_GAMES_STUDY.md). Design first, code after the modes |

## 15. LEAGUE RULES + DESIGN STUDIES

| # | Item | Status | Notes |
|---|---|---|---|
| 15.1 | Game rules (game length, when tackling/fighting is allowed, win conditions) | **DECISION** | The boss's calls; the build doesn't need them for milestone 1, the modes do |
| 15.2 | Sexy-sports evaluation (LFL/X League, Bikini Basketball, LFC, WOW/GLOW — uniforms, rules, what lasted) | **IN FLIGHT** | The study running now; its picks feed 15.1 and the layer design |

## 16. IN-GAME TESTING (the boss's PC)

| # | Item | Status | Notes |
|---|---|---|---|
| 16.1 | Install add-on packs + spawn test with Menyoo | **PC-STEP** | GTA runs on the boss's PC, not this machine — every in-game check happens there |
| 16.2 | First playable match test (Route Battle 1v1, two built girls) | **PC-STEP** | The end of the wiring order below |

---

## COUNTS

| Status | Count |
|---|---|
| HAVE | 31 |
| IN FLIGHT | 16 |
| GETTABLE | 23 |
| BUILD | 31 |
| DECISION | 8 |
| PC-STEP | 3 |
| **TOTAL ITEMS** | **112** |

Read on the counts: 47 items (HAVE + IN FLIGHT) are owned or already
moving. 23 more are one download away. The biggest block is BUILD (31) —
and almost all of it is repeat-work on owned assets (fitting, recoloring,
retargeting, filling sheets), not invention. Only 8 items wait on the
boss's word, and 3 can only happen on his PC.

---

## THE PULL-IN LIST — every GETTABLE item, ordered by how much it unblocks

Hand this list to download runs top-down. All free / open-source; nothing
here costs a cent.

1. **FiveM server files + txAdmin** — Cfx.re (free). Unblocks ALL in-game
   wiring: no server, no modes, no lobby, no save.
2. **FiveM client** — fivem.net (free). The boss's PC half of #1.
3. **Menyoo** — GTA5-Mods/GitHub (free). Unblocks every in-game test —
   spawning girls, playing clips, checking physics on the PC.
4. **Free FiveM ball/sports resource** — GitHub + Cfx free forum (free,
   open releases). A working ball (carry/throw/catch) is the one piece
   Route Battle can't start without.
5. **oxmysql** — GitHub, overextended/oxmysql (MIT). Unblocks save,
   standings, and the stats engine's memory.
6. **Wiggle 2 addon file** — the boss's own blend-physics-playground repo
   (GitHub, his code). Unblocks physics preview/tuning in Blender.
   *Waits on the GitHub rate limit clearing.*
7. **CMU full motion library (.amc)** — CMU Motion Capture Database
   (free). Unblocks clip variety far beyond the Rohr packs (fights,
   falls, runs, dances for signatures).
8. **Blender jiggle shelf** — EXea Jiggle, JiggleArmature,
   blender-jiggle-physics (GitHub, free/MIT). Unblocks Blender-side
   physics previews for every girl, not just GTA donors.
9. **mmd_tools** — GitHub, powroupi/blender_mmd_tools (free, GPL).
   Unblocks every MMD girl in the alt-team finds (Claudia, the Goths
   packs, the TDA witches…).
10. **Team font files** — fonts.google.com (free, open license). The
    exact fonts TEAM_IDENTITY.md names per team; unblocks jersey
    numbers, wordmarks, and menu text.
11. **Momiji GTA ped (mirror)** — GTAinside / LibertyCity (free). Closes
    the last Batch 6 miss.
12. **Dani Vega price check → pull if $0** — RenderHub, Mr shub's page.
    Closes the named-candidate gap either way (paid = list-only).
13. **DAZ Studio** — DAZ 3D's site (free). Completes the DAZ toolchain
    for the G9 girls' native files.
14. **Megami body GLB** — the boss's GitHub release
    `megami-pilot2-20261108` (his own files). Completes Megami — her
    tattoo textures live inside it. *429-gated, same as #6.*
15. **Repo remainder sweep** — his GitHub repos (playground characters,
    Infinity-Fighter, wh-mocap-viewer…). *429-gated.*
16. **Piper TTS** — GitHub, rhasspy/piper (MIT). The announcer's voice.
17. **Crowd audio** — freesound.org (CC0/CC-BY). Cheers and gasps for
    venues.
18. **Entrance music** — Pixabay Music / Free Music Archive
    (free licenses). One theme per team.
19. **Jersey pink-devil 3D model** — Sketchfab (CC, free). The mascot
    in scenes, not just on the logo.
20. **FiveM camera/replay scripts** — GitHub (free). Broadcast angles
    for walkouts and replays.
21. **4th & Fury LICENSE read** — GitHub, nearbycoder. A read, not a
    download: it decides whether its Blitz rules code can be borrowed
    or only studied.
22. **Mixamo** — mixamo.com (free Adobe account). The biggest animation
    library of all; waits on the boss's say-so for the signup.
23. **Standalone engine shelf** — Unity/Godot + ashleve/ActiveRagdoll
    (GitHub, MIT). Last because it's the later phase — pulled when the
    FiveM version proves the league and we decide to go standalone.

---

## THE WIRING ORDER — today → first playable match

Each step names its inputs. Steps with HAVE inputs can start the moment
the step before them lands; nothing here waits on a purchase.

**Step 0 — Pull-in wave 1.**
Pull: FiveM server + txAdmin, FiveM client (boss's PC), Menyoo, a free
FiveM ball resource, oxmysql, the team fonts, the jiggle shelf,
mmd_tools, CMU .amc library. *(Pull-in list #1–5, #7–10.)*
→ Out: the server stack and every tool the wiring needs.

**Step 1 — Lock the league skeleton master.**
Inputs: the boss's mp_f_freemode_01.yft (his GTA files) + Sollumz (HAVE)
+ Blender (HAVE).
→ Out: `league_skeleton_master` — the one file every build measures
against.

**Step 2 — Build Rosa's game files.**
Inputs: skeleton master (Step 1) + MP Female base + Basketball Jersey
Pack 1.1 (HAVE, with the filename fix) + bikini layer pack (HAVE).
→ Out: Rosa's add-on ped pack (base → bikini → jersey), checked in
CodeWalker/OpenIV (HAVE).

**Step 3 — Give Rosa her physics.**
Inputs: Rosa's pack (Step 2) + MP Female Breast Physics 3.8 donor
(HAVE) + the Bikerchic one-file method (HAVE).
→ Out: Rosa with special physics, preview-checked in Blender.

**Step 4 — Retarget her first two clips.**
Inputs: Anderson Rohr Basketball pack (HAVE) + Diffeomorphic retargeter
(HAVE) + skeleton master (Step 1) + CustomAnims container (HAVE).
→ Out: dribble + jump-shot as GTA .ycd clips in the league's anim pack.

**Step 5 — First in-game test (PC-STEP).**
Inputs: Rosa's pack + clips (Steps 2–4) + Menyoo (Step 0) + Rooftop
Eclipse Tower MLO (HAVE) — on the boss's PC.
→ Out: Rosa on a court, in the jersey, dribbling and shooting with
physics on, recorded. **The pipeline is proven.** (Milestone 1 of
START_THE_GAME.md.)

**Step 6 — Server up + lobby v1.**
Inputs: FiveM server + txAdmin + oxmysql (Step 0) + roster.csv (HAVE) +
the presentation app's screens (IN FLIGHT → done by now).
→ Out: a running server where you pick a team and see the roster —
the menu layer of the game.

**Step 7 — Route Battle 1v1 (the first playable match).**
Inputs: the SLF mode spec (HAVE) + ball resource (Step 0) + Rosa
(Steps 2–4) + ONE more girl built by repeating Steps 2–4 (Summer or
Coral — both native GTA girls, the fastest second build).
→ Out: **a real match**: two girls, 8 reps, swap every 2, first to 5.
Played and tested on the boss's PC (PC-STEP).

**Step 8 — Stats wired in.**
Inputs: the boss's 8 stats decisions (DECISION) → stat sheets (BUILD)
→ the stats engine layer (BUILD).
→ Out: her numbers drive her in-game mass/power — Brick hits like
Brick, a petite guard slips her.

**Step 9 — Grow to teams: 3v3, then basketball mode.**
Inputs: the 1v1 resource (Step 7) + more built girls (Steps 2–4
repeated — the starting 5 first) + venues landing (IN FLIGHT) +
colorways rolling (BUILD, as colors get picked).
→ Out: team matches in both sports.

**Step 10 — Presentation scenes.**
Inputs: venues (Step 9) + spot layouts (BUILD) + clip pick list
(BUILD) + announcer lines (BUILD).
→ Out: walkouts, huddle, bench cutaways, squad photos — the full
show around the match.

**Step 11 — Crowd, commentary, HUD polish.**
Inputs: crowd audio (GETTABLE) + Piper voice (GETTABLE) + scoreboard
HUD (BUILD).
→ Out: the match sounds and looks like a broadcast.

**Step 12 — Save + career.**
Inputs: oxmysql (Step 0) + season design (BUILD).
→ Out: standings, results, and a career that remembers — the league
runs week to week.

**Running in parallel the whole time:** the download runs landing
(RenderHub daily 5/day, the SmutBase direct route, the Sketchfab batch,
the recovery batch), the render batches, the master registry, and the
boss's decisions (colors, names, stats, rules) dropping in as he makes
them — each one unblocks its BUILD items the day it lands.
