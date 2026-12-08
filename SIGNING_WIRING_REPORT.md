# SIGNING + FULL WIRING REPORT — proven-bare set (2026-12-08)

Boss order 2026-12-08 09:51: girls cleared as proven-bare are SIGNED, in the
repo, and wired up fully — not left as "cleared to sign." All 17 girls are
now **SIGNED in roster data on main** (verified programmatically: 17/17 rows
status SIGNED, correct teams, 17/17 stat lines present; stat_lines.json now
carries 117 girls, roster 157 rows). Per-girl staging proof lives in
`~/workspace/xxxsl-wiring/signing-staging/<slug>/proof.md`.

Wiring standard per girl: (1) source binaries on main via binaries-pieces
(manifest + SHA-256), (2) roster row SIGNED with D0 PASS cited, (3) D0 GLB in
the Godot project with a preservation check (bones/morphs/images source vs
GLB, physique lock held — no body changes), (4) attire entry with D0 bare
default + source sets, (5) stat line, (6) Godot load proof.

## Fully wired — 12 of 17

| Girl | Team / slot | Repo (commit) | GLB + preservation | Godot load |
|---|---|---|---|---|
| Mei | Cairo Sphinxes slot 1 | `af18752` (pieces pre-existing) | mei.glb 57.6 MB; bones 901/901, morphs 30/30, 27 images embedded | PASS (scratch-project check: 902 bones, 30 blend shapes) — real-project .import still owed on next full project import |
| Katarin | Sleepy Hollow Mythics, bench depth | `646e161` | katarin.glb 160 MB; bones 308/308; morphs 269 (delta = 2 zero-displacement keys the exporter drops, measured 0.000000) | PASS (308 bones, 269 blend shapes); .import landed `32fabab` |
| Midna (imp form; Twili form owed) | Sleepy Hollow Mythics slot 5 | `a388774` | midna.glb 61.7 MB; joints 1,213/1,213; morphs 43 (delta = duplicate pseudo-Basis per eye, explained) | PASS (1,213 bones, 43 blend shapes); .import landed `32fabab` |
| Frieren | OPEN — free agent | `3d6b47e` | frieren.glb 15.8 MB; bones 712/712, morphs 34/34 real keys | PASS (712 bones, 38 blend shapes); .import landed `32fabab` |
| Laura Matsuda | Atlanta Alphas | `11d6231` | laura_matsuda.glb 15.9 MB; bones 1,123 exact (949 + 174 metarig), morphs 36/36 real keys incl. body-type dials | PASS (1,123 bones, 42 blend shapes); .import hash matches pre-existing stub |
| Marisa | Atlanta Alphas | `382e830` | marisa.glb 127 MB; bones 877 exact; morphs 4/4 after un-muting Costume1/Costume2/AnusOpen in the export copy (muted keys carry real deformation and the exporter silently skips them — caught and fixed) | PASS (877 bones) |
| Menat — **SHIP-BLOCKED (CC BY-NC-ND, permission owed)** | Atlanta Alphas | `da7f97a` | menat.glb 142.7 MB; morphs 430/430, armatures 719+22+22 exact, 19 images | PASS (763 bones, 430 blend shapes — scratch-project check run at landing) |
| Valentina | OPEN — free agent | `30c12ed` | valentina.glb 287 MB (oversized — optimization pass owed, see below); bones 579/579, morphs 808 (816 source incl. non-exporting keys) | PASS (project) |
| Mandy | OPEN — free agent | data `e63b192`; pieces on main (24 pieces, sha256 2870fd4f… = intake record, reassembly PASS) | mandy.glb 222 MB (oversized note); bones 387 exact (MHX), 647 morphs | PASS (project) |
| Lucia (hobossy) | OPEN — free agent | data `e56e763`; pieces `29ad598` (27 pieces, sha256 c275401f… verified, reassembly PASS) | lucia_hobossy.glb 236 MB (oversized note); bones 765 exact, 649 morphs | PASS (project) |
| Lucia (Sk1p) | OPEN — free agent | `9089de0` (pieces pre-existing) | lucia_sk1p.glb 62.3 MB with baked UAL battle clips; bones 339, morphs 119/119 | PASS (project) |
| Vicki | OPEN — free agent | data `c773e09`; pieces `2c42253` (25 pieces, sha256 f5b865b3… verified, reassembly PASS) | vicki.glb 273 MB (oversized note); bones 387 exact, 734 morphs. Known defect carried in roster notes: MASK-modifier finger bug (located on intake, untouched) | PASS (project) |

## Partially wired — 5 of 17 (each with the exact gap + next action)

