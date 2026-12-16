# Lizzy — Batch C inventory

- Source file: `mhvnsnt/physics-playground-pwa` `examples/lizzy/Lizzy.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 3,806,016 B, sha256 `4512c02e0c2586776f5533e6735f95b2188cf1aba0facd7a389529c5d621dae0`
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, EXT_texture_webp, KHR_materials_ior, KHR_materials_specular, KHR_mesh_quantization; required: EXT_meshopt_compression, EXT_texture_webp, KHR_mesh_quantization
- Provenance (physics-playground-pwa content/models.json): license/source: CC0 1.0 (TealGerudo via SmutBase)
- Repo note: Served build (3,806,016 B, 2026-11-10): converted in-repo from the batch-3 intake .blend (Lizzy) with Blender 5.2.4, morphs preserved (export_apply=False), then the lossless no-prune texture reduction + meshopt pipeline. 12 meshes, 1 skin (686-bone rig), 18 images, 63 morph targets, 0 anims — no clip in the source, viewer shows the named-gap state. The exporter's material conversion wired her shader-mask textures as base colour (black skin and hair, blank eyes in the first export); the shipped build's skin, hair, coat, eyes, teeth, gums, tongue and pants materials are rebuilt from Cycles bakes of the author's own evaluated diffuse, taken in-session from the untouched source scene. Eye disclosure: her iris texture is in the file and pixel-verified identical to the bake, but in the source her eyeballs are aimed by Damped Track constraints on target empties; glTF carries no constraints, so in bind pose the backs of the eyeballs show — the eyes read correctly once the eye bones are aimed at runtime. 187 Rigify WGT widget meshes excluded at export. Intake source: SmutBase batch-3, re-pulled 2026-11-10, SHA-256 verified against the publisher's listing.
- **Verdict: Likely base-default capable (separate jacket/skirt/shirt), 47 morphs (mostly face), no anim; eye-aim constraint loss disclosed in repo note.**

## Morphs / shape keys
- Unique named morphs: **47**; total targets summed per-mesh (max per mesh): 55
- Classes (unique names, name-based): {'face/expression/viseme': 35, 'other/unnamed-type': 4, 'body shape': 2, 'corrective/JCM/driver': 4, 'attire/clothing': 2}
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Mesh `Cube.001`: 40 targets
- Mesh `Sphere.001`: 2 targets
- Mesh `Cube.008`: 8 targets
- Mesh `Cube.005`: 4 targets
- Mesh `Plane.002`: 1 targets
- Names: `Crown`, `Highclosed`, `Highopen`, `L/H toggle`, `Lowopen`, `ah mouth`, `anusopen`, `boobscalar`, `correct_blink.B.L`, `correct_blink.B.R`, `correct_blink.T.L`, `correct_blink.T.R`, `grin.L`, `grin.R`, `jacket`, `lip F`, `lip down.B.L`, `lip down.B.R`, `lip down.T.L`, `lip down.T.R`, `lip in.B.L`, `lip in.B.R`, `lip in.T.L`, `lip in.T.R`, `lip side.B.L`, `lip side.B.R`, `lip side.T.L`, `lip side.T.R`, `lip up.B.L`, `lip up.B.R`, `lip up.T.L`, `lip up.T.R`, `lip wide.L`, `lip wide.R`, `oh mouth`, `open smile.L`, `open smile.R`, `pucker lip`, `puff cheek.L`, `puff cheek.R`, `pupil.L`, `pupil.R`, `shirt`, `smile.L`, `smile.R`, `suck cheek.L`, `suck cheek.R`

## Animations
- None embedded.

## Meshes / parts / attire / hair / layers
- Meshes 12 (15 primitives, ~25,250 verts summed, ~39,273 indexed tris summed); nodes 710, mesh nodes 12, skinned mesh nodes 12, scenes 1, cameras 0
- Mesh names: `Cube.001`, `Cube.007`, `Cube.009`, `Sphere.001`, `Cube.008`, `Cube.005`, `Mesh`, `Plane.002`, `Jacket__M_Coat`, `Shs_SHI017__M_SHI007-mesh_mesh0`, `Plane.003`, `Body__M_Skirt`
- Attire/part meshes (name match): `Jacket__M_Coat`, `Body__M_Skirt`
- Hair meshes (name match): none found by name; hair-named nodes/bones total 6
- Body/face meshes (name match): `Body__M_Skirt`
- Prop/set meshes (name match): `Cube.001`, `Cube.007`, `Cube.009`, `Cube.008`, `Cube.005`, `Plane.002`, `Plane.003`
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 6
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 12; joints total across skins 8232; largest skin 686 joints
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Skin `Lizzy Rig`: 686 joints, root `None`, sample: MCH-foot_ik_socket.L, foot_ik.L, foot_heel_ik.L, MCH-thigh_ik_target.L, MCH-heel.02_rock.L.001, MCH-heel.02_rock.L, MCH-heel.02_roll.L.001, MCH-heel.02_roll.L, MCH-foot_ik_socket.R, foot_ik.R, foot_heel_ik.R, MCH-thigh_ik_target.R, MCH-heel.02_rock.R.001, MCH-heel.02_rock.R, MCH-heel.02_roll.R.001, MCH-heel.02_roll.R, MCH-foot_pole_ik_socket.L, thigh_ik_target.L
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 7: B_hair, F_hair, F_hair.001, L_B_hair, R_B_hair, breast.L, breast.R

## Textures / materials
- Images 18 {'image/webp': 18}; textures 18; materials 14
- Image names: `8_skin`, `Rome_tentacles`, `8_eyeglass`, `8_eye`, `8_tongue`, `8_gums`, `8_teeth`, `M_AMB006_Nrm`, `M_AMB006_Alb`, `m_amb006_mtl-M_AMB006_Rgh`, `M_Coat_Nrm`, `M_Coat_Alb`, `M_HAP001_Nrm`, `M_HAP001_Alb`, `M_HAP001_Mtl-M_HAP001_Rgh`, `shiver_pants`, `M_Skirt_Nrm`, `M_Skirt_Alb`
- Materials: `8_skin`, `Rome_tentacles`, `8_eyeglass`, `8_eye`, `8_facemask`, `8_tongue`, `8_gums`, `8_teeth`, `M_AMB006`, `M_Coat`, `Effect_M_SHI007`, `shiver_pants`, `pants_button`, `M_Skirt`
- Non-opaque (alpha) materials: none; materials without baseColor texture: 2 (8_facemask, pants_button)

