# XXXSL FULL AUDIT — 2026-12-07

**Scope:** every system except Rosters / Route Battle / Stats internals (handled in their own lanes). Baseline: GAME_STATUS_AND_PHASES.md (2026-12-04), re-measured against the CURRENT state: clone `~/workspace/xxxsl-git` (main @ `42f6d09`), local Godot project `~/workspace/xxxsl-game/siren_league_game/` (Godot 4.7.2), recovery library, and live headless test runs performed during this audit.

**Method:** read current code/files, ran the cheap headless tests, grepped for stubs/placeholders/import-only binaries. Percentages follow the boss's rule: a system counts by what is PROVEN working.

**Tags:** `CODE` = buildable now, no boss/account/asset needed · `BOSS` = needs the boss's ruling, file, key, or pick · `ACCOUNT` = needs a sign-in run · `ASSET` = needs a download or an asset build.

---

## BOARD — verified current state

| # | System | Dec 4 | Verified now | Delta | One-line truth (2026-12-07) |
|---|---|---|---|---|---|
| 1 | FiveM server + key + live play | 35% | **35%** | 0 | Key placeholder `cfxk_PASTE_YOUR_KEY_HERE` still in BOTH server.cfg copies (GAME_DISK + fivem_league_v1). Never played live. Unchanged. |
| 2 | FiveM match code (league_core / routebattle / contact) | 60% | **60%** ⚠️ | 0 | **NEW: zero `.lua` files exist anywhere in the repo** — the in-repo resources are data JSON, HTML and READMEs only. The code the Dec 4 doc credits (27-check + 9-case headless passes) lives only on the game disk and is unverifiable from the repo. Scoring ruling still open (BOSS). |
| 3 | Downloads / accounts | 55% | **60%** | +5 | Gmail connected; both intake texture packs landed hash-verified; refetch batches landed (incl. Zuri Bennett + Amira Haddad Rocketbox FBXs, Jolt source, physics packages). Sketchfab (~44 girls), Beatrice, Patreon still gated. |
| 4 | Combat (fighting / grapple / wrestling, incl. fighter3d) | 45% | **45%** | 0 | Verified live this audit: moveset_test **120 PASS / 52 FAIL**, every fail is missing fighter3d data (jin `.tres` moves absent, fight library 0 clips, UAL2 shelf 0 clips). Grapple still data-only (11 positions / 28 transitions, no playable scene). |
| 5 | Mascot fight | 40% | **35%** | **−5** | Code exists (`league/mascot_fight/`) and the test script exists, but **the test's `.tscn` wrapper does not exist anywhere** — Dec 4 claimed a "headless test scene"; there is none, the test cannot run. No screenshot proof; placeholder fighters; real mascot models unbuilt. |
| 6 | Physics | 35% | **35%** | 0 | Jolt is the set physics engine in project.godot; ragdoll demo proven on puppets; Jolt 5.5 source + physics packages landed via refetch. No league girl carries soft-body/special physics in a match. |
| 7 | Kits / logos / decals | 35% | **40%** | +5 | 12 team kit dirs in GAME_DISK addons + builds/kits; Stars kit v2 exists. Dec 4's "helmets/pads/gloves: no source models owned" is STALE — gear GLBs (helmet, pads, gloves, cleats) are in the repo recovery sources now. Still: decals/names/numbers 0, football-cut kits 0, 144-design spec mostly unproduced. |
| 8 | Presentation (HUD / crowd / menus / save) | 30% | **35%** | +5 | Hub + full menu flow proven locally (menu_flow 14/0), Locker built, saves exist as custom JSON (locker/growth/roster overrides). Still: no rendered crowd, no career/season save, and **the repo copy still serves the old 146-girl snapshot** — all presentation progress is local-only. |
| 9 | Sports modes (all) | 25% | **25%** | 0 | Route Battle is done (its own lane). Everything else: swimming = 1 script, no scene; golf = GolfStub.cs + openfairway 3 scripts, unintegrated; haymaker (boxing) = 20 scripts, unintegrated; super_bash_folds = data only; basketball = no mode at all; soccer = standalone non-league game only. |
| 10 | Models pipeline | 35% | **45%** | +10 | The pipeline is now PROVEN end to end: 5 intake girls D0-fixed, textured, verified in-engine; Lucia wired into battle. BUT: **zero model binaries exist in the repo's game project** (models/ = 15 import stubs, 2.4 MB total), the 11 earlier girls are import-stubs-only in the local project too, exports run 57–287 MB each unoptimized, and ~179 owned girls have no game export yet. |
| 11 | Animations | 30% | **35%** | +5 | CMU batch 1: 114 clips retargeted + preservation-verified; only **61 of 114 are in the repo** (53 verified-local, unpushed). UAL1 binary in and playing. UAL2 binary missing (import stub only, itch $0 unclaimed). ~2,400 CMU clips remain — the scale-up run is scripted (~2.5–3 h) and has NOT been started. |
| 12 | CI | ~0% | **~0%** | 0 | **Zero GitHub workflows in the repo** (`.github/workflows/` does not exist). PR #1 still open/unmerged, CircleCI not connected. No automated test gate of any kind. |
| — | **OVERALL** | **~40%** | **~40%** | 0 | Gains in models/downloads/kits/presentation offset by the mascot downgrade and the discovery that the newest work (stats, route battle, fixed models) exists **only on this machine, not in the repo**. |

