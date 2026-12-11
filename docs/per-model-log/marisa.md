# Marisa — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/marisa.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 269,496,780 B
- **SHA-256:** `fba0c127c03274bfea9b77e960a877c5a7864224934bf5d5f6aa53405d288541`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source: `first21/marisa/Marisa_model.blend`
- **Source size:** 79,381,953 B; **source SHA-256:** `e1d1193a50d88d9398146e30f45bdd07b36dc78c2731b2be8452f4fdac22f532`
- **Source counts — from record (SHA matched):** 25 meshes, 18 shape keys (4 muted), 877 bones, 36 images
- **Morph-name check — from record (SHA matched):** source 6 unique names → GLB 6 unique names; missing 0; GLB-only 0

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 14** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 20** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 6** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `LOD_1_Group_0_Sub_1__esf_Body00_mesh0000.006`: 4
  - `LOD_1_Group_1_Sub_4__esf_Costume00_mesh0005`: 1
  - `LOD_1_Group_1_Sub_4__esf_Costume00_mesh0005.002`: 1
  - `LOD_1_Group_1_Sub_1__esf_Costume05_mesh0001`: 1
  - `LOD_1_Group_2_Sub_1__esf_Costume01_mesh0004`: 1
  - `LOD_1_Group_1_Sub_4__esf_Costume00_mesh0005.001`: 1
  - `LOD_1_Group_0_Sub_4__esf_ClothB_MetalB_mesh0003`: 1
  - `LOD_1_Group_0_Sub_1__esf_ClothA_SuitJacket_mesh0000`: 1
  - `LOD_1_Group_0_Sub_6__esf_ClothB_ScarfB_mesh0005`: 1
  - `LOD_1_Group_0_Sub_3__esf_ClothA_Shirts_mesh0002`: 1
  - `LOD_1_Group_0_Sub_5__esf_ClothB_Pants_mesh0004`: 1

### Face keys

- **The file does not distinguish face keys from body keys.** All morphs live on merged body mesh(es); there is no separate head/face mesh carrying its own keys, so no file-separated face-key count exists. Do not invent one.
- **Keyword scan of morph names (indicative only, NOT a file count):** 1 distinct face-related names, 2 distinct body-related names. Sample face names: SurfaceDeform

## Rig

- **Skins:** 1 — `Rig.Body` (614 joints)
- **Joints (distinct, across all skins):** 614 (summed per-skin: 614; distinct is the true count when skins share joints)
- **Nodes:** 637

## Materials / textures

- **Materials:** 18; **with baseColor texture:** 17; **flat colour only:** 1
- **Textured materials:** `Body`, `esf_Hair01`, `esf_EyeLash00`, `esf_Eye00`, `esf_EyeShadow00`, `esf_Head00`, `esf_Mouth00`, `esf_Costume00`, `esf_Costume01`, `ClothB_Belt`, `ClothB_Glasses`, `ClothA_Jacket`, `ClothB_Jewels`, `ClothB_Mocassini`, `ClothB_Scarf`, `ClothA_Shirt`, `ClothB_Pants`
- **Flat materials:** `esf_EyeTear00`
- **Images embedded:** 25 (248,573,779 B total)
- **Image sizes:** {"['PNG', 4096, 4096]": 18, "['PNG', 2048, 2048]": 5, "['PNG', 1024, 1024]": 1, "['PNG', 1024, 256]": 1}
- **Image names:** `Marisa_1_DefaultMaterial_Normal.1001`, `Marisa_1_DefaultMaterial_Diffuse.1001`, `Marisa_1_DefaultMaterial_Glossiness.1001`, `esf017_001_02_hair_nrrc.texout`, `esf017_001_02_hair_albd.texout-esf017_001_02_hair_atos.texout`, `esf017_001_02_hair_nrrc.texout`, `esf017_000_00_eye_1_cmask.texout`, `esf017_000_00_eyeshadow_alba.texout`, `esf017_000_00_head_nrrc.texout`, `esf017_000_00_head_2_cmask.texout`, `esf017_000_00_head_nrrc.texout`, `esf017_000_00_head_albd.texout`, `esf017_001_01_clotha_sa_blenda_nrrc.texout`, `esf017_001_01_clotha_2_cmask.texout`, `esf017_001_01_clotha_2_cmask.texout-esf017_001_01_clotha_albd.texout`, `esf017_001_01_clothb_albd.texout`, `esf017_001_01_clothb_nrrc.texout`, `esf017_001_01_clothb_albd.texout-esf017_001_01_clothb_nrrc.texout`, `esf017_002_01_clothb_nrrc.texout`, `esf017_002_01_clothb_2_cmask.texout`, `esf017_002_01_clothb_albd.texout`, `esf017_002_01_clotha_sa_blenda_nrrc.texout`, `esf017_002_01_clotha_albd.texout`, `esf017_002_01_clothb_albd.texout`, `esf017_002_01_clothb_albd.texout`

## Contents

