# Desert Gobbo — Batch C inventory

- Source file: `mhvnsnt/physics-playground-pwa` `examples/desertgobbo/DesertGobbo.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 4,458,544 B, sha256 `ce3edad621a544523b094160b509cfeaa9738b019da42bec61f171fd0a800327`
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_ior, KHR_materials_specular, KHR_mesh_quantization; required: EXT_meshopt_compression, EXT_texture_webp, KHR_mesh_quantization
- Provenance (physics-playground-pwa content/models.json): license/source: CC BY-NC-SA 4.0 (PalewdasArts via SmutBase)
- Repo note: Served build (4,458,544 B, 2026-11-10): converted in-repo from the batch-3 intake package .blend (Desert Gobbo) with Blender 5.2.4, morphs preserved (export_apply=False), then the lossless no-prune texture reduction + meshopt pipeline. 21 meshes, 1 skin (1,061-bone rig; the source's 5-bone camera dolly rig carries no skin and drives the Dolly_360° animation), 2 morph targets, 2 anims (Desert_Gob_Pose — the source's single-frame pose exported as a static clip; Dolly_360° camera move). The source's Desert_Gob_Keying action did not export — disclosed. The author's licence-notice text billboard in the scene was excluded at export (scene dressing, not the character). 7 library textures referenced by the source (HDRI, ambientCG PBRs, one art image) are not in the held package and were placeholdered where used by prop materials. Intake source: SmutBase batch-3, re-pulled 2026-11-10, SHA-256 verified against the publisher's listing.
- **Verdict: 21 opaque meshes, 2 morphs, pose + camera dolly anim: base-default UNPROVEN; set/prop planes retained.**

## Morphs / shape keys
- Unique named morphs: **2**; total targets summed per-mesh (max per mesh): 2
- Classes (unique names, name-based): {'corrective/JCM/driver': 2}
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Mesh `Cube.001`: 2 targets
- Names: `Butt_fix`, `Neck_fix`

## Animations
- `Desert_Gob_Pose`: 3183 channels, 0.0s, paths {'translation': 1061, 'rotation': 1061, 'scale': 1061}, morph-weight channels 0
- `Dolly_360°`: 15 channels, 10.417s, paths {'translation': 5, 'rotation': 5, 'scale': 5}, morph-weight channels 0

## Meshes / parts / attire / hair / layers
- Meshes 21 (21 primitives, ~24,831 verts summed, ~38,048 indexed tris summed); nodes 1108, mesh nodes 21, skinned mesh nodes 20, scenes 1, cameras 0
- Mesh names: `Circle.017`, `Cone`, `Cube.001`, `Plane.008`, `Circle.008`, `Circle.007`, `Plane.106`, `Circle.009`, `Circle.044`, `Circle.002`, `BezierCircle.001`, `Sphere.003`, `Plane.005`, `Plane.002`, `Circle.001`, `Cone.002`, `Circle.005`, `Circle.010`, `Circle.004`, `Circle.006`, `Cylinder`
- Attire/part meshes (name match): none found by name
- Hair meshes (name match): none found by name; hair-named nodes/bones total 26
- Body/face meshes (name match): none found by name
- Prop/set meshes (name match): `Cube.001`, `Plane.008`, `Plane.106`, `Plane.005`, `Plane.002`
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 2
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 20; joints total across skins 21220; largest skin 1061 joints
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- Skin `Desert_Gob_rig`: 1061 joints, root `None`, sample: MCH-eye_common.parent, eye_common, eye.L, eye.R, MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R
- …and 8 more skins (see inventory.json)
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 143: CRTL-breast.L.014, CRTL-breast.L.015, CRTL-breast.L.016, CRTL-breast.L.017, CRTL-breast.R.014, CRTL-breast.R.015, CRTL-breast.R.016, CRTL-breast.R.017, CRTL_Butt_fat.L.008, CRTL_Butt_fat.L.009, CRTL_Butt_fat.L.010, CRTL_Butt_fat.L.011, CRTL_Butt_fat.R.008, CRTL_Butt_fat.R.009, CRTL_Butt_fat.R.010, CRTL_Butt_fat.R.011, DEF-breast.L, DEF-breast.L.001, DEF-breast.L.002, DEF-breast.L.003, DEF-breast.L.004, DEF-breast.L.005, DEF-breast.L.006, DEF-breast.L.007, DEF-breast.L.008, DEF-breast.L.009, DEF-breast.L.010, DEF-breast.L.011, DEF-breast.L.012, DEF-breast.L.013, DEF-breast.R, DEF-breast.R.001, DEF-breast.R.002, DEF-breast.R.003, DEF-breast.R.004, DEF-breast.R.005, DEF-breast.R.006, DEF-breast.R.007, DEF-breast.R.008, DEF-breast.R.009, DEF-breast.R.010, DEF-breast.R.011, DEF-breast.R.012, DEF-breast.R.013, DEF-tail, DEF-tail.001, DEF-tail.002, DEF-tail.003, DEF-tail.004, DEF-tail.005, DEF-tail.006, DEF-tail.007, DEF-tail.008, DEF_Belly, DEF_Butt.L, DEF_Butt.L.001, DEF_Butt.L.002, DEF_Butt.R, DEF_Butt.R.001, DEF_Butt.R.002

## Textures / materials
- Images 8 {'image/webp': 8}; textures 8; materials 3
- Image names: `Desert_Gob_Cloth_Normal`, `Desert_Gob_Cloth_BaseColor`, `Desert_Gob_Cloth_Metallic-Desert_Gob_Cloth_Roughness`, `Desert_Gob_Body_Normal`, `Desert_Gob_Body_BaseColor`, `Desert_Gob_Body_Metallic-Desert_Gob_Body_Roughness`, `_placeholder2x2`, `_placeholder2x2`
- Materials: `Desert_Gob_Cloth`, `Desert_Gob_Body`, `Gold_Artefact`
- Non-opaque (alpha) materials: none; materials without baseColor texture: 0

