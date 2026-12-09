# Offload Inventory — 2026-12-09 (INVENTORY ONLY: nothing deleted, nothing pushed)

User order: "Get everything into the repos and offload disc and clean up level disc and get everything into the appropriate repos."
This pass: inventory + classification + ranked plan only.

## 0. Disk headline (measured by main agent, not re-run)

- Filesystem `/home/hatch`: **150G total, 99G used, 52G available (66%)**
- `~/workspace` total: **~133G** per first-pass `du` (sum of top folders below ≈ 128G + small dirs)
- `/tmp`: tmpfs 512M, **0 used** — nothing notable, nothing to recover there.
- Outside workspace: `~/master-raven` **264M** (Tekken 7 Master Raven model, 1 folder) — XXXSL source material sitting in home root, not in any repo. `~/.local` 564M, `~/agents` 203M = runtime, not user work.

### Workspace top folders (sizes supplied by main agent)

| Folder | Size | Type |
|---|---|---|
| xxxsl-git | 31G | git clone (main working clone) |
| xxxsl-game | 19G | Godot working project + exports |
| xxxsl-recovery | 16G | recovered sources + CMU working dirs |
| xxxsl-acquisition | 14G | per-girl downloaded source packages |
| xxxsl-wiring | 13G | reports + signing-staging/fix-pass working blends |
| xxxsl-git-b2 | 12G | git worktree/clone (CMU batch-2 lane) |
| xxxsl-git-sys | 9.6G | git worktree/clone (systems lane) |
| browser_downloads | 8.5G | 19 browser sessions, raw downloads |
| tools | 5.1G | Blender ×3 versions + tarballs, Godot, 7zip |
| xxxsl-pieces | 3.9G | per-girl piece sets (staging) |
| xxxsl-git-fast | 2.1G | git clone (clean, stale) |
| xxxsl-git-fix2 | 1.9G | git clone (staging, mostly missing worktree files) |
| lilith-tex (+lilith-tex-small) | 470M | Lilith textures, 68 files |
| xxxsl-binpush | 214M | binaries-chunks staging (195 files) |
| xxxsl-review | 100M | review docs/pictures, 258 files |
| imagine_media | 95M | Wish x Note videos, 99 files — **PAUSED, inventory only** |
| xxxsl-git-land, xxxsl-git-fixland | not in top list (small vs. the above, but 6,903–141 phantom deletions each, see §1) | git clones (landing staging) |
| xxxsl-binaries-stage1 | small | binaries-chunks staging (203 files) |

## 1. Git repos — all 7 are clones of ONE repo

Every repo found under `~/workspace` (and `~` maxdepth 3 — none outside workspace except the clones themselves) is the same remote:
`origin = https://github.com/mhvnsnt/XXXSL.git` (blobless clone, `blob:none` filter).
There are **no other git repos on this machine** — no Wish x Note repo, no second project repo. "Appropriate repos" = mhvnsnt/XXXSL for everything XXXSL; Wish x Note material has no repo (see §3c).

Newest known origin/main: **f01a40f** (2026-12-09 05:40 UTC, "canonical board Animations 55% → 65%, CMU library complete 2,542/2,548"). origin/main tree = **10,264 files** (animations 3,234; builds 2,706; refetch 771; binaries-pieces 699; in-game-assets 570; physics-playground 532; teams-kit 359; kits-logos 269; binaries-chunks 214; models_source_library 202; model-inventory 134; source_chunks 104; root .md docs 195).