| Girl | What's done | Gap + named next action |
|---|---|---|
| Shadowheart (Salem Witches slot 1) — `3011c37` | Roster/stat/attire (attire set created this pass), shadowheart.glb 64.7 MB, preservation PASS (bones 516/516, morphs 933/933), Godot load PASS (516 bones, 933 blend shapes) | **Textures are placeholders.** The 453.85 MB companion textures file was never downloaded; 97/99 source images missing, so 71 kept-material image slots were repointed to a packed 4×4 grey placeholder in the export copy only. Geometry/rig/morphs are 100% real. NEXT: browser-lane download of the SmutBase companion textures file, then re-export from `staging/shadowheart/export_copy.blend`. Real-project .import also owed. |
| Yennefer (Salem Witches slot 2, CC0) — `215be09` | Roster/stat/attire (15 sets), source + textures on main; her 402 "missing" textures were recovered from repo binaries-pieces/yennefer-textures (reassembled zip sha256 matches manifest; 356 files extracted) | **No GLB.** Export OOM-killed 8 times total on this shared 6–8 GB cell, including the parent's quiet-window retry (reached "Extracting primitive: geometry-6" before kill — route proven). NEXT: run `staging/_scripts/export_append_laneA.py` on a bigger-memory cell / boss machine; expected 651 joints, 382 body morph targets. |
| Roku (gifdoozer) — **SHIP-BLOCKED (CC BY-NC-ND)** — data `0d14167`, pieces `d044dfa` | Roster/stat/attire (attire set created this pass), source blend on main (32 pieces, sha256 e3b91952… verified, reassembly PASS) | **No GLB.** Export OOM-killed 4 times extracting the 1,144-morph Genesis9 body — same wall intake hit on Dec 6. NEXT: run Lane C's saved export recipe on a bigger-memory cell; expected ~600 joints, ~1,200 morph names. |
| Caldreth (free agent) — `25b1ed0` | Roster/stat/attire, source on main | **No GLB — conversion owed, nothing fabricated.** Source is SFM-only (MDL/VVD/VTF, 230 bones, 100,299 verts). NEXT (exact steps in staging/caldreth/proof.md): Crowbar decompile MDL→SMD+QC (Windows tool — Wine route or SMD/VVD parser is a tooling decision), VTF→PNG + VMT rewire, Blender Source Tools import, D0 export, preservation + load checks. |
| Tsukushi (Beach Queens slot 1) — `ac4f82c` | Roster (replaced a Beach Queens GAP row)/stat/attire (built from her listing's MustardUI outfit-selector layers) | **No model file on this machine.** Repo manifest references a 722 MB Tsukushi_model.blend working copy that does not exist here; her D0 PASS is maker-standard level (D0_CHECKS 2026-12-07), file-level dump still owed. NEXT: SmutBase Mustard pull via browser lane or boss-disk copy, then the standard export/preservation/load pipeline. |

## Corrections and notes surfaced by this pass

- **Marisa texture gap did NOT reproduce.** File-by-file check: all ~35
  referenced maps (incl. all 26 esf017_*.texout.tga) resolve on disk in
  `~/workspace/xxxsl-acquisition/marisa/textures/`. The D0_CHECKS "missing
  from the rar" note is stale (a re-pull evidently landed after D0). No
  browser re-pull needed; D0_CHECKS note should be reconciled.
- **Oversized GLBs:** Valentina (287 MB), Vicki (273 MB), Lucia-hobossy
  (236 MB), Mandy (222 MB) load and play but are far over shipping weight.
  Named next action: a dedicated optimization pass (Draco + texture
  resize/WebP re-export) with the same preservation check before/after.
  Not done here — load checks pass and the boss's order was wiring first.
- **Menat's attire file** still says "data only, no export built" — now
  stale; the export exists. Her operative restriction is the ND ship-block,
  which IS carried in her roster row.
- **Attire team fields** in some per-girl attire JSONs predate these
  assignments (e.g. Laura/Marisa/Menat say Florida Fighters internally);
  roster data landed here supersedes them.
- Push contention: concurrent lanes (CMU batch 2, attire piece-library)
  pushed to main throughout this pass; every landing here was rebased clean
  onto current main, no force-pushes. Landing was done from the
  `xxxsl-git-land` clone after the shared `xxxsl-git` clone was found with
  another lane's commit stack in progress.
- Local project data files (roster/stat/attires) were re-synced from repo
  main at the end of the pass; local and repo data now match.

## Final count

- **17 / 17 SIGNED in roster + stat + attire data on main.**
- **12 / 17 fully wired** (source in repo, D0 GLB in project, preservation
  PASS, Godot load PASS).
- **5 / 17 partial**, every gap named above with its next action: Shadowheart
  (textures), Yennefer (GLB export — memory), Roku (GLB export — memory),
  Caldreth (SFM conversion), Tsukushi (source file fetch).
- Ship-blocked flags visible in roster data: Menat, Roku (both CC BY-NC-ND).
