# XXXSL completion — stage report 2026-12-12 (PARTIAL)

## Verified state
- Repo: ~/workspace/gta6-sports-league-mod, branch main, local HEAD 255d8b2a2d628654a4110c8a5cf493024e7734f8 (2026-12-06), 294 local commits, origin https://github.com/mhvnsnt/XXXSL.git.
- Remote main SHA NOT verified from here (git ls-remote needs credentials; connector reads are parent/browser lane). Browser agent must read remote main head/tree before uploading — local tracked tree may contain unpushed commits.
- Working tree: 6,177 entries = 5,964 untracked + 191 modified + 22 deleted; untracked+modified 6,155 files / 6.801 GB. Nothing staged.
- Top-level sizes: downloads 36G, .git 24G, source_chunks 15G, builds 14G, renders 9.1G, from_repos 706M, chunk_store_upload 603M.
- Volume 150G, 48G free; write probe OK at inventory time. Per-user quota still the risk.

## Coverage checker (tools/check_repo_coverage.py, run 2026-12-12)
- TOTAL 49,663 files; TRACKED 36,817; CHUNK-STORE 0 (chunk files count as TRACKED); CHUNKED-ORIG 7; KEEP-LIST 6,299; UNCOVERED 6,540; COVERED 43,123/49,663 = 86.83% (file-count, not bytes).
- Uncovered by area: builds 6,110 files/2.648 GB; downloads 143/37.427 GB; renders 265/0.814 GB; from_repos 22/0.005 GB.
- Uncovered split: non-gitignored 2,018 files/2.240 GB (builds/siren_league_game 1,878/2.235 GB; gameplayfootball 87; renders/blender5 53). Gitignored 4,522 files/38.654 GB (downloads originals + gameplayfootball build/run/prefix/project_data outputs + renders scratch/tooling).
- Checker does not honor .gitignore reproducible-output piles; those need KEEP_LIST reasons or checker prefixes for an honest 100%.

## Working-tree upload set
- Keep-prefix entries (.godot cache, chunk_store_upload, from_repos deferrals): 4,045 entries/4.517 GB — KEEP_LIST disposition, not upload, unless boss orders literal 100%.
- Non-keep entries: 2,132 = 1,933 untracked + 187 modified + 12 deleted, 2.284 GB.
- Full-tree browser plan (child audit): 224 untracked commits + 3 modified-overwrite + 1 deletion = ~228 commits at ≤40MB/≤100 files. Excluding .godot: 96 untracked commits; also excluding quarantine: 71; also excluding fullstack_hold: 67.
- Secret-looking filenames: 0 hits (names only; contents not cleared).
- Batch plan files in this folder: xxxsl_upload_batches_20261212.json (65 batches for non-ignored uncovered), xxxsl_uncovered_*.txt, xxxsl_audit_records.json (6,177 records).

## Chunk store
- source_chunks: 1,203 files on disk, 1,203 tracked locally, 0 untracked. 238 manifest sets parsed, 964 pieces, 15.838 GB piece bytes, 0 missing pieces, 0 raw size mismatches. Manifest originals total 15.833 GB; only 7 originals still present on disk.
- Spot byte-verification: smallest (downloads/BATCH1_CONTENTS.md) and largest (downloads/Lady-Dimitrescu_model.blend, 1.762 GB) reassembled streams match manifest SHA-256.
- FULL byte-verification 2026-12-12: 238/238 chunk sets reassembled-stream SHA-256 + size match their manifests, 0 bad.
- Downloads pile still on disk: 336 files/37.623 GB; only 7 files/0.059 GB manifest-covered. Uncovered downloads: 143 files/37.427 GB, 140 >20MB → ~1,947 chunk pieces at 20MB. Chunking must be one file at a time (chunk → browser upload → verify → delete local chunks+original) to survive quota.

## Not done
- 0 files uploaded/committed to GitHub in this run; 0 GB freed; no deletions. Browser-upload portion must be executed by a browser-capable agent on the boss's signed-in GitHub session (generic subagent cannot operate live browser). GitHub sign-in in sibling lanes paused at Mobile 2FA digits 28 at 19:10 UTC — verify fresh; if needed, boss taps approval with digits shown in same message.
- Deletions of local copies: none until repo copies verify byte-for-byte.

## Keep/ignored pile sizes (measured 2026-12-12)
- chunk_store_upload 603M/3 files; builds/siren_league_game/.godot 3.7G/4,039 files (regenerable cache, KEEP_LIST).
- from_repos deferrals: 3d-fighter 486M/1,523; western-heart 156M/41; longtail-football 29M/355; codewalker 28M/740; Infinity-Fighter 416K/36.
- Gitignored reproducible/scratch: renders/gallery_work 776M/211; gameplayfootball project_data 142M/1,896 + run 126M/1,493 + build 93M/577 + prefix 38M/169; renders/all_previews 20K/1 (index only on disk).
- Blender installs in renders/: blender-4.2.9 1.3G/6,051; blender5 1.2G/5,601; blender-win 962M/6,377 (KEEP_LIST tooling; note renders/blender5 has 53 uncovered files in checker because only part is tracked).
- Missing on disk (gitignore entries with no folder): builds/route_battle_3d/work, builds/processing_sweep/work, builds/GAME_DISK/server-linux/alpine, builds/GAME_DISK/server-linux/server-data.