---

## NEW BREAKAGE / STUBS THE DEC 4 DOC DIDN'T KNOW ABOUT

1. **FiveM Lua is absent from the repo entirely.** `find` across the whole clone: **0 `.lua` files, 0 fxmanifest files.** Both FiveM trees (GAME_DISK server-data, fivem_league_v1) contain only READMEs, data JSON, HTML/CSS/JS, and Rosa's `.ymt.xml`. If the game disk copy is ever lost, the FiveM match code — the Dec 4 doc's 60% system — is gone with it. This is the single biggest preservation risk in the project.
2. **The local Godot project is ahead of the repo and none of it is pushed.** Local: 261 `.gd` / 13 `.tscn`. Repo `builds/siren_league_game`: 252 `.gd` / 7 `.tscn`, **no `league/stats/`, no `stat_lines.json`, no `team_ratings.json`, no Locker scene, no Lucia battle wiring, 0 model `.glb` binaries.** Everything the last two days proved (stats build, Route Battle completion, the 5 fixed girls) would be lost with this machine. "Nothing held hostage" is currently violated by circumstance, not intent.
3. **117 of 124 `.glb.import` files in the local project have no binary behind them.** 7 real GLBs exist locally (5 fixed intake girls, pilot walkloop, UAL1). The 11 other "exported" girls from the Dec 4 era (Baker, Bayonetta, Cammy, Esau, Hsien-Ko, Karlach, Laura, Lilith, Malevola, Marisa, Master Raven, Menat, Mileena, Thrud, Tifa — import stubs + textures only) cannot render in this project copy. Most of the other stubs are Kenney venue props (recoverable from the CC0 zips on disk).
4. **fighter3d module assets are 318 import stubs vs 1 real binary file** in the local copy. Its audio autoload already errors on boot (`back_001.ogg` missing). fight_anims.res **does not exist anywhere** (searched whole project). Jin's move `.tres` data files do not exist; only his retarget profile, docs, and texture stubs do.
5. **mascot_fight_test.gd and load_test.gd cannot run at all** — both `extends Node` and their headers name `.tscn` runners that don't exist. Verified live this audit: Godot refuses them ("doesn't inherit from SceneTree or MainLoop"). The mascot system's Dec 4 "headless test scene" claim is false in the current tree.
6. **sports_systems_test has 1 pre-existing FAIL** (LeagueMedic: legs at 32% → test expects OUT, shipped constants give LIMITED; OUT floor is 25). Medic tuning vs test expectation — a boss call, already flagged by the stats lane; recorded here so it isn't lost.
7. **Exports are 57–287 MB per girl** (5 girls ≈ 1.03 GB). No optimization pass (texture downscale, mesh LOD, Draco/meshopt) has been run on any of them. At this size the full roster would be tens of GB — unshippable as-is.

---

## PER-SYSTEM REMAINING ITEMS TO 100%

