# Da'ree — Batch C inventory

- Source file: `mhvnsnt/physics-playground-pwa` `examples/daree/Daree.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 14,465,956 B, sha256 `d84b003b558c3563b20749d180f78ead3da2c69b20002038af36db4615d938f6`
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_clearcoat, KHR_materials_emissive_strength, KHR_materials_sheen, KHR_materials_specular, KHR_materials_transmission, KHR_mesh_quantization, KHR_texture_transform; required: EXT_meshopt_compression, EXT_texture_webp, KHR_mesh_quantization, KHR_texture_transform
- Provenance (physics-playground-pwa content/models.json): license/source: CC BY-SA 4.0 (Samzan via SmutBase)
- Repo note: Served build (14,466,516 B, 2026-11-10): converted in-repo from the batch-3 intake .blend (Da'ree) — Blender 4.2.3 export with morphs preserved (export_apply=False), then the standard texture-reduce + meshopt pipeline. 53 meshes, 1 skin, 28 images, 108 morph targets, 1 anim (rigAction, 4,201 channels). Only the rigAction of the source's 4 actions is the armature's active action and exported; ChockerAction, GoddessDressAction and SpeedoPose are pose actions on other objects, not exported — disclosed. Intake source: GitHub release model-intake-20261108.
- **Verdict: 53 meshes, 23 morphs, static rigAction (0s); attire meshes opaque Genesis8Female.* names, dress/speedo pose actions not exported (repo note): base-default UNPROVEN from names.**

## Morphs / shape keys
- Unique named morphs: **23**; total targets summed per-mesh (max per mesh): 24
- Classes (unique names, name-based): {'other/unnamed-type': 5, 'body shape': 5, 'corrective/JCM/driver': 5, 'face/expression/viseme': 3, 'attire/clothing': 5}
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Mesh `Genesis8Female.010`: 2 targets
- Mesh `Genesis8Female.012`: 2 targets
- Mesh `Genesis8Female.005`: 13 targets
- Mesh `Tiny Eye 1.053`: 3 targets
- Mesh `Genesis8Female`: 4 targets
- Names: `Daree`, `ElbowCorr.L`, `ElbowCorr.R`, `ElbowCorrect.L`, `ElbowCorrect.R`, `Eye - Heart`, `Eye - Pupil Size`, `Eye - Size`, `GlovesSquish`, `GoddessDress`, `Key 15`, `Key 16`, `Key 17`, `KneeCorr.L`, `KneeCorr.R`, `KneeFix.L`, `KneeFix.R`, `MyAdjust`, `MyBreasts`, `PuffyPuss`, `SuitSock`, `SuitThing`, `SwimThingy`

## Animations
- `rigAction`: 4201 channels, 0.0s, paths {'translation': 1399, 'rotation': 1399, 'scale': 1399, 'weights': 4}, morph-weight channels 4

## Meshes / parts / attire / hair / layers
- Meshes 53 (76 primitives, ~1,516,199 verts summed, ~1,203,392 indexed tris summed); nodes 1823, mesh nodes 50, skinned mesh nodes 23, scenes 1, cameras 0
- Mesh names: `Genesis8Female.010`, `Sphere.001`, `BézierCurve.001`, `Cylinder.005`, `Genesis8Female.004`, `Plane.006`, `Genesis8Female.012`, `Plane.004`, `WaistChain_Curve.001`, `BézierCurve.006`, `Circle.001`, `Cylinder.004`, `Cube.001`, `Plane.005`, `Genesis8Female.003`, `Genesis8Female.007`, `Lines`, `Cylinder.006`, `Cube.002`, `Genesis8Female.005`, `Tiny Eye 1.053`, `BézierCurve.004`, `BézierCurve.002`, `BézierCurve.005`, `BézierCurve.003`, `Plane.001`, `Plane`, `Plane.009`, `Plane.012`, `Genesis8Female.006`, `Genesis9Mouth.001`, `BézierCircle.001`, `Genesis8Female.002`, `Genesis8Female.001`, `Genesis9Mouth`, `Genesis8Female`, `Circle`, `Cylinder`, `BézierCurve`, `BézierCurve.002`, `BézierCurve.004`, `BézierCurve.005`, `Genesis8Female.009`, `Genesis8Female.008`, `Cylinder.001`, `Cylinder.002`, `Cylinder.003`, `Cube`, `Circle.002`, `BézierCurve.001`, `Icosphere`, `WaistChain_Curve.001`, `Cylinder.007`
- Attire/part meshes (name match): none found by name
- Hair meshes (name match): none found by name; hair-named nodes/bones total 291
- Body/face meshes (name match): `Tiny Eye 1.053`, `Genesis9Mouth.001`, `Genesis9Mouth`
- Prop/set meshes (name match): `Plane.006`, `Plane.004`, `Cube.001`, `Plane.005`, `Cube.002`, `Plane.001`, `Plane`, `Plane.009`, `Plane.012`, `Cube`
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 27
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 1; joints total across skins 1400; largest skin 1400 joints
- Skin `rig`: 1400 joints, root `None`, sample: root, MCH-shoulder_target.R, MCH-shoulder_target.L, ORG-eye_target.L, ORG-eye_common, ORG-eye_target.R, ORG-knee_pin.L, ORG-elbow_pin.L, ORG-knee_pin.R, ORG-elbow_pin.R, elbow_pin.L, elbow_pin.R, knee_pin.L, knee_pin.R, DEF-spine, DEF-spine.001, DEF-spine.002, DEF-spine.003
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 445: BackCloth, BackCloth.001, BackCloth.002, BackCloth.003, BackCloth.004, BackCloth.005, DEF-BackCloth, DEF-BackCloth.001, DEF-BackCloth.002, DEF-BackCloth.003, DEF-BackCloth.004, DEF-BackCloth.005, DEF-FrontCloth, DEF-FrontCloth.001, DEF-FrontCloth.002, DEF-FrontCloth.003, DEF-FrontCloth.004, DEF-FrontCloth.005, DEF-HairBackOuter.L, DEF-HairBackOuter.L.001, DEF-HairBackOuter.L.002, DEF-HairBackOuter.R, DEF-HairBackOuter.R.001, DEF-HairBackOuter.R.002, DEF-HairBackTweak.Braid1.Bot, DEF-HairBackTweak.Braid1.L, DEF-HairBackTweak.Braid1.R, DEF-HairBackTweak.Braid1.Top, DEF-HairBackTweak.Braid2.Bot, DEF-HairBackTweak.Braid2.L, DEF-HairBackTweak.Braid2.R, DEF-HairBackTweak.Braid2.Top, DEF-HairBackTweak.Braid3.Bot, DEF-HairBackTweak.Braid3.L, DEF-HairBackTweak.Braid3.R, DEF-HairBackTweak.Braid3.Top, DEF-HairBackTweak.L, DEF-HairBackTweak.R, DEF-HairFront.L, DEF-HairFront.L.001, DEF-HairFront.L.002, DEF-HairFront.L.003, DEF-HairFront.L.004, DEF-HairFront.L.005, DEF-HairFront.R, DEF-HairFront.R.001, DEF-HairFront.R.002, DEF-HairFront.R.003, DEF-HairFront.R.004, DEF-HairFront.R.005, DEF-HairLoose.Back.Outer.L, DEF-HairLoose.Back.Outer.L.002, DEF-HairLoose.Back.Outer.L.004, DEF-HairLoose.Back.Outer.L.006, DEF-HairLoose.Back.Outer.L.008, DEF-HairLoose.Back.Outer.L.010, DEF-HairLoose.Back.Outer.L.012, DEF-HairLoose.Back.Outer.R, DEF-HairLoose.Back.Outer.R.002, DEF-HairLoose.Back.Outer.R.004

## Textures / materials
- Images 28 {'image/webp': 28}; textures 28; materials 33
- Image names: `TexturesCom_Fabric_Denim_1K_roughness`, `TexturesCom_Fabric_Denim_1K_normal (1)`, `TauSymbolSimple-TexturesCom_Fabric_Denim_1K_roughness`, `SuitThing_4Paint_SuitMAT_BaseColor_sRGB`, `LeafLow_Laurel_Normal_Raw`, `Laurel_Alpha`, `SwimThing_4Paint_SwimThingy_Normal_Raw`, `SwimThing_4Paint_SwimThingy_BaseColor_sRGB`, `normal `, `Metallic-Rough`, `rope-bind_normal`, `rope-bind`, `rope-bind`, `TexturesCom_Fabric_Denim_1K_albedo (1)`, `TexturesCom_Fabric_Denim_1K_roughness`, `SonkSweatBump`, `G8FBaseTorsoMapS_1002`, `skin-5_normal`, `Nipples`, `G8_1FBaseFaceMapS_1001`, `Mark`, `FSLulsShadowShmr10a`, `G8FBaseLegsMapS_1003`, `ToonT_Legs`, `G8FBaseArmsMapS_1004`, `ToonT_Arms`, `previewfile_724937484`, `i (1)`
- Materials: `SuitMAT`, `Transp`, `Laurel.Under`, `Laurel`, `Material.007`, `Material.009`, `Material.010`, `SuitMAT`, `SwimThingy`, `GoldThread`, `Gold metal (Imperfections)`, `Rope Wound`, `GownMat`, `Brows`, `BrowsDeets`, `Torso`, `Face`, `Legs`, `Arms`, `Fingernails`, `Tiny Iris 1.3 (Simple Default)`, `Tiny Sclera 1.3 (Simple Default)`, `HairMesh.001`, `HairBraidTies`, `Lashes`, `Mouth-1`, `Torso`, `Face`, `Legs`, `Arms`, `DressLogo`, `Material.005`, `Material.006`
- Non-opaque (alpha) materials: ['SuitMAT', 'Transp', 'Laurel', 'SuitMAT', 'GownMat', 'HairMesh.001']; materials without baseColor texture: 18 (Transp, Laurel.Under, Material.007, Material.009, Material.010, GoldThread, Brows, BrowsDeets, Face, Fingernails, Tiny Iris 1.3 (Simple Default), Tiny Sclera 1.3 (Simple Default), HairMesh.001, HairBraidTies, Lashes, Mouth-1, Face, Material.005)