| Clone | Size | HEAD | vs origin/main (f01a40f) | Working tree | Unique content verdict |
|---|---|---|---|---|---|
| **xxxsl-git** | 31G | c6aecea (Dec 9 01:55) | 0 ahead / **22 behind** | **788 changes: 528 staged deletions, 28 staged modifications, 232 untracked** | See §1.1 — mid-landing staging, mostly already superseded on main; staged mods differ from main and need a diff review before discard |
| **xxxsl-git-b2** | 12G | 4e54a73 (detached) | **4 ahead** / 111 behind (vs its stale ref; fewer vs f01a40f) | clean (0 changes) | 4 CMU batch-2 commits. Their substance is **already on origin/main**: animations/cmu-batch2 = 2,434 clips on main, CMU_BATCH2_REPORT.md and PER_GIRL_BAKE_REPORT.md at repo root on main, per-girl-bake scripts on main. Commits themselves are not ancestors of main (work was re-landed, e.g. 0f758e0). **No unique content identified; safe to delete after a final file-list diff.** |
| **xxxsl-git-sys** | 9.6G | d5457a5 (detached) | **1 ahead** / 45 behind | clean (0 changes) | **THE one genuinely unpushed commit.** d5457a5 "systems gap-fill": 22 files, +1,022/−194 — stat_lines.json/team_ratings.json recompute, league_data.gd, locker.gd/.tscn components tab, team_battle.gd (+380), team_match.gd small-sided formats, 2 CMU sample GLBs in-project, 7 test files (anim_playback, formats_ladder, locker_components, physics_jolt + fixes). Proofs claimed in commit msg: stats 276/0, menu 14/0, formats+ladder 21/0, physics 5/0. **Must be cherry-picked/landed before this clone is deleted.** Its report (SYSTEMS_MODES_GAPFILL_REPORT.md) is also NOT on main (exists in xxxsl-wiring + fix2 staging). |
| **xxxsl-git-fast** | 2.1G | 77456f4 (Dec 8 20:43) | 0/0 vs its own stale origin ref (= 77456f4, an ancestor of f01a40f) | clean | **Zero unique content.** Pure stale clone. Delete freely. |
| **xxxsl-git-fix2** | 1.9G | 77456f4 | 0/0 vs stale ref | **6,918: 15 staged adds, 6,903 unstaged deletions** | The 6,903 "deletions" are missing worktree files (partial/blobless checkout artifact), not real deletions. The 15 staged adds are the alignment-pass docs (AGENT_COMMS.md, GAME_STATUS_AND_PHASES.md, HANDOFF_INDEX.md + reports). Checked: AGENT_COMMS / GAME_STATUS / HANDOFF_INDEX **are on origin/main**; **SYSTEMS_MODES_GAPFILL_REPORT.md and GAP_FILL_REPORT.md are NOT on main** — but both also exist in xxxsl-wiring, so land them from there. No other unique content. Delete after those 2 docs land. |
| **xxxsl-git-land** | small | c6aecea | 0 ahead / 22 behind | **145: 141 staged deletions, 4 staged modifications** | Another mid-landing staging clone, same pattern as xxxsl-git: staged deletions = karlach-glb + katarin-std-glb pieces and in-game-assets/sources/tekken7-teardown + wwe2k trees (those sources exist on origin/main: tekken7-teardown 77 files, wwe2k 24 files under in-game-assets/sources). 4 staged mods (roster.json, aelia_blender.py, docs/STANDARDS_AND_DECISIONS.md, model-inventory/katarin.md) need the same diff-vs-main review as xxxsl-git. No commits ahead. |
| **xxxsl-git-fixland** | small | 77456f4 | 0/0 vs stale ref | **6,903 unstaged deletions, nothing else** | Same partial-checkout artifact as fix2, no staged adds, no commits. **Zero unique content.** Delete freely. |

### 1.1 xxxsl-git (main clone) uncommitted work in detail — 788 changes

