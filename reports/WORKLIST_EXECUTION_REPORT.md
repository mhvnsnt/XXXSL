# XXXSL MASTER WORKLIST EXECUTION — items 1–3 (2026-12-07)

Source list: FULL_AUDIT_2026-12-07.md master worklist. All three items were CODE-tagged. All work pushed to **main** of mhvnsnt/XXXSL via plain git from `~/workspace/xxxsl-git` (clean fast-forwards only, no force-push). Final HEAD: `fbd6764`.

---

## ITEM 1 — Local project landed in the repo ✅

**Commits (on main):**
| Commit | Contents |
|---|---|
| `5a4afe8` | Stats build: `league/stats/` (league_stats.gd, gen_stat_lines.py, match_001_lines.json), `league/data/stat_lines.json` (103 girls), `team_ratings.json`, extended `stats.json`, STAT_LINES_GENERATED.md, `league/systems/growth.gd`, updated `league_data.gd`, stats_build_test + stats_card_capture scenes/scripts |
| `84ef88c` | Locker: `league/locker/locker.tscn` (new), updated `locker.gd`, locker_capture.tscn, 3 locker proof screenshots |
| `da33713` | Route Battle completion: `team_battle.gd` (Lucia battle wiring), `team_match.gd`, series_gate_test, menu_playthrough + driver, models_showcase/shoot_showcase, model `.glb.import` records for the 5 fixed girls + their texture import records, **pilot_female_walkloop.glb binary**, playthrough + battle screenshots |
| `3ebfcbd` | Rename-consistency fix (below) |

