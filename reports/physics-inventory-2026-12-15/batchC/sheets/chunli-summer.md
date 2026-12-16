# Chun-li Summer — Batch C inventory

- Source file: `mhvnsnt/physics-playground-pwa` `examples/chunli-summer/ChunliSummer.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 9,007,236 B, sha256 `e8af3c43ed4d4257300a311587e5889b484d112a40dd006c31b323e391b4a1aa`
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, KHR_materials_clearcoat, KHR_materials_ior, KHR_materials_specular, KHR_materials_transmission, KHR_mesh_quantization, KHR_texture_transform; required: EXT_meshopt_compression, KHR_mesh_quantization, KHR_texture_transform
- Provenance (physics-playground-pwa content/models.json): license/source: CC BY 4.0 (lacoux3d)
- Repo note: Phone file landed 2026-11-04 (18,728,556 B). 13 meshes, 26 images, 0 anims. WORKING version: recovery-job export, morphs not baked; finished 100% version still owed. Summer version only, never Thick. Favorite.
- **Verdict: Likely base-default capable (Genesis8Female + separate suit/shoes/belt/hair), 2 clips (idle/walk), BUT 0 morphs — source keys not baked (repo note). Summer only.**

## Morphs / shape keys
- Unique named morphs: **0**; total targets summed per-mesh (max per mesh): 0
- Classes (unique names, name-based): none
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Names: none — served GLB carries NO morph targets.

## Animations
- `ChunLiIdle`: 2010 channels, 2.5s, paths {'translation': 670, 'rotation': 670, 'scale': 670}, morph-weight channels 0
- `ChunLiWalk`: 2010 channels, 1.333s, paths {'translation': 670, 'rotation': 670, 'scale': 670}, morph-weight channels 0

## Meshes / parts / attire / hair / layers
- Meshes 13 (56 primitives, ~208,193 verts summed, ~281,580 indexed tris summed); nodes 699, mesh nodes 13, skinned mesh nodes 12, scenes 1, cameras 0
- Mesh names: `caypantiesg8f_250`, `Chun-Li S4_Earrings-1`, `Chun-Li_Hair_99994`, `caystockingsrg8f_1771`, `caysuitg8f_7840`, `Genesis8Female`, `Chun-Li S4_Belt_4310`, `Chun-Li S4_Legband_2954`, `Chun-Li S4_Shoes_19787`, `Chun-Li S4_Suit_23063`, `Chun-Li S4_Wristwraps_1868`, `Chun-Li_Brows_3360`, `Chun-Li_Lash_7118`
- Attire/part meshes (name match): `caypantiesg8f_250`, `Chun-Li S4_Earrings-1`, `caystockingsrg8f_1771`, `caysuitg8f_7840`, `Chun-Li S4_Belt_4310`, `Chun-Li S4_Shoes_19787`, `Chun-Li S4_Suit_23063`
- Hair meshes (name match): `Chun-Li_Hair_99994`; hair-named nodes/bones total 15
- Body/face meshes (name match): `Chun-Li S4_Legband_2954`, `Chun-Li_Brows_3360`, `Chun-Li_Lash_7118`
- Prop/set meshes (name match): none
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 1
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 12; joints total across skins 7384; largest skin 670 joints
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Chun-Li_Hair`: 14 joints, root `None`, sample: head neck middle, head neck upper, braid left 1, braid left 2, braid right 1, hair left, hair right a, hair right a.001, hair right a.002, hair right a.003, hair right b, hair right b.001, hair right b.002, hair right b.003
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Skin `Rig.001`: 670 joints, root `None`, sample: gaze1, gaze, gaze.L, gaze.R, hip(drv), MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 15: Butt.L, Butt.R, MCH-thigh_ik_swing.L, MCH-thigh_ik_swing.R, MCH-upper_arm_ik_swing.L, MCH-upper_arm_ik_swing.R, hair left, hair right a, hair right a.001, hair right a.002, hair right a.003, hair right b, hair right b.001, hair right b.002, hair right b.003

