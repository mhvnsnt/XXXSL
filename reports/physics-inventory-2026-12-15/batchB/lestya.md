# Lestya — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/lestya/Lestya.glb`
- File: 4,624,352 B, sha256 `de7042f427c638983746fe75e694a5bd9cfe84011a0c21ce05480b612d8db8d4`
- Generator: glTF-Transform v4.5.1; extensions: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_ior, KHR_materials_specular, KHR_mesh_quantization
- Licence/provenance (models.json): CC BY-NC-ND 4.0 (pchelkashART; character: boogieman931 — via SmutBase)
- models.json notes: Tall/athletic female (206 cm). 779-bone rig, 3 shape keys, ~65K tris; only model of the ten with real multi-frame actions in source (kept in the GLB). Physics profile: content/profiles/lestya.json.
- Physics profile: `content/profiles/lestya.json` (present in repo)

## Verdict
- Base-default: **YES** — Clean named layers: body / clothes / shoes / bracelet / hair1-4 / brows / lashes / eyes / teeth / tongue. Only batch member with real source actions kept (blink/fist/shoes + idle/walk).
- Statue/Tripo: No. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 2 rows, **2 unique names**; primitive-level count 2 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): body/corrective 1, other/unnamed 1
- body/corrective (1): CTRL-anus
- other/unnamed (1): CTRL-vag

## Animations (8)
- LestyaIdle: 2.5s, 2337 channels, 779 target nodes, paths {'translation': 779, 'rotation': 779, 'scale': 779}
- LestyaWalk: 1.333s, 2337 channels, 779 target nodes, paths {'translation': 779, 'rotation': 779, 'scale': 779}
- rig_anus: 0.417s, 2338 channels, 780 target nodes, paths {'translation': 779, 'rotation': 779, 'scale': 779, 'weights': 1}
- rig_blink_bot: 0.417s, 2338 channels, 780 target nodes, paths {'translation': 779, 'rotation': 779, 'scale': 779, 'weights': 1}
- rig_blink_top: 0.417s, 2338 channels, 780 target nodes, paths {'translation': 779, 'rotation': 779, 'scale': 779, 'weights': 1}
- rig_fist: 0.417s, 2338 channels, 780 target nodes, paths {'translation': 779, 'rotation': 779, 'scale': 779, 'weights': 1}
- rig_vag: 0.417s, 2338 channels, 780 target nodes, paths {'translation': 779, 'rotation': 779, 'scale': 779, 'weights': 1}
- shoes: 0.417s, 2338 channels, 780 target nodes, paths {'translation': 779, 'rotation': 779, 'scale': 779, 'weights': 1}

## Meshes / parts (14 meshes, 37,580 verts, 64,608 tris)
- body: 1 prims, 22,148 verts, 39,644 tris, morphs 2, materials ['body']
- eye.l: 1 prims, 3,246 verts, 6,144 tris, morphs 0, materials ['eye']
- bracelet: 1 prims, 209 verts, 352 tris, morphs 0, materials ['bracelet']
- clothes: 1 prims, 1,226 verts, 2,092 tris, morphs 0, materials ['clothes']
- eyebrows: 1 prims, 21 verts, 24 tris, morphs 0, materials ['Material.006']
- eyelashes: 1 prims, 39 verts, 44 tris, morphs 0, materials ['Material.006']
- hair1: 1 prims, 1,088 verts, 1,596 tris, morphs 0, materials ['hair']
- hair2: 1 prims, 83 verts, 140 tris, morphs 0, materials ['hair']
- hair3: 1 prims, 156 verts, 220 tris, morphs 0, materials ['hair']
- hair4: 1 prims, 408 verts, 570 tris, morphs 0, materials ['hair']
- shoes: 1 prims, 5,875 verts, 9,572 tris, morphs 0, materials ['clothes.001']
- teath.b: 1 prims, 1,364 verts, 1,808 tris, morphs 0, materials ['teath']
- teath.t: 1 prims, 1,368 verts, 1,808 tris, morphs 0, materials ['teath']
- tongue: 1 prims, 349 verts, 594 tris, morphs 0, materials ['tongue']
- Cloth/attire meshes by name: ['bracelet', 'clothes', 'shoes']
- Hair meshes by name: ['hair1', 'hair2', 'hair3', 'hair4']
- Body mesh candidates: ['body']

## Rig / skins / physics
- Skins: 13 (joints per skin [779, 779, 779, 779, 779, 779, 779, 779, 779, 779, 779, 779, 779]); nodes 795; mesh-node bindings 14
- Physics-bone candidates (unique, excl. thigh/forearm): 46 — DEF-butt.l, DEF-butt.r, DEF-perineum_rear.l, DEF-perineum_rear.r, MCH-butt.l, MCH-butt.r, MCH-perineum_anchor_rear.l, MCH-perineum_anchor_rear.r, breast_1.l, breast_1.r, breast_2.l, breast_2.r, c_breast_1.l, c_breast_1.r, c_breast_2.l, c_breast_2.r, c_breast_4.l, c_breast_4.r, c_ear_01.l, c_ear_01.r, c_ear_02.l, c_ear_02.r, ear_01_ref.l, ear_01_ref.r, ear_02_ref.l, ear_02_ref.r, hair1_1, hair1_2, hair1_3, hair1_4, hair1_5, hair2_1.l, hair2_1.r, hair2_2.l, hair2_2.r, hair2_3.l, hair2_3.r, hair3_1.l, hair3_1.r, hair3_2.l, hair3_2.r, hair3_3.l, hair3_3.r, hair4_1, hair4_2, hair4_3
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (9): body, eye, bracelet, clothes, Material.006, hair, clothes.001, teath, tongue
- Images: 9 embedded; textures: 9; image names: Material, Material, Soothing-Ruby_eye_Normal, Soothing-Ruby_eye_BaseColor, Material, Material, clothes_Metallic-clothes_Roughness, Material_Normal_OpenGL, Material_Base_color

## Original source vs served GLB
- SmutBase free (CC BY-NC-ND, pchelkashART). Source 3 keys vs 2 in GLB; actions already kept.
