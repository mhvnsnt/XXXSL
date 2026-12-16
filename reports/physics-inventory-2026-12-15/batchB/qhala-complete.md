# Qhala complete — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/qhala/Qhala_complete.glb`
- File: 3,393,316 B, sha256 `70fc551778db29c3b05222855443c1e86563383321e72efd83f0baead2cbef24`
- Generator: glTF-Transform v4.5.1; extensions: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_ior, KHR_materials_specular, KHR_mesh_quantization
- Licence/provenance (models.json): CC BY-NC-SA 4.0 (OC by ratherdevious; geometry by petruz; Blender upgrade by AnnoAD; original rig by Sir Gynn — via SmutBase)
- models.json notes: Served build (3,393,316 B, 2026-11-09): texture-reduced Pages-fit export of the 30,880,812 B phone file (textures to 1024px WebP + meshopt; geometry, rig, morphs and all 3 anims preserved; one unreferenced skin dropped by dedup, disclosed). 8 meshes, 9 images, 3 anims, 143 morph targets. Complete version; distinct file from examples/qhala/Qhala.glb. Favorite.
- Physics profile: `content/profiles/qhala.json` (present in repo)

## Verdict
- Base-default: **YES (base, no clothes layer)** — cobra_girl body/head/feet-claws/hand-claws/tongue/eyes separate; suit look is body texture, no clothing meshes to remove. 71 morphs, authored life animation with shape-key tracks. Original blend 136 keys.
- Statue/Tripo: No. 1,463-joint rig, tail chain. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 71 rows, **71 unique names**; primitive-level count 143 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): body/corrective 24, expression/face 20, other/unnamed 27
- expression/face (20): tail thickness, eyebrow up, eyebrow down, eyebrow sad, eyebrow angry, upper angry, blink, eyes open, lids sad, lids angry, smile, smile open, frown, mouth angry, mouth wavy, mouth raise, mouth narrow, mouth cat, lips part, cheeks puff
- body/corrective (24): thicc, belly size, waist slim, abs, hips big, thighs big, arms big, butt big, legs big, breasts together, breasts out, breasts pull, nipples flat, nipples big, areolae big, anus open, anus pull, butt spread, pregnant, CORR-KneeBend140-back-R, CORR-KneeBend140-back-L, CORR-KneeBend140-front-R, CORR-KneeBend140-front-L, Armature
- other/unnamed (27): boobs big1, boobs big2, boobs small, boobs shapeA, boobs shapeB, vag open, vag in, vag out, ab def1, ab def2, upper surpirse, upper lid down, upper lid up, lower lid down, lower lid up, grin, pucker, pucker small, suck, suck in, suck out, suck wide, fangs large, nostril enlarge, boop, Fang L, Fang R

## Animations (3)
- QHala_AUTHORED_LIFE_v01: 6s, 4396 channels, 1470 target nodes, paths {'translation': 1463, 'rotation': 1463, 'scale': 1463, 'weights': 7}
- QHala_AUTHORED_LIFE_lash_shapekeys: 6s, 1 channels, 1 target nodes, paths {'weights': 1}
- QHala_AUTHORED_LIFE_head_shapekeys: 6s, 1 channels, 1 target nodes, paths {'weights': 1}

## Meshes / parts (8 meshes, 32,834 verts, 59,082 tris)
- cobra_girl_body_MESH: 1 prims, 16,976 verts, 30,836 tris, morphs 34, materials ['qhala_body_B_tenth']
- Cube: 1 prims, 64 verts, 120 tris, morphs 0, materials ['Material']
- Cube.002: 1 prims, 184 verts, 332 tris, morphs 0, materials ['Material']
- cobra_girl_feet_claws_MESH: 1 prims, 2,700 verts, 4,640 tris, morphs 1, materials ['qhala_nails']
- cobra_girl_hand_claws_MESH: 1 prims, 2,700 verts, 4,640 tris, morphs 0, materials ['qhala_nails']
- cobra_girl_head_MESH: 3 prims, 8,477 verts, 15,352 tris, morphs 36, materials ['qhala_head_B_tenth', 'qhala_mouth_B_tenth', 'socket_inner']
- Tiny Eye 1.043: 2 prims, 774 verts, 1,504 tris, morphs 0, materials ['Tiny Iris 1.3 (Cat Default Constrict)', 'Tiny Sclera 1.3 (Cat Default Constrict)']
- cobra_girl_tongue_MESH: 1 prims, 959 verts, 1,658 tris, morphs 0, materials ['qhala_mouth_B_tenth']
- Cloth/attire meshes by name: ['cobra_girl_body_MESH', 'cobra_girl_feet_claws_MESH', 'cobra_girl_hand_claws_MESH', 'cobra_girl_head_MESH', 'cobra_girl_tongue_MESH']
- Hair meshes by name: none named
- Body mesh candidates: none named

