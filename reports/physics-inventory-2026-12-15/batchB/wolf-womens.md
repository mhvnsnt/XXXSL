# Wolf womens — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/wolf-womens/wolf_womens_phone.glb`
- File: 3,342,616 B, sha256 `8dd7faea6e43b8eb18fa80347042663bf136c8341eb724fec94ce2ebb32c38e4`
- Generator: Khronos glTF Blender I/O v5.2.39; extensions: KHR_materials_clearcoat, KHR_materials_specular, KHR_texture_transform
- Licence/provenance (models.json): Licence not recorded in repo records — see source record; do not assume a licence
- models.json notes: Phone file landed 2026-11-03 (3,342,616 B, verified live). 24 meshes, 8 images, AUTHORED_idle_60 header, 0 skins / 33 nodes / 1 channel in this file — NOT counted as a skinned clip; a skinned clip for the women's version is still owed.
- Physics profile: `content/profiles/wolf-women-s.json` (present in repo)

## Verdict
- Base-default: **NO** — 24 unnamed Object_* meshes, 0 skins, animation is 1 channel on 1 node (dummy). Body/clothes/hair/hat exist only as material names. Served file cannot pose or strip layers.
- Statue/Tripo: YES in served form: unskinned/static. Original Sketchfab file is rigged (1.1M tris, CC BY, free) - re-import owed. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 0 rows, **0 unique names**; primitive-level count 0 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): none

## Animations (1)
- AUTHORED_idle_60: 2.5s, 1 channels, 1 target nodes, paths {'translation': 1}

## Meshes / parts (24 meshes, 37,326 verts, 49,494 tris)
- Object_10: 1 prims, 302 verts, 266 tris, morphs 0, materials ['Cloth_.1']
- Object_11: 1 prims, 145 verts, 110 tris, morphs 0, materials ['Cloth']
- Object_14: 1 prims, 4,089 verts, 5,417 tris, morphs 0, materials ['Hair']
- Object_15: 1 prims, 4,089 verts, 5,485 tris, morphs 0, materials ['Hair']
- Object_16: 1 prims, 4,164 verts, 5,582 tris, morphs 0, materials ['Hair']
- Object_17: 1 prims, 1,321 verts, 1,767 tris, morphs 0, materials ['Hair']
- Object_18: 1 prims, 4,039 verts, 5,282 tris, morphs 0, materials ['Hair']
- Object_19: 1 prims, 4,043 verts, 5,441 tris, morphs 0, materials ['Hair']
- Object_20: 1 prims, 4,118 verts, 5,598 tris, morphs 0, materials ['Hair']
- Object_21: 1 prims, 2,443 verts, 3,272 tris, morphs 0, materials ['Hair']
- Object_12: 1 prims, 4,035 verts, 5,448 tris, morphs 0, materials ['Hair']
- Object_13: 1 prims, 2,519 verts, 3,274 tris, morphs 0, materials ['Hair']
- Object_22: 1 prims, 32 verts, 30 tris, morphs 0, materials ['material']
- Object_23: 1 prims, 17 verts, 9 tris, morphs 0, materials ['Hat.1']
- Object_0: 1 prims, 989 verts, 1,183 tris, morphs 0, materials ['Wolf']
- Object_1: 1 prims, 238 verts, 260 tris, morphs 0, materials ['Paws']
- Object_2: 1 prims, 28 verts, 39 tris, morphs 0, materials ['Mouth']
- Object_3: 1 prims, 162 verts, 236 tris, morphs 0, materials ['Claws']
- Object_4: 1 prims, 75 verts, 112 tris, morphs 0, materials ['Ears']
- Object_5: 1 prims, 35 verts, 33 tris, morphs 0, materials ['Nsfw']
- Object_6: 1 prims, 325 verts, 450 tris, morphs 0, materials ['White']
- Object_7: 1 prims, 14 verts, 24 tris, morphs 0, materials ['Black']
- Object_8: 1 prims, 88 verts, 152 tris, morphs 0, materials ['Eyes']
- Object_9: 1 prims, 16 verts, 24 tris, morphs 0, materials ['material_0']
- Cloth/attire meshes by name: none named
- Hair meshes by name: none named
- Body mesh candidates: none named

## Rig / skins / physics
- Skins: 0 (joints per skin []); nodes 33; mesh-node bindings 24
- Physics-bone candidates (unique, excl. thigh/forearm): 0 — none
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (15): Cloth_.1, Cloth, Hair, material, Hat.1, Wolf, Paws, Mouth, Claws, Ears, Nsfw, White, Black, Eyes, material_0
- Images: 8 embedded; textures: 10; image names: Image_5, Image_4, Image_6, Image_7, Image_1, Image_2, Image_3, Image_0

## Original source vs served GLB
- Free CC BY on Sketchfab: 'The Wolf + Rig blender (Women's version)' by Teva (@TerrAxy), https://sketchfab.com/3d-models/the-wolf-rig-blender-womens-version-35c8a811537a4969860f2629357100f8 - rigged original 1.1M tris. Sketchfab download needs account/browser route; not fetched in this lane, not paid.
