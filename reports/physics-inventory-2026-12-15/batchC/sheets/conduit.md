# Conduit — Batch C inventory

- Source file: `mhvnsnt/physics-playground-pwa` `examples/conduit/Conduit.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 6,180,488 B, sha256 `a8ee7b25f4de6f660b75e7c3bdf4597d2537796b889c992ee7c3dab13af50e2a`
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_clearcoat, KHR_materials_emissive_strength, KHR_materials_ior, KHR_materials_specular, KHR_materials_transmission, KHR_mesh_quantization; required: EXT_meshopt_compression, EXT_texture_webp, KHR_mesh_quantization
- Provenance (physics-playground-pwa content/models.json): license/source: CC BY 4.0 (lacoux3d)
- Repo note: Served build (6,180,488 B, 2026-11-09): texture-reduced Pages-fit export of the 44,804,972 B phone file (textures to 1024px WebP + meshopt; geometry and rig preserved). 10 meshes, 44 images, 0 anims — no real clip yet, viewer shows the named-gap state. WORKING version: source shape keys not baked; finished 100% version still owed. Favorite.
- **Verdict: Likely base-default capable (Genesis8Female body + separate suit/kit/harness/hair), BUT 0 morphs in served GLB — source shape keys not baked (repo note), keys missing.**

## Morphs / shape keys
- Unique named morphs: **0**; total targets summed per-mesh (max per mesh): 0
- Classes (unique names, name-based): none
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Names: none — served GLB carries NO morph targets.

## Animations
- None embedded.

## Meshes / parts / attire / hair / layers
- Meshes 10 (40 primitives, ~256,258 verts summed, ~461,936 indexed tris summed); nodes 701, mesh nodes 10, skinned mesh nodes 7, scenes 1, cameras 0
- Mesh names: `Flow II_66417`, `left ear piercing-1`, `right ear piercing-1`, `hair_3532`, `conduit upper kit_6675`, `conduit kit-1`, `suit_11929`, `Genesis8Female`, `Genesis8FemaleEyelashes`, `BodyHarness REDUX`
- Attire/part meshes (name match): `left ear piercing-1`, `right ear piercing-1`, `suit_11929`
- Hair meshes (name match): `hair_3532`; hair-named nodes/bones total 10
- Body/face meshes (name match): `Genesis8FemaleEyelashes`, `BodyHarness REDUX`
- Prop/set meshes (name match): none
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 3
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 3; joints total across skins 688; largest skin 663 joints
- Skin `Rig`: 663 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `hair`: 7 joints, root `None`, sample: def_c_hair_jiggle, def_l_hair_jiggle, def_l_hair_strand_A_jiggle, def_l_hair_strand_B_jiggle, def_r_hair_jiggle, def_r_hair_strand_A_jiggle, def_r_hair_strand_B_jiggle
- Skin `conduit upper kit`: 18 joints, root `None`, sample: def_c_battery, jx_c_drones_delta, def_l_drone_main, def_l_drone_arm_a, def_l_drone_arm_b, def_l_drone_flap_a, def_l_drone_flap_b, def_l_drone_flap_c, def_l_drone_flap_d, def_l_drone_gatling, def_r_drone_main, def_r_drone_arm_a, def_r_drone_arm_b, def_r_drone_flap_a, def_r_drone_flap_b, def_r_drone_flap_c, def_r_drone_flap_d, def_r_drone_gatling
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 13: Butt.L, Butt.R, MCH-thigh_ik_swing.L, MCH-thigh_ik_swing.R, MCH-upper_arm_ik_swing.L, MCH-upper_arm_ik_swing.R, def_c_hair_jiggle, def_l_hair_jiggle, def_l_hair_strand_A_jiggle, def_l_hair_strand_B_jiggle, def_r_hair_jiggle, def_r_hair_strand_A_jiggle, def_r_hair_strand_B_jiggle

## Textures / materials
- Images 44 {'image/webp': 44}; textures 44; materials 25
- Image names: `Art_FlowSuit_03B`, `Art_FlowSuit_03T`, `conduit_base_body_emissiveTexture`, `conduit_base_body_specTexture`, `conduit_base_body_normalTexture`, `conduit_base_body_albedoTexture`, `conduit_base_body_glossTexture`, `conduit_base_hair_specTexture`, `conduit_base_hair_normalTexture`, `conduit_base_hair_albedoTexture`, `conduit_base_hair_glossTexture`, `conduit_base_kit_emissiveTexture`, `conduit_base_kit_specTexture`, `conduit_base_kit_normalTexture`, `conduit_base_kit_albedoTexture`, `conduit_base_kit_glossTexture`, `conduit_base_gear_emissiveTexture`, `conduit_base_gear_specTexture`, `conduit_base_gear_normalTexture`, `conduit_base_gear_albedoTexture`, `conduit_base_gear_glossTexture`, `SG_Torso_N`, `torso dfs`, `SG_Face_N`, `face dfs`, `G8FBaseMouthMapB_1005`, `G8FBaseMouthMapD_1005`, `SG_Legs_N`, `legs dfs`, `SG_Arms_N`, `arms dfs`, `G8FBaseEyesB_1007`, `eyes conduit`, `G8FBaseArmsMapS_1004`, `G8FBaseArmsMapB_1004`, `G8FBaseLegsMapS_1003`, `G8FBaseLegsMapB_1003`, `G8FBaseEyelashes_1006`, `BHarness_bump03`, `BHarness_tex03`, `BHarness_met03-BHarness_rough03`, `BHarness_bumpA03`, `BHarness_texA03`, `BHarness_metA03-BHarness_roughA03`
- Materials: `Waistband-1`, `Top_Back-1`, `Top_Front Inner-1`, `Ruffle_Bottom-1`, `Pants_Back-1`, `Ruffle_Top-1`, `conduit_base_body-3`, `conduit_base_hair-1`, `conduit_base_kit-1`, `conduit_base_gear-3`, `Torso-3-GLB`, `Face-2-GLB`, `Teeth-2`, `Legs-2-GLB`, `Arms-2-GLB`, `Pupils-2`, `EyeMoisture-3`, `Fingernails-2`, `Irises-2`, `Toenails-2`, `EyeMoisture-4`, `Eyelashes-1`, `Fabric-1`, `Loops-1`, `Rings-1`
- Non-opaque (alpha) materials: ['Eyelashes-1']; materials without baseColor texture: 8 (Waistband-1, Top_Back-1, Top_Front Inner-1, Ruffle_Bottom-1, Pants_Back-1, Ruffle_Top-1, EyeMoisture-3, EyeMoisture-4)

