# Cammy — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 5.2.0). GLB in hand, verified this lane. Hub girl / Fighting-Game Squad, not a Match 1 roster slot (MODEL_NOTES.md).
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/cammy.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 292,049,484 B
- **SHA-256:** `d3f06bf81dadc55c2d101e5617ec294f72125476d23c6fd7501dca6c57cab165`
- **Generator:** Khronos glTF Blender I/O v5.2.39
- **Source:** Source: `first21/cammy/Cammy_model.blend`
- **Source size:** 47,238,239 B; **source SHA-256:** `f9686d519d12ea94bdb2ed8915aa22f981a5d95b53ec8033446f5f8d5229d9ea`
- **Source counts — from record (SHA matched):** 198 meshes, 1,383 shape keys (0 muted), 797 bones, 63 images
- **Morph-name check — from record (SHA matched):** source 263 unique names → GLB 251 unique names; missing 12; GLB-only 0. Missing names (live only on 3 hidden alternate-variant meshes that would not select): Anus Open, Basic, Dick seam fix, Foreskin_Fw1/2/3, Longitudinal Bulge_Bottom, Scrotum Cleavage, Scrotum Stretch, Scrotum_Flacid, Zero FU - Genital Preset 01/02

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 1120** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 4572** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 251** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `esf00900201_1_Group_6_Sub_2__esf_Cloth_Emblem_mesh0003.001`: 21
  - `esf00900201_1_Group_2_Sub_1__esf_Cloth_Straps00_mesh0004.003`: 15
  - `geometry-3`: 241
  - `esf00900201_1_Group_3_Sub_1__esf_Cloth_StrapHolder_mesh0007.002`: 40
  - `esf00900101_1_Group_0_Sub_3__esf_Cloth_Necklace_mesh0002.002`: 22
  - `esf00900101_1_Group_0_Sub_6__esf_Cloth_BootsBase_mesh0005.002`: 15
  - `esf00900101_1_Group_0_Sub_4__esf_Cloth_GauntletGlove_mesh00.001`: 33
  - `esf00900101_1_Group_0_Sub_4__esf_Cloth_GauntletGlove_mesh00.003`: 48
  - `esf00900202_1_Group_0_Sub_1__esf_Hair02_mesh0014.001`: 1
  - `esf00900202_1_Group_0_Sub_2__esf_Hair00_mesh0015.001`: 1
  - `esf00900000_1_Group_0_Sub_5__esf_HairEyebrow00_mesh0026.001`: 51
  - `Lashes`: 64
  - `bs_TearProjectionShape-2`: 62
  - `esf00900201_1_Group_4_Sub_1__esf_Cloth_Gauntlet_mesh0010.001`: 37
  - `esf00900201_1_Group_4_Sub_1__esf_Cloth_Gauntlet_mesh0010.003`: 6
  - `esf00900201_1_Group_4_Sub_1__esf_Cloth_Gauntlet_mesh0010.006`: 8
  - `esf00900201_1_Group_4_Sub_1__esf_Cloth_Gauntlet_mesh0010.002`: 6
  - `esf00900101_1_Group_2_Sub_1__esf_Cloth_Jacket_mesh0007.001`: 55
  - `esf00900201_1_Group_6_Sub_1__esf_Cloth_Leotard_mesh0013.007`: 68
  - `geometry-2.001`: 36
  - `geometry-1`: 51
  - `esf00900201_1_Group_2_Sub_1__esf_Cloth_Straps00_mesh0004.004`: 10
  - `esf00900201_1_Group_2_Sub_1__esf_Cloth_Straps00_mesh0004.001`: 24
  - `esf00900101_1_Group_0_Sub_2__esf_Cloth_Tights_mesh0001.002`: 40
  - `esf00900101_1_Group_0_Sub_2__esf_Cloth_Tights_mesh0001.005`: 35
  - `esf00900101_1_Group_0_Sub_2__esf_Cloth_Tights_mesh0001.001`: 45
  - `esf00900101_1_Group_0_Sub_2__esf_Cloth_Tights_mesh0001.004`: 47
  - `geometry-2`: 38

### Face keys

- **Separate face meshes carry 177 morphs:** `esf00900000_1_Group_0_Sub_5__esf_HairEyebrow00_mesh0026.001` (51), `Lashes` (64), `bs_TearProjectionShape-2` (62)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 97 distinct face-related names, 32 distinct body-related names. Sample face names: Eyes Pupils Dilate, MCM_facs_BDL_xBIU, MCM_facs_BDR_xBIU, PHMEyesIrisSize_neg, PHMEyesIrisSize_pos, facs_BrowDownLeft, facs_BrowDownRight, facs_BrowOuterUpLeft, facs_BrowOuterUpRight, facs_bs_BrowInnerUpLeft_div2, facs_bs_BrowInnerUpRight_div2, facs_bs_CheekPuffLeft_div2

