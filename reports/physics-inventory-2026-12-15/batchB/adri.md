# Adri — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/adri/Adri.glb`
- File: 4,199,500 B, sha256 `e717a9ae61768a2663bbf48024f59e163065aa8cc91032397c847e016bc13a70`
- Generator: glTF-Transform v4.5.1; extensions: EXT_texture_webp, KHR_materials_clearcoat, KHR_materials_ior, KHR_materials_specular, KHR_materials_transmission
- Licence/provenance (models.json): Licence not recorded in repo records — see source record; do not assume a licence
- models.json notes: Served build (4,199,500 B, measured in-repo 2026-11-09): 1 mesh, 1 skin, 20 images, real clips AdriIdle + AdriWalk (UAL retargets onto her own rig; AdriIdle 42 moving nodes incl. arm chain, AdriWalk 61 — tools/audit_glb_anim_variance.py) + AUTHORED_idle_60. Favorite. (Supersedes the retired 85,331,312 B phone master note.)
- Physics profile: `content/profiles/adri.json` (present in repo)

## Verdict
- Base-default: **PARTIAL (served GLB) / YES (original blend)** — Served GLB: 1 merged body mesh, no hair, no clothes, 0 morphs. Original Adrii_v5.2.blend: 1,464 keys (557 on body incl. full FACS), Dress/Bottom/Bra/Top/Pantie/Pastie/Necklace separate, hair rigs 89+57. Re-export owed.
- Statue/Tripo: No. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 0 rows, **0 unique names**; primitive-level count 0 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): none

## Animations (3)
- AdriIdle: 2.5s, 2181 channels, 727 target nodes, paths {'translation': 727, 'rotation': 727, 'scale': 727}
- AdriWalk: 1.333s, 2181 channels, 727 target nodes, paths {'translation': 727, 'rotation': 727, 'scale': 727}
- AUTHORED_idle_60: 2.5s, 2183 channels, 728 target nodes, paths {'translation': 728, 'rotation': 728, 'scale': 727}

## Meshes / parts (1 meshes, 22,852 verts, 40,674 tris)
- Adri Mesh: 18 prims, 22,852 verts, 40,674 tris, morphs 0, materials ['Torso-3', 'Face-2', 'Lips-2', 'Teeth-2.002', 'Ears-2', 'Legs-2', 'EyeSocket-2', 'Mouth-2.002', 'Arms-3', 'Pupils-2', 'EyeMoisture-3', 'Fingernails-2', 'Cornea-2', 'Irises-2', 'Sclera-2', 'Toenails-2', 'GP_Torso-1', 'GP_Torso_Back-1']
- Cloth/attire meshes by name: none named
- Hair meshes by name: none named
- Body mesh candidates: none named

## Rig / skins / physics
- Skins: 1 (joints per skin [727]); nodes 731; mesh-node bindings 1
- Physics-bone candidates (unique, excl. thigh/forearm): 6 — MCH-upper_arm_ik_swing.L, MCH-upper_arm_ik_swing.R, ear.L, ear.R, lBreast, rBreast
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (18): Torso-3, Face-2, Lips-2, Teeth-2.002, Ears-2, Legs-2, EyeSocket-2, Mouth-2.002, Arms-3, Pupils-2, EyeMoisture-3, Fingernails-2, Cornea-2, Irises-2, Sclera-2, Toenails-2, GP_Torso-1, GP_Torso_Back-1
- Images: 20 embedded; textures: 20; image names: Noise, Blue Torso Bump, Blue Torso Diffuse, Bimbofication_Face_B, Adria Head rgb fixed2, Bimbofication_Face_D, Mouth_R_2, Mouth_D_2, MicroDetail_Main, Blue Legs Diffuse, Blue Face Bump, Blue Face Diffuse, Blue Arms Bump, Blue Arms Diffuse, G8Eyes Bump, G8Eyes02, Blue Legs Bump, GoldenPalace_WetMap, GoldenPalace_Specularity, GoldenPalace_Translucency

## Original source vs served GLB
- Licence not recorded; original Adrii_v5.2.rar/blend was a local download (340 MB blend, 106 images, 44 materials). Far richer than GLB (keys/clothes/hair above). No free public source verified in this lane; do not assume paid or free.
