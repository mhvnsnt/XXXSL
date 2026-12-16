# Kiriko — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/kiriko/Kiriko.glb`
- File: 5,286,424 B, sha256 `69cbf08ed48e0aae081f981817acca0c47f37a54d3b18e3459b5c246f5dcc52b`
- Generator: glTF-Transform v4.5.1; extensions: EXT_meshopt_compression, KHR_mesh_quantization
- Licence/provenance (models.json): Licence not recorded in repo records — see source record; do not assume a licence
- models.json notes: Served build (5,286,424 B, measured in-repo 2026-11-09): 4 meshes, 14 images, 2 real clips (KirikoIdle 2.5 s + KirikoWalk 1.33 s, UAL retargets onto her own rig, meshopt — same treatment as Adri). Favorite, original (SultryRenders). (Supersedes the 27,063,092 B phone-file note, which predates the clip retarget.)
- Physics profile: `content/profiles/kiriko.json (+ kiriko-original.json)` (present in repo)

## Verdict
- Base-default: **PARTIAL (served GLB) / YES (original blend)** — Served: Genesis8Female body + hair + brows + lashes, no clothes, 0 morphs. Original Kiriko Blacked.blend: 707 keys (410 body correctives, 250 anatomy, 16 face), panty/mask clothes, Rigify 624 + Genesis 246. Re-export owed.
- Statue/Tripo: No. Idle/walk retargets. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 0 rows, **0 unique names**; primitive-level count 0 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): none

## Animations (2)
- KirikoIdle: 2.5s, 738 channels, 246 target nodes, paths {'translation': 246, 'rotation': 246, 'scale': 246}
- KirikoWalk: 1.333s, 738 channels, 246 target nodes, paths {'translation': 246, 'rotation': 246, 'scale': 246}

## Meshes / parts (4 meshes, 259,879 verts, 362,663 tris)
- Genesis8FemaleEyelashes: 2 prims, 490 verts, 704 tris, morphs 0, materials ['PHONE_EyeMoisture-5', 'PHONE_Eyelashes-1']
- Kiriko Eyebrowns_18680: 2 prims, 18,680 verts, 16,812 tris, morphs 0, materials ['PHONE_Layer1-1', 'PHONE_Layer2-1']
- Kiriko FInal Hair_217516: 4 prims, 217,796 verts, 304,491 tris, morphs 0, materials ['PHONE_Main-1', 'PHONE_Bow-1', 'PHONE_HairA-1', 'PHONE_HairB-1']
- Genesis8Female: 21 prims, 22,913 verts, 40,656 tris, morphs 0, materials ['PHONE_Torso-5', 'PHONE_Face-3', 'PHONE_Lips-3', 'PHONE_Teeth-3', 'PHONE_Ears-3', 'PHONE_Legs-3', 'PHONE_EyeSocket-3', 'PHONE_Mouth-3', 'PHONE_Arms-4', 'PHONE_Pupils-3', 'PHONE_EyeMoisture-4', 'PHONE_Fingernails-3', 'PHONE_Cornea-3', 'PHONE_Irises-3', 'PHONE_Sclera-3', 'PHONE_Toenails-3', 'PHONE_Torso-6', 'PHONE_Gen-1', 'PHONE_AP_Anus-1', 'PHONE_Torso-8', 'PHONE_Arms-6']
- Cloth/attire meshes by name: none named
- Hair meshes by name: ['Kiriko FInal Hair_217516']
- Body mesh candidates: ['Genesis8FemaleEyelashes', 'Genesis8Female']

## Rig / skins / physics
- Skins: 4 (joints per skin [246, 246, 246, 246]); nodes 251; mesh-node bindings 4
- Physics-bone candidates (unique, excl. thigh/forearm): 4 — lBreast, lEar, rBreast, rEar
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (29): PHONE_EyeMoisture-5, PHONE_Eyelashes-1, PHONE_Layer1-1, PHONE_Layer2-1, PHONE_Main-1, PHONE_Bow-1, PHONE_HairA-1, PHONE_HairB-1, PHONE_Torso-5, PHONE_Face-3, PHONE_Lips-3, PHONE_Teeth-3, PHONE_Ears-3, PHONE_Legs-3, PHONE_EyeSocket-3, PHONE_Mouth-3, PHONE_Arms-4, PHONE_Pupils-3, PHONE_EyeMoisture-4, PHONE_Fingernails-3, PHONE_Cornea-3, PHONE_Irises-3, PHONE_Sclera-3, PHONE_Toenails-3, PHONE_Torso-6, PHONE_Gen-1, PHONE_AP_Anus-1, PHONE_Torso-8, PHONE_Arms-6
- Images: 14 embedded; textures: 14; image names: eyelashes_D, hair_N, hair_D, base_N, base_D, hairA_RGBA, hairB_RGBA, body_D, face_D, mouth_D, legs_D, arms_D, eyes_N, eyes_D

## Original source vs served GLB
- Licence not recorded; original SultryRenders 'Kiriko Blacked' blend+textures 169-199 MB local. 707 keys + clothes vs 0 morphs/no clothes in GLB. No free public source verified; the Mustard Kiriko found online is a different model.
