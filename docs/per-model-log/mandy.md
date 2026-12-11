# Mandy — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/mandy.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 285,457,816 B
- **SHA-256:** `3bbbc944d9e703591b3c2e26667be3cfd96ebbf27ebb0d524c0747d5929d3a3b`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source: `first21/mandy/mandy.blend`
- **Source size:** 716,036,413 B; **source SHA-256:** `db3a34d96c81daa91c2d63e39cf6e57dc31277df8458895e4e5bdcec58bf63b9`
- **Source counts — from record (SHA matched):** 34 meshes, 715 shape keys (0 muted), 423 bones, 94 images
- **Morph-name check — from record (SHA matched):** source 565 unique names → GLB 565 unique names; missing 0; GLB-only 0

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 715** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 7472** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 565** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `submesh_00_LOD_1_doubled`: 3
  - `Ashley_Williams`: 555
  - `Ashley_Williams_Cornea`: 2
  - `Ashley_Williams_Eyes`: 3
  - `Ashley_Williams_Eyelashes_Teeth`: 87
  - `Body_Military_Fatigues`: 63
  - `Glasses_01`: 2

### Face keys

- **Separate face meshes carry 90 morphs:** `Ashley_Williams_Eyes` (3), `Ashley_Williams_Eyelashes_Teeth` (87)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 123 distinct face-related names, 158 distinct body-related names. Sample face names: Areola Eliptical L, Areola Eliptical R, Ashley_Williams_Face_Morph, Eye_Indent, Face_Preset: Angry_01, Face_Preset: Angry_02, Face_Preset: Angry_03, Face_Preset: Angry_04, Face_Preset: Angry_05, Face_Preset: Angry_06, Face_Preset: Angry_07, Face_Preset: Angry_08

## Rig

- **Skins:** 2 — `PC_020_A_AGT_HEAD_003` (36 joints); `Female Rig` (320 joints)
- **Joints (distinct, across all skins):** 356 (summed per-skin: 356; distinct is the true count when skins share joints)
- **Nodes:** 380

## Materials / textures

