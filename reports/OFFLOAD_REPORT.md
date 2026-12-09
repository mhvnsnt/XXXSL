# XXXSL Full Disk Offload + Cleanup — Report

Ordered by the user 2026-12-09 ~02:33 CST: "Get everything into the repos and offload disc and clean up level disc and get everything into the appropriate repos."
Lane: offload subagent (side chat), 2026-12-09. Repo: private mhvnsnt/XXXSL, branch main. All landings via the proven plumbing route (hash-object + mktree --missing + commit-tree + push), clean fast-forwards, no force-push. Binaries landed as 20 MiB pieces + manifest.json (SHA-256) under `binaries-pieces/binaries-pieces/<slug>/`, the established convention on main. Wish x Note material was inventory only, never moved or deleted.

## Disk

- BEFORE: workspace 133G; volume /home/hatch 150G total, 99G used, 52G avail.
- AFTER: workspace 65G; volume 54G used, 96G avail (final measurement Dec 9, ~12:30 CST, after the last deletion wave; other lanes kept writing all day, so the volume delta is not the whole story — see the deletion log. The lowest point reached during the lane was 44G used / 106G avail).
- Deletion log: 466 DELETED entries, 106,489,234,763 bytes logged (the log is the audit trail; it counts every deleted file/tree, including staging sets created during the lane itself, so it is larger than the net disk delta).
- Streaming-reassembly PASS lines in `offload_verify_log.txt`: 121 (every slug landed by this lane that had a local file to check against, plus pre-existing slugs re-verified).

## Standing rules applied

