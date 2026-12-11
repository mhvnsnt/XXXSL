# Vicki — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/vicki.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 316,870,980 B
- **SHA-256:** `7ac7a674705a34dc989d4d1510b67d33cb8580d7be835fde16e3ed71c6b45d58`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source: `first21/vicki/vicki.blend`
- **Source size:** 744,555,608 B; **source SHA-256:** `461efb0a0455a9f21e57f6e9f138d938802858d02af389a83ce7d7addc195a86`
- **Source counts — from record (SHA matched):** 36 meshes, 802 shape keys (0 muted), 423 bones, 95 images
- **Morph-name check — from record (SHA matched):** source 568 unique names → GLB 568 unique names; missing 0; GLB-only 0

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 802** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 7488** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 568** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `submesh_00_LOD_1_doubled`: 3
  - `Ashley_Williams`: 556
  - `Ashley_Williams_Eyes`: 4
  - `Ashley_Williams_Eyelashes_Teeth`: 87
  - `Body_Military_Fatigues`: 63
  - `Ashley_Williams_Eyelashes_Teeth.001`: 87
  - `Glasses_01`: 2

### Face keys

- **Separate face meshes carry 178 morphs:** `Ashley_Williams_Eyes` (4), `Ashley_Williams_Eyelashes_Teeth` (87), `Ashley_Williams_Eyelashes_Teeth.001` (87)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 124 distinct face-related names, 158 distinct body-related names. Sample face names: Areola Eliptical L, Areola Eliptical R, Ashley_Williams_Face_Morph, Eye_Indent, Face_Preset: Angry_01, Face_Preset: Angry_02, Face_Preset: Angry_03, Face_Preset: Angry_04, Face_Preset: Angry_05, Face_Preset: Angry_06, Face_Preset: Angry_07, Face_Preset: Angry_08

## Rig

- **Skins:** 2 — `PC_020_A_AGT_HEAD_003` (36 joints); `Female Rig` (320 joints)
- **Joints (distinct, across all skins):** 356 (summed per-skin: 356; distinct is the true count when skins share joints)
- **Nodes:** 382

## Materials / textures