- **28 staged modifications** (registries/roster/data): ACQUISITION_INVENTORY.md, ATTIRE_BUILD_REPORT.md, BINARY_PUSH_LEDGER.md, DOWNLOAD_MANIFEST.md, MASTER_REGISTRY.md, MASTER_SOURCE_MAP.md, STUB_AUDIT.md, TEAMS_FULL_ROSTERS.md, roster.json, roster.csv, wardrobe/wardrobe_catalog.json, docs/STANDARDS_AND_DECISIONS.md, docs/TOP_STANDARDS.md, model-inventory/{katarin,marisa,shadowheart,tsukushi}.md, models_source_library/SOURCE_LIBRARY.md + manifests/{baker,tsukushi}.json, builds roster/stat data (league_core roster.json ×2, siren_league_game roster.csv/json, stat_lines.json, attires/index.json, character_packages.json), modules/fighter3d/tools/aelia_blender.py.
  - Spot-check: staged versions of ACQUISITION_INVENTORY.md, MASTER_REGISTRY.md, roster.json, docs/STANDARDS_AND_DECISIONS.md **do NOT byte-match origin/main** (different SHA-256). They are an alternate/older landing state from before the 22 newer commits. **Do not commit as-is; do not delete until each file is diffed against origin/main and any unique lines merged.**
- **528 staged deletions**: 314 under binaries-pieces/, 200 under in-game-assets/, 13 under builds/, plus INGAME_FIX_PASS_REPORT.md and SIGNING_WIRING_REPORT.md. Evidence these are the local half of a move already completed on main: e.g. `binaries-pieces/bayonetta-glb/*` (deleted here) exists on origin/main at `binaries-pieces/binaries-pieces/bayonetta-glb/*` (19 files; the nested double-path layout). **Do not commit these deletions.** After per-path verification against the nested layout on main, this clone's index/worktree can be reset to origin/main.
- **232 untracked**: 225 under builds/siren_league_game/modules/, 6 under builds/siren_league_game/league/data/, 1 .godot/uid_cache.bin. Sampled: **all are Godot-generated `*.translation` files** (roster.*.translation, openfairway fs_SoT.*.translation) plus the uid cache. Generated artifacts, not source. Safe to delete / gitignore after landing; ~0 unique value.
- xxxsl-git worktree itself holds large tracked binaries (refetch/: cape_jones_rigged.blend 95M, STICKUP_HQ.glb 83M, DynamicBone zip 99M…) — those are on main (refetch = 771 files on main), so the 31G is mostly .git object store + checked-out binaries of content already in the repo. A fresh blobless clone + sparse checkout would shrink the keeper clone substantially, but that is an optimisation, not a landing blocker.

### 1.2 Repos with uncommitted/unpushed work — count

- **Unpushed commits: 2 clones** — xxxsl-git-sys (1 commit, REAL, must land) and xxxsl-git-b2 (4 commits, substance already on main, verify-then-delete).
- **Uncommitted changes: 4 clones** — xxxsl-git (788), xxxsl-git-fix2 (6,918, mostly phantom), xxxsl-git-land (145), xxxsl-git-fixland (6,903, all phantom).
- **Clean + fully contained: 1 clone** — xxxsl-git-fast.

## 2. Non-repo folders — classification

Classes: (a) already on origin/main · (b) should go to XXXSL repo · (c) Wish x Note, paused, inventory only · (d) duplicate/cache, delete after landing verification · (e) unknown/needs user call.

### xxxsl-recovery — 16G, 8,176 files
- `cmu-batch2/` 4,873 files + `cmu-full/` 2,555 files (incl. mirror.zip, src/) + `cmu-batch1/` 364 files — **(a)** CMU library is on origin/main: animations/cmu-batch2 = 2,434 clips + animations/animations/cmu-batch2 = 678 (the nested duplicate landing) + per-girl-bake; canonical board says 2,542/2,548 = 99.8% complete, 6 failed clips named in b2 commit (01_05, 79_77, 89_05, 104_01, 104_18, 138_54). After a manifest/hash check of local clips vs main, the CMU working dirs are **(d)** — the single biggest recovery target inside this folder.
- `sources/` 147 .glb — **(a/d)** recovered sources; repo holds in-game-assets/sources = 401 files on main (incl. intake-2026-12-06 = 134, tekken7-teardown 77, wwe2k 24). Verify per-file hashes vs RECOVERY_LEDGER, then (d).
- `intake-2026-12-06/` 180 files — **(a)** intake is on main (in-game-assets/intake-2026-12-06, 134 files + previews in binaries-chunks). Verify, then (d).
- `per-girl-bake/` 32, `pilot/` 21, `morph-layer/` 2, kaykit_split.py, RECOVERY_LEDGER.md — **(a/b)** scripts/reports: per-girl bake scripts are on main (animations/per-girl-bake/); RECOVERY_LEDGER is a repo doc. Small; land anything missing, then (d).

