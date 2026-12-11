# Laura Matsuda — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane. Hub girl; Laura animates in the fighter (MODEL_NOTES.md: 3-hit combo + rope bounce proof, `screenshots/laura_fight_proof.png`).
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/laura_matsuda.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 96,042,924 B
- **SHA-256:** `5262ba91d206fbaaf0a3e1aa0abbec3f87c5ddeafca8f73bf13e06a2481a089c`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source: `first21/laura-matsuda/Laura-Matsuda_model.blend`
- **Source size:** 209,575,878 B; **source SHA-256:** `c5aaaa7d5482f7eaa925dc986bbbb1c1c73ba84de28a28021d3a2664f3de307b`
- **Source counts — from record (SHA matched):** 427 meshes, 60 shape keys (4 muted), 1,123 bones, 47 images
- **Morph-name check — from record (SHA matched):** source 50 unique names → GLB 47 unique names; missing 3; GLB-only 0. Missing: DefaultShape, Height, Width — all three live only on 0-poly rig-widget meshes (WGT.EyeMaster.002, WGT.Foot.*) and are correctly not exported

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 56** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 260** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 47** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `laura_body`: 1
  - `Body`: 40
  - `laura_body.003`: 1
  - `L.Pants`: 2
  - `L.Top`: 2
  - `LA..Top`: 1
  - `LB. Stomach`: 1
  - `LS.Shirt`: 2
  - `laura_body.006`: 1
  - `Eyes`: 3
  - `laura_body.001`: 1
  - `mesh.003`: 1

### Face keys

- **Separate face meshes carry 3 morphs:** `Eyes` (3)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 3 distinct face-related names, 13 distinct body-related names. Sample face names: Close Iris, Eye Size, Open Iris

## Rig

- **Skins:** 2 — `Rig_2.0` (201 joints); `metarig` (174 joints)
- **Joints (distinct, across all skins):** 375 (summed per-skin: 375; distinct is the true count when skins share joints)
- **Nodes:** 414

## Materials / textures

- **Materials:** 34; **with baseColor texture:** 18; **flat colour only:** 16
- **Textured materials:** `Body.1001`, `Body.1002`, `Body.1003`, `Body.1004`, `Glasses`, `Original Cloth`, `Pants`, `Top`, `Neckless`, `Alternative Shoes`, `Alternative Outfit`, `Bikini`, `LB.Blouse`, `Beach Earrings Feathers`, `Beach Shoes`, `Beach Flowers`, `24_+shirt_0.3_0_0`, `Socks`
- **Flat materials:** `Head`, `Laura Metal`, `Fingernails`, `Toenails`, `Lenses`, `Chain`, `Hair`, `Laura Gold`, `Bikin`, `Pearls`, `Long Socks`, `Procedural Eye`, `ProceduralCornea`, `Set`, `Socks.002`, `Socks Holes`
- **Images embedded:** 30 (76,859,783 B total)
- **Image sizes:** {"['PNG', 1024, 1024]": 7, "['JPEG', 852, 480]": 1, "['PNG', 852, 480]": 1, "['JPEG', 4096, 4096]": 4, "['JPEG', 2048, 2048]": 4, "['PNG', 2048, 2048]": 9, "['JPEG', 1024, 1024]": 1, "['JPEG', 800, 800]": 1, "['PNG', 800, 800]": 1, "['JPEG', 720, 720]": 1}
- **Image names:** `tedxaboc_1024_Roughness`, `watter_drop`, `SSS.1001`, `watter_drop`, `SSS.1002`, `SSS.1003`, `SSS.1004`, `CT_Z0E_10_NORMAL_01`, `CT_Z0E_10_COLOR_01`, `CT_LAR_01_NORMAL`, `CT_LAR_01_COLOR`, `CT_LAR_01_S`, `CT_LAR_01_S`, `CT_DC9_02_NORMAL`, `CT_DC9_02_COLOR`, `CT_DC9_02_SPEC`, `CT_Z0E_10_S_01`, `CT_Z0E_10_S_01`, `CT_Z0E_10_NORMAL_02`, `CT_Z0E_10_COLOR_02`, `CT_Z0E_10_S_02`, `Bump Fabric`, `Bump Fabric`, `CT_LAR_04_NORMAL_01`, `CT_LAR_04_COLOR_01`, `CT_LAR_04_SPEC_01`, `Heart`, `Socks_N`, `Tracer Socks D`, `Short Socks R`

## Contents

