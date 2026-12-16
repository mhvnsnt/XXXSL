# Studio Female — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/studio-female/studio_female_clip.glb`
- File: 3,531,488 B, sha256 `2d8edc2b8b07d30e25565addcbcf44f0f26a430120d3def76e8c570ad73a09ac`
- Generator: Khronos glTF Blender I/O v5.2.39; extensions: none
- Licence/provenance (models.json): Licence not recorded in repo records — see source record; do not assume a licence
- models.json notes: Phone clip landed 2026-11-03 (3,531,488 B, verified live). 3 meshes (GEO-body_female_realistic 42,340 verts + eyes), 706-joint rig, AUTHORED_step_sway_loop frames 1-85, 0 images/textures in this clip.
- Physics profile: `content/profiles/blender-studio-female.json` (present in repo)

## Verdict
- Base-default: **YES (base only)** — GEO-body_female_realistic + 2 eye meshes, 1 plain material, 0 textures, 0 morphs, no hair/clothes. Clean sculpt base, everything else owed.
- Statue/Tripo: No. Rigged 706 (Rigify), authored sway clip. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 0 rows, **0 unique names**; primitive-level count 0 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): none

## Animations (1)
- AUTHORED_step_sway_loop: 2.833s, 2118 channels, 706 target nodes, paths {'translation': 706, 'rotation': 706, 'scale': 706}

## Meshes / parts (3 meshes, 46,692 verts, 23,336 tris)
- GEO-body_female_realistic: 1 prims, 42,340 verts, 21,160 tris, morphs 0, materials ['StudioFemaleSkin']
- GEO-body_female_realistic.eye.L: 1 prims, 2,176 verts, 1,088 tris, morphs 0, materials [None]
- GEO-body_female_realistic.eye.R: 1 prims, 2,176 verts, 1,088 tris, morphs 0, materials [None]
- Cloth/attire meshes by name: none named
- Hair meshes by name: none named
- Body mesh candidates: ['GEO-body_female_realistic', 'GEO-body_female_realistic.eye.L', 'GEO-body_female_realistic.eye.R']

## Rig / skins / physics
- Skins: 1 (joints per skin [706]); nodes 710; mesh-node bindings 3
- Physics-bone candidates (unique, excl. thigh/forearm): 36 — DEF-breast.L, DEF-breast.R, DEF-ear.L, DEF-ear.L.001, DEF-ear.L.002, DEF-ear.L.003, DEF-ear.L.004, DEF-ear.R, DEF-ear.R.001, DEF-ear.R.002, DEF-ear.R.003, DEF-ear.R.004, MCH-upper_arm_ik_swing.L, MCH-upper_arm_ik_swing.R, ORG-breast.L, ORG-breast.R, ORG-ear.L, ORG-ear.L.001, ORG-ear.L.002, ORG-ear.L.003, ORG-ear.L.004, ORG-ear.R, ORG-ear.R.001, ORG-ear.R.002, ORG-ear.R.003, ORG-ear.R.004, breast.L, breast.R, ear.L, ear.L.002, ear.L.003, ear.L.004, ear.R, ear.R.002, ear.R.003, ear.R.004
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (1): StudioFemaleSkin
- Images: 0 embedded; textures: 0; image names: 

## Original source vs served GLB
- Blender Studio Human Base Meshes v1.4.1, CC0 free (blender.org demo files). Original bundle has 17 base meshes (male/female realistic+stylized, heads, hands, feet, eyes) but no morphs/clothes/hair either. Direct zip fetch was blocked by the proxy ('Your request was blocked'); identified, not re-downloaded, not paid.
