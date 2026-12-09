# XXXSL Repo Audit — mhvnsnt/XXXSL

- **Repo:** `mhvnsnt/XXXSL` — private, description in GitHub search: "XXXSL womens sports league game - private home for the league project"
- **Audit method:** Read-only only. All GitHub reads via `/opt/hatch/bin/github call-read-tool` (`get_file_contents`, `list_commits`, `list_pull_requests`, `pull_request_read`). No writes to GitHub were made.
- **Parsing note applied:** For single files, `get_file_contents` returns `content[0]` = "successfully downloaded text file (SHA: …)" and `content[1].resource.text` = the actual file text. That second item was used for every file below.
- **Main HEAD cited by the newest docs:** `COUNT_RECONCILIATION.md` was reconciled at HEAD `161924a`; `list_commits` on main then showed a newer HEAD (see §7).

---

## 1. Project purpose

From `README.md` and `PLAN.md` (both owner idea: Mar5 / Marquis, 2026-12-02; title decided 2026-12-04):

- **XXXSL (XXX Sports League) — "Sexy Sports Simulator."** An adult/NSFW women's multi-sports league: basketball and football first, plus tackles, fighting, combat / martial arts / boxing and contact sports. Retired working label: "Siren League" (folder names still say `siren_league` — `GAME_STATUS_AND_PHASES.md` says the rename patch is staged, not applied).
- **Design core:** base body first, then swappable/removable component layers — bikini → helmet/pads → jersey/shorts/leggings → shoes. Each layer is a separate GTA component slot (`README.md`, "Clothing layers — build order").
- **Current working platform:** GTA 5 on PC (legally available), via FiveM for the league pack and a Godot 4.7 project for the standalone game. GTA 6 is explicitly **not** used: `README.md` / `PLAN.md` state VIctory / Project Leonida are unofficial, reportedly built from a leaked build and subject to a Take-Two takedown (2026-12-01), and are documented only, never hosted/built on. A tie-in is planned only if/when Rockstar releases GTA 6 officially on PC.
- **Sorting rule (`README.md`, `SORTING_RULE.md` per `REPO_INDEX_AND_WORKFLOWS.md`):** a version that can be nude/bikini/clothing-swapped is a PLAYER; the stock fixed-outfit version is a fan / crowd / NPC / clothed playable character.
- **Repo's own self-description is contradictory across dates and must be read carefully:** `README.md` says "This folder is our repo for the IDEA and DESIGN only. It does not hold GTA game files." The Dec 6 root listing (170 entries, read in this audit) shows that is no longer the whole story — see §2.

---

## 2. What is actually in the repo — docs, assets, or code?

Root listing read in this audit (`get_file_contents`, path `""`, main): **170 entries**.

- **~150 Markdown / data files at root:** design, roster, hunt, audit and rule docs, plus `roster.csv` (26,098 B) and `roster.json` (46,043 B), `MANIFEST_DEC2026.md` (50,485 B), `DELETION_MANIFEST.tsv` (184,299 B), `SIGNATURE_MOVES.md` (60,482 B), `STATS_SYSTEM.md` (40,130 B), `MASTER_REGISTRY.md` (41,140 B), `DOWNLOAD_MANIFEST.md` (68,129 B), etc.
- **Asset / binary directories that ARE in the repo:** `logos-generated/` (21 entries incl. .png/.webp logos up to ~4.2 MB), `logos/`, `teams-kit/` (18 entries — 17 team folders + `teams-kit-index.md`), `san-antonio-stars-kit/`, `in-game-assets/` (12 entries incl. `variation-table.csv` 541,112 B, `sources/`, `scripts/`, `godot-test/`), `fonts/`, `faces/`, `concept_art/`, `mascot_candidates/`, `wardrobe/`, `matches/`.
- **Code / build directories that ARE in the repo:** `builds/` (13 subdirs read in this audit: `GAME_DISK`, `fivem_league_v1`, `siren_league_game`, `gameplayfootball`, `route_battle_3d`, `rosa_ped`, `kits`, `league_skeleton`, `gta_batch_1`, `codewalker_inventory`, `longtail_league`, `processing_sweep`, `venue_assets`), plus `models_source_library/`, `physics-playground/`, `source_chunks/`.
- **Verdict on composition:** Primarily a **design-docs + roster-data + generated-image-asset repo**, with real build trees vendored under `builds/`. It is **not** a clean single-engine code repo: the playable code described in the docs (Godot project, FiveM Lua resources) lives under `builds/siren_league_game/` and `builds/fivem_league_v1/` / `builds/GAME_DISK/`, and much of the working material the docs cite (downloads/, renders/, the .glb sources — §6) is **not** in the repo at all, but on Marquis's machine / a league VM.

Key orientation files:

