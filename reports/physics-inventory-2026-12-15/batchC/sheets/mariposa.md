# Mariposa (western-heart) — Batch C inventory

- Source file: `mhvnsnt/western-heart` `game/assets/models/mariposa.glb`
- Downloaded + parsed 2026-12-15 (glTF JSON chunk; GLB deleted after parse): 25,177,360 B, sha256 `ca9cf441d84fdbc79f3a66d5c2aa18bdbb003b23d62fec5127931cdbab74202e`
- Generator: glTF-Transform v4.5.1; extensionsUsed: EXT_meshopt_compression, KHR_mesh_quantization; required: EXT_meshopt_compression, KHR_mesh_quantization
- Provenance: western-heart game/assets/models/mariposa.glb; MODEL-STATUS.md: one of '6 Tripo statics' — k-NN weight transfer from Pantera, 1 skinned mesh, 49 bones, 1.75m, wings follow arm/shoulder bones. customization/parts/mariposa-default/MANIFEST.json describes a separate Tekken-6-base Slot 1 Butterfly Default build (36 body meshes, parametric morphs recorded in manifest, hair-original GLB part); roster/mariposa/attires/butterfly-default/ path named in manifest returned 404 on main 2026-12-15. Tripo statue origin = excluded from XXXSL.
- **Verdict: Excluded from XXXSL (Tripo statue).**

## Morphs / shape keys
- Unique named morphs: **0**; total targets summed per-mesh (max per mesh): 0
- Classes (unique names, name-based): none
- Count note: repo notes' morph totals (e.g. Astra 1,449 / Vielra 1,965 / Hara 4,403) are primitive-summed targets; unique named shape keys above are the usable key count.
- Names: none — served GLB carries NO morph targets.

## Animations
- None embedded.

## Meshes / parts / attire / hair / layers
- Meshes 1 (1 primitives, ~1,013,363 verts summed, ~1,919,310 indexed tris summed); nodes 51, mesh nodes 1, skinned mesh nodes 1, scenes 1, cameras 0
- Mesh names: ``
- Attire/part meshes (name match): none found by name
- Hair meshes (name match): none found by name; hair-named nodes/bones total 0
- Body/face meshes (name match): none found by name
- Prop/set meshes (name match): none
- Hidden nodes (KHR_node_visibility): none; non-unit-scale nodes: 0
- Layers note: glTF has no Blender collections; wardrobe layering shows as separate meshes/nodes above (all visible unless listed hidden).

## Bones / skins / physics
- Skins 1; joints total across skins 49; largest skin 49 joints
- Skin `(unnamed)`: 49 joints, root `None`, sample: Hips, Spine, Spine1, Spine2, Neck, Head, LeftShoulder, LeftArm, LeftForeArm, LeftHand, LeftHandThumb1, LeftHandThumb2, LeftHandIndex1, LeftHandIndex2, LeftHandIndex3, LeftHandMiddle1, LeftHandMiddle2, LeftHandMiddle3
- Physics extensions in GLB: none (no spring-bone/cloth extension = physics must be wired at runtime/profile, not shipped in file)
- Physics-candidate bones (hair/skirt/cloth/jiggle/tail/wing names): 0

## Textures / materials
- Images 3 {'image/jpeg': 2, 'image/png': 1}; textures 3; materials 1
- Image names: `Color_187bb8a9-669f-4a56-9b2c-f1ab87cbd225`, `ORM_187bb8a9-669f-4a56-9b2c-f1ab87cbd225`, `NormalGL_187bb8a9-669f-4a56-9b2c-f1ab87cbd225`
- Materials: `tripo_material_187bb8a9-669f-4a56-9b2c-f1ab87cbd225`
- Non-opaque (alpha) materials: none; materials without baseColor texture: 0