## Rig

- **Skins:** 1 — `Cammy Armature` (277 joints)
- **Joints (distinct, across all skins):** 277 (summed per-skin: 277; distinct is the true count when skins share joints)
- **Nodes:** 325

## Materials / textures

- **Materials:** 41; **with baseColor texture:** 32; **flat colour only:** 9
- **Textured materials:** `Cloth_Emblem`, `Cloth_Emblem.001`, `Cloth bits`, `Boots`, `Torso`, `Face`, `Arms`, `Legs`, `Teeth`, `EyeSocket`, `Fingernails`, `Irises`, `Sclera`, `Toenails`, `Genitalia`, `Cloth_StrapHolder`, `Cloth_Straps`, `Cloth_StrapBuckles`, `esf_Cloth_Necklace`, `esf_Cloth_BootsBase`, `esf_Cloth_BootsParts`, `esf_Cloth_GauntletSocks`, `esf_Cloth_GauntletGlove`, `esf_Cloth_GauntletGlove Cloth`, `Eyelashes-1`, `Gauntlets`, `esf_Cloth_Jacket`, `esf_Cloth_Badge`, `Cloth_Leotard`, `Bikini (Tacticool)`, `Cloth_Pouch`, `esf_Cloth_Tights`
- **Flat materials:** `Beret Trim`, `Pupils`, `EyeMoisture`, `Cornea`, `Hair Main Outfit`, `Hair`, `EyeMoisture-6`, `Bikini Trim`, `Thong`
- **Images embedded:** 46 (200,770,312 B total)
- **Image sizes:** {"['PNG', 4096, 4096]": 26, "['PNG', 256, 256]": 2, "['PNG', 2048, 2048]": 7, "['PNG', 512, 512]": 4, "['PNG', 1024, 1024]": 2, "['JPEG', 2048, 2048]": 4, "['JPEG', 1920, 1920]": 1}
- **Image names:** `esf009_002_01_clotha_nrrc.texout`, `esf009_002_01_ClothA_1_CMASK`, `esf009_002_01_clotha_nrrc.texout`, `esf009_002_01_ClothA_NRRC`, `esf009_002_01_clotha_albd.texout`, `SDM_stitch001_MSK4`, `esf009_002_01_ClothA_1_CMASK`, `cammy_torso_n`, `cammy_torso_cmask`, `TexturesCom_Animated_Raindrops_512_mask`, `cammy_face_cmask2 v2`, `cammy_scarmask`, `cammy_face_cmask2 v2`, `cammy_arms_n`, `Microdetail_n03`, `cammy_legs_n`, `cammy_leg_cmask`, `G8FBaseMouthMapB_1005`, `G8FBaseMouthMapD_1005`, `cammy_face_d v2`, `cammy_arms_d`, `cammy_eye_d`, `G8FBaseEyesB_1007`, `cammy_leg_d`, `Gens_T`, `Gens_T`, `esf009_002_01_ClothA_1_CMASK-esf009_002_01_clotha_nrrc.texout`, `esf009_001_01_clotha_1_cmask.texout`, `esf009_001_01_clotha_1_cmask.texout`, `esf009_001_01_clotha_1_cmask.texout`, `esf009_001_01_clotha_n`, `SDM_stitch001_MSK4`, `esf009_001_01_clotha_1_cmask.texout`, `esf009_001_01_clotha_dmask.texout`, `esf009_001_01_clotha_1_cmask.texout`, `esf009_001_01_clotha_roughness`, `G8FBaseEyelashes_1006`, `MDM_Metal002_MSK4`, `MDM_Metal002_MSK4-esf009_002_01_ClothA_1_CMASK`, `esf009_001_01_clotha_dmask.texout`, `esf009_001_01_clotha_2_cmask.texout`, `esf009_002_01_clotha_dmask.texout`, `CDM_PlainWeaveB001_MSK4`, `camo texture`, `CDM_PlainWeaveB001_MSK4`, `esf009_001_01_clotha_2_cmask.texout`

## Contents

