# Grussy — Batch C inventory

- Source file: `mhvnsnt/physics-playground-pwa` `examples/grussy/Grussy.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 3,505,608 B, sha256 `f207d462152130df06610684e60bdbaaddd5144be1f382dc72cdf20b14c8980b`
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_emissive_strength, KHR_materials_specular, KHR_mesh_quantization; required: EXT_meshopt_compression, EXT_texture_webp, KHR_mesh_quantization
- Provenance (physics-playground-pwa content/models.json): license/source: CC BY 4.0 (justyschultzy via SmutBase)
- Repo note: Served build (3,505,608 B, 2026-11-10): converted in-repo from the batch-3 intake .blend (Grussy) with Blender 5.2.4, morphs preserved (export_apply=False), then the lossless no-prune texture reduction + meshopt pipeline. 27 meshes, 2 skins (536-bone exo rig + 502-bone body rig), 9 images, 4 morph targets, 1 anim (MouthAction — a static single-channel pose action from the source; the source's Eye/Mouth pose actions are single-frame, no real motion clip exists, disclosed). 195 Rigify control-widget (cs_*) meshes excluded at export. Intake source: SmutBase batch-3, re-pulled 2026-11-10, SHA-256 verified against the publisher's listing.
- **Verdict: 27 opaque mesh.* parts, exo+body rigs, 2 morphs, static MouthAction: base-default UNPROVEN from names.**

## Morphs / shape keys
- Unique named morphs: **2**; total targets summed per-mesh (max per mesh): 2
- Classes (unique names, name-based): {'other/unnamed-type': 2}
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Mesh `GEO-head_stylized.002`: 2 targets
- Names: `Key 1`, `Key 2`

## Animations
- `MouthAction`: 1 channels, 0.0s, paths {'weights': 1}, morph-weight channels 1

## Meshes / parts / attire / hair / layers
- Meshes 27 (28 primitives, ~48,837 verts summed, ~84,732 indexed tris summed); nodes 1073, mesh nodes 27, skinned mesh nodes 21, scenes 1, cameras 0
- Mesh names: `Sphere.002`, `Sphere.005`, `Sphere.008`, `Sphere.004`, `mesh.011`, `mesh.030`, `mesh.028`, `mesh.032`, `mesh.002`, `mesh.008`, `mesh.009`, `mesh.010`, `mesh.012`, `mesh.013`, `mesh.038`, `mesh.041`, `mesh.042`, `mesh.043`, `mesh.044`, `mesh.045`, `mesh.006`, `mesh.022`, `mesh.056`, `mesh.025`, `mesh.015`, `Sphere.003`, `GEO-head_stylized.002`
- Attire/part meshes (name match): none found by name
- Hair meshes (name match): none found by name; hair-named nodes/bones total 0
- Body/face meshes (name match): `GEO-head_stylized.002`
- Prop/set meshes (name match): none
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 7
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 21; joints total across skins 11086; largest skin 536 joints
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- Skin `Grussy Exo_rig`: 536 joints, root `None`, sample: c_arms_pole.l, c_arms_pole.r, c_foot_ik.l, c_p_foot_ik.l, foot_bank_01.l, foot_bank_02.l, foot_heel.l, toes_end.l, c_foot_01.l, foot_01_pole.l, foot_ik_target.l, c_toes_ik.l, toes_end_01.l, foot_ik.l, foot_snap_fk.l, toes_track.l, toes_01_ik.l, toes_02.l
- …and 9 more skins (see inventory.json)
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 8: Breast1.l, Breast1.r, Breast2.l, Breast2.r, Breast3.l, Breast3.r, BreastBase.l, BreastBase.r

## Textures / materials
- Images 9 {'image/webp': 9}; textures 9; materials 8
- Image names: `ExoArm Normal`, `ExoArm Diffuse`, `ExoArm Roughness`, `ExoLeg Normal`, `ExoLeg Diffuse`, `ExoLeg Roughness`, `Grussy Normal`, `Grussy Diffuse`, `Grussy Roughness`
- Materials: `Material.004`, `Eye Material.001`, `ExoArms`, `ExoLegs`, `Material.013`, `GrussyMat`, `Material.009`, `Material.003`
- Non-opaque (alpha) materials: none; materials without baseColor texture: 5 (Material.004, Eye Material.001, Material.013, Material.009, Material.003)