- **Materials:** 41; **with baseColor texture:** 35; **flat colour only:** 6
- **Textured materials:** `PC_003_AGT_F_003_Hair_PartA_MI`, `PC_003_AGT_F_003_Hair_PartB_MI`, `PC_003_AGT_F_003_Helmet_MI`, `Default`, `Base_Face`, `Base_Torso`, `Base_Legs`, `Base_Mouth`, `Base_Arms`, `Base_Fingernails`, `Base_Toenails`, `Base_Gens`, `Base_Anus`, `Ashley_Williams_Irises`, `Ashley_Williams_Sclera`, `Body_Military_Fatigues`, `brabikini_fr1_004_regular_ws00_full/shader00_39ddb9ca`, `braceletbeaded_fr1_001_regular_ws00_full/shader00_7574b09b`, `Ashley_Williams_Eyelashes`, `Glasses_01_Frame`, `Glasses_01_Glass`, `cs_monalisa_undiesgstring_fr1_000_regular_hw_full/shader00_d5ed`, `necklacependant_fr1_015_small_ws01_full/shader00_6f3c7994`, `necklacependant_fr1_014_regular_ws00_full/shader00_84af5c61`, `Material.003`, `Material.002`, `necklacependant_fr1_014_regular_ws00_full/shader01_81153bcc`, `piercingsmulti_fr1_006_combo_c_ws00_full/shader00_73055d06.003`, `bootscombat_fr1_002_calf_sh_full/shader00_d5ed50f4`, `shortsjeans_fr1_018_slim_hw_high_full/shader00_c78a3e26`, `shortsjeans_fr1_018_slim_hw_high_full/shader01_39ddb9ca`, `tanktopcropped_fr1_004_slim_un_full/shader00_39ddb9ca`, `shadesaviators_fr1_002_regular_ws00_full/shader01_1c43a65b`, `shadesaviators_fr1_002_regular_ws00_full/shader00_d5ed50f4`, `piercingsmulti_fr1_006_combo_c_ws00_full/shader00_73055d06`
- **Flat materials:** `Material.004`, `Base_Eye`, `Pupils`, `EyeMoisture`, `Ashley_Williams_Teeth`, `braceletchain_fr1_008_regular_ws00_full/shader00_c78a3e26`
- **Images embedded:** 58 (194,291,368 B total)
- **Image sizes:** {"['PNG', 1024, 1024]": 10, "['PNG', 2048, 2048]": 18, "['PNG', 512, 512]": 11, "['PNG', 4096, 4096]": 6, "['PNG', 512, 256]": 2, "['PNG', 2048, 1024]": 6, "['PNG', 4, 4]": 2, "['PNG', 256, 256]": 1, "['PNG', 1024, 512]": 2}
- **Image names:** `PC_007_A_F_012A_Hair_P`, `PC_007_A_F_012A_Hair_P`, `PC_018_A_VAR_Head_003A_Hair_P`, `PC_018_A_VAR_Head_003A_Hair_P`, `PC_003_AGT_F_003_Helmet_N`, `PC_003_AGT_F_003_Helmet_P`, `PC_003_AGT_F_003_Helmet_P`, `hh_long01_alpha01_r`, `Meredith_Stout_Hair_D`, `hh_long01_id01_r`, `droplets01_norm`, `head 2`, `torso 3`, `legs`, `Ashley_Williams_N.1005`, `Mouth_D`, `Mouth_D`, `arms`, `Ashley_Williams_D.1004`, `Ashley_Williams_D.1003`, `Gens_D`, `Microdetail_n01`, `Eyes_N.tif`, `Eyes_D.tif`, `HMF_ARM_CTHb_Nav_SPwr_Stack`, `HMF_ARM_CTHb_Nav_Diff_Baked`, `HMF_ARM_CTHb_Nav_SPwr_Stack`, `7d8bc00fa2943035`, `fabric_4d8ad392_0dd8e1a0`, `fabric_4d8ad392_0dd8e1a0_mr`, `be2f02ae93879aca`, `ba7f74180615c818`, `cd8f47faa7a5d905`, `Eyelashes`, `Eyelashes`, `head_c_t10_gbr_pl_ratcliff_bodyguard_Shades_RMA`, `head_c_t10_gbr_pl_ratcliff_bodyguard_Shades_RMA`, `head_c_t10_gbr_pl_ratcliff_bodyguard_ShadesGlass_NORM`, `head_c_t10_gbr_pl_ratcliff_bodyguard_ShadesGlass_RMA`, `head_c_t10_gbr_pl_ratcliff_bodyguard_ShadesGlass_RMA`, `aa3cde65fe5dc8bd`, `fabric_e6315551_e78bc63c`, `fabric_e6315551_e78bc63c_mr`, `da7f21e945e21a6b`, `fabric_fbdcfb09_f1de05b5`, `fe8838d8cab12f71`, `ab770a5cbbe36b2d`, `984614f3ca6c6fd5`, `dd2d6fd2f29535bb_g_tint_05317603_5c`, `3bff6aaff206057c`, `5165db39d3b2a2e6_g_tint_2071bb12_16`, `9ffa85db51e6295f`, `96e543df4513c6f1_g_flat_843f5a`, `c8a8d66b2be3095a`, `fabric_5075d936_0c10020a`, `07ac05c343992eff`, `fabric_589c1512_1a2f743b`, `fabric_589c1512_bde0cd9e`

## Contents