- **Meshes:** 47 (216,065 verts total)
  - `esf00900201_1_Group_1_Sub_2__esf_Cloth_Emblem_mesh0002.002` — 1 primitive(s), 2,174 verts, 0 morphs
  - `esf00900201_1_Group_6_Sub_2__esf_Cloth_Emblem_mesh0003.001` — 1 primitive(s), 151 verts, 21 morphs
  - `esf00900201_1_Group_1_Sub_1__esf_Cloth_Beret_mesh0001.002` — 2 primitive(s), 1,897 verts, 0 morphs
  - `esf00900201_1_Group_2_Sub_1__esf_Cloth_Straps00_mesh0004.003` — 2 primitive(s), 19,342 verts, 15 morphs
  - `geometry-3` — 14 primitive(s), 20,273 verts, 241 morphs
  - `esf00900201_1_Group_3_Sub_1__esf_Cloth_StrapHolder_mesh0007.002` — 3 primitive(s), 10,086 verts, 40 morphs
  - `esf00900101_1_Group_0_Sub_3__esf_Cloth_Necklace_mesh0002.002` — 1 primitive(s), 2,292 verts, 22 morphs
  - `esf00900101_1_Group_0_Sub_6__esf_Cloth_BootsBase_mesh0005.002` — 3 primitive(s), 11,608 verts, 15 morphs
  - `esf00900101_1_Group_0_Sub_5__esf_Cloth_GauntletSocks_mesh00.001` — 1 primitive(s), 1,197 verts, 0 morphs
  - `esf00900102_1_Group_20_Sub_1__esf_Hair_Front_mesh0016.002` — 1 primitive(s), 543 verts, 0 morphs
  - `esf00900102_1_Group_120_Sub_1__esf_Hair_Front_mesh0017.002` — 1 primitive(s), 543 verts, 0 morphs
  - `esf00900101_1_Group_0_Sub_4__esf_Cloth_GauntletGlove_mesh00.001` — 2 primitive(s), 6,212 verts, 33 morphs
  - `esf00900101_1_Group_0_Sub_4__esf_Cloth_GauntletGlove_mesh00.003` — 1 primitive(s), 3,486 verts, 48 morphs
  - `esf00900102_1_Group_0_Sub_1__esf_Hair_BobCover_mesh0009.002` — 1 primitive(s), 590 verts, 0 morphs
  - `esf00900102_1_Group_0_Sub_2__esf_Hair_Layer00_mesh0010.002` — 1 primitive(s), 8,482 verts, 0 morphs
  - `esf00900102_1_Group_0_Sub_3__esf_Hair_Layer01_mesh0011.002` — 1 primitive(s), 2,118 verts, 0 morphs
  - `esf00900102_1_Group_0_Sub_4__esf_Hair_Bob_mesh0012.002` — 1 primitive(s), 1,788 verts, 0 morphs
  - `esf00900102_1_Group_0_Sub_5__esf_Hair_Long00_mesh0013.002` — 1 primitive(s), 1,550 verts, 0 morphs
  - `esf00900102_1_Group_0_Sub_6__esf_Hair_Flaway01_mesh0014.002` — 1 primitive(s), 1,640 verts, 0 morphs
  - `esf00900102_1_Group_0_Sub_7__esf_Hair_Layer02_mesh0015.002` — 1 primitive(s), 804 verts, 0 morphs
  - `esf00900202_1_Group_0_Sub_1__esf_Hair02_mesh0014.001` — 1 primitive(s), 2,808 verts, 1 morphs
  - `esf00900202_1_Group_0_Sub_2__esf_Hair00_mesh0015.001` — 1 primitive(s), 21,766 verts, 1 morphs
  - `esf00900202_1_Group_1_Sub_1__esf_Hair01_mesh0016.001` — 1 primitive(s), 5,328 verts, 0 morphs
  - `esf00900202_1_Group_1_Sub_2__esf_Hair04_mesh0019.001` — 1 primitive(s), 5,414 verts, 0 morphs
  - `esf00900202_1_Group_1_Sub_3__esf_Hair03_mesh0020.001` — 1 primitive(s), 2,676 verts, 0 morphs
  - `esf00900202_1_Group_1_Sub_4__esf_HairBand_mesh0021.001` — 1 primitive(s), 618 verts, 0 morphs
  - `esf00900000_1_Group_0_Sub_5__esf_HairEyebrow00_mesh0026.001` — 1 primitive(s), 8,198 verts, 51 morphs
  - `Lashes` — 2 primitive(s), 490 verts, 64 morphs
  - `bs_TearProjectionShape-2` — 1 primitive(s), 212 verts, 62 morphs
  - `esf00900201_1_Group_4_Sub_1__esf_Cloth_Gauntlet_mesh0010.001` — 1 primitive(s), 3,484 verts, 37 morphs
  - `esf00900201_1_Group_4_Sub_1__esf_Cloth_Gauntlet_mesh0010.003` — 1 primitive(s), 3,456 verts, 6 morphs
  - `esf00900201_1_Group_4_Sub_1__esf_Cloth_Gauntlet_mesh0010.006` — 1 primitive(s), 1,944 verts, 8 morphs
  - `esf00900201_1_Group_4_Sub_1__esf_Cloth_Gauntlet_mesh0010.002` — 1 primitive(s), 1,046 verts, 6 morphs
  - `esf00900101_1_Group_2_Sub_1__esf_Cloth_Jacket_mesh0007.001` — 1 primitive(s), 16,177 verts, 55 morphs
  - `esf00900101_1_Group_2_Sub_2__esf_Cloth_Pin_mesh0008.002` — 1 primitive(s), 122 verts, 0 morphs
  - `esf00900202_1_Group_20_Sub_1__esf_Hair01_mesh0017.001` — 1 primitive(s), 765 verts, 0 morphs
  - `esf00900201_1_Group_6_Sub_1__esf_Cloth_Leotard_mesh0013.007` — 1 primitive(s), 5,209 verts, 68 morphs
  - `geometry-2.001` — 2 primitive(s), 10,997 verts, 36 morphs
  - `geometry-1` — 2 primitive(s), 7,138 verts, 51 morphs
  - `esf00900202_1_Group_120_Sub_1__esf_Hair01_mesh0018.001` — 1 primitive(s), 767 verts, 0 morphs
  - `esf00900201_1_Group_2_Sub_1__esf_Cloth_Straps00_mesh0004.004` — 2 primitive(s), 2,310 verts, 10 morphs
  - `esf00900201_1_Group_2_Sub_1__esf_Cloth_Straps00_mesh0004.001` — 1 primitive(s), 2,512 verts, 24 morphs
  - `esf00900101_1_Group_0_Sub_2__esf_Cloth_Tights_mesh0001.002` — 1 primitive(s), 4,314 verts, 40 morphs
  - `esf00900101_1_Group_0_Sub_2__esf_Cloth_Tights_mesh0001.005` — 1 primitive(s), 4,314 verts, 35 morphs
  - `esf00900101_1_Group_0_Sub_2__esf_Cloth_Tights_mesh0001.001` — 1 primitive(s), 2,782 verts, 45 morphs
  - `esf00900101_1_Group_0_Sub_2__esf_Cloth_Tights_mesh0001.004` — 1 primitive(s), 2,782 verts, 47 morphs
  - `geometry-2` — 1 primitive(s), 1,660 verts, 38 morphs