### 1. FiveM server + key + live play — 35%
1. `BOSS` Paste the real Cfx licence key into both server.cfg copies (placeholder verified today in both).
2. `BOSS` Supply Rosa's two PC-only pieces: binary `.ymt` + stock head mesh from the boss's GTA install (only `.ymt.xml` is in the repo).
3. `BOSS` Place the venue MLO files (league_venue is a `PLACE_FILES_HERE.md` placeholder).
4. `CODE` Boot the staged Linux server with the key in → confirm it passes the licence check it currently stops at.
5. `CODE` First live join + `/rbjoin` / `/rbstart` test with two clients.
6. `CODE` One full two-player live match end-to-end (the 100% proof for this system).

### 2. FiveM match code — 60%
1. `ASSET` **Recover the Lua source into the repo.** The code exists on the game disk per the Dec 4 audit but is in NO repo tree. Land league_core / league_routebattle / league_contact `.lua` + fxmanifests in main before anything else here — every other item depends on the code being somewhere durable.
2. `BOSS` **Scoring ruling (open since Dec 4):** FiveM scores only on a score, so first-to-5 can be unreachable in limited reps; the Godot mode gives the defense a point on a stop. Flip FiveM to match Godot? Recommendation on record: yes. Awaiting the boss's yes.
3. `CODE` Re-run the 27-check routebattle + 9-case contact headless suites against the recovered source (cannot be re-verified until item 1 lands).
4. `CODE` Run both suites against the LIVE server resources (blocked by system 1).
5. `ASSET` Celebration clips drop in when the CMU retarget pass produces them (system 11).