- Nothing deleted until its content was verified on origin/main. For binaries-pieces slugs: streaming reassembly — every remote piece fetched, each piece SHA-256 checked against the landed manifest, the concatenated stream SHA-256 checked against the manifest and the local file. For files stored whole in the repo: git blob SHA-1 equality. For archive extractions: container hash matched to the manifest.
- Verifier transport lessons (Dec 9): the git-blobs API route intermittently returns oversized payloads (e.g. a 20 MiB piece arriving as 28–40 MB) and the contents API intermittently fails on large raw blobs; both produce false FAILs, never false PASSes. Two slugs that FAILed on that route were proven byte-correct by direct re-fetch (female-draenei pieces 001/003/009 fetched and hash-matched individually), and a raw-url verifier (`offload_verify_rawurl.py`, fetch via each piece's raw.githubusercontent.com download_url) was built and used for the final female-draenei PASS and the batch-12 verifies. `gh api` also refuses binary output containing terminal escape sequences unless `--allow-escape-sequences` is passed.
- Abandoned pushes, do NOT retry: batch-3a monolith `3fe419f` (hung 3x), batch-4 monolith `4bbc87e` (RPC curl 92, 2x), batch-6c first attempt `25e4e6b` (GH001 >100 MB file), batch-7d first attempt `a622c4e` (GH001). Working ceiling ~600 MB per push.
- Keeper clone: `~/workspace/xxxsl-git` only. Its index was reset to origin/main (mixed reset) at lane end to clear the stale staged deletions/mods; working-tree differences vs the index remain visible as unstaged, which is the safe state. The clone's `.git` object store holds ~25 GB of piece blobs (cache of what is on main); a fresh blobless re-clone would shrink it, ranked as a follow-up.
- The xxxsl-git / xxxsl-git-land staged-mod reconciliation (inventory plan step): completed before this lane's batches — all 28 + 4 staged mods were older states main later corrected; nothing unique was merged, nothing was clobbered.
- xxxsl-git-sys commit d5457a5 "systems gap-fill": content is ON MAIN (21/22 files blob-identical, the 22nd superseded by main's newer version). No cherry-pick was needed.

## Landed on origin/main by this lane (commit refs)

- `384e703` AGENT_COMMS lane-start.
- `9241e62` batch 1: 23 Sketchfab re-pull originals (nocturna, goblin-girl-shortstack, elena, vida, monstergirl, succubus-unal, succubus-boss, sheeva-mk9, urbosa-retail, noctheria, sheva-alomar, morwenna, serana, jeanette-voerman, shalltear-bloodfallen, vampire-remade, ninja-vampire-girl, velixia, spectral-goth-punk, duskrella, scarlet-witch, ice-witch) + TDA Onryou Luka (processed from sess-2733032449). All 23 PASSed streaming reassembly.
- `6b665fe` batch 2: she-hulk, lilith-rework, lilith-rework-toe-claws, power-girl, assumi, assumi-rig-tools, liara-tsioni, helen-parr + v15/v14/v13/v12/v11/v10 + helen-rar.
- `f54f6c3` + `24c99aa` power-girl repair: batch 2 had landed power-girl from a truncated download with no manifest; the correct manifest (PowerGirl.blend 417,957,793 B, sha256 97bf3048...) was landed and piece-019 replaced (its first 6,209,536 bytes hash-match the old remote piece, confirming the truncation). Power-girl then PASSed.
- `c1c7f2c` + `380a3f0` batch 3a (split re-land): cmu-bvh-mirror complete (mirror.zip 1,157,149,223 B, sha b5f823b6..., 56 pieces).
- `8d6a8ba` batch 3b-i: slim-mandy (slim_mandy.blend, 595,133,809 B — a derived intake variant, NOT inside mandy.rar).
- `d52a8dd` batch 3b-ii: valentina-textures, lucia-sk1p-textures, katarin-components-pilot, lilith-rework-d0-blend, ual-jponzo, browser-session-images (tar of 50 loose preview/candidate images + 1 webm).
- `0d7e5ee` batch 4a: AGENT_COMMS progress entry + 19 wiring docs to `reports/` (incl. SCREENSHOT_PICKS_REPORT) + KayKit 17 GLBs + pilot scripts + clip_table.md + binpush work scripts + acquisition work/ (24 files).
- `22f5453` batch 4b: xxxsl-review tree (100 files) to `review/`. `cc88d27` batch 4c: signings2 (158 files) to `review/signings2/`. `13b2231` batch 4d: signing-staging per-girl records (171 files) to `review/signing-staging/`.
- `2721ec4` / `e930499` / `e2a516c` batch 5a–c: signing working-blend snapshots (shadowheart export/export2, laura export/work/work1).
- `79f2ec5` batch 6a: last 6 recovery sources GLBs (recovery sources now 147/147 on main) + CMU batch1/batch2 driver scripts/logs/indexes.
- `c0d068e` batch 6b: Godot project sync, 1,321 files ≤20 MB at `builds/siren_league_game/`.
- `82c40d0` / `f27bf98` / `8a2ad95` batch 6c-w1–3: 34 project big files ≤100 MB landed whole at project paths.
- `5b356c4` / `87d414d` / `59dd6fe` / `9d8e3cd` / `72dd92e` batch 6d-1–5: the 11 project files >100 MB as pieces slugs (project-mandy-glb, project-valentina-glb, project-vicki-glb, project-katarin-baked-glb, project-lucia-hobossy-glb, project-shadowheart-glb, project-menat-glb, project-katarin-cmu-0202/0203/0901). project-katarin-glb was staged but never landed under that name: its content (sha 9a0a3e67...) is byte-identical to the katarin-std-glb slug, which PASSed in chain5.
- `43ada8b` batch 7a: fix-pass scripts/cfgs/LANDING_SESSION3.md + impproj files to `reports/fix-pass/`. `695e92d` batch 7b: fix-work-shadowheart. `4ef767b` batch 7c: fix-work-laura, laura-fixed, laura-fixed2, marisa, midna, fix-shadowheart-notex-glb. `ae4643a` batch 7d: per-girl-bake run records to `animations/per-girl-bake/` + per-girl-bake-katarin-roundtrip-glb slug.
- `44f6f2d` batch 8a: defect-mandy-glb-broken + defect-fix-valentina-glb. `80c0b66` batch 8b: xxxsl-game root reports + export_model.py/check_glb.py + defect-study records (392 files). `ff4eb53` batch 8c: full battle-fix tree (56 files, 520 MB).
- `1ec43b5` batch 9: menat-components-pilot + backup + toolchain-audit scratch records.
- `8ad9a83` batch 10a: valentina-unpacked. `15ea3e7` batch 10b: roku-cabot-v2-unpacked. `4834e72` / `b1f05ec` / `e1a2628` batch 10c-1–3: roku-gifdoozer-unpacked (60 pieces).
- `6f5e337` batch 11: DAZ IM00042071 Genesis 8 Starter Essentials family (6 zips, snapshot of the DAZ lane's Dec 9 downloads).
- `38ebe5b` / `c19ef8f` / `2c0b224` batch 11b-1–3: signing-check-projects tar (check2 + godotcheck scratch Godot load-check projects).
- `b52e164` batch 11c: lilith-rework-records tar + DAZ IM00042071-03 mimic zip.
- `b990093` batch 11d: wiring small working dirs (work/ morph-basis npz + scripts, roster-push, div-sections, fetch-queues) + offload-inventory-2026-12-09.md + 3 acquisition records (pilot_before_snapshot.json, helen-parr PROVENANCE.md, thicc-spooky anatomy-proof png).
- `0ad3ca3` batch 11e: intake-2026-12-06 records (per-girl JSONs, preview PNGs, download logs, inspect/render scripts, INTAKE_INSPECTION, roku gif).
- `65e7ef3` batch 12b: Blend.rar + nv_toufa.obj + children_kit.obj + KayKit Platformer Pack (snapshot landings of the Dec 9 downloads).
- Batch 12a note: the parallel fighter3d/free-gets lane landed UAL2_Standard.glb, anemi, bimbo-lips, mukta, zhi, knee-pads-neofigurelab, ronaldo-siu-mocap-arazcreates and sport-cycling-helmet-neofigurelab in commit `11dc30a` while this lane was staging identical copies. Manifest SHA-256 equality was checked for all eight (local file sha == remote manifest sha), so this lane deleted its duplicate staging sets instead of re-landing. UAL2_Standard.glb is on main at `binaries-pieces/binaries-pieces/ual2-standard-glb/` (sha256 8cee20ab..., 8,091,444 B, 43 anims per the landing commit).

## Per-area state

- browser_downloads: 8.5G at lane start → 541M. Everything landed and verified is deleted. Remaining: DAZ lane zips (landed as snapshots in batch 11, local copies left deliberately for the active DAZ lane), the RenderHub free-gets zips from sess-593410722 (landed in batch 12 / by the parallel lane; locals left for the acquiring lanes), and empty session dirs.
- xxxsl-recovery: intake-2026-12-06 originals all landed + verified + deleted (mandy.rar, vicki.rar, valentina.blend, lucia-hobossy.rar, lucia-sk1p.blend, roku blends, texture zips, unpacked blends); sources/ 147/147 on main; cmu-batch2 tree deleted (2,428/2,428 GLBs on main); cmu-batch1 tree deleted (114/114 GLBs blob-matched + work records landed batch 10d); cmu-full deleted (mirror.zip PASS). Remaining: intake remainder (preview/json/log small files — landed batch 11e, local copies still present at report time; gif-study records are on main), and `pilot/` (8.7M — PRESERVED per the fighter3d guard: it holds ual_standard_gltf material; its contents are the UAL standard layer the project stubs stand in for).
- xxxsl-acquisition: every girl folder landed + verified + deleted except empty shells. Eirie: all three zip copies + the extraction folder deleted after the eirie slug PASSed (user's Dec 9 order superseded the keep-a-local-copy instruction). New Dec 9 arrivals (anemi, mukta, bimbo-lips, zhi, ual2) landed as snapshots in batch 11/12; their local copies were left in place for the acquiring lanes. `ual2/` holds the fetched UAL2_Standard.glb (7.8M) plus fetch records; cookies.txt in that folder was NOT landed (session material).
- xxxsl-pieces: 0 bytes of files remain (all staged piece sets verified + deleted).
- xxxsl-review: local tree deleted (258 files, 0 blob-SHAs missing vs origin/main).
- xxxsl-wiring: all offload_stage3/5/6/7/8/9/10/11/12 staging deleted; signing-staging worked blends + texture trees + record folders deleted after their slugs/records PASSed; fix-pass/ is ACTIVE (work/ files left in place; only staging snapshots were taken). The wiring .md reports are landed in the repo; local copies remain as the wiring lane's working docs. This lane's own tooling (offload_*.py, logs, chains) is landed with the report in the final batch (see below).
- xxxsl-game (local Godot project): project sources fully landed (batches 6b/6c/6d); the project itself stays as the active game workspace. defect-study/ (6.0G) stays as the active fix workspace; battle-fix/ records are on main (batch 8c). .godot caches deleted (regenerable).
- Clones: xxxsl-git-fast, xxxsl-git-fixland, xxxsl-git-sys, xxxsl-git-b2, xxxsl-git-land, xxxsl-git-fix2 all deleted (logged, contents proven on main first). Keeper: xxxsl-git only.
- Tools: 3 Blender tarballs + Blender 5.0.1 tree deleted (~3G). Kept: Blender 4.2.9, Blender 5.3.1, Godot, 7zip.
- Workspace root strays: offload-inventory-2026-12-09.md landed (batch 11d). No other XXXSL material found outside the areas above.

## Could NOT be landed (exact reasons)

- Fighter3d scene/binary layer (title, fight and character-select scenes, animation resource beyond the UAL 2 standard character): NOT on this machine as files. This is a fetch job, not a conclusion: the sources are the user's game disk (a copy run) and the itch.io UAL 2 $0 claim. What HAS landed: the real UAL2_Standard.glb (batch 12a, commit 11dc30a, by the parallel lane) and the local `xxxsl-recovery/pilot/` UAL material, preserved. The route decision is with the user in the main chat. Nothing fighter3d was deleted in this lane.
- DAZ Genesis 8 base file (Genesis8Female.dsf): still not on this machine; Eirie/Arzu/Nanami/Meena/Gymbo D0 renders stay blocked on the DAZ Starter Essentials install (the IM00042071 packages landed in batch 11 are the installer packages, not an installed base). Next step: the DAZ lane installs them.
- Mandy brow re-export + Lucia-hobossy + Vicki fix-queue items: still owed by the fix lane; their source files are landed, working copies left in place.
- Lilith Vana3D vs REWORK swap, medic legs-32% ruling, team assignments, FiveM scoring ruling + Cfx key, paid-item decisions (Cookie $5.94, Lilly $8.00, Eirene $9.60, Miamy $12, OrPixels CL $4.90): still the user's calls; nothing here blocks the offload.
- Log corrections: two deletion-log rows were written with mistyped anchor SHAs during fast tree deletes (offload_stage8 and signing-staging/shadowheart). Both were corrected in the log with the true SHAs fetched from the remote manifests; the deletions themselves were legitimate (both slugs PASSed reassembly before deletion).

## Ranked next steps

1. Fighter3d fetch: run the chosen route (itch.io UAL 2 $0 claim first, recommended, vs game-disk copy run) and land the scene/binary layer; the UAL2_Standard.glb landing proves the pipeline works.
2. DAZ install: install the landed IM00042071 Starter Essentials packages and unblock the Eirie/Arzu/Nanami/Meena/Gymbo D0 renders.
3. Fix queue: Mandy brow re-export, Lucia-hobossy, Vicki — then re-verify and land the new exports.
4. Shrink the keeper clone: fresh blobless re-clone of mhvnsnt/XXXSL to drop the ~25 GB local object cache (everything in it is on origin/main).
5. Re-pull the 19 Dec-8 Sketchfab files only if the repo copies are ever needed locally again — they are all on main (batch 1, commit 9241e62, all 23 PASSed); the 10:48 re-pull run found empty session dirs because the files were already landed and cleaned, not because they were lost.
6. Verify the 8 parallel-lane slugs (ual2-standard-glb, anemi, bimbo-lips, mukta, zhi, knee-pads-neofigurelab, ronaldo-siu-mocap-arazcreates, sport-cycling-helmet-neofigurelab) with a full streaming reassembly when API conditions are quiet; manifest SHA-256 equality with the local files is already established for all eight.
7. Recount done at lane end (tip 0d0389a, folded in per the high-row closeout lane's flag): 154 entries under `binaries-pieces/binaries-pieces/`, 152 of them with manifest.json. The inventory's per-section COUNTS table should be refreshed from these numbers.