- **Hair / eyes:** SF6 hair in many meshes: Bob / BobCover, Long00, Layer00/01/02, Flaway01, Front (×2), Hair00/01/02/03/04, HairBand. Hair materials (`Hair`, `Hair Main Outfit`) are FLAT in the GLB (no baseColor texture) even though hair albedo files exist beside the GLB in the worktree — the GLB itself does not carry them. Eyes: `Irises` textured, `Sclera` textured, `Cornea` / `Pupils` / `EyeMoisture` flat; `Lashes` mesh (64 morphs); `bs_TearProjectionShape-2` (62 morphs); eyebrow mesh `HairEyebrow00` (51 morphs).
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES — bare base present and textured.** SF6 body mesh `geometry-3` (241 morphs) + `geometry-2` / `geometry-2.001` / `geometry-1`; textured material `Genitalia`; nodes `Genitals`, `Anus`; images `Gens_T` (×2). Default body + active hair ARE in the GLB. Outfits are separate meshes (leotard, jacket, tights, boots, gauntlets, beret, straps) — the leotard/bikini/thong materials (`Cloth_Leotard`, `Bikini (Tacticool)`, `Thong`) are options over the base.

## What's missing / broken

- 12 morph names absent (alternate-variant meshes only — see name check; the Dick body mesh + Classic/Default hair were hidden at export). Hair untextured in the GLB. MODEL_NOTES.md open defects: renders pale/white in Godot although embedded textures sample correct skin tones (face (178,131,109), arms (214,174,155), legs (207,167,153)) — engine-side material issue; SF6 cloth/hair albedos are greyscale in the source itself; rig carries two pelvis-class bones. `properties` zero-face helper mesh not in GLB (non-visual). No animations in the GLB (0).

## Notes

- **MODEL_NOTES.md:** 276 bones (this file: 277 joints, 1 skin `Cammy Armature`), 22/22 UAL core, 1 export-missing (the `properties` helper).

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.

## Staged sources (STAGED-SOURCES lane, verified Dec 10 ~04:30 UTC)

- `first21/cammy/Cammy_textures.zip` — 251,498,567 B, SHA-256 `3ccee0399c79a53d1ddb9c1d81ab44367eafa1ff4776af2575ef8ef90d644b6d`, manifest MATCH. SmutBase, maker lynya, https://smutba.se/project/36330/, $0. Textures ONLY: 64 files listed (body maps, hair, leotard/cloth, G8F base maps). Full listing: `_sources/cammy_textures_listing.txt`.
- Model blend NOT in hand (expected 47,238,239 B, SHA `f9686d51…` — re-fetch in progress, batch B). From record (Batch C measurement): 5'11", bust 39.1, waist 26.0, hips 63.5, thighs 28.7, ~165 lb, bare base present.
- Staging: split pieces + manifest in `landing-staging/repo-pieces/cammy-textures/`; target `binaries-pieces/binaries-pieces/cammy-textures/`. Not landed — push flag-blocked.