### 3. Downloads / accounts — 60%
1. `ACCOUNT` **Sketchfab sign-in run** — the biggest single gate: ~44 girls + parts (Morwenna first), plus Vida's rig inspection and the Elena test download. Card timed out twice; needs the boss awake for the Google step.
2. `ACCOUNT` RenderHub run (account Fmmgmars, 5/day): the 33-character + 57-item queue, Beatrice G9 retry (9 attempts failed to date), and the Dani Vega page check (identified: Mr shub's fan-made "Lucia", free listing, licence to be read on the page at pull time).
3. `ACCOUNT` DeviantArt run — the morph haul (dankedoo, Female Plus 2.0) + Mei/Tsukushi preview access for the signing pack.
4. `ACCOUNT` itch.io $0 claims: **UAL 2 Standard** (unblocks system 4/11), KayKit remainder.
5. `ACCOUNT` CGTrader (2 items), DAZ (Genesis 9 $0 claim), Renderosity (email confirmation now fetchable via connected Gmail), Gumroad card.
6. `BOSS` Patreon — no account exists; the boss creates it himself (standing record).
7. `CODE` Copy the boss-owned "12 the Girls Morph Pack" (532 MB) from the boss's disk — `BOSS` file, listed here because the route is a copy, not a download.
8. `ASSET` SmutBase §1 batch: 50 owned girls' source packages (~26.5 GB) via live browser — the morph-layer recovery target #1.

### 4. Combat / fighter3d — 45%
1. `ASSET` **UAL2_Standard.glb binary** — import stub only, in both local project and repo. Source: itch.io $0 claim (system 3, item 4). Blocks the fighter3d compile path and the UAL2 shelf checks.
2. `ASSET` **fight_anims.res** — exists nowhere. Must be recovered from the fighter3d assembly source or rebuilt from the UAL1/UAL2 clip sets.
3. `ASSET` **Jin moveset data** — every `data/moves/jin/*.tres` is missing (jab, straight, mid_kick, roundhouse, …). Recover from assembly source or author from MOVESET_SYSTEM.md.
4. `CODE` After 1–3: moveset_test 52 FAIL → 0 (verified baseline today: 120 PASS / 52 FAIL, all 52 are the three items above).
5. `ASSET` fighter3d's 318 import-stub assets (audio SFX, cutins, portraits, voice) — recover binaries from the module's source or the Dec 6 fetch pile; the audio autoload errors on boot until then.
6. `CODE` Grapple/ground game: build the playable scene that drives the existing tested data (11 positions, 28 transitions) — data has sat without a driver since before Dec 4.
7. `CODE` Wrestling flavor beyond design references (signature moves are data in the FiveM pack; no Godot driver).

### 5. Mascot fight — 35%
1. `CODE` **Create the missing test scenes**: `mascot_fight_test.tscn` (and `load_test.tscn` — same defect, presentation's load test) so the existing test scripts can run at all.
2. `CODE` Run the full-loop test (trigger → fight → winner → rewards → match resumes) and capture the first screenshot proof — none exists on disk.
3. `ASSET` Build the real mascot models (art job previously blocked by disk quota; candidates in MASCOT_CANDIDATES.md) to replace placeholder fighters.
4. `CODE` Wire the proven loop into a live Route Battle match (currently only a wrapper-scene demo design).

### 6. Physics — 35%
1. `CODE` Put a league girl (Lucia first — she's the wired battle body) on the Jolt ragdoll + soft-body stack in a match, with the pilot preservation checklist (bones/keys/morphs before-after).
2. `CODE` Extend from pilot to the battle cast; verify no regression in team_battle tests (33/0 baseline).
3. `CODE` Cloth/hair physics pass for the converted card hair (currently static cards).
4. `ASSET` Integrate the refetch-landed physics packages (batch 6, 30 files) — landed in the repo, not yet wired into the project.

### 7. Kits / logos / decals — 40%
1. `CODE` Names/numbers decal system: 0 today. Build the decal pipeline (per-player identity data already specced in PER_PLAYER_IDENTITY.md).
2. `ASSET` Football-cut kit master: 0 produced — needed before the 144-design spec can advance past the 12 home sets.
3. `CODE` Fit the now-owned gear GLBs (helmet, pads, gloves, cleats from recovery sources) onto girls per the fitting system — assets exist, fitting hasn't run.
4. `ASSET` Produce the remaining kit designs from the 144 spec (12 home done; bikini base 11/12; Stars v2 judged oversized by the boss — refit owed at the corrected scale).
5. `CODE` Verify kits in-engine on the fixed girls (kit work predates the D0 pipeline).

### 8. Presentation — 35%
1. `CODE` **Push the local project to the repo** (shared with systems 10/11 and the Route Battle/Stats lanes): the repo's presentation layer still serves the 146-girl snapshot; local serves 103 stat lines with a working hub/Locker.
2. `CODE` Create `load_test.tscn` (see system 5, item 1) and get the load test green.
3. `ASSET` Crowd: no rendered crowd exists — build/buy-free a crowd system for venues (Kenney/prototype-grade is acceptable per the CC0 stack already in use).
4. `CODE` Career/season save: design donor picked, nothing built. The JSON save pieces (locker/growth/roster) exist and are the foundation; no season state, no save slots UI.
5. `CODE` Presentation data refresh: point every screen at LeagueData's live 103-line data (done locally, stale in repo — item 1 covers the landing).

### 9. Sports modes — 25%
1. `CODE` Basketball mode: nothing exists beyond stats/paperwork. First playable: 1v1/3v3 on the Route Battle contest chassis per MATCH_TYPES_AND_MODES.md.
2. `CODE` Soccer: integrate or rebuild — the standalone soccer game (GameplayFootball, licence split noted in the wiring docs — verify the vendored copy's licence before reuse) is not the league mode.
3. `CODE` Swimming: 1 script, no scene, no swimmer — build the race scene on the existing water.
4. `CODE` Golf: GolfStub.cs + openfairway scripts — integrate openfairway as the golf mode or formally cut it.
5. `CODE` Haymaker (boxing, 20 scripts) and super_bash_folds (data only): integrate or cut — currently dead weight in the tree.
6. `CODE` Per MATCH_TYPES_AND_MODES.md: small-sided → full-team formats unlock by roster gates; the gates exist (series_gate 13/0), the modes behind them mostly don't.

### 10. Models pipeline — 45%
1. `CODE` **Land the 5 fixed GLBs + the whole local project state in the repo** (git route is authorized; clean merges only). Today the repo's game project contains zero model binaries.
2. `CODE` GLB optimization pass: texture downscale + mesh optimization on all 5 exports (57–287 MB → commercial range), re-verify preservation sheets after.
3. `ASSET` Recover the 11 stub-only girls' binaries (Baker…Tifa) from the Dec 6 fetch pile / source packages and re-run them through the PROVEN D0 pipeline (their old exports carried the defects the intake 5 had fixed; do not resurrect the old exports as-is).
4. `CODE` Wire the remaining fixed girls into team_battle beyond Lucia (slots currently disc+label).
5. `ASSET` Volume pass: ~179 owned girls have no game export. The pipeline is proven and scripted; this is machine time + per-girl keep lists, in roster priority order.
6. `BOSS` Roku shipping decision: both Rokus are CC BY-NC-ND — a permission ask to the makers before either ships in the game (team assignment also open).

### 11. Animations — 35%
1. `CODE` Push the 53 verified-but-unpushed CMU batch-1 clips (manifest exists: `cmu-batch1-missing53-manifest.md`, 82.8 MB, all <25 MB, plain git works) → repo count 61 → 114.
2. `CODE` Run the scripted CMU scale-up: remaining ~2,400 clips, ~2.5–3 h machine time, resumable driver exists. Includes the index-curation pass.
3. `ACCOUNT` UAL2 claim (system 3, item 4) → UAL2 shelf loads; fighter3d anim checks unblocked.
4. `CODE` In-engine playback proof for the CMU library at scale (batch 1 clips are verified files; engine-played proof exists only for the UAL pilot walk).
5. `CODE` Roku GIF performance recreation on gifdoozer Roku (timing sheet done; recreation not started — becomes the cutscene performance-layer template per REALTIME_CUTSCENE_SYSTEM.md).

### 12. CI — ~0%
1. `CODE` Add a GitHub Actions workflow: headless Godot test suite (team_battle, menu_flow, series_gate, stats_build, sports_systems, moveset) on push to main. All tests exist and run headless today — this is wiring, not new tests.
2. `BOSS` PR #1 (CircleCI cascade): still open, still DO NOT MERGE per standing instruction; CircleCI connection is a boss-side OAuth. Decide: close it in favour of Actions, or leave it parked.
3. `CODE` Add the known-failures baseline (moveset 52, sports_systems 1) as tracked expectations so CI goes green on today's truth and ratchets as systems 4/stats close them.

---

## MASTER WORKLIST — buildable right now, no boss/account needed, in unblock order

1. **Land the local project in the repo** (git, clean merges): stats, Locker, Route Battle completion, playthrough harness, 5 fixed GLBs. Unblocks Presentation, Models, and removes the project's biggest single-machine risk. *(Systems 8, 10)*
2. **Push the 53 CMU clips** → animations folder complete at 114. *(System 11)*
3. **Create the two missing test scenes** (`mascot_fight_test.tscn`, `load_test.tscn`) and run both; capture mascot's first screenshot proof. *(Systems 5, 8)*
4. **Start the CMU scale-up run** (~2,400 clips, resumable, ~2.5–3 h of machine time) — longest pole in Animations; start it early, it runs itself. *(System 11)*
5. **GLB optimization pass** on the 5 fixed girls + re-verify preservation sheets. *(System 10)*
6. **GitHub Actions CI workflow** with the known-failures baseline. *(System 12)*
7. **Grapple playable scene** on the existing tested graph data. *(System 4)*
8. **Physics on Lucia in a match** (Jolt ragdoll/soft-body + preservation checklist), then the battle cast. *(System 6)*
9. **Decal system** (names/numbers) + gear fitting from the owned recovery GLBs. *(System 7)*
10. **Recover the 11 stub-only girls** through the proven D0 pipeline; wire the fixed ones into battle. *(System 10)*
11. **Crowd system + career/season save** on the existing JSON save foundation. *(System 8)*
12. **Basketball first playable** on the contest chassis; swimming scene; integrate-or-cut calls on haymaker / openfairway / super_bash_folds. *(System 9)*

**Waiting on the boss (not in the worklist):** FiveM key paste + Rosa PC files + venue MLOs; the FiveM scoring-flip ruling; the medic OUT/LIMITED tuning call; signing yes/noes (11 pictured, 3 unpictured); Roku ND permission ask + team; PR #1's fate.
**Waiting on account runs:** Sketchfab (biggest), RenderHub queue + Beatrice + Dani Vega page, DeviantArt morph haul, itch UAL2/KayKit claims, CGTrader, DAZ, Renderosity confirmation.
**Waiting on asset recovery:** FiveM Lua source from the game disk (preservation-critical), fighter3d binaries (UAL2, fight_anims.res, jin .tres, 318 stub assets), SmutBase §1 source-package batch.

*Audit performed 2026-12-07. Tests run live during audit: moveset_test (120 PASS / 52 FAIL, all fighter3d-data), mascot_fight_test + load_test (unrunnable — missing .tscn). All other figures from current files in the clone, the local project, and the recovery tree.*