## Textures / materials
- Images 26 {'image/png': 10, 'image/jpeg': 16}; textures 26; materials 56
- Image names: `cay_struct_bump`, `cay_stockings_trans`, `Chun-Li_Suit_Bake1_PBR_Roughness`, `Chun-Li_Suit_Bake1_PBR_Normal`, `Chun-Li_Suit_Bake1_PBR_Diffuse`, `Chun-Li_Suit_Bake1_PBR_Metalness-Chun-Li_Suit_Bake1_PBR_Roughness`, `esf004_000_02_Hair_ATOS_R`, `Chun-Li_Hair_Bake1_PBR_D-esf004_000_02_Hair_ATOS_R_png`, `Chun-Li_Hair_Bake1_PBR_Metalness-esf004_000_02_Hair_ATOS_R_png`, `Chun-Li_Hair_Bake1_PBR_Diffuse`, `Chun_LiG8_Torso_D0`, `Chun_LiG8_Head_D`, `G8F_Mouth_DPS_B`, `Chun_LiG8_Mouth_D`, `Chun_LiG8_Legs_D`, `Chun_LiG8_Arms_D`, `Chun_LiG8_Eyes_B`, `Chun_LiG8_Eyes_D0`, `Chun_LiG8_Arms_R`, `Chun-Li_Nails_B`, `Chun_LiG8_Legs_R`, `Chun-Li_Nails_B00`, `Chun-Li_Lash_Bake1_PBR_Roughness`, `Chun-Li_Lash_Bake1_PBR_Normal`, `Chun-Li_Lash_Bake1_PBR_D-Chun-Li_Lash_Bake1_PBR_Alpha`, `Chun-Li_Lash_Bake1_PBR_Metalness-Chun-Li_Lash_Bake1_PBR_Roughness`
- Materials: `PantiesTrim-1`, `PantiesBody-1`, `PantiesCrotch-1`, `Chun-Li_Suit_baked-8`, `Chun-Li_Hair_baked-1`, `Chun-Li_Hair_Shadow.001-1`, `Chun-Li_Suit_baked-7`, `StockingTop-3`, `StockingToes-3`, `StockingFoot-3`, `StockingBody-3`, `StockingTop-2`, `StockingToes-2`, `StockingFoot-2`, `StockingBody-2`, `SuitTrim-1`, `SuitBody-1`, `SuitStraps-1`, `SuitMiddle-1`, `SuitNeck-1`, `Metals-1`, `BowsCenter-5`, `Bows-5`, `BowsCenter-6`, `Bows-6`, `BowsCenter-8`, `Bows-8`, `BowsCenter-9`, `Bows-9`, `BowsCenter-7`, `Bows-7`, `Torso-3-GLB`, `Face-2-GLB`, `Lips-2-GLB`, `Teeth-2`, `Legs-2-GLB`, `EyeSocket-2-GLB`, `Arms-2-GLB`, `Pupils-2`, `EyeMoisture-2`, `Fingernails-2`, `Cornea-2`, `Irises-2`, `Sclera-2`, `Toenails-2`, `Torso-4-GLB`, `Gen-1-GLB`, `AP_Anus-1-GLB`, `AP_Vagina-1-GLB`, `Chun-Li_Suit_baked-9`, `Chun-Li_Suit_baked-10`, `Chun-Li_Suit_baked-11`, `Chun-Li_Suit_baked-12`, `Chun-Li_Suit_baked-13`, `Chun-Li_Lash_baked-3`, `Chun-Li_Lash_baked-2`
- Non-opaque (alpha) materials: ['Chun-Li_Hair_baked-1', 'Chun-Li_Hair_Shadow.001-1', 'Chun-Li_Lash_baked-3', 'Chun-Li_Lash_baked-2']; materials without baseColor texture: 29 (PantiesTrim-1, PantiesBody-1, PantiesCrotch-1, StockingTop-3, StockingToes-3, StockingFoot-3, StockingBody-3, StockingTop-2, StockingToes-2, StockingFoot-2, StockingBody-2, SuitTrim-1, SuitBody-1, SuitStraps-1, SuitMiddle-1, SuitNeck-1, Metals-1, BowsCenter-5, Bows-5, BowsCenter-6, Bows-6, BowsCenter-8, Bows-8, BowsCenter-9, Bows-9, BowsCenter-7, Bows-7, EyeMoisture-2, Cornea-2)

