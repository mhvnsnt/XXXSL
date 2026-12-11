# Selene — re-export log

- **Status:** REMOVE — cannot fix by re-export. No export job. (Per the task: check the source FIRST; if the source has no rig, STOP and report "remove, cannot fix by re-export" — do not invent a rig.)
- **Audit verdict (2026-12-09):** FAIL — 0 skins (rig-less, confirmed), 0 textured, 0 images, 0 morphs; body+clothes are one merged mesh. Shipped GLB `selene.glb`, 8,167,796 B, 4 meshes, 0 joints, 0 morph targets (verify_glb.py counter).
- **GLB documentation (2026-12-10, GLB-19 lane — read from the file, pure Python):** 8,167,796 B, SHA-256 `f7cc347e95718e63adaf6a47caabbc89850edc0da09eefcf8415ad3aa6ab0570` (matches EXPORT-REPORT 2026-12-08, so source counts there are "from record (SHA matched)"). Meshes 4: `selenneV3` (merged skin+bra+corset+boots), `SelenneGloveL`, `SelenneGloveR`, `holsters`. Materials 75, **0/75 with a baseColor texture** (flat only — incl. `SkinHead`, `SkinScalp`, `RIris`/`LIris`, `Glove`, `Cloth:2`, `BraHiV`/`BraU`/`BraV`, `Buttock:1`, `HipPant:1`); 0 images; 0 morphs; 0 skins / 0 joints / 0 nodes that are bones; 199,841 unskinned-mesh verts (EXPORT-REPORT). Animations 0. No hair mesh (hair is only a `SkinScalp` material zone); no separate eye meshes (iris/cornea/pupil are flat materials on the merged mesh). **REMOVE — recorded again below; the re-export lane agrees.**

## Source

- **Archive:** `65-runtime_underworld.rar`, 39,022,625 B
- **SHA-256:** `4a8cc953859982f09aa75a10ee584060084683ecc6c3ab116e942b9f5f350052` (matches manifest; reassembled from split pieces)
- **Extracted:** 78 files, 106,305,112 B at `refetch/reexport/work/extracted/selene/`
- **Contents:** 4 .obj (`selenneV3`, `SelenneGloveL/R`, holsters), 5 .cr2 (Poser character files), 5 .png thumbnails, 5 .xmp, **58 .jpg + 6 .png textures** (boot, catsuit, corset, gloves, hair, holsters, weapon)
- **What is NOT in the pack:** no .blend, no .fbx, no .dae, no armature anywhere.

## Source check (this job, 2026-12-09)

- **No Blender-usable rig exists in the source.** The .cr2 files DO contain a Poser actor hierarchy — grep found 1,623 actor/joint/bone matches (actors BODY, hip, rButtock, rThigh, …) — but no tool in this pipeline converts a Poser .cr2 into a Blender armature. Building one by hand would be re-rigging / a from-scratch substitute — both banned.
- **No separable bare base exists.** The body mesh (`selenneV3`) is ONE merged mesh: skin + bra + corset + boots fused. Even if a rig existed, there is no bare body to show.
- **Textures DO exist in the pack** (catsuit, corset, boot, hair, gloves, holsters). That does not save her: a textured statue with no rig and no bare base still fails the league bar.
- **Previous lane confirms:** `export-lane/selene_counts.json` — 4 meshes, 0 armatures, 0 bones, 0 images, 0 shape keys. Its export was an OBJ import (selenneV3 + gloves + holsters).

## Verdict

**REMOVE — cannot fix by re-export.** The defect is in what the source IS (a rig-less Poser/OBJ pack with a merged clothed mesh), not in how it was exported. Re-exporting the same source through Blender's own exporter would produce the same rig-less statue, textured or not. Do not invent a rig. Do not hand-build one. Removal is Jay's decision to confirm (the audit already lists her as fix-or-remove; this log supplies the evidence for remove).

## Export

- None. No job enqueued, no GLB to produce.
