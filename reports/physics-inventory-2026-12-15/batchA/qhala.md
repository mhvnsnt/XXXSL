# Qhala — Batch A inventory

- Source file: mhvnsnt/physics-playground-pwa examples/qhala/Qhala.glb
- Download: downloaded raw this run; size 4,931,052 B; sha256 1e11438f269f3909819cde5ac03b09556bb2559fd164e2a1b23726289be6cb63
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_ior, KHR_materials_specular, KHR_mesh_quantization; required: EXT_meshopt_compression, EXT_texture_webp, KHR_mesh_quantization
- Licence/provenance (models.json): CC BY-NC-SA 4.0 (OC by ratherdevious; geometry by petruz; Blender upgrade by AnnoAD; original rig by Sir Gynn — via SmutBase)
- models.json notes: Serpentine cobra-girl: non-humanoid ragdoll + long-chain spring case. Source rig 2,237 bones (control+deform) — GLB ships the deform rig only. 136 shape keys (thicc, belly size, waist slim), ~58K tris. Physics profile: content/profiles/qhala.json.
- Provenance/source-original check: Source Qhala_Upgrade_Version_1.1.blend FREE pwa release model-intake-20261108; source 136 keys vs 128 served (Qhala_complete.glb entry claims 143 morphs — fuller served variant exists in repo, not this file).

## Counts
- Nodes 1472; meshes 8; skins 8; joints per skin [1463, 1463, 1463, 1463, 1463, 1463, 1463, 1463] (unique joint names 1463)
- Morph targets: 128 entries (86 unique names) — expression/face-class 53, body-class 18, other 57 (keyword classification, names below)
- Animations 2: QhalaIdle (4389ch), QhalaWalk (4389ch)
- Images 10; textures 10; materials 10
- Physics-extension: none in extensionsUsed (no VRM/springbone ext); physics-relevant bones by name: 177 unique
- Base-default capable: YES as creature base — body/head/claws/tongue separate, no attire layer.
- Statue/Tripo flag: No — serpentine rigged, 1463-joint skin.

## Meshes / parts (mesh — nodes — morphs)
- cobra_girl_body_MESH — nodes: qhala_body — prims 1, morphs 34
- Cube — nodes: qhala_eyebrows — prims 1, morphs 6
- Cube.002 — nodes: qhala_eyelashes — prims 1, morphs 38
- cobra_girl_feet_claws_MESH — nodes: qhala_feet_claws — prims 1, morphs 1
- cobra_girl_hand_claws_MESH — nodes: qhala_hand_claws — prims 1, morphs 0
- cobra_girl_head_MESH — nodes: qhala_head — prims 3, morphs 36
- Tiny Eye 1.043 — nodes: qhala_TinyEye — prims 2, morphs 13
- cobra_girl_tongue_MESH — nodes: qhala_tongue — prims 1, morphs 0

## Hair meshes/nodes
none named

## Attire/outfit meshes/nodes
cobra_girl_body_MESH, cobra_girl_feet_claws_MESH, cobra_girl_hand_claws_MESH, cobra_girl_head_MESH, cobra_girl_tongue_MESH

## Body meshes/nodes
Tiny Eye 1.043, qhala_TinyEye, qhala_body, qhala_eyebrows, qhala_eyelashes, qhala_hand_claws, qhala_head, qhala_tongue

## Morph names (unique)
Armature, CORR-KneeBend140-back-L, CORR-KneeBend140-back-R, CORR-KneeBend140-front-L, CORR-KneeBend140-front-R, Cornea Bulge, Fang L, Fang R, Iris - Convex, Iris · Grow, Iris · Oval, Iris · Shrink, Iris · Square, Key 39, Pupil · Cat, Pupil · Goat, Pupil · Heart, Pupil · Oval, Pupil · Reptile, Pupil · Size, Pupil · Square, ab def1, ab def2, abs, anus open, anus pull, areolae big, arms big, belly size, blink, boobs big1, boobs big2, boobs shapeA, boobs shapeB, boobs small, boop, breasts out, breasts pull, breasts together, butt big, butt spread, cheeks puff, eyebrow angry, eyebrow down, eyebrow sad, eyebrow up, eyes open, fangs large, frown, grin, hips big, legs big, lids angry, lids sad, lips part, lower lid down, lower lid up, mouth angry, mouth cat, mouth narrow, mouth raise, mouth wavy, nipples big, nipples flat, nostril enlarge, pregnant, pucker, pucker small, smile, smile open, suck, suck in, suck out, suck wide, tail thickness, thicc, thighs big, upper angry, upper lid down, upper lid up, upper surpirse, upper surprise, vag in, vag open, vag out, waist slim

## Materials
qhala_body_B_tenth, Material, Material.001, qhala_nails, qhala_head_B_tenth, qhala_mouth_B_tenth, socket_inner, Tiny Iris 1.3 (Cat Default Constrict), Tiny Sclera 1.3 (Cat Default Constrict), qhala_mouth_B_tenth.001

