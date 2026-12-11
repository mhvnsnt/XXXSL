# Bayonetta — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/bayonetta.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 371,712,672 B
- **SHA-256:** `a7f743eb9618894ba773b0e06cd858a285c68a9f19e1d11d14d201c087ff2fc2`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source SHA-256 `00dd4bfc4419c8193802be6cb1ea8542395b74b1577af89471fc8285722312d8` (438,785,326 B) — file path not re-matched on disk in EXPORT-REPORT
- **Source size:** 438,785,326 B; **source SHA-256:** `00dd4bfc4419c8193802be6cb1ea8542395b74b1577af89471fc8285722312d8`
- **Source counts — from record (SHA matched):** 43 meshes, 929 shape keys (0 muted), 363 bones, 82 images
- **Morph-name check — from record (SHA matched):** source 510 unique names → GLB 510 unique names; missing 0; GLB-only 0

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 928** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 10634** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 510** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `0002_normal_face`: 1
  - `0004_Body.035`: 420
  - `geometry-2.005`: 507

### Face keys

- **Separate face meshes carry 1 morphs:** `0002_normal_face` (1)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 6 distinct face-related names, 282 distinct body-related names. Sample face names: PHMBrowCompression_HD_div2, PHMCheeksDimpleCreaseL_HD_div2, PHMCheeksDimpleCreaseR_HD_div2, PHMNoseCompression_HD_div2, ePHMCheekCreaseL, ePHMCheekCreaseR

## Rig

- **Skins:** 2 — `hair` (11 joints); `Genesis 8 Female` (203 joints)
- **Joints (distinct, across all skins):** 214 (summed per-skin: 214; distinct is the true count when skins share joints)
- **Nodes:** 227

## Materials / textures

- **Materials:** 45; **with baseColor texture:** 23; **flat colour only:** 22
- **Textured materials:** `27_jewelCBack_0.6_0_0`, `24_shoes_0.6_0_0`, `27_jewelD_0.6_0_0`, `_draw_highlight_eye_L2`, `matuge5`, `M_Mayuge1`, `Eyelashes-1`, `Torso-3`, `Face-3`, `Lips-3`, `Teeth-3`, `Ears-3`, `Legs-3`, `EyeSocket-3`, `Mouth-3`, `Arms-3`, `Fingernails-3`, `Toenails-3`, `GP_Torso-1`, `GP_Vagina-1`, `GP_Labia Minora-1`, `GP_Rectum-1`, `GP_Torso_Back-1`
- **Flat materials:** `EyeMoisture-4`, `Cornea-3`, `Material114.001`, `es0050_plastic1.001`, `es0050_metal1.001`, `Material093.001`, `Helmet_M_StraightA.002`, `Helmet_M_TextureB1.002`, `ue_M_StraightA_summon.001`, `ue_M_StraightA.001`, `mituami_M_TextureB1.001`, `M_Ribon.002`, `Material082`, `pl0000_BackRibon.001`, `Material01.002`, `WatchMat.002`, `Material00.001`, `M_NewCloth.001`, `M_Accs`, `EyeMoisture-5`, `Hairs2-1`, `Hairs1-1`
- **Images embedded:** 32 (123,733,949 B total)
- **Image sizes:** {"['PNG', 1024, 1024]": 7, "['PNG', 512, 512]": 3, "['PNG', 2048, 2048]": 1, "['JPEG', 4096, 4096]": 10, "['PNG', 4096, 4096]": 8, "['JPEG', 2048, 2048]": 3}
- **Image names:** `jewels_nrm`, `jewels_dif`, `shoes_ao`, `shoes_spc`, `shoes_nrm`, `shoes_dif`, `Bayo3EyeM`, `Bayonetta3DefaultEyeN`, `Bayonetta3DefaultEyeD`, `pl0013_5`, `G8FBaseEyelashes_1006`, `Torso_Jessie_S`, `Torso_Jessie_B`, `torso texture`, `Torso_Jessie_B`, `Face_Jessie_S`, `Face_Jessie_B`, `face texture`, `Face_Jessie_B`, `G8FBaseMouthMapB_1005`, `G8FBaseMouthMapD_1005`, `Legs_Jessie_S`, `Legs_Jessie_B`, `leg texture copia`, `Legs_Jessie_B`, `G8FBaseFaceMapS_1001`, `G8FBaseFaceMapB_1001`, `Arms_Jessie_S`, `Arms_Jessie_B`, `arms texture copia`, `Arms_Jessie_B`, `GP_TW_Wrinkles_01_BM`