- **Meshes:** 22 (187,384 verts total)
  - `LOD_1_Group_0_Sub_1__esf_Body00_mesh0000.006` — 1 primitive(s), 26,151 verts, 4 morphs
  - `LOD_1_Group_0_Sub_3__esf_Eyebrows00_mesh0002` — 1 primitive(s), 1,152 verts, 0 morphs
  - `LOD_1_Group_0_Sub_2__esf_EyeLash00_mesh0001` — 1 primitive(s), 1,340 verts, 0 morphs
  - `LOD_1_Group_0_Sub_6__esf_Eye00_mesh0005` — 1 primitive(s), 948 verts, 0 morphs
  - `LOD_1_Group_0_Sub_4__esf_EyeShadow00_mesh0003` — 1 primitive(s), 84 verts, 0 morphs
  - `LOD_1_Group_0_Sub_7__esf_EyeTear00_mesh0006` — 1 primitive(s), 414 verts, 0 morphs
  - `LOD_1_Group_0_Sub_1__esf_Head00_mesh0000` — 1 primitive(s), 9,513 verts, 0 morphs
  - `LOD_1_Group_0_Sub_5__esf_Mouth00_mesh0004` — 1 primitive(s), 5,209 verts, 0 morphs
  - `LOD_1_Group_1_Sub_4__esf_Costume00_mesh0005` — 2 primitive(s), 4,642 verts, 1 morphs
  - `LOD_1_Group_1_Sub_4__esf_Costume00_mesh0005.002` — 2 primitive(s), 11,952 verts, 1 morphs
  - `LOD_1_Group_20_Sub_2__esf_Hair03_mesh0002` — 1 primitive(s), 28,544 verts, 0 morphs
  - `LOD_1_Group_1_Sub_1__esf_Costume05_mesh0001` — 1 primitive(s), 3,484 verts, 1 morphs
  - `LOD_1_Group_2_Sub_1__esf_Costume01_mesh0004` — 2 primitive(s), 6,868 verts, 1 morphs
  - `LOD_1_Group_1_Sub_4__esf_Costume00_mesh0005.001` — 2 primitive(s), 18,942 verts, 1 morphs
  - `LOD_1_Group_0_Sub_4__esf_ClothB_MetalB_mesh0003` — 1 primitive(s), 2,724 verts, 1 morphs
  - `LOD_1_Group_20_Sub_4__esf_ClothB_Glass_mesh0005` — 1 primitive(s), 4,702 verts, 0 morphs
  - `LOD_1_Group_0_Sub_1__esf_ClothA_SuitJacket_mesh0000` — 2 primitive(s), 13,998 verts, 1 morphs
  - `LOD_1_Group_0_Sub_2__esf_ClothB_MetalA_mesh0001` — 1 primitive(s), 17,612 verts, 0 morphs
  - `LOD_1_Group_0_Sub_4__esf_ClothB_MetalB_mesh0003.002` — 1 primitive(s), 2,222 verts, 0 morphs
  - `LOD_1_Group_0_Sub_6__esf_ClothB_ScarfB_mesh0005` — 1 primitive(s), 11,046 verts, 1 morphs
  - `LOD_1_Group_0_Sub_3__esf_ClothA_Shirts_mesh0002` — 2 primitive(s), 10,663 verts, 1 morphs
  - `LOD_1_Group_0_Sub_5__esf_ClothB_Pants_mesh0004` — 1 primitive(s), 5,174 verts, 1 morphs
- **Hair / eyes:** Hair mesh `LOD_1_Group_20_Sub_2__esf_Hair03_mesh0002`; `esf_Hair01` material textured (`esf017_001_02_hair_albd` image). Eyes: `esf_Eye00` mesh, `esf_Eye00` material textured (iris in the eye albedo); `esf_EyeLash00` textured, `esf_EyeShadow00` textured, `esf_EyeTear00` flat; eyebrow mesh `esf_Eyebrows00`.
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES — bare base present and textured, proven by the body mesh's own morph names.** Body mesh `LOD_1_Group_0_Sub_1__esf_Body00_mesh0000.006` carries exactly 4 morphs named `Costume1`, `Costume2`, `AnusOpen`, `VaginaOpen` — genital geometry exists in the body mesh. Nodes include `Clitoris`. Skin material `Body` textured (RE-Engine `_albd` maps carried). Costume is separate meshes (suit jacket, shirt, pants, scarf, belt, glasses, jewels, mocassini).

## What's missing / broken

- Nothing missing by name (6/6). Only 6 unique morph names in the whole file — Marisa is nearly morph-free (RE-Engine source: 18 source keys, 4 muted). MODEL_NOTES.md flag: costume reads light grey in the audit render although the maker's `_albd` maps are carried — flagged for an in-game look before calling it a defect. No animations in the GLB (0). Source rig 877 bones → GLB 614 joints (single skin `Rig.Body`) — recorded reduction.

## Notes

- **MODEL_NOTES.md:** 615 bones in the Match-1 table (this file: 614 joints), 22/22 UAL core, 0 missing.

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
