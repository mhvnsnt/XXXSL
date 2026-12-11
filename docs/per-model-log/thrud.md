# Thrud — GLB documentation log

- **Status:** EXPORT-REPORT 2026-12-08: PASS (Blender 4.5.7). GLB in hand, verified this lane — but see the texture defect below.
- **Documented:** 2026-12-10 (GLB-19 lane) — read from the GLB file itself with pure-Python `refetch/colab-export/verify_glb.py` + `refetch/glb19_dump.py`. No Blender run; no file modified. Source counts below are from `first21-exported/EXPORT-REPORT.md` (2026-12-08 export lane), labelled "from record (SHA matched)" because that report's recorded GLB SHA-256 matches this file's SHA-256.

## Source file (GLB in hand)

- **File:** `landing-clone/builds/siren_league_game/models/thrud.glb` (read-only; the worktree is another lane's dirty checkout — nothing written there)
- **Size:** 215,840,292 B
- **SHA-256:** `e36da3325946e104af33f66343bd09386cea0fa79da8b1b6e2a77ac18c8f2a8d`
- **Generator:** Khronos glTF Blender I/O v4.5.51
- **Source:** Source SHA-256 `1bb69b1399207471faef34f41208c7c792de6baa8a4765fd4f7c7948550ae230` (419,705,364 B) — file path not re-matched on disk in EXPORT-REPORT
- **Source size:** 419,705,364 B; **source SHA-256:** `1bb69b1399207471faef34f41208c7c792de6baa8a4765fd4f7c7948550ae230`
- **Source counts — from record (SHA matched):** 47 meshes, 3,729 shape keys (0 muted), 484 bones, 71 images
- **Morph-name check — from record (SHA matched):** source 793 unique names → GLB 792 unique names; missing 1; GLB-only 0. Missing: Basic

## Morph / shape-key counts (source vs GLB)

- **GLB morph comparable total: 3716** (sum over meshes of the max targets in ONE primitive — do NOT use the raw per-primitive sum)
- **GLB morph raw total: 14159** (per-primitive sum; over-counts where a mesh is split into several primitives repeating its morphs)
- **GLB unique morph names: 792** (union of `targetNames` across meshes; this is the reliable comparison against the source)
- **Source total shape keys (record):** see source counts above — note the source total sums keys per source mesh, so it is NOT directly comparable to the GLB comparable total when meshes were merged at export; the unique-name check above is the authoritative comparison.
- **Per-mesh morphs (max in one primitive):**
  - `geometry-4`: 455
  - `geometry-5`: 247
  - `Coquette Skirt`: 246
  - `Coquette Top`: 448
  - `P0011`: 253
  - `00`: 271
  - `Lashes`: 32
  - `geometry-3`: 434
  - `Sunny Bikini Bottom`: 232
  - `Sunny Bikini Top`: 261
  - `Thrud Eyebrows`: 25
  - `Thrud EyeLashes`: 26
  - `geometry-2`: 786

### Face keys

- **Separate face meshes carry 83 morphs:** `Lashes` (32), `Thrud Eyebrows` (25), `Thrud EyeLashes` (26)
- The main body mesh ALSO carries face morphs mixed with body morphs, so the file does not give one clean head-vs-body split; the separate-face-mesh total above is the only file-separated face count.
- **Keyword scan of morph names (indicative only, NOT a file count):** 18 distinct face-related names, 273 distinct body-related names. Sample face names: Areola Eliptical L, Areola Eliptical R, PHMBrowCompression_HD_div2, PHMCheeksDimpleCreaseL_HD_div2, PHMCheeksDimpleCreaseR_HD_div2, PHMEyelashesCurl, PHMEyelashesHideLayer1, PHMEyelashesHideLayer2, PHMEyelashesLengthLower, PHMEyelashesLengthUpper, PHMEyelashesTopPoint, PHMEyesCorneaBulge

## Rig

- **Skins:** 2 — `Thrud hair` (16 joints); `Thrud` (169 joints)
- **Joints (distinct, across all skins):** 185 (summed per-skin: 185; distinct is the true count when skins share joints)
- **Nodes:** 201

## Materials / textures

- **Materials:** 32; **with baseColor texture:** 7; **flat colour only:** 25
- **Textured materials:** `PANTY-1`, `TOP-1`, `Eyelashes-1`, `Cloth-3`, `Cloth-2`, `Material.004-3`, `Material.004-2`
- **Flat materials:** `Skirt-1`, `Straps-3`, `ThrudHairShader-1`, `ThrudHairShader3-1`, `Material.021-1`, `Bra-1`, `CoquetteSkirt-1`, `CoquetteTop-1`, `TRIM-2`, `TRIM-3`, `EyeMoisture-5`, `Suit-1`, `Torso-3`, `Face-3`, `Teeth-3`, `Legs-3`, `EyeSocket-3`, `Mouth-3`, `Arms-3`, `Pupils-3`, `EyeMoisture-4`, `Cornea-3`, `Sclera-3.001`, `Genitalia-1`, `Anus-2`
- **Images embedded:** 1 (177 B total)
- **Image sizes:** {"['PNG', 1, 1]": 1}
- **Image names:** `Image`

## Contents

- **Meshes:** 14 (166,997 verts total)
  - `geometry-4` — 2 primitive(s), 4,894 verts, 455 morphs
  - `Thrud hair` — 3 primitive(s), 86,925 verts, 0 morphs
  - `geometry-5` — 1 primitive(s), 673 verts, 247 morphs
  - `Coquette Skirt` — 1 primitive(s), 6,884 verts, 246 morphs
  - `Coquette Top` — 1 primitive(s), 14,633 verts, 448 morphs
  - `P0011` — 2 primitive(s), 4,686 verts, 253 morphs
  - `00` — 2 primitive(s), 6,441 verts, 271 morphs
  - `Lashes` — 2 primitive(s), 490 verts, 32 morphs
  - `geometry-3` — 1 primitive(s), 4,998 verts, 434 morphs
  - `Sunny Bikini Bottom` — 1 primitive(s), 1,662 verts, 232 morphs
  - `Sunny Bikini Top` — 1 primitive(s), 2,096 verts, 261 morphs
  - `Thrud Eyebrows` — 1 primitive(s), 2,894 verts, 25 morphs
  - `Thrud EyeLashes` — 1 primitive(s), 9,448 verts, 26 morphs
  - `geometry-2` — 13 primitive(s), 20,273 verts, 786 morphs
- **Hair / eyes:** Hair mesh `Thrud hair`; hair shader materials `ThrudHairShader-1` / `ThrudHairShader3-1` flat (no baseColor texture). Eyes: `Cornea-3` / `Pupils-3` / `EyeMoisture` flat; `Eyelashes-1` textured; `Thrud Eyebrows` mesh (25 morphs) + `Thrud EyeLashes` mesh (26 morphs) + `Lashes` mesh (32 morphs).
- **Animations / actions / poses in the GLB:** 0 — none. (Any motion comes from clips applied at runtime, not from this file.)

## Bare-base verdict

- **YES geometrically — bare base present, effectively UNTEXTURED in this GLB.** Body meshes `geometry-2` (786 morphs) + `geometry-3` (434) + `geometry-4` (455) + `geometry-5` (247); materials `Genitalia-1`, `Anus-2` (flat); nodes `Genitals`, `Anus`; but only 7/32 materials have a baseColor texture and the GLB carries exactly ONE image, a 1×1 px 177-byte placeholder named `Image`. Skin renders flat from this file. Outfits are separate meshes (Coquette Top/Skirt, Sunny Bikini Top/Bottom, `P0011`, `00`, Suit, Bra, Panty).

## What's missing / broken

- Texture loss is the defect: 71 source images → 1 placeholder image in the GLB (same class as Karlach/Lucia/Sindel/Valentina). MODEL_NOTES.md also records one picked texture not carried (TorsoB_jpg, a bump detail map for 3 torso materials — diffuse set complete per that note, but the GLB read shows the diffuse set did NOT survive either: only `Cloth-2`/`Cloth-3`/`Eyelashes-1` carry baseColor textures). 1 morph name absent (Basic). No animations in the GLB (0).

## Notes

- **MODEL_NOTES.md:** 169 bones in the Match-1 table (this file: 185 distinct joints: `Thrud` 169 + `Thrud hair` 16), 22/22 UAL core, 1 export-missing (TorsoB_jpg). The GLB was not yet imported into Godot on the VM (299 MB GLB import repeatedly OOM-killed there).

## Repo status

- **Staging/landing:** NOT done by this lane. The GLB lives in `landing-clone` (another lane's dirty checkout); the coordinator stages and lands centrally. Do not split, copy, or push from this lane.

## Staged sources (STAGED-SOURCES lane, verified Dec 10 ~04:30 UTC)

- `first21/thrud/Thrud_model.rar` — 101,646,785 B, SHA-256 `2dc031fda2ce9a3aacf0135b12402dc7adf908b49bf6d238afa4ff4d0c8d16fe`, manifest MATCH. `first21/thrud/Thrud_textures.rar` — 345,748,445 B, SHA-256 `947aea57cde2eb0f8b4470f26c828c6a0f29273871c474c2aeef98da6282bb08`, manifest MATCH. SmutBase, maker Plague99, https://smutba.se/project/73101353-7764-4666-b8e0-dceb92cc1dd0/, $0.
- Both archives UNOPENED — no RAR extractor on this machine. Nothing claimed about contents. From record (Batch C measurement, from a GLB/other copy, not these rars): 5'10", bust 37.8, waist 26.3, hips 59.9, thighs 23.7, ~134 lb, bare base present; same base body as Mandy and Vicki.
- Staging: split pieces + manifest in `landing-staging/repo-pieces/thrud-source/`; target `binaries-pieces/binaries-pieces/thrud-source/`. Not landed — push flag-blocked.