## Physics-relevant bone names (unique)
DEF-bip_breast_01_l, DEF-bip_breast_01_r, DEF-bip_breast_02_l, DEF-bip_breast_02_r, DEF-bip_breast_03_l, DEF-bip_breast_03_r, DEF-bip_breast_04_l, DEF-bip_breast_04_r, DEF-bip_butt_l, DEF-bip_butt_r, DEF-bip_tail00, DEF-bip_tail01, DEF-bip_tail010, DEF-bip_tail011, DEF-bip_tail012, DEF-bip_tail013, DEF-bip_tail014, DEF-bip_tail015, DEF-bip_tail016, DEF-bip_tail017, DEF-bip_tail018, DEF-bip_tail019, DEF-bip_tail02, DEF-bip_tail020, DEF-bip_tail021, DEF-bip_tail022, DEF-bip_tail023, DEF-bip_tail024, DEF-bip_tail025, DEF-bip_tail03, DEF-bip_tail04, DEF-bip_tail05, DEF-bip_tail06, DEF-bip_tail07, DEF-bip_tail08, DEF-bip_tail09, MCH-bip_UpperArm_ik_swing_l, MCH-bip_UpperArm_ik_swing_r, MCH-bip_hip_ik_swing_l, MCH-bip_hip_ik_swing_r, MCH-bip_tail01-end-twist.stretch, MCH-bip_tail01-end.parent, MCH-bip_tail01-end.psocket, MCH-bip_tail01-end01.hook, MCH-bip_tail01-end01.parent, MCH-bip_tail01-end02.hook, MCH-bip_tail01-end02.parent, MCH-bip_tail01-end03.hook, MCH-bip_tail01-end03.parent, MCH-bip_tail01-end04.hook, MCH-bip_tail01-end04.parent, MCH-bip_tail01-mid01.parent, MCH-bip_tail01-mid02.parent, MCH-bip_tail01-mid03.parent, MCH-bip_tail01-mid04.parent, MCH-bip_tail01-start.psocket, MCH-bip_tail01-start01.hook, MCH-bip_tail01-start01.parent, MCH-bip_tail01-start02.hook, MCH-bip_tail01-start02.parent, MCH-bip_tail01-start03.hook, MCH-bip_tail01-start03.parent, MCH-bip_tail01-start04.hook, MCH-bip_tail01-start04.parent, MCH-bip_tail01.ik, MCH-bip_tail010.ik, MCH-bip_tail011.ik, MCH-bip_tail012.ik, MCH-bip_tail013.ik, MCH-bip_tail014.ik, MCH-bip_tail015.ik, MCH-bip_tail016.ik, MCH-bip_tail017.ik, MCH-bip_tail018.ik, MCH-bip_tail019.ik, MCH-bip_tail02.ik, MCH-bip_tail020.ik, MCH-bip_tail021.ik, MCH-bip_tail022.ik, MCH-bip_tail023.ik, MCH-bip_tail024.ik, MCH-bip_tail025.ik, MCH-bip_tail03.ik, MCH-bip_tail04.ik, MCH-bip_tail05.ik, MCH-bip_tail06.ik, MCH-bip_tail07.ik, MCH-bip_tail08.ik, MCH-bip_tail09.ik, ORG-bip_breast_01_l, ORG-bip_breast_01_r, ORG-bip_breast_02_l, ORG-bip_breast_02_r, ORG-bip_breast_03_l, ORG-bip_breast_03_r, ORG-bip_breast_04_l, ORG-bip_breast_04_r, ORG-bip_butt_l, ORG-bip_butt_r, ORG-bip_tail00, ORG-bip_tail01, ORG-bip_tail010, ORG-bip_tail011, ORG-bip_tail012, ORG-bip_tail013, ORG-bip_tail014, ORG-bip_tail015, ORG-bip_tail016, ORG-bip_tail017, ORG-bip_tail018, ORG-bip_tail019, ORG-bip_tail02, ORG-bip_tail020, ORG-bip_tail021, ORG-bip_tail022, ORG-bip_tail023, ORG-bip_tail024, ORG-bip_tail025, ORG-bip_tail03, ORG-bip_tail04, ORG-bip_tail05, ORG-bip_tail06, ORG-bip_tail07, ORG-bip_tail08, ORG-bip_tail09, bip_breast_01_l, bip_breast_01_r, bip_breast_02_l, bip_breast_02_r, bip_breast_03_l, bip_breast_03_r, bip_breast_04_l, bip_breast_04_r, bip_butt_l, bip_butt_r, bip_tail00, bip_tail01, bip_tail01-end, bip_tail01-end-twist, bip_tail01-end01, bip_tail01-end02, bip_tail01-end03, bip_tail01-end04, bip_tail01-master, bip_tail01-mid01, bip_tail01-mid02, bip_tail01-mid03, bip_tail01-mid04, bip_tail01-start, bip_tail01-start01, bip_tail01-start02, bip_tail01-start03, bip_tail01-start04, bip_tail010, bip_tail011, bip_tail012, bip_tail013, bip_tail014, bip_tail015, bip_tail016, bip_tail017, bip_tail018, bip_tail019, bip_tail02, bip_tail020, bip_tail021, bip_tail022, bip_tail023, bip_tail024, bip_tail025, bip_tail03, bip_tail04, bip_tail05, bip_tail06, bip_tail07, bip_tail08, bip_tail09

## Image names
body_glow, body_Normal, body_BaseColor, head_glow, head_Normal, head_BaseColor, head_eyemask, mouth_Glow, mouth_Normal, mouth_BaseColor