- **Materials:** 36; **with baseColor texture:** 30; **flat colour only:** 6
- **Textured materials:** `PC_003_AGT_F_003_Hair_PartA_MI`, `PC_003_AGT_F_003_Hair_PartB_MI`, `PC_003_AGT_F_003_Helmet_MI`, `Default`, `Base_Face`, `Base_Torso`, `Base_Legs`, `Base_Mouth`, `Base_Arms`, `Base_Fingernails`, `Base_Toenails`, `Base_Gens`, `Base_Anus`, `Ashley_Williams_Irises`, `Ashley_Williams_Sclera`, `Ashley_Williams_Eyelashes`, `Body_Military_Fatigues`, `brabikini_fr1_011_small_ws00_full/shader00_39ddb9ca`, `braceletbangle_fr1_007_regular_ws00_full/shader00_d5ed50f4`, `braceletbangle_fr1_007_regular_ws00_full/shader01_1c43a65b`, `Glasses_01_Frame`, `Glasses_01_Glass`, `necklacependant_fr1_005_small_ws02_full/shader00_6f3c7994`, `necklacependant_fr1_005_small_ws02_full/shader01_39ddb9ca`, `shoesflipflops_fr1_011_slider_fh_full/shader00_d5ed50f4`, `shoesflipflops_fr1_002_slider_fh_full/shader00_d5ed50f4`, `shortsjeans_fr1_004_regular_mw_high_full/shader00_d5ed50f4`, `tanktopcropped_fr1_004_slim_un_full/shader00_39ddb9ca`, `undiesgstring_fr1_005_slim_hw_full/shader00_d5ed50f4`, `watchsmart_fr1_000_regular_ws00_full/shader00_7574b09b`
- **Flat materials:** `Material.003`, `Base_Eye`, `EyeMoisture`, `Pupils`, `Ashley_Williams_Teeth`, `Material.001`
- **Images embedded:** 61 (163,760,134 B total)
- **Image sizes:** {"['PNG', 1024, 1024]": 10, "['PNG', 2048, 2048]": 27, "['PNG', 512, 512]": 6, "['JPEG', 4096, 4096]": 4, "['PNG', 4096, 4096]": 2, "['PNG', 512, 256]": 2, "['PNG', 2048, 1024]": 6, "['PNG', 4, 4]": 2, "['PNG', 1024, 512]": 1, "['PNG', 256, 256]": 1}
- **Image names:** `PC_007_A_F_012A_Hair_P`, `PC_007_A_F_012A_Hair_P`, `PC_018_A_VAR_Head_003A_Hair_P`, `PC_018_A_VAR_Head_003A_Hair_P`, `PC_003_AGT_F_003_Helmet_N`, `PC_003_AGT_F_003_Helmet_P`, `PC_003_AGT_F_003_Helmet_P`, `hh_long01_alpha01_r`, `Meredith_Stout_Hair_D`, `hh_long01_id01_r`, `droplets01_norm`, `face`, `torso`, `legs`, `Ashley_Williams_N.1005`, `Mouth_D`, `Mouth_D`, `arms tattooed`, `Ashley_Williams_D.1004`, `Ashley_Williams_D.1003`, `Gens_D`, `Microdetail_n01`, `Eyes_N.tif`, `Eyes_D.tif`, `Eyelashes`, `Eyelashes`, `HMF_ARM_CTHb_Nav_SPwr_Stack`, `HMF_ARM_CTHb_Nav_Diff_Baked`, `HMF_ARM_CTHb_Nav_SPwr_Stack`, `e8db07534a8cc183`, `fabric_230f0639_a5e5f7a9`, `07ac05c343992eff`, `fabric_79b91fb3_b768acb4`, `fabric_79b91fb3_b768acb4_mr`, `fabric_79b91fb3_a50cae75`, `fabric_79b91fb3_a50cae75_mr`, `head_c_t10_gbr_pl_ratcliff_bodyguard_Shades_RMA`, `head_c_t10_gbr_pl_ratcliff_bodyguard_Shades_RMA`, `head_c_t10_gbr_pl_ratcliff_bodyguard_ShadesGlass_NORM`, `head_c_t10_gbr_pl_ratcliff_bodyguard_ShadesGlass_RMA`, `head_c_t10_gbr_pl_ratcliff_bodyguard_ShadesGlass_RMA`, `984614f3ca6c6fd5`, `fabric_08209d96_f2271ac4`, `fabric_08209d96_f2271ac4_mr`, `fabric_08209d96_d4558637`, `fabric_08209d96_d4558637_mr`, `04d31f3cd094d7b7`, `fabric_2ad3efe4_cc1a5537`, `dde546a007cf0528`, `fabric_1ea2856f_469a6163`, `fabric_1ea2856f_469a6163_mr`, `de45cc5bb80641be`, `fabric_02a236eb_e5804602`, `fabric_02a236eb_e5804602_mr`, `c8a8d66b2be3095a`, `fabric_f6c03b1b_c40b03e5`, `fabric_f6c03b1b_c40b03e5_mr`, `9a7d402654e8ab4f`, `fabric_3b2607c2_5642e0a6`, `f45a1f937fd31383`, `c8856e312762ea7c`

## Contents

