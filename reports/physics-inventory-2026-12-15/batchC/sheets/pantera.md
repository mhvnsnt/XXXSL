# Pantera (western-heart) — Batch C inventory

- Source file: `mhvnsnt/western-heart` `game/assets/models/pantera.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 7,625,912 B, sha256 `7085ce665a6e1dcebb40af4783a1f6661669fb98379b1310871e74f82d736ab6`
- Generator: Khronos glTF Blender I/O v4.0.44; extensionsUsed: KHR_materials_specular, KHR_materials_ior
- Provenance: western-heart game/assets/models/pantera.glb; MODEL-STATUS.md: 18 skinned meshes, 49-bone WH skeleton, 1.75m, roster PANTERA (King-based, no face/mouth rig per Pantera rule). Variants in repo: pantera-body/pantera_alt1 (725,820 B), pantera_fixed, pantera-weights-v2. NOT Tripo-listed in TRIPO-ATTIRES.md; statue/Tripo flag per task = excluded from XXXSL regardless.
- **Verdict: Excluded from XXXSL (task flag).**

## Morphs / shape keys
- Unique named morphs: **0**; total targets summed per-mesh (max per mesh): 0
- Classes (unique names, name-based): none
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Names: none — served GLB carries NO morph targets.

## Animations
- `Idle`: 147 channels, 1.958s, paths {'translation': 49, 'rotation': 49, 'scale': 49}, morph-weight channels 0
- `Run`: 147 channels, 0.667s, paths {'translation': 49, 'rotation': 49, 'scale': 49}, morph-weight channels 0
- `TPose`: 147 channels, 0.0s, paths {'translation': 49, 'rotation': 49, 'scale': 49}, morph-weight channels 0
- `Walk`: 147 channels, 1s, paths {'translation': 49, 'rotation': 49, 'scale': 49}, morph-weight channels 0

## Meshes / parts / attire / hair / layers
- Meshes 18 (18 primitives, ~11,376 verts summed, ~16,683 indexed tris summed); nodes 68, mesh nodes 18, skinned mesh nodes 18, scenes 1, cameras 0
- Mesh names: `Mesh`, `Mesh.001`, `Mesh.002`, `Mesh.003`, `Mesh.004`, `Mesh.005`, `Mesh.006`, `Mesh.007`, `Mesh.008`, `Mesh.009`, `Mesh.010`, `Mesh.011`, `Mesh.012`, `Mesh.013`, `Mesh.014`, `Mesh.015`, `Mesh.016`, `Mesh.017`
- Attire/part meshes (name match): none found by name
- Hair meshes (name match): none found by name; hair-named nodes/bones total 0
- Body/face meshes (name match): none found by name
- Prop/set meshes (name match): none
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 0
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 1; joints total across skins 49; largest skin 49 joints
- Skin `Character`: 49 joints, root `None`, sample: Hips, Spine, Spine1, Spine2, Neck, Head, LeftShoulder, LeftArm, LeftForeArm, LeftHand, LeftHandThumb1, LeftHandThumb2, LeftHandIndex1, LeftHandIndex2, LeftHandIndex3, LeftHandMiddle1, LeftHandMiddle2, LeftHandMiddle3
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 0

## Textures / materials
- Images 54 {'image/png': 54}; textures 54; materials 18
- Image names: `King_Eyehole_S`, `King_Eyehole_N`, `King_Eyehole_D`, `King_Eye_S`, `King_Eye_N`, `King_Eye_D`, `King_Teeth_S`, `King_Teeth_N`, `King_Teeth_D`, `King_DefaultHead_S`, `King_DefaultHead_N`, `King_DefaultHead_D`, `King_Arms_S`, `King_Arms_N`, `King_Arms_D`, `King_ArmBelt_S`, `King_ArmBelt_N`, `King_ArmBelt_D`, `King_BootProtector1_S`, `King_BootProtector1_N`, `King_BootProtector1_D`, `King_BootProtector2_S`, `King_BootProtector2_N`, `King_BootProtector2_D`, `King_FootAcc_S`, `King_FootAcc_N`, `King_FootAcc_D`, `King_Buckles_S`, `King_Buckles_N`, `King_Buckles_D`, `King_Hand_S`, `King_Hand_N`, `King_Hand_D`, `King_ArmProtectors_S`, `King_ArmProtectors_N`, `King_ArmProtectors_D`, `King_Neck_S`, `King_Neck_N`, `King_Neck_D`, `King_PantsUpper_S`, `King_PantsUpper_N`, `King_PantsUpper_D`, `King_PantsLower_S`, `King_PantsLower_N`, `King_PantsLower_D`, `King_Torso_S`, `King_Torso_N`, `King_Torso_D`, `King_MaskFur1_S`, `King_MaskFur1_N`, `Image-Image`, `King_PantsLogo_S`, `King_PantsLogo_N`, `Image-Image`
- Materials: `Modeleyein_Material002`, `Modeleyes_Material003`, `Modelteeth_Material004`, `Modelhead_Material005`, `Modelarms_Material018`, `Modelbelt2_Material019`, `Modelboots1_Material020`, `Modelboots2_Material021`, `Modelboots3_Material022`, `Modelbuckles_Material023`, `Modelfingers_Material024`, `Modelgloveparts_Material025`, `Modelneck_Material026`, `Modelpants_Material027`, `Modelthighs_Material029`, `Modeltorso_Material030`, `Modelfur3out_Material036`, `Modellogo_Material041`
- Non-opaque (alpha) materials: ['Modelfur3out_Material036', 'Modellogo_Material041']; materials without baseColor texture: 0

