# Menat — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/menat.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 232,891,900 B
- **SHA-256:** `198ec4f6e63cc2d490d7fd40483ee9100231bd957d47e5ead925f9367942ca0e`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source SHA-256 `af317f3c324c80a044cc538f6485db1aa9e7c0861b098f63feafcc9409240411` (120,784,102 B) — file path not re-matched on disk in EXPORT-REPORT
- **Source size:** 120,784,102 B; **source SHA-256:** `af317f3c324c80a044cc538f6485db1aa9e7c0861b098f63feafcc9409240411`
- **Source counts — from record (SHA matched):** 169 meshes, 976 shape keys (0 muted), 763 bones, 64 images
- **Morph-name check — from record (SHA matched):** source 246 unique names → GLB 245 unique names; missing 1; GLB-only 0. Missing: Basic

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 700** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 4972** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 245** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `CP_Menat Crown`: 31
  - `CP_Menat Hair`: 31
  - `CP_Menat Eyelashes`: 78
  - `geometry.005`: 237
  - `Lashes`: 84
  - `Menat Arm Shaw`: 90
  - `Menat Belt`: 32
  - `Menat Glove`: 64
  - `Menat Legging`: 23
  - `Menat Suit`: 1
  - `Menat Suit Bottom1`: 29

### Face keys

- **Separate face meshes carry 162 morphs:** `CP_Menat Eyelashes` (78), `Lashes` (84)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 104 distinct face-related names, 27 distinct body-related names. Sample face names: MCM_facs_BDL_xBIU, MCM_facs_BDR_xBIU, PHMEyelashesCurl, PHMEyelashesHideLayer1, PHMEyelashesHideLayer2, PHMEyelashesLengthLower, PHMEyelashesLengthUpper, PHMEyelashesTopPoint, PHMEyesCorneaBulge, eJCMFrown_HD_div2, eJCMSmileFullFace_HD_div2, eJCMSmileOpenFullFace_HD_div2

## Rig

- **Skins:** 3 — `CP_Menat Crown.001` (22 joints); `CP_Menat Hair.001` (22 joints); `CP_Menat` (216 joints)
- **Joints (distinct, across all skins):** 260 (summed per-skin: 260; distinct is the true count when skins share joints)
- **Nodes:** 278

## Materials / textures

- **Materials:** 34; **with baseColor texture:** 30; **flat colour only:** 4
- **Textured materials:** `24_metals_0.8_0_0-3`, `25_hair_1_0_0-1`, `25_+hairalpha_1_0_0-1`, `24_skin_0.2_0_0-1`, `Torso_Menat`, `Face_menat`, `Lips-3`, `Teeth-3.001`, `Legs_Chunli`, `EyeSocket-3.001`, `Arms_Chunli`, `Pupils-3`, `Fingernails-3.001`, `Irises-3`, `Sclera-3`, `Toenails-3.001`, `Genitalia_Chunli`, `24_+arm_shawl_0.4_0_0-1`, `24_+rope.met_0.5_0_0-1`, `24_+rope_0.3_0_0-1`, `25_+lower_shawl_0.2_0_0-1`, `24_+collar_0.5_0_0-1`, `24_+crown_0.5_0_0-1`, `24_-crown_2_0.5_0_0-1`, `24_leggingsgloves_0.2_0_0-3`, `24_metal_0.5_0_0-1`, `24_leggingsgloves_0.2_0_0-2`, `24_+Suit_0.2_0_0-1`, `24_-Suit_0.2_0_0-2`, `24_-Suit_0.2_0_0-3`
- **Flat materials:** `EyeMoisture-4`, `Cornea-3.001`, `EyeMoisture-5`, `Eyelashes-1.001`
- **Images embedded:** 26 (182,752,429 B total)
- **Image sizes:** {"['PNG', 4096, 4096]": 4, "['PNG', 2048, 2048]": 8, "['PNG', 512, 2048]": 1, "['PNG', 256, 1024]": 1, "['JPEG', 2048, 2048]": 3, "['JPEG', 4096, 4096]": 9}
- **Image names:** `CT_Z23_03_NORMAL_01`, `CT_Z23_03_COLOR_01`, `CT_Z23_03_COLOR_01_Skin-CT_Z23_03_COLOR_01_SkinAO`, `CT_Z23_03_NORMAL_02`, `CT_Z23_03_COLOR_02-CT_Z23_03_COLOR_02AO`, `CT_Z23_03_COLOR_01 Skin`, `MDBD_Blood_BaseColor`, `G8FBaseMouthMapB_1005`, `G8FBaseMouthMapD_1005`, `Face-G`, `Face-B`, `Face-C`, `G8FBaseEyesB_1007`, `Eye-1`, `G8FBaseArmsMapB_1004`, `G8FBaseArmsMapS_1004`, `Arms-C`, `G8FBaseLegsMapS_1003`, `G8FBaseLegsMapB_1003`, `Legs-C`, `ct_z23_01_normal_01`, `ct_z23_01_color_01-ct_z23_01_color_skin_01_1`, `ct_z23_01_color_01_m`, `ct_z23_01_color_01`, `ct_z23_01_normal_02`, `ct_z23_01_color_02`

