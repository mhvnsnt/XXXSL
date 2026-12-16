# Baigo — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/baigo/Baigo.glb`
- File: 7,338,584 B, sha256 `f26cae6239567c08d64262a858a92f3a898a91fbcd269fb331c22ddb9d02bdbe`
- Generator: glTF-Transform v4.5.1; extensions: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_ior, KHR_materials_sheen, KHR_materials_specular, KHR_materials_transmission, KHR_mesh_quantization
- Licence/provenance (models.json): CC BY 4.0 (Baigo via SmutBase)
- models.json notes: Large/stocky male. 651-bone rig, 18 shape keys, ~451K tris. Physics profile: content/profiles/baigo.json.
- Physics profile: `content/profiles/baigo.json` (present in repo)

## Verdict
- Base-default: **PARTIAL** — 22 mostly unnamed meshes (Plane/Cube/mesh); body retopology meshes separate but attire pieces not identifiable by name. Separation pass owed.
- Statue/Tripo: No. Rigged 651, idle/walk. Source 18 keys, GLB 11 unique. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 14 rows, **11 unique names**; primitive-level count 16 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): body/corrective 6, expression/face 2, other/unnamed 3
- expression/face (2): Vert Eye, MouthDownFix
- body/corrective (6): Dilated, ArmBendL, ArmBendR, Anus Control, Penis Cum, Genital Hide
- other/unnamed (3): Constricted, Testes Cum, Feet Hide

## Animations (3)
- BaigoIdle: 2.5s, 1953 channels, 651 target nodes, paths {'translation': 651, 'rotation': 651, 'scale': 651}
- BaigoWalk: 1.333s, 1953 channels, 651 target nodes, paths {'translation': 651, 'rotation': 651, 'scale': 651}
- rigAction: 0s, 1954 channels, 652 target nodes, paths {'translation': 651, 'rotation': 651, 'scale': 651, 'weights': 1}

## Meshes / parts (22 meshes, 363,977 verts, 351,896 tris)
- Plane.012: 1 prims, 2,917 verts, 5,440 tris, morphs 0, materials ['PaletteMaterial005']
- Sphere.003: 1 prims, 658 verts, 1,088 tris, morphs 3, materials ['PaletteMaterial003']
- Sphere.001: 1 prims, 658 verts, 1,088 tris, morphs 3, materials ['PaletteMaterial003']
- Cube.003: 2 prims, 492 verts, 364 tris, morphs 2, materials ['PaletteMaterial003', 'PaletteMaterial004']
- Cube: 2 prims, 430 verts, 364 tris, morphs 0, materials ['PaletteMaterial003', 'PaletteMaterial004']
- Plane.009: 1 prims, 3,276 verts, 6,044 tris, morphs 0, materials ['PaletteMaterial006']
- Plane.015: 1 prims, 4,708 verts, 8,768 tris, morphs 0, materials ['PaletteMaterial003']
- Cube_Retopology.001: 1 prims, 4,100 verts, 7,272 tris, morphs 6, materials ['Skin']
- Plane.006: 1 prims, 50 verts, 50 tris, morphs 0, materials ['PaletteMaterial003']
- Plane.013: 1 prims, 54 verts, 54 tris, morphs 0, materials ['PaletteMaterial003']
- Plane.014: 1 prims, 60 verts, 60 tris, morphs 0, materials ['PaletteMaterial003']
- Plane.026: 1 prims, 60 verts, 60 tris, morphs 0, materials ['PaletteMaterial003']
- Plane.020: 1 prims, 450 verts, 752 tris, morphs 0, materials ['PaletteMaterial003']
- mesh.002: 1 prims, 8,200 verts, 16,340 tris, morphs 0, materials ['PaletteMaterial007']
- mesh.001: 1 prims, 8,456 verts, 16,848 tris, morphs 0, materials ['PaletteMaterial007']
- mesh: 1 prims, 1,948 verts, 3,892 tris, morphs 0, materials ['PaletteMaterial007']
- Plane.002: 1 prims, 1,742 verts, 2,752 tris, morphs 0, materials ['Cotton']
- Plane.004: 1 prims, 3,118 verts, 4,840 tris, morphs 0, materials ['PaletteMaterial008']
- Plane.008: 1 prims, 3,926 verts, 7,040 tris, morphs 0, materials ['PaletteMaterial009']
- Cube_Retopology.002: 1 prims, 140 verts, 248 tris, morphs 0, materials ['Condom']
- Mesh.001: 1 prims, 89,639 verts, 48,454 tris, morphs 0, materials ['PaletteMaterial001']
- Mesh.003: 1 prims, 228,895 verts, 220,078 tris, morphs 0, materials ['PaletteMaterial002']
- Cloth/attire meshes by name: ['Cube_Retopology.001', 'Cube_Retopology.002']
- Hair meshes by name: none named
- Body mesh candidates: none named

## Rig / skins / physics
- Skins: 15 (joints per skin [651, 651, 651, 651, 651, 651, 651, 651, 651, 651, 651, 651, 651, 651, 651]); nodes 675; mesh-node bindings 22
- Physics-bone candidates (unique, excl. thigh/forearm): 8 — c_ear_01.l, c_ear_01.r, c_ear_02.l, c_ear_02.r, ear_01_ref.l, ear_01_ref.r, ear_02_ref.l, ear_02_ref.r
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (12): PaletteMaterial005, PaletteMaterial003, PaletteMaterial004, PaletteMaterial006, Skin, PaletteMaterial007, Cotton, PaletteMaterial008, PaletteMaterial009, Condom, PaletteMaterial001, PaletteMaterial002
- Images: 9 embedded; textures: 9; image names: PaletteBaseColor, PaletteMetallicRoughness, Baigo Normal, Baigo Roughness, cotton_Normal, cotton_BaseColor, cotton_Roughness, 25_omote_5_0_0_n, 25_omote_5_0_0_d

## Original source vs served GLB
- SmutBase free (CC BY). Source 18 keys vs 11 unique in GLB.
