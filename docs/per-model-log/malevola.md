# Malevola — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane. Hub girl.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/malevola.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 197,490,084 B
- **SHA-256:** `5a0dc7c4b63e353d782a527e2db7e92dcd4da9396368000a719542b9197c0f6d`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source: `first21/malevola/Malevola_model.blend`
- **Source size:** 30,160,427 B; **source SHA-256:** `a9e27063227e13cbfb05526cdd4db803cd493fe26229b0b0d56e77f3784d0702`
- **Source counts — from record (SHA matched):** 223 meshes, 672 shape keys (4 muted), 731 bones, 42 images
- **Morph-name check — from record (SHA matched):** source 552 unique names → GLB 550 unique names; missing 2; GLB-only 0. Missing: Basis (do not delete), Basis Old (do not delete)

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 668** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 6582** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 550** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `Genesis8_1Female`: 535
  - `Tiny Eye 1.003`: 13
  - `Tiny Eye 1.001`: 13
  - `Genesis8_1FemaleEyelashes`: 51
  - `Hairs_10892`: 1
  - `EyebrowFibers.001`: 2
  - `Outfits_27775.001`: 2
  - `Outfits_27775`: 2
  - `Female 8_1 Tear`: 49

### Face keys

- **Separate face meshes carry 128 morphs:** `Tiny Eye 1.003` (13), `Tiny Eye 1.001` (13), `Genesis8_1FemaleEyelashes` (51), `EyebrowFibers.001` (2), `Female 8_1 Tear` (49)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 112 distinct face-related names, 241 distinct body-related names. Sample face names: Iris · Grow, Iris · Oval, Iris · Shrink, Iris · Square, Lips, MCM_facs_BDL_xBIU, MCM_facs_BDR_xBIU, PHMBrowCompression_HD_div2, PHMCheeksDimpleCreaseL_HD_div2, PHMCheeksDimpleCreaseR_HD_div2, PHMNoseCompression_HD_div2, Pupil · Cat

## Rig

- **Skins:** 1 — `Rig` (197 joints)
- **Joints (distinct, across all skins):** 197 (summed per-skin: 197; distinct is the true count when skins share joints)
- **Nodes:** 210

## Materials / textures

- **Materials:** 25; **with baseColor texture:** 16; **flat colour only:** 9
- **Textured materials:** `Sword-3`, `Face`, `EyeSocket`, `Teeth`, `Arms`, `Fingernails`, `Body`, `Tail`, `Pussy`, `Anus`, `Legs`, `Toenails`, `Body-5`, `Hair-1`, `Outfit-2`, `Outfit-3`
- **Flat materials:** `Lips`, `Tiny Iris 1.3 (Simple Blackout)`, `Tiny Sclera 1.3 (Simple Blackout)`, `Eyelashes-1`, `Hairs2-1`, `Hairs1-1`, `Eyebrows_Secondary-1.001`, `Eyebrows_Primary-1.001`, `Tear-1`
- **Images embedded:** 22 (135,136,676 B total)
- **Image sizes:** {"['PNG', 4096, 4096]": 10, "['JPEG', 4096, 4096]": 8, "['JPEG', 2048, 2048]": 3, "['PNG', 1024, 1024]": 1}
- **Image names:** `Sword_BaseColor`, `G8FBaseFaceMapS_1001`, `G8FBaseFaceMapB_1001`, `Face`, `G8FBaseMouthMapB_1005`, `G8FBaseMouthMapD_1005`, `G8FBaseArmsMapS_1004`, `G8FBaseArmsMapB_1004`, `Arms`, `G8FBaseTorsoMapS_1002`, `G8FBaseTorsoMapB_1002`, `Torso 2`, `Body_Roughness`, `Tail`, `G8FBaseLegsMapS_1003`, `G8FBaseLegsMapB_1003`, `Legs`, `G8_1FEyelashesNM`, `Body_Normal`, `Body_BaseColor`, `Hair_Color`, `Outfit_BaseColor-Outfit_Opacity`

## Contents

- **Meshes:** 12 (144,800 verts total)
  - `Sword-2` — 1 primitive(s), 2,335 verts, 0 morphs
  - `Genesis8_1Female` — 12 primitive(s), 21,467 verts, 535 morphs
  - `Tiny Eye 1.003` — 2 primitive(s), 594 verts, 13 morphs
  - `Tiny Eye 1.001` — 2 primitive(s), 594 verts, 13 morphs
  - `Genesis8_1FemaleEyelashes` — 1 primitive(s), 1,128 verts, 51 morphs
  - `Hairs_10892` — 2 primitive(s), 16,198 verts, 1 morphs
  - `Heels_4011` — 1 primitive(s), 4,543 verts, 0 morphs
  - `Hair 1_23424` — 2 primitive(s), 23,424 verts, 0 morphs
  - `EyebrowFibers.001` — 2 primitive(s), 45,961 verts, 2 morphs
  - `Outfits_27775.001` — 1 primitive(s), 18,659 verts, 2 morphs
  - `Outfits_27775` — 1 primitive(s), 9,685 verts, 2 morphs
  - `Female 8_1 Tear` — 1 primitive(s), 212 verts, 49 morphs
- **Hair / eyes:** Hair meshes `Hair 1_23424` + `Hairs_10892`; `Hair-1` material textured (`Hair_Color` image); `Hairs1-1` / `Hairs2-1` flat. Eyes: `Tiny Eye 1.001` / `.003` meshes (13 morphs each); iris material `Tiny Iris 1.3 (Simple Blackout)` flat, sclera flat; `Genesis8_1FemaleEyelashes` mesh (51 morphs), `Eyelashes-1` flat; `Female 8_1 Tear` mesh (49 morphs); eyebrow fibers flat. Sword prop (`Sword-2` mesh, `Sword_BaseColor` 4096×4096 image) + heels + outfit meshes (`Outfits_27775` / `.001`).
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES — bare base present and textured.** Genesis 8.1 Female body mesh `Genesis8_1Female` (535 morphs); textured materials `Body`, `Body-5`, `Pussy`, `Anus`, `Face`, `Legs`, `Arms`; nodes `Vagina`, `Clitoris`, `Left/Right Small Labia 1–4`, `Rectum`; images include G8F base maps (`G8FBaseFaceMapB_1001`, `G8FBaseTorsoMapB_1002`, `G8FBaseLegsMapB_1003`, `G8FBaseArmsMapB_1004`) + `Body_BaseColor` / `Body_Normal`. Tail mesh/material present (`Tail`).

## What's missing / broken

- 2 morph names absent (Basis / Basis Old — basis keys, not a loss). 1 source-missing texture (MODEL_NOTES.md: Cyrillic-named shirt print `Адик 3 полоски` genuinely absent from the source pack). Source rig 731 bones → GLB 197 joints (single skin `Rig`) — recorded reduction. No animations in the GLB (0).

## Notes

- **MODEL_NOTES.md:** 197 bones, 22/22 UAL core, 0 export-missing / 1 source-missing (the shirt print above).

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
