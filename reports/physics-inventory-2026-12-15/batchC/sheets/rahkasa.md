# Rahkasa — Batch C inventory

- Source file: `mhvnsnt/physics-playground-pwa` `examples/rahkasa/Rahkasa.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 3,371,816 B, sha256 `4ed1ca433e5b8ab7f4a728a50e74b68fcb506f07f5162985997bfc780807bd69`
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, EXT_texture_webp, KHR_mesh_quantization; required: EXT_meshopt_compression, EXT_texture_webp, KHR_mesh_quantization
- Provenance (physics-playground-pwa content/models.json): license/source: Licence not recorded in repo records — see source record; do not assume a licence
- Repo note: Served build (3,371,816 B, 2026-11-09): texture-reduced Pages-fit export of the 51,012,464 B phone file (textures to 1024px WebP + meshopt; geometry and rig preserved). 2 meshes, 6 images, 0 anims — no real clip yet, viewer shows the named-gap state.
- **Verdict: Rigged body base (98 morphs) + NurbsPath only: no separate attire/hair meshes in served GLB — bare base, attire owed; not a statue.**

## Morphs / shape keys
- Unique named morphs: **98**; total targets summed per-mesh (max per mesh): 98
- Classes (unique names, name-based): {'body shape': 68, 'corrective/JCM/driver': 10, 'attire/clothing': 1, 'other/unnamed-type': 18, 'face/expression/viseme': 1}
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Mesh `ReVAmped_body_base_female_standard`: 98 targets
- Names: `AnklesThiccness`, `AnusOpen`, `ArmBendCorrect.L`, `ArmBendCorrect.R`, `Arms Shapes`, `ArmsSlim`, `ArmsThiccness`, `Ass Shapes`, `AssLowered`, `AssThiccness`, `AssUndefined`, `BackCurve`, `Belly Shapes`, `BellyBalloon`, `BellyBulgeStruggle1`, `BellyBulgeStruggle2`, `BellyBulgeStruggle3`, `BellyBulgeStruggle4`, `BellyBulgeStruggle5`, `BellyBulgeStruggle6`, `BellyChubby`, `BellyDefine`, `BellyPregnant`, `BellyStuffed`, `BellyUndefined`, `BodyDefine`, `BodyPetite`, `BodyPositive`, `BodyshapeMale`, `BodyshapeShortstack`, `Breasts Shapes`, `BreastsApart`, `BreastsAreolaBigger`, `BreastsBalloons`, `BreastsCleavage`, `BreastsDefine`, `BreastsGrab`, `BreastsLarge`, `BreastsLonger`, `BreastsNippleCannon`, `BreastsNippleInvertedLine`, `BreastsNippleInvertedTriangle`, `BreastsNippleOutwards`, `BreastsNipplePerky`, `BreastsNippleRound`, `BreastsNippleSize`, `BreastsPaizuri`, `BreastsRaise`, `BreastsRounded`, `BreastsSmall`, `BreastsSmoosh`, `BreastsSpread`, `BreastsTogether`, `BreastsUpwards`, `BreastsWider`, `BulgeGroin1`, `BulgeGroin2`, `ChestWidth`, `Corrective Shapes`, `FOR SHAPEKEY TRANSFERS`, `FeetCurve`, `Fitness Shapes`, `FootBendCorrect.L`, `FootBendCorrect.R`, `ForearmsDefined`, `Fullbody Shapes`, `Genitals Shapes`, `HipsSlim`, `HipsThiccness`, `Inflation Shapes`, `KneeBendCorrect.L`, `KneeBendCorrect.R`, `Legs Shapes`, `Local Adjust Shapes`, `NONFUNCTIONAL (RIG CHANGE REQUIRED)`, `NailsLonger`, `Nipple Shapes`, `No Nipples`, `PelvisWidth`, `RibcageDefine`, `ShapeV3`, `ShapeV4`, `ShapeV4.1`, `ShapeV5Old`, `ShoulderWidth`, `ThighGap`, `ToesBendCorrect.L`, `ToesBendCorrect.R`, `Torso Shapes`, `VagClitBigger`, `VagLipsPuffy`, `VagOpen`, `VagOpen2`, `VagOpen3`, `VagPuffy`, `Vagina Shapes`, `WaistBoneDefine`, `WaistWidth`

## Animations
- None embedded.

## Meshes / parts / attire / hair / layers
- Meshes 2 (4 primitives, ~46,620 verts summed, ~78,287 indexed tris summed); nodes 1113, mesh nodes 2, skinned mesh nodes 2, scenes 1, cameras 0
- Mesh names: `NurbsPath`, `ReVAmped_body_base_female_standard`
- Attire/part meshes (name match): none found by name
- Hair meshes (name match): none found by name; hair-named nodes/bones total 33
- Body/face meshes (name match): `ReVAmped_body_base_female_standard`
- Prop/set meshes (name match): none
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 2
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 2; joints total across skins 1109; largest skin 975 joints
- Skin `RahkasaRIG`: 975 joints, root `None`, sample: MCH-foot_ik.parent.L, foot_ik.L, MCH-foot_ik_scale.L, foot_ik_pivot.L, MCH-foot_ik_pivot.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll3.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `RahkasaRIG_Deform`: 134 joints, root `None`, sample: DEF-spine, DEF-Anus, DEF-Anus.B, DEF-Anus.L, DEF-Anus.R, DEF-Anus.T, DEF-belly, DEF-butt.L, DEF-butt.B.L, DEF-butt.Inn.L, DEF-butt.L.001, DEF-butt.Out.L, DEF-butt.T.L, DEF-butt.R, DEF-butt.B.R, DEF-butt.Inn.R, DEF-butt.Out.R, DEF-butt.R.001
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 154: DEF-belly, DEF-breast.B.L, DEF-breast.B.R, DEF-breast.Inn.L, DEF-breast.Inn.R, DEF-breast.L, DEF-breast.L.001, DEF-breast.L.002, DEF-breast.Out.L, DEF-breast.Out.R, DEF-breast.R, DEF-breast.R.001, DEF-breast.R.002, DEF-breast.T.L, DEF-breast.T.R, DEF-butt.B.L, DEF-butt.B.R, DEF-butt.Inn.L, DEF-butt.Inn.R, DEF-butt.L, DEF-butt.L.001, DEF-butt.Out.L, DEF-butt.Out.R, DEF-butt.R, DEF-butt.R.001, DEF-butt.T.L, DEF-butt.T.R, DEF-buttcrack, MCH-breast_end_handle.L.002, MCH-breast_end_handle.R.002, MCH-breast_handle.L, MCH-breast_handle.L.001, MCH-breast_handle.L.002, MCH-breast_handle.R, MCH-breast_handle.R.001, MCH-breast_handle.R.002, MCH-breast_offset.L.001, MCH-breast_offset.L.002, MCH-breast_offset.R.001, MCH-breast_offset.R.002, MCH-butt_end_handle.L.001, MCH-butt_end_handle.R.001, MCH-butt_handle.L, MCH-butt_handle.L.001, MCH-butt_handle.R, MCH-butt_handle.R.001, MCH-butt_offset.L.001, MCH-butt_offset.R.001, MCH-thigh_ik_swing.L, MCH-thigh_ik_swing.R, MCH-upper_arm_ik_swing.L, MCH-upper_arm_ik_swing.L.001, MCH-upper_arm_ik_swing.R, MCH-upper_arm_ik_swing.R.001, ORG-belly, ORG-breast.B.L, ORG-breast.B.R, ORG-breast.Inn.L, ORG-breast.Inn.R, ORG-breast.L

## Textures / materials
- Images 6 {'image/webp': 6}; textures 6; materials 4
- Image names: `Rahkasa_Hair_Normal`, `Rahkasa_Body_Emission`, `Rahkasa_Body_BaseColor`, `Rahkasa_Head_Emission`, `Rahkasa_Head_BaseColor`, `Rahkasa_Eyes_BaseColor`
- Materials: `Rahkasa_Hair`, `Rahkasa_Body`, `Rahkasa_Head`, `Rahkasa_Eyes`
- Non-opaque (alpha) materials: none; materials without baseColor texture: 1 (Rahkasa_Hair)