### xxxsl-acquisition — 14G, 1,841 files, 27 girl/component folders
Folders: arzu, caldreth, components, eirie, elastigirl-definitive, female-draenei, frieren, gymbo-fantasy-fbb, gymbo-female-bodybuilder, helen-parr, katarin, laura, lilith, lilith-rework, marisa, master-raven-shinteo, meena, mei, menat, midna, nanami, shadowheart, she-hulk, thicc-spooky, tsukushi, urbosa-shinteo, yennefer (+ work/).
- **(a)** Evidence of landing: origin/main binaries-pieces/binaries-pieces/ holds **54 piece sets** including arzu, caldreth, eirie, elastigirl-definitive, female-draenei, frieren, gymbo×2, katarin(+std), laura, lilith(+textures), marisa(+textures), master-raven-shinteo, meena, mei, menat, midna, nanami, shadowheart(+textures), thicc-spooky, tsukushi, urbosa-shinteo, yennefer(+textures) — i.e. most acquisition girls already have piece sets on main.
- **(b)** Not seen in the on-main piece list: **helen-parr, she-hulk, lilith-rework, components/, work/**. Largest unlanded files on the machine live here: she-hulk/shehulk.blend **1.97G**, lilith-rework Lilith futa.blend **1.44G** + Lilith.blend **1.42G** + toe-claws/Lilith.blend **1.08G**, tsukushi_v1a.blend 722M (tsukushi pieces ARE on main; the raw .blend may still need the chunks route). These go via the repo's pieces/chunks route (>25MB split, per binaries-pieces/source_chunks precedent).
- Raw extracted packages for already-pieced girls are **(d)** after hash verification against the landed pieces (keep the raw .blend/.zip only where the repo precedent keeps sources — models_source_library on main = 202 files; check per girl).

### xxxsl-game — 19G, 5,767 files
- `siren_league_game/` 5,142 files — the local Godot project. On main, builds/siren_league_game = **2,327 files**. Local has ~2,800 more files than main's copy: largely .godot import cache + .import/.translation generated files, BUT the sys lane's unpushed commit (d5457a5) also touches this tree, so the local project and the sys clone must be reconciled together. Source (.gd/.tscn/data json) = **(b)** land via the sys commit + a final source-only sync; .godot cache, logs (import.log, main_scene_run.log, showcase_run.log, test_*.log) = **(d)**.
- `exports/` 11 files — raw GLB exports (lucia_hobossy, lucia_sk1p, mandy, valentina, vicki + logs + 1 .bak). The fixed girls' GLBs are landing via pieces (katarin-std-glb etc. on main); these raw exports are **(d)** after piece verification, except keep export logs with the fix-pass report if not already in repo.
- `defect-study/` 465 files, `attire-build/` 127, `before/` 5, `stats-build/` 4, `showcase/` 3, reports (GAME_BRINGUP/ROUTE_BATTLE_COMPLETION/STATS_BUILD .md) — reports are repo docs **(a/b)** (check root list; STATS/ROUTE reports were landed in the worklist push); defect-study renders are evidence files — **(e)** keep-or-land call, small.

### xxxsl-wiring — 13G, 1,591 files (NOT just docs)
- Root: 58 .md reports. **37 of 58 are at repo root on origin/main (a). 21 are NOT on main (b)**: ALT_VERSION_HUNT, ANATOMY_SWAP_REPORT, BARE_CHECK_OPEN_CANDIDATES, COMPONENT_SYSTEM_REPORT, EIRIE_FREE_CHECK, EIRIE_TEARDOWN, FE_CHRISTABELLA, FULL_AUDIT_2026-12-07, GAP_FILL_REPORT, HEAVY_HUNT, INGAME_D0_REPORT, KITS_LOGOS_REPORT, MODEL_INVENTORY_REPORT, ROSTER_DATA_REPORT, SPECTRUM_HUNT, SYSTEMS_MODES_GAPFILL_REPORT, TOOLCHAIN_AUDIT, TOP_STANDARDS_RESEARCH, VISUAL_SWEEP, VISUAL_TRAWL, WORKLIST_EXECUTION_REPORT. All small text — land them all in one docs push (incl. AGENT_COMMS.md + HANDOFF_INDEX.md updates).
- The 13G bulk is working data: `signing-staging/` 1,105 files (incl. textures_1R4yQEv.zip 736M — duplicate of the browser_downloads copy, shadowheart export_copy.blend 535M + export_copy2.blend 535M + a .godot-imported .scn 647M), `fix-pass/` 158 files (work_shadowheart.blend 535M, work_mandy.blend 467M + .blend1 467M, mandy_std.glb 305M), `audit-scratch/` 225 files. Classification: fixed GLBs land via pieces **(b)** (katarin-std pattern); intermediate .blend work copies + .godot cache + duplicate texture zip = **(d)** after the fixed GLBs are verified on main. Note from memory: clean in-engine count is only Frieren/Lucia-Sk1p/Katarin so far — shadowheart/mandy fix-pass outputs must be verified landed before their work files are deleted.

### browser_downloads — 8.5G, 19 sessions (8 `sess-*`, 11 `node-session-*`)
Raw download staging only; everything of value should already be extracted into xxxsl-acquisition / landed. Confirmed duplicate downloads across sessions (same file, same byte size, different sessions): eirie_kimotahla zip 51,443,640 B ×2 (sess-2930997473 + sess-875491158), elenastreet-fighter.zip 13,705,297 B ×2, vida.zip 7,544,908 B ×2, noctheria zip 50,114,157 B ×2, jeanette-voerman.zip 42,091,342 B ×2, arzu zip 64,355,616 B ×2 (also in wiring signing-staging as textures zip 735,609,787 B ×2 across downloads + wiring). Big singles: tsukushi_v1a.blend 722M (also in acquisition), shadowheart_textures 476M, shehulk.7z 693M, Lilith.rar 687M, PowerGirl.blend 418M, yennefer textures zips 794M + 736M.
Classification: **(d)** almost entirely — after a per-file check that each download's content exists in acquisition or on main. Nothing here is a repo; nothing should be pushed from here directly.

### xxxsl-pieces — 3.9G, 33 files, 16 entries
caldreth, frieren, katarin, laura, lilith(+textures), lucia-sk1p, marisa(+textures), mei, menat, midna, roku-cabot-v2, valentina, yennefer(+textures). This is the staging form of exactly what lives on main under binaries-pieces/ (54 sets). **(a/d)**: verify each set's manifest/hash against main, then delete the staging copies. roku-cabot-v2 + valentina + lucia-sk1p sets must be checked individually — intake pieces were reported landed (commit b5c46af), so expected (a).

### xxxsl-binpush (214M, 195 files) + xxxsl-binaries-stage1 (203 files)
- stage1 binaries-chunks: 11 sets (onyx-face-corset, onyx-front-base/street, pilot-female-walkloop, preview-* ×7) — **(a)** identical names on origin/main under binaries-chunks/. Delete after spot-hash check.
- binpush binaries-chunks: 37 sets named recovery-* (sports gear, bannon bodies, ashlane parts…). Only **5 recovery-* dirs are on origin/main** under binaries-chunks/ → **(b)** the remaining ~32 sets still need landing (they are already in chunk form, under the per-file limit — cheapest landing on the board), then (d).
- binpush/work/ — scratch, **(d/e)** check for unique scripts before deleting.

### tools — 5.1G
Blender 4.2.9 + 5.0.1 + 5.3.1 extracted **plus three tarballs** (blender.tar.xz, blender5.tar.xz, blender-5.3.1.tar.xz), Godot, 7zip. Not repo content **(d, partial)**: delete the tarballs and superseded Blender versions once the pipeline's standard version is confirmed (retarget driver used Blender 4.2.9; keep that + newest). Est. ~2–3G recoverable. **(e)** which Blender is canonical is a pipeline call, not a user call.

### lilith-tex — 470M, 68 files
Lilith textures. lilith-textures piece set is on main; these raw textures are **(a/d)** after hash check. lilith-rework (in acquisition) is the related unlanded work — do not delete lilith-tex until the rework lands or is rejected.

### xxxsl-review — 100M, 258 files
Docs + signing pictures (SIGNING_PICTURES pack, signings2/). Mostly text/images that belong in repo reports **(b, small)**; the DECISIONS.md record is the signing ledger. Land the docs, keep pictures that are already in repo, then (d). Small either way.

### ~/master-raven — 264M (home root, outside workspace)
Tekken 7 Master Raven model folder. XXXSL source material; master-raven-glb + master-raven-shinteo are on main, but this raw folder should be checked against acquisition/master-raven-shinteo and either landed via chunks **(b)** or confirmed duplicate **(d)**. It should not stay loose in the home root.

## 3. Other workspace areas

- **(c) Wish x Note — PAUSED, inventory only, do not touch:** imagine_media 95M / 99 files (generic + zodiac carve videos), goals/personalized-monogram-video-page/ (tracker + drafts). No git repo exists for it. Classification (e) for later: when the user unpauses, it needs its own repo or a decision to keep it local; no action now.
- goals/xxxsl-women-s-sports-league-game/ — goal workspace; its files/ docs should mirror into the XXXSL repo per the nothing-held-hostage rule **(b, small)**.
- agents/, proactivity/, feed/, scheduler/, system/, voices/, spaces/, your_files/, user/, custom-skills/, custom-connectors/ — Muse runtime/user areas, not project repos; out of scope for the XXXSL offload except your_files/proactive_messages (records, keep).
- research_notes/, onboarding_tour/, self_improvement/, memory/ (workspace copy) — small, keep local.

## 4. Ranked landing + cleanup plan (estimated recoverable)

| # | Step | Lands / verifies | Est. recoverable |
|---|---|---|---|
| 1 | **Land sys commit d5457a5** (cherry-pick onto current origin/main, resolve vs the 22 newer commits; proofs in commit msg) + land SYSTEMS_MODES_GAPFILL_REPORT.md from wiring | The only unpushed code commit on the machine | then delete xxxsl-git-sys: **~9.6G** |
| 2 | **Verify b2's 4 commits fully contained on main** (file-list + report diff; CMU 2,434 clips + reports already confirmed) | CMU batch-2 closure proof | then delete xxxsl-git-b2: **~12G** |
| 3 | **Delete the two zero-unique clones** xxxsl-git-fast (2.1G) + xxxsl-git-fixland (small) — clean/contained, no verification beyond this inventory | — | **~2.1G+** |
| 4 | **Land the 21 wiring-only reports + fix2's GAP_FILL_REPORT** in one docs push; diff xxxsl-git + xxxsl-git-land staged mods (28 + 4 files) against origin/main and merge any unique lines; verify staged deletions against the nested binaries-pieces layout on main; then reset xxxsl-git to origin/main and delete fix2 + land clones | All loose reports on main; main clone clean | **~1.9G+** (fix2) + land/fixland small; xxxsl-git stays as the one keeper clone |
| 5 | **browser_downloads sweep**: per-file verify each download exists in acquisition or on main (hash where manifests exist), delete all 19 sessions incl. confirmed duplicate sets | Download layer closed | **up to ~8.5G** |
| 6 | **Recovery CMU + sources verification**: manifest/hash-check cmu-batch2/cmu-full/cmu-batch1 and sources/ (147 glb) against origin/main, then delete working dirs | CMU + recovery closed | **bulk of 16G (est. 12–15G)** |
| 7 | **Land unlanded acquisition girls** (she-hulk 1.97G blend, lilith-rework ~3.9G of blends, helen-parr, components) via pieces/chunks route; verify pieced girls' raw packages against landed piece hashes | Roster source completeness | then delete acquisition raws: **est. 8–12G of 14G** |
| 8 | **Wiring working-data cleanup**: land/verify shadowheart + mandy fixed GLBs via pieces, then delete signing-staging + fix-pass intermediates (.blend copies, .godot cache, duplicate 736M texture zip) | Fix-pass closed | **est. 10–12G of 13G** |
| 9 | **Game project sync**: land any source-only files in xxxsl-game/siren_league_game not on main (after step 1 reconciliation), then delete .godot caches, logs, exports/ raw GLBs (after piece verification) | Godot project on main | **est. 8–14G of 19G** |
| 10 | **Pieces/binpush/stage1 staging cleanup**: verify xxxsl-pieces (3.9G) manifests vs main and delete; land binpush's ~32 unlanded recovery-* chunk sets (already chunk-sized), then delete both staging dirs; lilith-tex hash-check vs lilith-textures on main | Staging layer closed | **~4.1G+** |
| 11 | **Tools trim**: remove Blender tarballs + superseded versions, keep pipeline-standard Blender + Godot | — | **~2–3G** |
| 12 | **~/master-raven (264M)**: land via chunks or confirm duplicate of acquisition/master-raven-shinteo, remove from home root | Home root clean | **~0.26G** |

**Total estimated recoverable: ~65–85G of the 99G used** — i.e. disk could drop to roughly 15–35G used, keeping one keeper clone (xxxsl-git, itself shrinkable later), tools, and runtime. Every figure above is gated on its verification step; nothing in steps 5–10 should be deleted on this inventory alone.

## 5. Blockers / risks / needs-a-call

1. **Do NOT commit xxxsl-git or xxxsl-git-land as-is.** Their staged deletions (528 + 141) would delete live piece sets and Tekken/WWE source trees from the repo if pushed. They are staging artifacts of moves already landed on main — reset, don't commit.
2. **Blobless-clone trap (known, paid for before):** diffs/status on these clones fetch blobs on demand and hang (a `git diff --cached --stat` on xxxsl-git ran >90s and had to be killed in this pass). Landing work should use the plumbing route (hash-object + mktree + commit-tree) per AGENT_COMMS, and per-file hash checks instead of full diffs where possible.
3. **sys commit cherry-pick conflicts are likely**: d5457a5 is 45 commits behind and touches team_battle.gd heavily (+380 lines) while main moved on (22+ newer commits incl. CMU landing). Needs a careful merge, not a blind cherry-pick. This is the #1 landing risk.
4. **Nested duplicate layouts on main** (binaries-pieces/binaries-pieces/, animations/animations/cmu-batch2 with 678 files alongside animations/cmu-batch2 with 2,434) mean "is it on main?" checks must test BOTH layouts, or things will be wrongly re-landed or wrongly deleted. A repo-side dedup is a separate job.
5. **ND-licence material** (Roku sets, Menat, Master Raven old port, Tekken/WWE teardown sources) is already in the private repo by the user's standing instruction; landing more of it (master-raven folder, wwe2k sources) follows the same private-repo pattern — flagged here only so the cleanup doesn't mistake it for deletable junk.
6. **Wish x Note has no repo (e)**: when unpaused, the user needs to pick its home (own private repo vs local-only). No action while paused.
7. **(e) defect-study renders in xxxsl-game** (465 files): evidence vs junk is a judgement call for the fix-pass lane owner; small either way.
8. Sketchfab-parked downloads and the Eirie watch are unaffected by this cleanup; no download in browser_downloads should be deleted until the acquisition cross-check in step 5 names it — some session files (e.g. sess-3590570284 free gets: Arzu/Nanami/Meena/Gymbo) are the only local copy until their landing is hash-verified.
