# Valentina — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane — but see the texture defect below.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/valentina.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 176,689,040 B
- **SHA-256:** `c170a8b3dc7f5fc4fd99c7e8c2a34fb583c51dd17e00cb5bb55fb3c3e00138b1`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source: `first21/valentina/valentina.blend`
- **Source size:** 102,237,992 B; **source SHA-256:** `03ec5b9cf318130857999fa344648977dcbc7ac761cd0de1baf36a9416421749`
- **Source counts — from record (SHA matched):** 114 meshes, 809 shape keys (0 muted), 579 bones, 58 images
- **Morph-name check — from record (SHA matched):** source 642 unique names → GLB 642 unique names; missing 0; GLB-only 0

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 809** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 3408** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 642** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `G9EyebrowFibers`: 53
  - `Genesis9Eyelashes`: 56
  - `Genesis9Eyes`: 1
  - `Genesis9`: 634
  - `Genesis9Mouth`: 8
  - `Genesis9Tear`: 56
  - `dressmini_fr1_019_slim_high_full/geom00_0`: 1

### Face keys

- **Separate face meshes carry 174 morphs:** `G9EyebrowFibers` (53), `Genesis9Eyelashes` (56), `Genesis9Eyes` (1), `Genesis9Mouth` (8), `Genesis9Tear` (56)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 214 distinct face-related names, 240 distinct body-related names. Sample face names: FACSDetails_facs_bs_BIU_BOULeft_HD2, FACSDetails_facs_bs_BIU_BOURight_HD2, FACSDetails_facs_bs_BrowDownLeft_HD2, FACSDetails_facs_bs_BrowDownRight_HD2, FACSDetails_facs_bs_BrowInnerUpLeft_HD2, FACSDetails_facs_bs_BrowInnerUpRight_HD2, FACSDetails_facs_bs_BrowOuterUpLeft_HD2, FACSDetails_facs_bs_BrowOuterUpRight_HD2, FACSDetails_facs_bs_BrowSqueezeLeft_HD2, FACSDetails_facs_bs_BrowSqueezeRight_HD2, FACSDetails_facs_bs_CheekSquintLeft_HD2, FACSDetails_facs_bs_CheekSquintRight_HD2

## Rig

- **Skins:** 1 — `Valentina` (266 joints)
- **Joints (distinct, across all skins):** 266 (summed per-skin: 266; distinct is the true count when skins share joints)
- **Nodes:** 278

## Materials / textures

- **Materials:** 21; **with baseColor texture:** 3; **flat colour only:** 18
- **Textured materials:** `Eyelashes Lower-1`, `watchcrowex_fr1_001_regular_ws00_full/shader01_1f747353`, `shader01_1f747353`
- **Flat materials:** `Eyebrows_Primary-1`, `Eyebrows_Secondary-1`, `aaMetal01`, `EyeMoisture Left-1.002`, `Eye Left-1.002`, `Fingernails`, `Valentina Skin - Legs`, `Valentina Skin - Arms`, `Valentina Skin - Body`, `Valentina Skin - Head`, `Mouth`, `Teeth`, `Tear-1`, `dressmini_fr1_019_slim_high_full/shader00_d5ed50f4`, `necklacefestoon_fr1_001_regular_ws02_full/shader01_d5ed50f4`, `aaMetal01.002`, `shoescourts_fr1_003_low_hh_full/shader00_d5ed50f4`, `shader00_7574b09b`
- **Images embedded:** 1 (177 B total)
- **Image sizes:** {"['PNG', 1, 1]": 1}
- **Image names:** `Image`

## Contents

- **Meshes:** 11 (139,438 verts total)
  - `G9EyebrowFibers` — 2 primitive(s), 81,902 verts, 53 morphs
  - `piercingsdrop_fr1_001_ear_c_ws00_full/geom00_0.001` — 1 primitive(s), 696 verts, 0 morphs
  - `Genesis9Eyelashes` — 1 primitive(s), 2,028 verts, 56 morphs
  - `Genesis9Eyes` — 2 primitive(s), 2,216 verts, 1 morphs
  - `Genesis9` — 5 primitive(s), 37,477 verts, 634 morphs
  - `Genesis9Mouth` — 2 primitive(s), 5,976 verts, 8 morphs
  - `Genesis9Tear` — 1 primitive(s), 280 verts, 56 morphs
  - `dressmini_fr1_019_slim_high_full/geom00_0` — 2 primitive(s), 3,134 verts, 1 morphs
  - `Solid Ring` — 1 primitive(s), 735 verts, 0 morphs
  - `shoescourts_fr1_003_low_hh_full/geom00_0` — 1 primitive(s), 1,630 verts, 0 morphs
  - `watchcrowex_fr1_001_regular_ws00_full/geom01_79910` — 3 primitive(s), 3,364 verts, 0 morphs
- **Hair / eyes:** **NO hair mesh in the GLB.** Mesh list is `Genesis9` + face meshes + dress/shoes/watch/jewellery only — the Genesis 9 base figure ships bald and no hair was carried. Eyes: `Genesis9Eyes` mesh (1 morph, `facs_bs_EyePupilsDilate`); `Eye Left-1.002` / `EyeMoisture Left-1.002` flat; `Eyelashes Lower-1` textured; `G9EyebrowFibers` mesh (53 morphs) + `Genesis9Eyelashes` (56) + `Genesis9Tear` (56) + `Genesis9Mouth` (8, tongue/jaw) — the face meshes ARE separate here (see face keys).
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES geometrically — bare base present, effectively UNTEXTURED in this GLB.** Genesis 9 body mesh `Genesis9` (634 morphs, FACS face + body morphs); nodes `clitoris`, `clitzilla01`–`clitzilla14`, `anus_01`/`anus_02`, `rectum_01`–`rectum_04`; but only 3/21 materials have a baseColor texture and the GLB carries exactly ONE image, a 1×1 px 177-byte placeholder named `Image`. The skin materials (`Valentina Skin - Body/Head/Arms/Legs`) are all flat-colour. Outfit is separate meshes (mini dress, court shoes, watch, earrings, necklace, rings).

## What's missing / broken

- Texture loss is the defect: 58 source images → 1 placeholder image in the GLB (same class as Karlach/Lucia/Sindel/Thrud). No hair at all in the GLB. Nothing missing by morph name (642/642). No animations in the GLB (0).

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