- **Meshes:** 24 (99,962 verts total)
  - `PC_020_A_AGT_HEAD_003` — 3 primitive(s), 18,295 verts, 0 morphs
  - `submesh_00_LOD_1_doubled` — 1 primitive(s), 13,372 verts, 3 morphs
  - `Plane.002` — 1 primitive(s), 4 verts, 0 morphs
  - `Ashley_Williams` — 13 primitive(s), 28,121 verts, 556 morphs
  - `Ashley_Williams_Eyes` — 4 primitive(s), 888 verts, 4 morphs
  - `Ashley_Williams_Eyelashes_Teeth` — 1 primitive(s), 1,454 verts, 87 morphs
  - `Body_Military_Fatigues` — 1 primitive(s), 5,527 verts, 63 morphs
  - `brabikini_fr1_004_regular_ws00_full/geom00_0` — 1 primitive(s), 2,742 verts, 0 morphs
  - `braceletbeaded_fr1_001_regular_ws00_full/geom00_0` — 1 primitive(s), 1,040 verts, 0 morphs
  - `braceletchain_fr1_008_regular_ws00_full/geom00_0` — 1 primitive(s), 158 verts, 0 morphs
  - `Ashley_Williams_Eyelashes_Teeth.001` — 1 primitive(s), 1,128 verts, 87 morphs
  - `Glasses_01` — 2 primitive(s), 1,158 verts, 2 morphs
  - `cs_monalisa_undiesgstring_fr1_000_regular_hw_full/geom00_0` — 1 primitive(s), 1,344 verts, 0 morphs
  - `necklacependant_fr1_015_small_ws01_full/geom01_50000` — 1 primitive(s), 2,341 verts, 0 morphs
  - `necklacependant_fr1_014_regular_ws00_full/geom00_0` — 2 primitive(s), 816 verts, 0 morphs
  - `necklacependant_fr1_014_regular_ws00_full/geom00_0.001` — 2 primitive(s), 830 verts, 0 morphs
  - `piercingsmulti_fr1_006_combo_c_ws00_full/geom00_0.003` — 1 primitive(s), 4,526 verts, 0 morphs
  - `bootscombat_fr1_002_calf_sh_full/geom00_0.001` — 1 primitive(s), 3,916 verts, 0 morphs
  - `bootscombat_fr1_002_calf_sh_full/geom00_0` — 1 primitive(s), 3,916 verts, 0 morphs
  - `shortsjeans_fr1_018_slim_hw_high_full/geom00_8c8a0` — 2 primitive(s), 3,850 verts, 0 morphs
  - `tanktopcropped_fr1_004_slim_un_full/geom00_0` — 1 primitive(s), 2,403 verts, 0 morphs
  - `Plane` — 1 primitive(s), 4 verts, 0 morphs
  - `shadesaviators_fr1_002_regular_ws00_full/geom01_2db00` — 2 primitive(s), 1,617 verts, 0 morphs
  - `piercingsmulti_fr1_006_combo_c_ws00_full/geom00_0` — 1 primitive(s), 512 verts, 0 morphs
- **Hair / eyes:** Hair materials `PC_003_AGT_F_003_Hair_PartA/B_MI` textured (`PC_007_A_F_012A_Hair_P`, `Meredith_Stout_Hair_D` images); hair rig nodes `Bn_Hair02/05/07/08/09/10/11/12_Parent`. Eyes: `Ashley_Williams_Eyes` mesh (4 morphs); `Ashley_Williams_Irises` textured, `Ashley_Williams_Sclera` textured; `Ashley_Williams_Eyelashes_Teeth` mesh (87 morphs) + `.001` duplicate (87 morphs), eyelashes textured; `Base_Eye` / `EyeMoisture` / teeth flat; `Glasses_01` + `shadesaviators` as accessories.
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES — bare base present and textured.** Body mesh `Ashley_Williams` (556 morphs); textured materials `Base_Torso`, `Base_Face`, `Base_Legs`, `Base_Arms`, `Base_Mouth`, `Base_Gens`, `Base_Anus`; image `Gens_D`; nodes `Anus`, `AnusPull`, `Anus_Bottom/Left/Right/Top`, `Anus_Outer_Left/Right`. Outfits are separate meshes (military fatigues, bikini, g-string, jeans shorts, cropped tanktop, combat boots, glasses, shades, necklaces, bracelets, piercings).

## What's missing / broken

- Nothing missing by name (568/568). 15,509 unskinned-mesh verts in the EXPORT-REPORT count (accessories/props). No animations in the GLB (0).

## Notes

- Vicki and Mandy share the same base body/rig (both `Ashley_Williams`, both 356 joints, both skins `PC_020_A_AGT_HEAD_003` 36 + `Female Rig` 320) with different outfits/accessories.

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
