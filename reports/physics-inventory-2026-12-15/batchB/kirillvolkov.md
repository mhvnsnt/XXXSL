# KirillVolkov — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/kirillvolkov/KirillVolkov.glb`
- File: 8,785,480 B, sha256 `2d912695a03a18ac77a860889517bf83309845c63b63c4d33bd9aa7a4e8baff6`
- Generator: glTF-Transform v4.5.1; extensions: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_specular, KHR_mesh_quantization
- Licence/provenance (models.json): CC BY-NC-ND 4.0 (ArtherArts3D via SmutBase)
- models.json notes: Muscular male. 742-bone single rig, 10 shape keys, ~285K tris. Physics profile: content/profiles/kirillvolkov.json.
- Physics profile: `content/profiles/kirillvolkov.json` (present in repo)

## Verdict
- Base-default: **PARTIAL** — Gloves, casual suit and hair are separate named meshes, but body/clothing split hides in unnamed Plane/Object meshes; needs a naming/separation pass before clothes can swap cleanly.
- Statue/Tripo: No. Rigged, idle/walk. Morphs stripped: source 10 keys, GLB 2 unique (Key 1/Key 2). No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 5 rows, **2 unique names**; primitive-level count 5 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): other/unnamed 2
- other/unnamed (2): Key 1, Key 2

## Animations (3)
- KirillVolkovIdle: 2.5s, 2232 channels, 744 target nodes, paths {'translation': 744, 'rotation': 744, 'scale': 744}
- KirillVolkovWalk: 1.333s, 2232 channels, 744 target nodes, paths {'translation': 744, 'rotation': 744, 'scale': 744}
- rigAction: 0.042s, 2232 channels, 744 target nodes, paths {'translation': 744, 'rotation': 744, 'scale': 744}

## Meshes / parts (18 meshes, 231,629 verts, 282,412 tris)
- Plane.029: 1 prims, 8,032 verts, 9,036 tris, morphs 0, materials ['Eyebrown.001']
- Sphere.028: 2 prims, 1,137 verts, 2,110 tris, morphs 0, materials ['LenEye', 'Eyes.001']
- Cube.003: 1 prims, 2,907 verts, 5,440 tris, morphs 0, materials ['Cube.001']
- Cube.004: 1 prims, 2,894 verts, 5,440 tris, morphs 0, materials ['Cube.001']
- Object_0: 1 prims, 27,218 verts, 38,890 tris, morphs 2, materials ['modddif_material_0']
- TopStripes_LP_Material_01_0: 1 prims, 107,333 verts, 100,840 tris, morphs 0, materials ['Material_01']
- Plane.033: 1 prims, 4,016 verts, 4,518 tris, morphs 0, materials ['Eyebrown.001']
- gloves with finger_0: 1 prims, 3,049 verts, 5,668 tris, morphs 1, materials ['gloves_with_finger']
- Plane.287: 1 prims, 4,265 verts, 4,188 tris, morphs 0, materials ['Hair1.004']
- hair09_hair09_0: 1 prims, 3,413 verts, 3,352 tris, morphs 1, materials ['hair09']
- Plane.012: 1 prims, 19,166 verts, 35,282 tris, morphs 0, materials ['Kirill Volkov mesh']
- Plane.003: 1 prims, 19,047 verts, 35,282 tris, morphs 0, materials ['Kirill Volkov mesh']
- male_casualsuit06.001: 1 prims, 3,422 verts, 6,143 tris, morphs 1, materials ['BakedPants']
- Plane.030: 1 prims, 504 verts, 448 tris, morphs 0, materials ['Eyebrown.002']
- Plane.199: 1 prims, 14,420 verts, 12,816 tris, morphs 0, materials ['Hair2']
- model.001: 1 prims, 9,225 verts, 10,000 tris, morphs 0, materials ['材质.002']
- Circle: 1 prims, 733 verts, 1,431 tris, morphs 0, materials ['sock']
- Cube.005: 1 prims, 848 verts, 1,528 tris, morphs 0, materials ['Cube.001']
- Cloth/attire meshes by name: ['TopStripes_LP_Material_01_0', 'gloves with finger_0', 'male_casualsuit06.001']
- Hair meshes by name: ['hair09_hair09_0']
- Body mesh candidates: none named

## Rig / skins / physics
- Skins: 9 (joints per skin [744, 744, 744, 744, 744, 744, 744, 744, 744]); nodes 764; mesh-node bindings 19
- Physics-bone candidates (unique, excl. thigh/forearm): 36 — DEF-breast.L, DEF-breast.R, DEF-ear.L, DEF-ear.L.001, DEF-ear.L.002, DEF-ear.L.003, DEF-ear.L.004, DEF-ear.R, DEF-ear.R.001, DEF-ear.R.002, DEF-ear.R.003, DEF-ear.R.004, MCH-upper_arm_ik_swing.L, MCH-upper_arm_ik_swing.R, ORG-breast.L, ORG-breast.R, ORG-ear.L, ORG-ear.L.001, ORG-ear.L.002, ORG-ear.L.003, ORG-ear.L.004, ORG-ear.R, ORG-ear.R.001, ORG-ear.R.002, ORG-ear.R.003, ORG-ear.R.004, breast.L, breast.R, ear.L, ear.L.002, ear.L.003, ear.L.004, ear.R, ear.R.002, ear.R.003, ear.R.004
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (15): Eyebrown.001, LenEye, Eyes.001, Cube.001, modddif_material_0, Material_01, gloves_with_finger, Hair1.004, hair09, Kirill Volkov mesh, BakedPants, Eyebrown.002, Hair2, 材质.002, sock
- Images: 19 embedded; textures: 19; image names: HairCard N, Image_0, Image_2, Image_0, Image_1, Image_3, Image_2, Image_0, Image_1, HairCard N, KirillBakeNormal, Kirill Volkov body Color, BakedSweatPants_Normal_Fixed, BakedSweatPants, BakedSweatPants_Rough, HairCard N, Shoe 07_Normal, Shoe 07_Diffuse, Shoe 07_Roughness

## Original source vs served GLB
- SmutBase free (CC BY-NC-ND, ArtherArts3D). Source 10 keys, GLB stripped to 2 unique. Free original re-pull would restore keys; project URL not in repo records.