273 paths changed in the sync. Excluded per instructions: `.godot/` cache, `*.uid` files (the repo's own .gitignore bans them — Lane C rule, regenerated on import), `*.translation` (generated CSV-import products), loose model textures (~749 MB of PNG/JPG in local `models/` — asset-route material; the fixed GLBs embed their textures), and the 5 giant GLBs (pieces route, separately).

**⚠️ Conflict found and handled (not clobbered):** the repo's `league/data/roster.json` + `roster.csv` are NEWER than the local copies — the roster lane's locked renames (Cairo Sphinxes, Beach Queens, Florida Fighters, San Antonio Stars; 72 rows) exist only in the repo versions. Field-level diff proved the ONLY difference between local and repo roster.json is the `team` field. **Repo versions kept**; local roster files were not synced.

**Breakage the combination caused, found and fixed:** the stats lane's `stat_lines.json` (37 girls) and `team_ratings.json` still carried the four OLD team names, so once combined with the renamed roster, the rollup snapshot check failed (live rollups group by roster team). Fix `3ebfcbd` applied the locked rename mapping to both stats files. This also corrects the audit-era record: the renames had NOT in fact reached every data file — they have now.

**Repo-copy test results** (Godot 4.7.2 headless, run from `~/workspace/xxxsl-git/builds/siren_league_game` after `--import`):

| Suite | Repo copy | Local baseline | Verdict |
|---|---|---|---|
| team_battle_test | **33 PASS / 0 FAIL** | 33/0 | identical |
| menu_flow_test | **14 PASS / 0 FAIL** | 14/0 | identical |
| series_gate_test | **13 PASS / 0 FAIL** | 13/0 | identical |
| stats_build_test | **265 PASS / 0 FAIL** | 265/0 | identical (after the rename fix; was 264/1 before it) |

**Model binaries in the repo project** (also recorded in BINARY_PUSH_LEDGER.md):
- IN: `models/pilot_female_walkloop.glb` (1,177,972 B, sha256 `f04d1126…` — matches the stage-1 chunk manifest), `modules/fighter3d/assets/animations/UAL1_Standard.glb` (already in repo).
- STUB-ONLY (`.glb.import` record, no binary) — 20: baker, bayonetta, cammy, esau, hsien_ko, karlach, laura_matsuda, lilith, lucia_hobossy, lucia_sk1p, malevola, mandy, marisa, master_raven, menat, mileena, thrud, tifa, valentina, vicki. The 5 fixed girls' binaries (59–301 MB) remain on the split-pieces route.

## ITEM 2 — CMU 53 ✅

Commit `4b5de1f`. Re-counted first: repo had exactly 61 clips, none of the manifest's 53 was present (no duplicates). All 53 files were SHA-256-verified against the manifest **before** copying (53/53 matched, sizes matched), then pushed by plain git.

- **Repo count: 61 → 114/114** in `animations/cmu-batch1/`.
- Post-push spot-checks (from the pushed tree): `cmu_139_28_walk.glb` `a07e7633…` ✓, `cmu_143_24_kick.glb` `2cc488d5…` ✓, `cmu_91_59_fall.glb` `39717019…` ✓ — all match the manifest.

## ITEM 3 — Missing test scenes created ✅ (one green, one honestly red)

Commit `fbd6764`. Three scenes authored in the project's existing pattern (root node + script; the scripts build/drive everything in code):
- `tests/mascot_fight_test.tscn` and `tests/load_test.tscn` (the two runners the audit ordered), **plus** `league/mascot_fight/mascot_fight.tscn` — the wrapper scene the mascot test drives, which was ALSO missing (only `mascot_fight.gd` existed). The audit didn't know about this third missing scene.

**mascot_fight_test: 20 PASS / 0 FAIL — fully green on its first ever run.** The full loop works end to end: registry (2 mascots, role=mascot, 1000 HP class), seeded brawl rules incl. out-of-range, trigger during a live rep, brawl to a finish (Pumpkin Head beat Bones by reveal), +3 crowd pop, score untouched, frozen rep resumed, match played to a final result (HellHounds 5–2). Mascot fight's verified state is therefore better than the audit's 35%: the system logic + full loop are proven; what remains is real mascot models (ASSET) and screenshot proof under a display.

**load_test: 18 PASS / 14 FAIL — and the identical 18/14 with the identical failure list reproduces in the LOCAL project**, so none of the 14 is caused by the repo move. All are pre-existing substance:
- 1 stale expectation: "LeagueData stat lines" expects 36, data is now **103** by design (the stats build). The test predates the build; the expectation, not the data, is wrong.
- 3 fighter3d scenes (`modules/fighter3d/scenes/title|fight|character_select.tscn`): that whole `scenes/` directory exists in neither tree, and the module's scripts parse-fail on the known missing assets (fight_anims.res, UAL2) — audit system 4, ASSET-tagged.
- 5 scene paths that exist nowhere in either tree: haymaker `scenes/main.tscn` (scripts only), ragdoll_demo `demo.tscn`/`character.tscn` (scripts only), `scenes/golf_stub.tscn` (only GolfStub.cs exists), bounded_buoyancy `demo/demo.tscn` + `demo_waves.tscn` (demo .gd files only, no scenes ever authored).
- laura CharacterData (`laura.tres` unloadable), GameState roster size 0, laura GLB loads, Quaternius UAL shelf GLB loads — the known fighter3d/stub-binary asset gaps (the UAL shelf GLB is import-stub-only in BOTH trees; the pilot walkloop GLB is a different file and is in).

Fixing load_test substance = the audit's fighter3d asset recovery + module-scene authoring + one stale number in the test — follow-up work, not this job (no small/obvious fix among them except the 36→103 expectation, left untouched so the failure stays visible until the stats lane rules on it).

## Contradictions / corrections to the audit

1. The audit said mascot's missing piece was the test `.tscn`; in fact the **wrapper scene `mascot_fight.tscn` was missing too** — three scenes were missing, not two. With them created, mascot runs 20/0, so the audit's mascot downgrade to 35% was measuring the missing scenes, not broken logic.
2. The audit (and the roster lane's commit message) implied the locked renames were fully applied in the data layer; they were not — `stat_lines.json` + `team_ratings.json` still used the old names until fix `3ebfcbd` in this run.
3. Everything else in the audit's items 1–3 checked out as written (file counts, the 61/114 CMU split, the local-only state of stats/Locker/Route Battle).

**Remaining from the master worklist (not this job):** items 4–12 unchanged — CMU scale-up run, GLB optimization, CI workflow, grapple scene, Lucia physics, decals/gear fitting, stub-girl recovery, crowd + season save, basketball/swimming/mode integration.