## Rig / skins / physics
- Skins: 1 (joints per skin [1463]); nodes 2249; mesh-node bindings 8
- Physics-bone candidates (unique, excl. thigh/forearm): 177 — DEF-bip_breast_01_l, DEF-bip_breast_01_r, DEF-bip_breast_02_l, DEF-bip_breast_02_r, DEF-bip_breast_03_l, DEF-bip_breast_03_r, DEF-bip_breast_04_l, DEF-bip_breast_04_r, DEF-bip_butt_l, DEF-bip_butt_r, DEF-bip_tail00, DEF-bip_tail01, DEF-bip_tail010, DEF-bip_tail011, DEF-bip_tail012, DEF-bip_tail013, DEF-bip_tail014, DEF-bip_tail015, DEF-bip_tail016, DEF-bip_tail017, DEF-bip_tail018, DEF-bip_tail019, DEF-bip_tail02, DEF-bip_tail020, DEF-bip_tail021, DEF-bip_tail022, DEF-bip_tail023, DEF-bip_tail024, DEF-bip_tail025, DEF-bip_tail03, DEF-bip_tail04, DEF-bip_tail05, DEF-bip_tail06, DEF-bip_tail07, DEF-bip_tail08, DEF-bip_tail09, MCH-bip_UpperArm_ik_swing_l, MCH-bip_UpperArm_ik_swing_r, MCH-bip_hip_ik_swing_l, MCH-bip_hip_ik_swing_r, MCH-bip_tail01-end-twist.stretch, MCH-bip_tail01-end.parent, MCH-bip_tail01-end.psocket, MCH-bip_tail01-end01.hook, MCH-bip_tail01-end01.parent, MCH-bip_tail01-end02.hook, MCH-bip_tail01-end02.parent, MCH-bip_tail01-end03.hook, MCH-bip_tail01-end03.parent, MCH-bip_tail01-end04.hook, MCH-bip_tail01-end04.parent, MCH-bip_tail01-mid01.parent, MCH-bip_tail01-mid02.parent, MCH-bip_tail01-mid03.parent, MCH-bip_tail01-mid04.parent, MCH-bip_tail01-start.psocket, MCH-bip_tail01-start01.hook, MCH-bip_tail01-start01.parent, MCH-bip_tail01-start02.hook, MCH-bip_tail01-start02.parent
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (8): qhala_body_B_tenth, Material, qhala_nails, qhala_head_B_tenth, qhala_mouth_B_tenth, socket_inner, Tiny Iris 1.3 (Cat Default Constrict), Tiny Sclera 1.3 (Cat Default Constrict)
- Images: 9 embedded; textures: 9; image names: body_glow_trim_only, body_Normal, body_BaseColor, head_glow_trim_only, head_Normal, head_BaseColor, mouth_Glow, mouth_Normal, mouth_BaseColor

## Original source vs served GLB
- SmutBase free CC BY-NC-SA: AnnoAD upgrade https://smutba.se/project/4c7cfba9-6c9e-47ac-a450-8bd7cda0a52e/ (original rig https://smutba.se/project/a640af46-de14-4f09-bb93-779ee4710a4b/). Original 136 keys vs 71 in GLB, 2,237 source bones vs 1,463 deform in GLB.