- `REPO_INDEX_AND_WORKFLOWS.md` (2026-12-03): index of rule docs (BOSS_RULE, UNBLOCK_RULE, READY_MADE_RULE, FULL_PACKAGE_RULE, PERFECT_BASE_RULE, ADD_NOT_REPLACE_RULE, SORTING_RULE, ALL_MODELS_PHYSICS_RIGGING, etc.), registers (DOWNLOAD_MANIFEST, CHECKSUMS_SHA256, RENDERHUB_QUEUE, PAID_FINDS), and 7 workflows (download pipeline, direct-route downloads, RenderHub daily auto-run, render pipeline, preview extraction, repo pulls, build pipeline). Note: several counts in it are Dec 3 and stale (e.g. "137 at last audit").
- `START_THE_GAME.md` (updated 2026-12-04): the "what can you actually play" page — see §4.

---

## 3. Completion 0–100% by area

**Scoring source:** `GAME_STATUS_AND_PHASES.md` (audit date 2026-12-04, scored by "what is PROVEN working; code written but never run counts less; 100% = a player can use it, it works, and it is finished"). Its headline: **"The whole game, honestly: ≈ 40% to a finished, playable XXXSL."**

Where Dec 6 docs supersede Dec 4 numbers, the Dec 6 figure is used and flagged.