- **Meshes:** 22 (93,666 verts total)
  - `Plane.002` — 1 primitive(s), 4 verts, 0 morphs
  - `PC_020_A_AGT_HEAD_003` — 3 primitive(s), 18,295 verts, 0 morphs
  - `submesh_00_LOD_1_doubled` — 1 primitive(s), 13,372 verts, 3 morphs
  - `Ashley_Williams` — 13 primitive(s), 28,121 verts, 555 morphs
  - `Ashley_Williams_Cornea` — 2 primitive(s), 380 verts, 2 morphs
  - `Ashley_Williams_Eyes` — 3 primitive(s), 540 verts, 3 morphs
  - `Ashley_Williams_Eyelashes_Teeth` — 2 primitive(s), 2,582 verts, 87 morphs
  - `Body_Military_Fatigues` — 1 primitive(s), 5,527 verts, 63 morphs
  - `brabikini_fr1_011_small_ws00_full/geom00_0` — 2 primitive(s), 2,607 verts, 0 morphs
  - `braceletbangle_fr1_007_regular_ws00_full/geom00_0` — 2 primitive(s), 2,692 verts, 0 morphs
  - `Glasses_01` — 2 primitive(s), 1,158 verts, 2 morphs
  - `necklacependant_fr1_005_small_ws02_full/geom00_0` — 2 primitive(s), 4,697 verts, 0 morphs
  - `shoesflipflops_fr1_011_slider_fh_full/geom00_0` — 1 primitive(s), 995 verts, 0 morphs
  - `shoesflipflops_fr1_011_slider_fh_full/geom00_0.001` — 1 primitive(s), 996 verts, 0 morphs
  - `shoesflipflops_fr1_002_slider_fh_full/geom00_0` — 1 primitive(s), 1,293 verts, 0 morphs
  - `shoesflipflops_fr1_002_slider_fh_full/geom00_0.001` — 1 primitive(s), 1,293 verts, 0 morphs
  - `shortsjeans_fr1_004_regular_mw_high_full/geom00_0` — 1 primitive(s), 2,831 verts, 0 morphs
  - `tanktopcropped_fr1_004_slim_un_full/geom00_0` — 1 primitive(s), 3,640 verts, 0 morphs
  - `undiesgstring_fr1_005_slim_hw_full/geom00_0` — 1 primitive(s), 757 verts, 0 morphs
  - `undiesgstring_fr1_005_slim_hw_full/geom00_0.002` — 1 primitive(s), 757 verts, 0 morphs
  - `watchsmart_fr1_000_regular_ws00_full/geom00_0` — 1 primitive(s), 1,125 verts, 0 morphs
  - `Plane` — 1 primitive(s), 4 verts, 0 morphs
- **Hair / eyes:** Hair materials `PC_003_AGT_F_003_Hair_PartA/B_MI` textured (`PC_007_A_F_012A_Hair_P`, `Meredith_Stout_Hair_D` images); hair rig nodes `Bn_Hair02/05/07/08/09/10/11/12_Parent`. Eyes: `Ashley_Williams_Eyes` mesh (3 morphs) + `Ashley_Williams_Cornea` (2 morphs); `Ashley_Williams_Irises` textured, `Ashley_Williams_Sclera` textured; `Ashley_Williams_Eyelashes_Teeth` mesh (87 morphs), eyelashes textured; `Base_Eye` / `EyeMoisture` / teeth flat.
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES — bare base present and textured.** Body mesh `Ashley_Williams` (555 morphs); textured materials `Base_Torso`, `Base_Face`, `Base_Legs`, `Base_Arms`, `Base_Mouth`, `Base_Gens`, `Base_Anus`; image `Gens_D`; nodes `Anus`, `AnusPull`, `Anus_Bottom/Left/Right/Top`, `Anus_Outer_Left/Right`. Outfits are separate meshes (military fatigues, bikini, g-string, jeans shorts, cropped tanktop, flip-flops, watch, glasses, necklaces, bracelets).

## What's missing / broken

- Nothing missing by name (565/565). 13,380 unskinned-mesh verts in the EXPORT-REPORT count (accessories/props). No animations in the GLB (0).

## Notes

- Mandy and Vicki share the same base body/rig (both `Ashley_Williams`, both 356 joints, both skins `PC_020_A_AGT_HEAD_003` 36 + `Female Rig` 320) with different outfits/accessories.

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
