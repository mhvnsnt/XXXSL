# Wolf werewolf — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/wolf-werewolf/wolf_werewolf_phone.glb`
- File: 6,650,388 B, sha256 `dfbb38a85fcc1389610430738b2eab4cc68882ac4f7993d1e54d6f1e36e26d16`
- Generator: Khronos glTF Blender I/O v5.2.39; extensions: KHR_materials_clearcoat, KHR_materials_specular, KHR_texture_transform
- Licence/provenance (models.json): Licence not recorded in repo records — see source record; do not assume a licence
- models.json notes: Phone file landed 2026-11-03 (6,650,388 B, verified live). 1 mesh, 8 images, 1 skin, AUTHORED_idle_60.
- Physics profile: `content/profiles/wolf-werewolf.json` (present in repo)

## Verdict
- Base-default: **NO** — 1 fused mesh; cloth/hair/hat/paws are material slots on the same mesh, nothing removable.
- Statue/Tripo: No, skinned 707 joints, but fused-clothes statue by the base-default law. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 0 rows, **0 unique names**; primitive-level count 0 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): none

## Animations (1)
- AUTHORED_idle_60: 2.5s, 2120 channels, 707 target nodes, paths {'translation': 707, 'rotation': 707, 'scale': 706}

## Meshes / parts (1 meshes, 37,073 verts, 49,488 tris)
- Object_1: 15 prims, 37,073 verts, 49,488 tris, morphs 0, materials ['Paws', 'Wolf', 'Mouth', 'Claws', 'Ears', 'Nsfw', 'White', 'Black', 'Eyes', 'material_0', 'Cloth_.1', 'Cloth', 'Hair', 'material', 'Hat.1']
- Cloth/attire meshes by name: none named
- Hair meshes by name: none named
- Body mesh candidates: none named

## Rig / skins / physics
- Skins: 1 (joints per skin [707]); nodes 745; mesh-node bindings 1
- Physics-bone candidates (unique, excl. thigh/forearm): 36 — DEF-breast.L, DEF-breast.R, DEF-ear.L, DEF-ear.L.001, DEF-ear.L.002, DEF-ear.L.003, DEF-ear.L.004, DEF-ear.R, DEF-ear.R.001, DEF-ear.R.002, DEF-ear.R.003, DEF-ear.R.004, MCH-upper_arm_ik_swing.L, MCH-upper_arm_ik_swing.R, ORG-breast.L, ORG-breast.R, ORG-ear.L, ORG-ear.L.001, ORG-ear.L.002, ORG-ear.L.003, ORG-ear.L.004, ORG-ear.R, ORG-ear.R.001, ORG-ear.R.002, ORG-ear.R.003, ORG-ear.R.004, breast.L, breast.R, ear.L, ear.L.002, ear.L.003, ear.L.004, ear.R, ear.R.002, ear.R.003, ear.R.004
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (15): Paws, Wolf, Mouth, Claws, Ears, Nsfw, White, Black, Eyes, material_0, Cloth_.1, Cloth, Hair, material, Hat.1
- Images: 8 embedded; textures: 10; image names: Image_0, Image_1, Image_2, Image_3, Image_5, Image_4, Image_6, Image_7

## Original source vs served GLB
- Same Wolf family; repo records: werewolf GLB 35,225,136 B local original, static Sketchfab export. Free source, exact page not recorded.