## Contents

- **Meshes:** 15 (100,013 verts total)
  - `CP_Menat Crown` — 1 primitive(s), 6,969 verts, 31 morphs
  - `CP_Menat Hair` — 2 primitive(s), 6,301 verts, 31 morphs
  - `CP_Menat Eyelashes` — 1 primitive(s), 2,560 verts, 78 morphs
  - `geometry.005` — 18 primitive(s), 22,225 verts, 237 morphs
  - `Lashes` — 2 primitive(s), 490 verts, 84 morphs
  - `Menat Arm Shaw` — 1 primitive(s), 1,598 verts, 90 morphs
  - `Menat Belt` — 3 primitive(s), 5,327 verts, 32 morphs
  - `Menat Collar` — 1 primitive(s), 2,509 verts, 0 morphs
  - `Menat Crown 1` — 1 primitive(s), 459 verts, 0 morphs
  - `Menat Crown 2` — 1 primitive(s), 578 verts, 0 morphs
  - `Menat Glove` — 2 primitive(s), 8,978 verts, 64 morphs
  - `Menat Legging` — 1 primitive(s), 2,558 verts, 23 morphs
  - `Menat Suit` — 1 primitive(s), 22,814 verts, 1 morphs
  - `Menat Suit Bottom1` — 1 primitive(s), 6,886 verts, 29 morphs
  - `Menat Suit Top` — 1 primitive(s), 9,761 verts, 0 morphs
- **Hair / eyes:** Hair mesh `CP_Menat Hair` (31 morphs); hair materials `25_hair_1_0_0-1` / `25_+hairalpha_1_0_0-1` textured. Eyes: `Irises-3` textured, `Cornea-3.001` flat, `EyeMoisture` flat; `Lashes` mesh (84 morphs) + `CP_Menat Eyelashes` mesh (78 morphs), `Eyelashes-1.001` flat; crown meshes `CP_Menat Crown` / `Menat Crown 1` / `Menat Crown 2`.
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES — bare base present and textured.** Body mesh `geometry.005` (237 morphs); textured material `Genitalia_Chunli`; nodes `Genitals`, `Anus`; skin images include G8F base maps (`G8FBaseLegsMapB_1003`, `G8FBaseArmsMapB_1004`) + `Face-G` / `Face-B` / `Face-C`, `Arms-C`, `Legs-C`. Outfit is separate meshes (Menat Suit / Suit Top / Suit Bottom1, Legging, Glove, Belt, Collar, Arm Shaw, crowns).

## What's missing / broken

- 1 morph name absent (Basic — basis key, not a loss). Source 976 total keys across 169 meshes vs GLB comparable 700 across 15 meshes — the gap is mesh merging (same key names repeated per source mesh), not lost morphs: the unique-name check is 245/246. No animations in the GLB (0). Source rig 763 bones → GLB 260 distinct joints across 3 skins (`CP_Menat` 216 + hair 22 + crown 22) — recorded reduction.

## Notes

- **MODEL_NOTES.md:** 216 bones in the Match-1 table (this file: 260 distinct joints across 3 skins), 22/22 UAL core, 0 missing.

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
