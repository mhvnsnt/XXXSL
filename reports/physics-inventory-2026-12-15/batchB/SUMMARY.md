# Physics playground inventory — batch B summary

16 entries parsed from downloaded GLBs (glTF JSON chunk; each GLB deleted after parse). Quaternius/KayKit excluded per task. Cross-checked against content/models.json, content/character-rig-status.json, content/on-disk-models.json, docs/bare-base-status-2026-11-03.md, docs/shape-key-survey/SHAPE-KEY-SURVEY-2026-11-08.md, content/profiles/ listing (all 16 have a physics profile).

| Model | Bytes | Meshes | Tris | Morphs unique (expr/body/other) | Anims | Skin joints | Images/Mats | Base-default |
|---|---:|---:|---:|---|---:|---|---:|---|
| MrSmith | 11,378,720 | 17 | 562,843 | 138 (7/121/10) | 2 | 609 | 25/27 | YES |
| KirillVolkov | 8,785,480 | 18 | 282,412 | 2 (0/0/2) | 3 | 744 | 19/15 | PARTIAL |
| Baigo | 7,338,584 | 22 | 351,896 | 11 (2/6/3) | 3 | 651 | 9/12 | PARTIAL |
| Lestya | 4,624,352 | 14 | 64,608 | 2 (0/1/1) | 8 | 779 | 9/9 | YES |
| BioFemale | 11,462,272 | 2 | 41,360 | 410 (14/396/0) | 2 | 246 | 21/7 | YES (base only) |
| Succubus | 12,721,744 | 26 | 205,825 | 170 (144/18/8) | 2 | 557 | 58/40 | YES |
| Studio Female | 3,531,488 | 3 | 23,336 | 0 (0/0/0) | 1 | 706 | 0/1 | YES (base only) |
| Build-A-Bod Female | 1,682,040 | 1 | 43,112 | 0 (0/0/0) | 1 | 174 | 0/0 | YES (base only, morphs stripped) |
| Wolf womens | 3,342,616 | 24 | 49,494 | 0 (0/0/0) | 1 | 0 | 8/15 | NO |
| Wolf werewolf | 6,650,388 | 1 | 49,488 | 0 (0/0/0) | 1 | 707 | 8/15 | NO |
| Yeah boy | 5,439,332 | 31 | 28,451 | 65 (11/8/46) | 1 | 74 | 0/17 | PARTIAL |
| Adri | 4,199,500 | 1 | 40,674 | 0 (0/0/0) | 3 | 727 | 20/18 | PARTIAL (served GLB) / YES (original blend) |
| Kiriko | 5,286,424 | 4 | 362,663 | 0 (0/0/0) | 2 | 246 | 14/29 | PARTIAL (served GLB) / YES (original blend) |
| Kiriko full | 5,286,424 | 4 | 362,663 | 0 (0/0/0) | 2 | 246 | 14/29 | DUPLICATE |
| Qhala complete | 3,393,316 | 8 | 59,082 | 71 (20/24/27) | 3 | 1463 | 9/8 | YES (base, no clothes layer) |
| Daldri | 3,863,112 | 31 | 117,391 | 28 (3/9/16) | 0 | 1047 | 13/22 | YES |

## Counts
- Parsed OK: 16/16. Missing from repo: 0. Duplicate: Kiriko full = Kiriko byte-identical.
- Base-default YES: MrSmith, Lestya, BioFemale (base only), Succubus, Studio Female (base only), Build-A-Bod Female (base only, morphs stripped), Qhala complete, Daldri = 8.
- PARTIAL: KirillVolkov, Baigo, Yeah boy (unnamed meshes), Adri, Kiriko (rich originals, stripped GLBs) = 5.
- NO: Wolf womens (unskinned/static in served file), Wolf werewolf (fused single mesh) = 2. Duplicate: 1.
- Statue/Tripo: no Tripo/AI markers anywhere; Wolf womens is statue-like only because the served export lost its skin.
- Zero-morph GLBs: Studio Female, Build-A-Bod Female, Wolf womens, Wolf werewolf, Adri, Kiriko, Kiriko full = 7 entries (6 distinct models).
- Zero-animation: Daldri only. Wolf womens animation is a 1-channel dummy.
- Viseme-named morphs: none in any batch B GLB (expression sets are FACS/DAZ-style, no vrc/viseme naming).

## Missing / stripped vs originals (biggest gaps first)
1. Adri: 1,464 keys + clothes + hair rigs in original blend, 0 morphs/no hair/no clothes in GLB.
2. Kiriko: 707 keys + clothes in original, 0 morphs/no clothes in GLB; Kiriko full distinct build missing entirely.
3. Build-A-Bod Female: 277 keys in original, 0 in GLB.
4. Qhala complete: 136 keys original vs 71 GLB. Daldri: 106 vs 28 unique, plus 0 animations.
5. KirillVolkov 10->2 keys, Baigo 18->11, Lestya 3->2, MrSmith 142->138, BioFemale 423->410, Succubus 331->170 unique (mostly de-duplicated FACS).
6. Wolf womens: rig lost in served export. Wolf werewolf: parts fused.
7. Studio Female / Build-A-Bod: no textures/materials in GLB (originals also textureless by design).

## Re-downloaded / paid-only
- Re-downloaded originals this lane: 0 landed. Free originals identified with URLs: Build-A-Bod (CC BY, Blender Artists attachment - fetch failed, not retried per tool instruction), Studio Female bundle (CC0, blender.org zip - proxy blocked the download), Wolf womens (CC BY Sketchfab, needs account/browser route), Qhala (SmutBase project URLs above).
- SmutBase six (MrSmith, KirillVolkov, Baigo, Lestya, BioFemale, Succubus) + Qhala + Daldri are free CC downloads at source; project URLs are not in repo records except Qhala, so no blind re-pull was attempted.
- Paid-only: none confirmed. Adri/Kiriko/Yeah boy licence and public source are unrecorded - unknown, not paid-only on current evidence. No paid purchase made or needed.

## Method / caveats
- GLBs fetched via GitHub connector download URLs, parsed, deleted; sheets + this summary are the durable output. A sparse git clone attempt was abandoned after a security flag on the cloned content; nothing was checked out of it and it was deleted.
- Morph type split is name-based classification (expression/viseme/body/other); full name lists are in each sheet.
- Base-default verdicts are from mesh/material layer separation in the file plus repo bare-base/shape-key docs, not from a visual render in this lane.

