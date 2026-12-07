# Exporter proof — Mileena (Lane 3)

Date: Dec 6–7, 2026. Blender 4.2.0 (this VM).

## What is in this folder

- `mileena_source.blend` (170,644,732 B) — Mileena's real source file,
  reassembled from the repo's own split pieces
  (`source_chunks/models/mileena.blend.parts/`, 9 parts) and hash-checked:
  SHA-256 `9cdf5fd49464620fdcf562bf4e3db081528fc18429131317a6e3370400200432`
  — matches the repo's MANIFEST.json exactly.
- `mileena_source_counts.json` — every mesh, shape key, bone and skin-weight
  count read out of that source file in Blender.
- `mileena_morph_OFF.glb` (3,729,904 B) — control run: same source,
  morphs switched off. 0 morph targets. This is what a morph-off export does.
- `mileena_morph_ON.glb` (4,285,692 B) — morphs switched on, nothing else
  changed. 7 morph targets — exactly the 7 the repo's manifest says the old
  export carried. Proves the old export already had morphs on, and the loss
  came from somewhere else.
- `mileena_morph_FIXED.glb` (13,174,028 B) — the fix: 72 muted shape keys
  unmuted first, then exported with morphs on. **79 morph targets — all of
  them.** Names kept (`CTRLBreastsImplants`, `FBMBodySize`, …).
- `before_after_counts.json` — the before/after numbers in one file.
- `inspect_mileena.py`, `inspect_keys.py`, `export_proof.py`,
  `export_proof2.py` — the exact scripts used, so anyone can re-run this.

## The exporter + settings (the standing procedure)

Tool: **Blender's own glTF 2.0 exporter** (`bpy.ops.export_scene.gltf`,
the Khronos glTF-Blender-IO add-on that ships inside Blender) — the
industry-standard route, verified against the Blender manual
(docs.blender.org, glTF 2.0: "Data - Shape Keys: Export shape keys
(morph targets)") and against this Blender 4.2.0 install, where the
exporter's own defaults are `export_morph=True`,
`export_morph_normal=True`, `export_skins=True`.

Settings that matter:

1. **Unmute every shape key first.** The exporter skips muted keys — its
   own code says so (`skip_sk`: do not export if muted). In Mileena's
   source, 72 of 77 body keys were muted, so they never reached the file.
   Unmuting keys at value 0.0 does not change how the model looks.
2. `export_morph=True`, `export_morph_normal=True`.
3. `export_skins=True`, `export_def_bones=True`.
4. `export_apply=False` (baking modifiers can break the shape-key stack).
5. Unhide viewport-hidden meshes before export (5 of Mileena's meshes were
   hidden in the viewport and were left out of this proof export — none of
   them carries shape keys, but a complete re-export needs them).
6. `export_format='GLB'`, `export_yup=True`, no animations in this pass.

## Before / after (Mileena)

| | Shape keys / morphs | Bones | Skin weights |
|---|---|---|---|
| Source `.blend` | 79 | 546 (Mileena_Rig) | 0 unweighted verts |
| Old export (repo manifest) | 7 carried | 212 in GLB | — |
| Control, morphs OFF | 0 | 212 joints | — |
| Morphs ON, no unmute | 7 | 212 joints | — |
| **Fixed: unmute + morphs ON** | **79** | **212 joints** | **0 zero-weight verts** |

Verified two ways: direct read of the GLB file (pygltflib: 77 + 1 + 1 = 79
morph targets, names kept) and re-importing the GLB back into Blender
(body 77, belt 1, mask 1, armature 212 bones).

## Limits of this proof (honest)

- The proof export holds 12 meshes, not the manifest's 15: the 5
  viewport-hidden meshes (brows, eyes cornea, hair2, panty, sai on the
  back) were left out, and the two sai hand props were included instead.
  None of the hidden meshes carries shape keys, so the 79-of-79 result
  stands — but a complete re-export must unhide them first.
- Tifa is NOT covered by this proof: her source is a Blender 5.0 file
  (this VM has Blender 4.2.0, which cannot open it) and her file lives
  only on the other computer. Her re-export is still owed.