- **Meshes:** 37 (105,967 verts total)
  - `laura_body` — 2 primitive(s), 6,285 verts, 1 morphs
  - `Body` — 6 primitive(s), 20,784 verts, 40 morphs
  - `LB.Glasses` — 2 primitive(s), 1,002 verts, 0 morphs
  - `Object_10.003` — 1 primitive(s), 182 verts, 0 morphs
  - `laura_body.003` — 1 primitive(s), 2,279 verts, 1 morphs
  - `laura_hair1` — 1 primitive(s), 7,370 verts, 0 morphs
  - `L.Bracelet` — 2 primitive(s), 3,912 verts, 0 morphs
  - `L.Pants` — 1 primitive(s), 7,327 verts, 2 morphs
  - `L.Socks` — 1 primitive(s), 1,308 verts, 0 morphs
  - `L.Top` — 1 primitive(s), 2,967 verts, 2 morphs
  - `LA..Neckless` — 2 primitive(s), 496 verts, 0 morphs
  - `LA..Shoes` — 1 primitive(s), 2,135 verts, 0 morphs
  - `LA..Short` — 2 primitive(s), 2,560 verts, 0 morphs
  - `LA..Top` — 1 primitive(s), 2,267 verts, 1 morphs
  - `LA.Panty` — 1 primitive(s), 1,054 verts, 0 morphs
  - `LB. Bra` — 1 primitive(s), 1,333 verts, 0 morphs
  - `LB. Stomach` — 1 primitive(s), 159 verts, 1 morphs
  - `LB.Bikini` — 2 primitive(s), 1,452 verts, 0 morphs
  - `LB.Blouse` — 1 primitive(s), 2,027 verts, 0 morphs
  - `LB.Bra` — 2 primitive(s), 2,206 verts, 0 morphs
  - `LB.Bracelet` — 2 primitive(s), 787 verts, 0 morphs
  - `LB.Earrings` — 3 primitive(s), 4,446 verts, 0 morphs
  - `LB.Panty` — 1 primitive(s), 1,054 verts, 0 morphs
  - `LB.Shoes` — 3 primitive(s), 2,673 verts, 0 morphs
  - `Long Socks` — 1 primitive(s), 3,400 verts, 0 morphs
  - `LS.Anklets` — 1 primitive(s), 1,833 verts, 0 morphs
  - `LS.Shirt` — 1 primitive(s), 4,957 verts, 2 morphs
  - `laura_body.006` — 1 primitive(s), 2,216 verts, 1 morphs
  - `Eyes` — 2 primitive(s), 2,778 verts, 3 morphs
  - `laura_body.001` — 1 primitive(s), 434 verts, 1 morphs
  - `laura_hair1.001` — 1 primitive(s), 164 verts, 0 morphs
  - `Plane` — 1 primitive(s), 18 verts, 0 morphs
  - `Socks` — 1 primitive(s), 4,212 verts, 0 morphs
  - `mesh.003` — 1 primitive(s), 2,324 verts, 1 morphs
  - `RetopoFlow.003` — 1 primitive(s), 2,180 verts, 0 morphs
  - `RetopoFlow.004` — 1 primitive(s), 2,224 verts, 0 morphs
  - `LS.Earrings` — 2 primitive(s), 1,162 verts, 0 morphs
- **Hair / eyes:** Hair meshes `laura_hair1` + `laura_hair1.001`; `Hair` material is flat (no baseColor texture). Eyes: `Eyes` mesh (3 morphs); `Procedural Eye` / `ProceduralCornea` materials flat; glasses `LB.Glasses`, earrings (`LB.Earrings`, `LS.Earrings`), necklace, bracelet, anklets as accessories.
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES — bare base present and textured.** Body meshes `laura_body` / `laura_body.001` / `.003` / `.006` + `Body` (40 morphs, incl. Voluptuous / Pear Figure / Heavy per the prior counts file); textured skin materials `Body.1001`–`Body.1004` (UDIM tiles); outfits are separate meshes (`LB.Bra`, `LB.Panty`, `LB.Bikini`, `LB.Blouse`, `L.Top`, `L.Pants`, `LA..Top`, `LA..Short`, `LA.Panty`, `LS.Shirt`, socks, shoes). No genital mesh/material is NAMED in the GLB — the bare-base evidence is the separate textured body meshes + outfit meshes, not a genital part name; say so plainly.

## What's missing / broken

- 3 morph names absent (widget-only, correctly not exported). 2 accessory meshes exported unskinned in the source (LS.Earrings, LB.Glasses). Hair untextured in the GLB. 15,195 unskinned-mesh verts in the EXPORT-REPORT count (accessories/props). No animations in the GLB (0). Source rig is 1,123 bones; the GLB carries 375 distinct joints across 2 skins (`Rig_2.0` 201 + `metarig` 174) — the export kept the DEF rig + metarig, not the full 1,123-bone source rig; that is a recorded reduction, not a silent one.

## Notes

- **MODEL_NOTES.md:** exported via the proven route_battle_3d GLB as pipeline source (her gallery blend crashes the glTF serializer; the blend holds only 2 image datablocks). Wave GLB 5.5 MB in the Match-1 table; this file is 96,042,924 B — the EXPORT-REPORT (Dec 8) file, SHA-matched.
- **MEASUREMENTS-ALL-MODELS.md:** blend in hand locally; prior counts file notes the `Body` mesh with Voluptuous / Pear Figure / Heavy shape keys.

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.