## Contents

- **Meshes:** 11 (102,917 verts total)
  - `27_jewelCBack_0.6_0_0.079` — 3 primitive(s), 2,147 verts, 0 morphs
  - `0012_normal_face.003` — 3 primitive(s), 395 verts, 0 morphs
  - `0012_normal_face.006` — 3 primitive(s), 395 verts, 0 morphs
  - `0031_glass_nodis` — 3 primitive(s), 11,482 verts, 0 morphs
  - `0004_Body.401` — 7 primitive(s), 17,688 verts, 0 morphs
  - `0002_normal_face` — 2 primitive(s), 4,389 verts, 1 morphs
  - `0013_normal_face` — 1 primitive(s), 265 verts, 0 morphs
  - `0004_Body.035` — 6 primitive(s), 22,104 verts, 420 morphs
  - `Lashes` — 2 primitive(s), 490 verts, 0 morphs
  - `geometry-2.005` — 16 primitive(s), 20,138 verts, 507 morphs
  - `Hair 1_5` — 2 primitive(s), 23,424 verts, 0 morphs
- **Hair / eyes:** Hair mesh `Hair 1_5` (21,764 + 1,660 verts) on its own 11-joint skin (`hair`); hair materials `Hairs1-1` / `Hairs2-1` are flat (no baseColor texture). Eyes: face meshes `0012_normal_face` / `0002_normal_face` / `0013_normal_face`; eye images `Bayonetta3DefaultEyeD/N`, `Bayo3EyeM`; materials `EyeMoisture` / `Cornea` flat, `_draw_highlight_eye_L2` textured; `Lashes` mesh present; glasses mesh `0031_glass_nodis` + jewels + watch + shoes as accessories.
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES — bare base present and textured.** Genesis 8 Female body: meshes `0004_Body.035` (420 morphs) + `geometry-2.005` (507 morphs) carry FBM body morphs; textured materials `GP_Torso-1`, `GP_Vagina-1`, `GP_Labia Minora-1`, `GP_Rectum-1`, `GP_Torso_Back-1`; nodes `Vagina`, `Clitoris`, `Left/Right Small Labia 1–4`, `Rectum`, `anus`. Skin maps are the Jessie set (`Torso_Jessie_B/S`, `Face_Jessie_B/S`, `Legs_Jessie_B/S`, `Arms_Jessie_B/S`) plus G8F base maps.

## What's missing / broken

- Hair materials untextured in the GLB (flat `Hairs1-1`/`Hairs2-1`); eye moisture/cornea flat; a set of black flat materials (`Material093.001`, `Helmet_M_*`, `ue_M_StraightA*`, `M_Ribon.002`, `Material082`, `M_NewCloth.001`, `M_Accs`, `WatchMat.002`) — summon-form / accessory leftovers with baseColorFactor [0,0,0,1]. No animations in the GLB (0).

## Notes

- **MODEL_NOTES.md:** 203 bones, 22/22 UAL core, 0 missing (export/manifest). Wave GLB was 264.8 MB in the Match-1 table; this file is 371,712,672 B — the EXPORT-REPORT (Dec 8) file, SHA-matched.

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.

## Staged sources (STAGED-SOURCES lane, verified Dec 10 ~04:30 UTC)

- `first21/bayonetta/Bayonetta_model.rar` — 173,352,426 B, SHA-256 `7da3935d5b6ae83ffa13f16e1565b82719e38de69b7dcd34f2079b82096c6259`, manifest MATCH. SmutBase, maker keyd10iori, https://smutba.se/project/37159/, $0.
- Archive UNOPENED — no RAR extractor on this machine (no 7z/unrar/unar/bsdtar, no Python rarfile). Nothing claimed about its contents. From record (Batch C measurement, from a GLB/other copy, not this rar): 6'1", bust 43.5, waist 23.3, hips 62.9, thighs 26.8, ~142 lb, bare base present.
- Staging: split pieces + manifest in `landing-staging/repo-pieces/bayonetta-source/`; target `binaries-pieces/binaries-pieces/bayonetta-source/`. Not landed — push flag-blocked.