| Area | % | Evidence and what the number means |
|---|---|---|
| **Rosters / teams / league data** | **75%** (Dec 4 board, §12) — but counts corrected Dec 6 | Strongest area. `GAME_STATUS_AND_PHASES.md` §12: 146-row roster, 12 teams defined, Match 1 lineups real. `COUNT_RECONCILIATION.md` (2026-12-06, counted row-by-row at HEAD `161924a`) **corrects the numbers, not the %**: owned girls **184** (retire "198 owned" and "72 READY / 124 PARTIAL / 1 NO-SOURCE" — they sum to 197, not 198, and match no file); roster.csv/json = **146 rows, 103 named, 43 GAP** (retire "87 named / 59 GAP"); full league is now **13 teams × 18 = 234 slots, 103 named = 44%, 131 to fill**. `FULL_ROSTER_COUNT.md` (Dec 3) counted 137 slots / 129 distinct girls (8 double-counts named in the reconciliation). Nude split of the 184 owned (registry): YES 102 / BUILD 49 / UNKNOWN 32 / NO 1 (Petra). In flight 55, queued 48 claimed / 49 counted, not owned 1 (Dani Vega), tracked total 288 claimed / 289 counted. Only 8 girls pass tryouts today (A-tag, confirmed in both docs). |
| **Teams / kits / logos / decals** | **35%** (Dec 4 board, §10) | Home sports kits: **12 of 12 teams done**; bikini base 11 of 12 (Carolina jersey-only by team rule). But of **144 kit designs specced (now 156 for 13 teams per `COUNT_RECONCILIATION.md`), only the 12 home sets are produced**; away/alt/throwback 0 produced, football-cut kits **0** (no master), casual/lingerie **0** produced, helmets/pads/gloves/boots **0 source models owned** at Dec 4, per-girl name/number decals **0**. Logos: 9 of 12 teams had an approved alpha logo at Dec 4. **Dec 6 progress not re-scored in any doc read:** the Dec 6 image commits (§7) landed large `logos-generated/` and `teams-kit/` sets for ~17 team folders, and `TEAMS.md` records the locked Dec 6 renames — Overwatch Squad → **Cairo Sphinxes**, Dead or Alive Squad → **Beach Queens**, Resident Evil Squad → **San Antonio Stars**, Fighting-Game Squad → **Florida Fighters** (commit `eb9b0ba`). No updated % exists for kits/logos after those pushes. |
| **Models in game** | **35%** (Dec 4 board, §4) | **15 girls exported as game models** (GLB + manifest, in `builds/siren_league_game/models/`): Tifa, Laura, Bayonetta, Menat, Master Raven, Marisa, Karlach, Mileena, Malevola, Lilith, Hsien-Ko, Thrud, Female Dark Esau, Day of the Dead Baker, Cammy. That is 15 of 36 Match 1 slots (42%). 21 Match 1 slots never exported: 4 too big for the machine's RAM (Millie, Lilith REWORK, Lara Croft, Lady Dimitrescu), 1 corrupt source (Wonder Woman), 1 unrigged (Selene), 16 with no Blender-ready source yet (8 stock GTA girls route through CodeWalker, "still needs the boss's go-ahead tap"). Named defects remain (Cammy pale material, Master Raven missing 2 spine bones, Hsien-Ko partial map + flat shading, Esau flat shading, Tifa ~5,300 shape keys not exported, Thrud GLB not import-proven, Baker rig cannot take shared clips). |
| **Animations** | **30%** (Dec 4 board, §5) | 46-clip Quaternius UAL library wired and playing on exported girls (hub idles proven on screen). **CMU mocap shelf: 2,514 clips, ZERO converted/retargeted** at Dec 4; paired throw clips likewise zero; no per-girl signature finishers; FiveM celebration .ycd clips zero. Note `CMU_CLIPS_CATALOG.md` exists at root and the newest commit `7d35a89` is titled in part "CMU clips catalog" — cataloguing is not retargeting; no doc read re-scores this %. |
| **Physics** | **35%** (Dec 4 board, §6) | Jolt runs the Godot project; active-ragdoll demo proven — on demo puppets, not on league girls in a match. Special/soft-body physics ordered for all models is on **no** girl in-game yet. |
| **Combat (fighting + grapple + wrestling)** | **45%** (Dec 4 board, §7) | Standing fighting proven (Laura fights, screenshot on disk). Grapple graph exists as tested data (11 positions, 28 transitions) with **no playable scene driving it**. Wrestling is design references only. |
| **Gameplay systems — FiveM Route Battle / league_core / league_contact** | **60%** (Dec 4 board, §2) | Match code written and headless-tested: routebattle state machine 27 checks, contact contest 9 cases, all Lua compiles; 87 signature moves as data. **Never run inside a live server with players.** One open boss ruling: FiveM scores only on a score (first-to-5 may be unreachable in limited reps); Godot already gives defense a point on a stop; flipping FiveM to match is recommended and awaiting the boss's yes (also flagged in `START_THE_GAME.md`). |
| **Gameplay systems — Godot Team Route Battle** | **70%** (Dec 4 board, §3) | A full AI-vs-AI Match 1 was played start to finish (HellHounds 5–1, screenshots on disk; load test 31/31, C# build clean per `START_THE_GAME.md`). Not yet a player-driven match through menus end-to-end; runs on the 15 exported girls only; no series/season wrapper. |
| **Sports modes (all)** | **25%** (Dec 4 board, §8) | Route Battle is the one real mode (~65% across both hosts). Full football match 0%, basketball ~10% (paperwork/stats, no mode), soccer ~20% (standalone GameplayFootball plays, not league-wearing), swimming ~25% (Bounded Buoyancy water proven, no swimmer/race), golf ~15% (physics stub), rest ~5%. |
| **Stats system** | **65%** (Dec 4 board, §11) | Design decided and written (8-stat shared core, boss-ruled flavor names, translation layer, stamina/wear-and-tear); 36 Match 1 stat lines are live data in three places. Not built: Locker tuning screen, growth in play, team-rating rollups; ~110+ non-Match-1 girls have no stat lines. (Contrast `FULL_BUILD_AUDIT.md` Dec 3, where the 8 stat decisions were still DECISION — they were decided between Dec 3 and Dec 4.) |
| **Mascot fight** | **40%** (Dec 4 board, §9) | Full loop coded + headless test scene; **no screenshot proof on disk**, real mascot models not built (art job blocked by disk quota), placeholder fighters in the slots. |
| **Presentation (HUD / crowd / menus / save)** | **30%** (Dec 4 board, §14) | Hub, character select, FiveM team-pick screen, fight HUDs exist. Missing: crowd, full menu flow, any save/career, and presentation data still shows the old 146-girl snapshot / retired title in places. |
| **Downloads / accounts holding content** | **55%** (Dec 4 board, §13) | Bulk of library on disk, hash-verified (~47 GB under checksum manifest per Dec 4). Blocked remainder detailed in §6. |
| **Code / engine — FiveM server + live play** | **35%** (Dec 4 board, §1) | Server built and boot-tested on Windows and Linux (FXServer build 38435 + txAdmin, per `GAME_DISK_CONTENTS.md`); it stops only at the license-key wall — `server.cfg` still reads `cfxk_PASTE_YOUR_KEY_HERE`. **Nobody has ever played on it live.** `GAME_DISK_CONTENTS.md`: game disk at `builds/GAME_DISK/`, ~211 MB before kit batch 2 (addons/kits then ~109 MB); every resource has an fxmanifest, all pack JSON parses, contact 9-case and routebattle 27-check headless tests pass. Missing from the disk: Rosa's binary `rosa_delgado.ymt` + her stock head mesh (boss-PC only), Rooftop Eclipse Tower MLO venue files (boss-PC OpenIV step, by design), per-girl .ycd celebrations (retarget pipeline has not run), any database (v1 keeps state in memory by design). |
| **Code / engine — overall build readiness (Dec 3 baseline)** | n/a — status-count audit | `FULL_BUILD_AUDIT.md` (2026-12-03) counted 112 items: HAVE 31, IN FLIGHT 16, GETTABLE 23, BUILD 31, DECISION 8, PC-STEP 3. Its headline at that date: "What does NOT exist yet is any game-mode code: zero lines of FiveM/Lua, no server" — **superseded within a day** by the FiveM/Godot work scored in `GAME_STATUS_AND_PHASES.md`; do not quote the Dec 3 headline as current. |
| **Model package completeness** | n/a — package audit | `COMPLETENESS_AUDIT.md` (2026-12-03): VERIFIED-COMPLETE **78 packages**; INCOMPLETE with named missing items **3** (Lara Croft — ROTTR outfit textures part 2 + "Main Outfit Assets Bundle" 254.66 MB, both via the MediaFire link on her SmutBase project 32657 page; Shadowheart — on disk Alpha 5, current free build Alpha 6; Brazilian Mestizo Girl — texture set only, needs the separate "Mai Shiranui Custom" (King of Fighters) ped from GTA5-Mods, the owned Mai V is the wrong base); UNVERIFIED **46 SmutBase models** (pages could not be re-fetched; every held file is SHA-256-verified as the maker's exact file, but companion files cannot be ruled out). |
| **CI** | **~0% live — staged only** | No root `.github/workflows` (PR #1 body, §5 below). GitHub Actions free minutes were exhausted Dec 5. The only CI change in flight is PR #1's CircleCI backup config, which is **not live** (no CircleCI org/GitHub connection, no Oracle self-hosted runner registered). See §5. |
| **Asset binaries in repo** | **Partial — images largely landed Dec 6; model .glbs 0% in repo** | See §6. |

**Playable today (`START_THE_GAME.md`, 2026-12-04) — 4 things:** (1) the Godot game (hub, Team Route Battle, 3d-fighter with Laura as a real roster fighter, Haymaker boxing, contact lab, golf stub, mascot fight); (2) the Route Battle 3D web artifact (Laura vs Karlach, browser); (3) the FiveM league pack (boot-tested, one Cfx key away); (4) GameplayFootball (a full soccer match — the league's "match brain," explicitly not American football). **Not playable yet (named in that file):** 3v3 football, 5v5 basketball, ball/catch system, FiveM visuals for any girl except Rosa, swimming as a mode, career/save.

**Ordered path to 100% (`GAME_STATUS_AND_PHASES.md`):** Phase 0 Unblock (Cfx key, CodeWalker tap, account codes via Gmail, disk relief) → Phase 1 Prove what's in → Phase 2 Finish Match 1's cast (36 girls) → Phase 3 Animation depth (CMU retarget) → Phase 4 Wardrobe complete → Phase 5 More sports on the same core → Phase 6 The shell (menus, crowd, save/career, full library exported team by team).

---

## 4. Teams snapshot

From `TEAMS.md` (Dec 3, with Dec 6 renames locked) and `COUNT_RECONCILIATION.md` §1:

- 13 teams going forward (Beverly Hills Bunnies confirmed as the 13th on Dec 6): Atlanta Alphas, Carolina Clothed's, Beach Queens, Florida Fighters, Cairo Sphinxes, San Antonio Stars, Sleepy Hollow Mythics, The Cutters, The HellHounds, Jersey Cheerleaders, Salem Witches, Portland Goths, Beverly Hills Bunnies.
- Roster rows exist for only 9 of 13 teams. Per-team named/GAP in roster.csv/json: Atlanta 18/0, Carolina 20/0 (2 spare rows), Beach Queens 9/9, Florida Fighters 12/6, Cairo Sphinxes 11/7, San Antonio Stars 5/13 (thinnest), Mythics 10/8, Cutters 1/0 (17 rows missing), HellHounds 17/0 (1 row missing). **Four teams have no rows at all (72 slots): Jersey Cheerleaders, Salem Witches, Portland Goths, Beverly Hills Bunnies.**
- **Data/docs mismatch (open item in `COUNT_RECONCILIATION.md`):** commit `eb9b0ba` renamed the four franchise squads in the team docs, but roster.csv, roster.json and TEAMS_FULL_ROSTERS.md still use the old names (Dead or Alive / Overwatch / Resident Evil / Fighting-Game). The rename still needs applying to the data files.
- `TEAMS.md` headline (Dec 3) still says "8 teams, 87 of 144 slots named, 59 GAPs" — stale; the reconciliation explains the audit likely counted the 16 provisional Match-1 signings (10 Atlanta call-ups + 6 HellHounds signings) as unfilled. Use 103 named / 43 GAP in the roster files, 131 slots to fill across the full 234.

---

## 5. PR #1 review

**PR #1 — "CI cascade: Oracle runners + CircleCI backup + cascade law"**
Read via `pull_request_read` methods `get`, `get_files`, `get_commits`, `get_reviews`, `get_comments`, `get_status`, `get_check_runs`.

- **State:** open, not draft, not merged. Created 2026-12-06T02:42:25Z. Author: `mhvnsnt`. No reviews, no comments.
- **Head / base:** head `muse/ci-cascade-xxxsl` @ `da9b4d633c73f0ee40c061d5f8eceb9cabad0e1a` (single commit, author "Muse", 2026-12-05T23:11:53Z); base `main` @ `3425570cbe0d765e3dcd22cc3ea6ab21bb8a4398` — i.e. the Dec 5 "Add files via upload" commit. **Main has since advanced ~29 commits past that base (to `7d35a89`), so the PR is stale-based**, though its two files do not overlap the Dec 6 pushes.
- **Changes: 2 files added, +57 lines, 0 deletions** (`get_files`):
  1. `LAWS.md` (+7) — the "CI cascade law," quoted verbatim from Mars, 2026-12-05: *"When GitHub Actions minutes run out, use the Oracle self-hosted runners. When those run out, find another free industry-standard one that does the same thing and use that. Keep finding the next free one whenever one runs out — for every repo, every blocker, anything that stops anything."*
  2. `.circleci/config.yml` (+50) — a single `validate` job on `cimg/python:3.12` that asserts README.md, PLAN.md and LEAGUE_ROSTER_OFFICIAL.md exist, that `roster.json` parses as a non-empty list, and that `roster.csv` parses with >1 row; prints counts and "OK".
- **Explicitly NOT in the PR (per its own body and commit message):** no `runs-on` flips — the repo has no live root workflows (the two nested `.github/workflows` are vendored sub-projects GitHub Actions does not run); runner registration is "prepared separately (runner-xxxsl.sh in the ci-cascade lane) and is NOT done yet."
- **Does its own body say do not merge? YES — verbatim, as its last line: "Do not merge this PR — leave it open per the CI cascade job rules."** `PUSH_BINARIES.md` independently repeats the instruction: "PR #1 (CI cascade) — do NOT merge it."
- **Risks:**
  - *Low code risk if merged:* two new files only, no existing file touched; the CircleCI job is read-only validation of files that do exist on main, so it would very likely pass if CircleCI were connected.
  - *Process risk is the real risk:* merging contradicts two separate written instructions in the repo (the PR body and `PUSH_BINARIES.md`).
  - *False-confidence risk:* the config is **staged, not live** — per the PR body, "CircleCI org + GitHub connection is not set up yet (needs Mars's OAuth tap)" and "No Oracle self-hosted runner is registered for this repo." Merging would not turn any CI on.
  - *No CI signal available to check:* `get_status` and `get_check_runs` for head `da9b4d6` both failed with `403 Resource not accessible by integration` via this connector, so there is no check-run evidence either way. That is a connector-permission limit, not a PR failure.
  - *Resource caution in the body:* do not register runners en masse until the Oracle VM disk has real headroom (disk was ~5 GB free Dec 5).
  - The body is explicit that CircleCI is a **parallel backup, NOT automatic failover**: "nothing here takes over automatically when GitHub dies."
- **Recommendation: DO NOT MERGE. Leave PR #1 open, exactly as its body and `PUSH_BINARIES.md` instruct.** It is a staged, harmless pair of files whose value is as a parked record of the cascade law + a ready config. Revisit only after (a) the CircleCI org + GitHub OAuth connection is actually made, and (b) the boss lifts the do-not-merge instruction — and rebase onto current main first, since the base is now ~29 commits behind.

---

## 6. Blockers / held-back items — the "held hostage" material

### 6a. Binaries staged on disk, not in the repo (the core held-back pile)

- **Model .glbs — staged, NOT in repo.** `SOURCES_BLOCKED_2026-12-06.md` §9 and `MODEL_LOCATION_LEDGER_2026-12-06.md` §H.5 agree: the GitHub connector **cannot** push binaries — `push_files` is UTF-8 text only (16 MiB cap) and `create_or_update_file` base64-encodes string content, so neither can carry .glb bytes. Staged at `~/workspace/xxxsl/in-game-assets/sources/`: **132 .glb files, ~164 MB** (97 pre-existing, ~100 MB + 36 new, ~59.5 MB pulled in the Dec 6 run — Quaternius female+male bases, 1DesignTool Queen + Petra "Boxer", 10 Vinish girls, 12 Vinish boots, 4 gloves, 2 belts, 2 scarves, 2 ties; all glTF-verified per `DEDUP_AUDIT_2026-12-06.md`). **Unblock:** GitHub web upload in a live browser (repo → Add file → Upload files), or gh CLI login with Git LFS. Both docs warn: do not claim the .glbs are in the repo until read back live from GitHub. In this audit they were **not** found in the repo — `in-game-assets/sources/` exists as a directory, but no .glb landing was verified.
- **Dec 2026 image staging — PARTIALLY landed since the staging doc was written.** `PUSH_BINARIES.md` describes 472 unique files, 284 MB, deduplicated (127 duplicates, 98.2 MB, left out), largest file ~4.3 MB, no LFS needed, with `MANIFEST_DEC2026.md` / `.json` SHA256 manifests, to be pushed by plain git or web upload. The Dec 6 evening commits (§7) show folder-by-folder image uploads **did** land after that doc: logos-generated (112 files), in-game-assets (76 files), and ~17 teams-kit folders. So the image half of the staged pile appears pushed via web upload; the .glb half (above) did not and cannot go the connector route. `PUSH_BINARIES.md` also lists what must NOT be added: WWE 2K26 / Tekken 7 commercial files, Def Jam ISO, any commercial rip, any .env/credential, superseded `cairo-snipers/` and `teams-kit/overwatch-squad/` material, generation .json sidecars, alpha backups.
- **184 owned girls' source files — on Marquis's machine, not the VM, not the repo.** `MODEL_LOCATION_LEDGER_2026-12-06.md` §C: every OWNED girl's file is in `downloads/` on Marquis's machine; the step still to do per girl is import/fit/export, then push the exported .glb (which hits the binary wall above). Ledger totals on disk here after the Dec 6 run: 132 .glb, ~164 MB.
- **Licence flag inside the owned set:** DAZ girls (§C of the ledger, 9 girls) — files exist, but DAZ Genesis 9 game use needs the **$50 Interactive Licence per product**; Standard licence is 2D renders only. "Do not ship DAZ mesh as a game asset until that licence is bought per product (Marquis decision — paid, flag it, don't buy unasked)."

### 6b. Blocked sources (`SOURCES_BLOCKED_2026-12-06.md` — master list, FREE ONLY rule throughout)

Every item is free; nothing was paid for and nothing blocked is claimed as pulled. Almost every blocker is **a live-browser login session**, not money:

1. **Sketchfab account / API token** — the largest single gate: ~44 IN FLIGHT girls (registry §17; Elena, ZARYTHA, Morwenna, Succubus/Succubus Boss, Sheeva, Urbosa, Sheva Alomar, Serana, Shalltear, the Atahan3D lines, witch/goth lines, etc.), plus new candidates (Cleopatra, Werewolf Female, Vivian, Tanya cheerleader, Riju, mermaids, fairies…) and ~25 CC cloth parts (Atraxium tops/chokers/lingerie, helmets, cleats, sport bra, bikini pieces…). API returns "Authentication credentials were not provided" without an account. One login unblocks all of it. A named subset is **not downloadable / no usable licence — do NOT use** (Morrigan, Lilith Aensland, Speedflex helmet, shoulder pads, etc.); alternatives for several are already on disk.
2. **GTA5-Mods account login** — Rebecca Chambers (RE5 + DbD), Rumi (HUNTR/X). Download redirects to the mod page without a session. Mira (HUNTR/X) is **paid ₹320–400 — EXCLUDED, free only**. Zoey is only on the GTA5MODSWORLD mirror, licence unverified.
3. **CGTrader account login** — Fat Female Base Mesh (free, Royalty Free per CGTrader terms — verify licence text at download; page fetch was bot-blocked/empty).
4. **RigModels login / DeviantArt sign-in** — Marie Rose / Helena Douglas / Leifang / Kokoro (DOA, free ~8.6k-poly game rips, nude UNKNOWN).
5. **SmutBase account / Open3DLab bot-check** — Asuka Kazama, Ling Xiaoyu, Lili Rochefort, Anna Williams (release status NOT confirmed). Open3DLab pages sit behind an Anubis bot-check curl cannot pass; Helena Douglas's project "may show 'Deleted by uploader'."
6. **RenderHub account queue run** — Lagertha, Elegant Mesh Toon Woman + the rest of the 33-character RenderHub queue and the 15-entry DeviantArt list (registry §18). Paid RenderHub items are explicitly NOT queued/counted (Regina $4.77, Berkley $5.97, Dana $9.99, Vessra $16.19, SG Sarah $9.00, Maeve $8.93, Sonya Blade $8 — do not buy unasked).
7. **itch.io $0 flow / phone zips** — Quaternius Universal Base Characters full Standard zip (122 MB, SHA256 `fdbf1804…5f40`): the female+male Superhero bases are already on disk via a CC0 mirror, so fitting is unblocked; the full zip (Regular/Teen females + 20 hairstyles + textures) still needs the live-browser $0 download or the zips on Marquis's phone. Same $0 flow for Quaternius Modular Character Outfits (Fantasy).
8. **MMD download run + Dani Vega** — the MMD girls (Claudia, E-Girl Vamp 2.0, Bloody Queen, Satanic Witch, Werewolf Girl + pack, Goth packs, TDA witches, Ella, etc.) exist at their MMD sources (DeviantArt/Bowlroll, free accounts); the run is unfinished. **Dani Vega is the only girl with no model file anywhere** — named in records only, a RenderHub paperwork gap in `CREATORS.md` §15; the step is to resolve the paperwork or re-find her, "do not invent a substitute."
9. **Dec 4 account shelf (`GAME_STATUS_AND_PHASES.md` §13)** — overlapping/earlier list: Sketchfab code (~44 girls), CGTrader, DAZ, DeviantArt (the morph haul), itch.io $0 claims (UAL 2 + KayKit — KayKit blocks part of the animation work), RenderHub Beatrice G9 (in library, 9 download attempts failed, auto-run retries), Renderosity (email unconfirmed), Patreon (no account; boss creates it), Gumroad (sign-in card open). Gmail connection was the Dec 4 unlock for the email-link routes.

`DEDUP_AUDIT_2026-12-06.md` adds the anti-duplicate guardrail for all future pulls: 14 gallery names and 36 further fill-plan names are **already** in the registry (OWNED / IN FLIGHT / QUEUED) and must not be re-hunted or re-downloaded; registry parsed at SHA `85118e85` (MASTER_REGISTRY.md): 251 rows = 184 OWNED + 55 IN FLIGHT + 48 QUEUED + 1 NOT OWNED.

### 6c. Game / CI blockers

- **FiveM Cfx license key** — `server.cfg` placeholder `cfxk_PASTE_YOUR_KEY_HERE`; key needs a signed-in Cfx/keymaster browser session on the boss's account. This single item gates all live FiveM play (Phase 0).
- **Rosa's two PC-only pieces** — binary `rosa_delgado.ymt` + stock head mesh, only from the boss's own GTA install (`builds/rosa_ped/PC_STEPS.md` per `GAME_DISK_CONTENTS.md`).
- **Venue MLO files** — Rooftop Eclipse Tower files are extracted with OpenIV on the boss's PC by design (`league_venue/PLACE_FILES_HERE.md`); `league_venue` is a skeleton + commented-out ensure line until then.
- **CodeWalker go-ahead tap** — gates the stock-GTA-girl export route for 16 Match 1 slots (`GAME_STATUS_AND_PHASES.md` §4).
- **FiveM scoring ruling** — boss's yes/no on giving defense a point on a stop (§3, gameplay 60% row).
- **CircleCI / Oracle runners** — not live (see §5): CircleCI org + GitHub OAuth tap outstanding; no Oracle runner registered; Oracle VM disk ~5 GB free on Dec 5.
- **Disk quota on the league machine** — cited as blocking the mascot art job, the staged title-rename patch, queued commits, and Godot headless re-runs (`GAME_STATUS_AND_PHASES.md` §§9/14, `START_THE_GAME.md` notes).

---

## 7. Recent commit narrative — Dec 5–6, 2026

From `list_commits` on main (perPage 30, read in this audit). Times are UTC as returned by GitHub; the repo's own docs date these Dec 6 CST.

**Newest first:**

| SHA | Date (UTC) | Subject |
|---|---|---|
| `7d35a89` | 2026-12-07T00:04:27Z | XXXSL Dec 6, 2026: land count reconciliation, signing proposals, CMU clips catalog, best showcase character — **current main HEAD in this audit; this is the commit that landed `COUNT_RECONCILIATION.md`, `SIGNING_PROPOSALS.md`, `CMU_CLIPS_CATALOG.md`, `BEST_CHARACTER_PICK.md`** |
| `161924a` | 2026-12-06T23:10:18Z | Part 2C pull Dec 6 2026 — dedup audit, model location ledger, blocked sources (text manifests; binaries staged on disk, web upload still needed) |
| `c28d7ba` | 2026-12-06T23:10:15Z | Part 2B starters source ledger Dec 6 2026 — de-duplicated, exact source locations for all 10 other-team starter sets, export status, next steps + kit builder |
| `499e354` | 2026-12-06T23:09:24Z | images — teams-kit/the-cutters (18 files) |
| `f8f71e5` | 2026-12-06T23:08:41Z | images — teams-kit/sleepy-hollow-mythics (19 files) |
| `de40ef3` | 2026-12-06T23:07:59Z | images — teams-kit/san-antonio-stars (21 files) |
| `cea4d25` | 2026-12-06T23:07:18Z | images — teams-kit/salem-witches (19 files) |
| `5e57a20` | 2026-12-06T23:06:36Z | images — teams-kit/portland-goths (17 files) |
| `7f6d972` | 2026-12-06T23:05:50Z | images — teams-kit/overwatch-squad (10 files) |
| `b9ee2ff` | 2026-12-06T22:56:47Z | Part 2A starters source register Dec 6 2026 — de-duplicated, exact source locations for all 27 Stars/Cairo/Atlanta starters, export status, next steps |
| `dbb8c7a` | 2026-12-06T22:55:13Z | images — teams-kit/locker-room (1 file) |
| `6623b98` | 2026-12-06T22:54:28Z | images — teams-kit/jersey-cheerleaders (18 files) |
| `359d410` | 2026-12-06T22:53:20Z | images — teams-kit/hellhounds (42 files) |
| `6a5db04` | 2026-12-06T22:51:24Z | images — teams-kit/handmask-candidates (1 file) |
| `e75dd62` | 2026-12-06T22:50:38Z | images — teams-kit/florida-fighters (19 files) |
| `837f061` | 2026-12-06T22:49:29Z | images — teams-kit/carolina-clotheds (54 files) |
| `3e5e638` | 2026-12-06T22:48:41Z | images — teams-kit/cairo-sphinxes (25 files) |
| `439e0f6` | 2026-12-06T22:47:51Z | images — teams-kit/beverly-hills-bunnies (18 files) |
| `c388ad0` | 2026-12-06T22:46:41Z | images — teams-kit/beach-queens (19 files) |
| `c7dee80` | 2026-12-06T22:43:52Z | images — teams-kit/atlanta-alphas (44 files) |
| `bd185fe` | 2026-12-06T22:43:11Z | images — teams-kit/alpha-backup-20261206-handmask (3 files) |
| `8a100c5` | 2026-12-06T22:42:24Z | images — san-antonio-stars-kit (11 files) |
| `1af33a2` | 2026-12-06T22:41:41Z | images — logos-generated (112 files) |
| `cc6f2c4` | 2026-12-06T22:40:24Z | images — in-game-assets (76 files) |
| `eb9b0ba` | 2026-12-06T20:53:59Z | rename the four franchise squads in team docs — Cairo Sphinxes, Beach Queens, San Antonio Stars, Florida Fighters (LOCKED) |
| `f37849f` | 2026-12-06T20:53:02Z | team logos, kits, lingerie levels, in-game assets docs + Dec 2026 updates (Marquis locked) |
| `3425570` | 2026-12-05T15:27:37Z | Add files via upload — **PR #1's base** |
| `99ab5a0` | 2026-12-05T15:25:37Z | Delete source_chunks/models/sindel.blend.parts/.keep |
| `2ec43e6` | 2026-12-05T15:24:33Z | Add files via upload |
| `497ba14` | 2026-12-05T15:17:39Z | Add files via upload |

**Narrative:** Dec 5 was bulk web-upload construction of the repo (three "Add files via upload" commits + one deletion). Dec 6 had three waves: (1) the locked-decisions docs + franchise-squad renames (`f37849f`, `eb9b0ba`, ~20:53 UTC); (2) a ~30-minute folder-by-folder **web-upload of the staged image binaries** (`cc6f2c4` → `499e354`, 22:40–23:09 UTC — logos, in-game assets, and every team's kit folder, ~440 files by the commit subjects); (3) the text-manifest pulls Part 2A/2B/2C (`b9ee2ff`, `c28d7ba`, `161924a`) landing the starters registers, dedup audit, model location ledger and blocked-sources list — whose own subject line states the remaining gap: "binaries staged on disk, web upload still needed." The final commit `7d35a89` landed the count reconciliation and signing proposals. Off main, PR #1's single commit `da9b4d6` (Dec 5 23:11 UTC) sits on the Dec 5 base and was never merged.

---

## 8. Branches — not checked (tool classification)

`list-tools` classifies **`list_branches` as `hatch_action: write`, `hatch_command: call-tool`** — i.e. it is not one of the reviewed read tools and calling it would require fresh write approval. Per the audit brief (read-only, skip if approval is required), **it was not called**. The only branch names evidenced by read tools in this audit are `main` (default) and PR #1's head `muse/ci-cascade-xxxsl`. A full branch list still needs a `call-tool` approval or a look at the repo's branches page.

---

## 9. Bottom line for the parent agent

1. **Overall: ≈40% to a finished, playable XXXSL** (project's own Dec 4 scoring, `GAME_STATUS_AND_PHASES.md`). Data/rosters are the strength (75%, counts now reconciled to 184 owned / 103 named roster rows / 234 full-league slots); the long tail is models (15 of 198-tracked girls in game form at Dec 4 — 15 of 184 owned by the corrected count), animation retargeting (0 of 2,514 CMU clips), other sports modes, gear, and the presentation shell.
2. **PR #1: leave it open, do not merge** — its own body and `PUSH_BINARIES.md` both say so; it changes only `LAWS.md` + `.circleci/config.yml`, and CircleCI is not connected, so merging would enable nothing.
3. **The "held hostage" pile is real and precisely inventoried, not lost:** 132 .glb model/parts files (~164 MB) staged at `~/workspace/xxxsl/in-game-assets/sources/` on the league VM, plus the 184 owned girls' sources in `downloads/` on Marquis's machine. They are out of the repo for one mechanical reason — **the GitHub connector cannot push binaries** — and the unblock is a live-browser web upload or gh CLI + LFS, per `SOURCES_BLOCKED_2026-12-06.md` §9. The Dec 6 image uploads prove that web-upload route works (it landed ~440 image files in 30 minutes).
4. **Most other blockers are one live-browser login each** (Sketchfab is the big one — ~44 girls + parts), plus three boss-only items: the FiveM Cfx key, Rosa's PC-only ped pieces / venue MLO extraction, and the FiveM scoring ruling.
5. **Trust the Dec 6 numbers, retire the Dec 4 ones:** 184 owned (not 198), 103 named / 43 GAP in roster files (not 87/59), 13 teams / 234 slots (not 12/144). Open data fixes: apply the locked renames to roster.csv/json + TEAMS_FULL_ROSTERS.md, add the 4 missing teams' 72 roster rows, and settle the 48-vs-49 queued count (one unexplained DeviantArt row) — all itemised in `COUNT_RECONCILIATION.md` §4.
