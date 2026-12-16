# Reptilian/Alien woman — Batch C inventory

- Source file: `mhvnsnt/physics-playground-pwa` `examples/reptilianalienwoman/ReptilianAlienWoman.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 3,125,400 B, sha256 `c4fbbd17843140084d68a69156d1d6a1b6bae583b617a8a3480ea89b83d901be`
- Generator: Khronos glTF Blender I/O v5.2.41; extensionsUsed: KHR_materials_clearcoat, KHR_materials_specular, KHR_materials_ior
- Provenance (physics-playground-pwa content/models.json): license/source: CC BY-SA 4.0 (Trumbonsukk via SmutBase)
- Repo note: Served build (3,125,400 B, 2026-11-10): converted in-repo from the batch-3 intake .blend (Reptilian/Alien woman) with Blender 5.2.4 (the source is a Blender 5.x file; 4.2.3 cannot open it), morphs preserved (export_apply=False); under the 25 MiB Pages cap, served unreduced. 3 meshes, 1 skin (706-joint Rigify rig), 0 morph targets, 0 anims — no clip in the source, viewer shows the named-gap state. Texture disclosure: 2 of the source's 7 packed textures converted (skin base colour + a rock diffuse); the Lizard Skin material's metallic/roughness/height maps did not survive the exporter's material conversion (factor-only in the GLB), and one unused temp image was placeholdered. ~220 Rigify WGT widget meshes excluded at export (rig UI, not character geometry). Intake source: SmutBase batch-3, re-pulled 2026-11-10, SHA-256 verified against the publisher's listing.
- **Verdict: Rigged (706 joints) but 3 fused meshes, 0 morphs, 2 images, no attire/hair separation: NOT base-default as served; outfit + keys owed (source had no morphs/clip per repo note).**

## Morphs / shape keys
- Unique named morphs: **0**; total targets summed per-mesh (max per mesh): 0
- Classes (unique names, name-based): none
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Names: none — served GLB carries NO morph targets.

## Animations
- None embedded.

## Meshes / parts / attire / hair / layers
- Meshes 3 (3 primitives, ~12,098 verts summed, ~14,308 indexed tris summed); nodes 714, mesh nodes 3, skinned mesh nodes 1, scenes 1, cameras 0
- Mesh names: `Object_0.002`, `Sphere.002`, `Sphere.003`
- Attire/part meshes (name match): none found by name
- Hair meshes (name match): none found by name; hair-named nodes/bones total 0
- Body/face meshes (name match): none found by name
- Prop/set meshes (name match): none
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 5
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 1; joints total across skins 706; largest skin 706 joints
- Skin `rig`: 706 joints, root `None`, sample: MCH-foot_ik.parent.L, foot_ik.L, foot_spin_ik.L, foot_heel_ik.L, MCH-heel.02_rock2.L, MCH-heel.02_rock1.L, MCH-heel.02_roll2.L, MCH-heel.02_roll1.L, MCH-foot_roll.L, MCH-thigh_ik_target.L, MCH-toe_ik_parent.L, toe_ik.L, MCH-foot_ik.parent.R, foot_ik.R, foot_spin_ik.R, foot_heel_ik.R, MCH-heel.02_rock2.R, MCH-heel.02_rock1.R
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 10: DEF-breast.L, DEF-breast.R, MCH-thigh_ik_swing.L, MCH-thigh_ik_swing.R, MCH-upper_arm_ik_swing.L, MCH-upper_arm_ik_swing.R, ORG-breast.L, ORG-breast.R, breast.L, breast.R

## Textures / materials
- Images 2 {'image/jpeg': 2}; textures 4; materials 2
- Image names: `Dragon_Skin_02`, `Cracked_Rock_02-diffuse`
- Materials: `Lizard Skin`, `Eyeball / Pixel Eyeball`
- Non-opaque (alpha) materials: none; materials without baseColor texture: 1 (Eyeball / Pixel Eyeball)

