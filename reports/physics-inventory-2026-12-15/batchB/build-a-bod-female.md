# Build-A-Bod Female — physics playground inventory (batch B)

- Repo path: `mhvnsnt/physics-playground-pwa examples/buildabod/buildabod_phone_clip.glb`
- File: 1,682,040 B, sha256 `6929844e3da22c617204b989c27139dcd49d0ca2f293d85dae767f565d08a1fb`
- Generator: Khronos glTF Blender I/O v5.2.39; extensions: none
- Licence/provenance (models.json): Licence not recorded in repo records — see source record; do not assume a licence
- models.json notes: Phone clip landed 2026-11-03 (1,682,040 B, verified live). 1 mesh (G3F 23,890 verts), 174-joint armature, AUTHORED_step_sway_loop frames 1-85, 0 materials/images in this clip.
- Physics profile: `content/profiles/build-a-bod-female.json` (present in repo)

## Verdict
- Base-default: **YES (base only, morphs stripped)** — Single G3F body mesh, 0 materials/images, 0 morphs in GLB. Original blend carries 277 keys (269 body) - re-export with morphs owed.
- Statue/Tripo: No. Rigged 174. No Tripo/AI-statue markers in file or records.

## Morph targets
- Mesh-level targets: 0 rows, **0 unique names**; primitive-level count 0 (how repo notes count Daldri 117 / Qhala 143).
- By type (unique): none

## Animations (1)
- AUTHORED_step_sway_loop: 2.833s, 522 channels, 174 target nodes, paths {'translation': 174, 'rotation': 174, 'scale': 174}

## Meshes / parts (1 meshes, 23,890 verts, 43,112 tris)
- G3F: 1 prims, 23,890 verts, 43,112 tris, morphs 0, materials [None]
- Cloth/attire meshes by name: none named
- Hair meshes by name: none named
- Body mesh candidates: ['G3F']

## Rig / skins / physics
- Skins: 1 (joints per skin [174]); nodes 176; mesh-node bindings 1
- Physics-bone candidates (unique, excl. thigh/forearm): 2 — lEar, rEar
- Physics wiring: profile json above; jiggle/spring behaviour is profile-driven in the PWA, no physics extension in the GLB itself.

## Materials / textures
- Materials (0): none
- Images: 0 embedded; textures: 0; image names: 

## Original source vs served GLB
- Free CC BY 4.0 by Neroticus via Blender Artists (BuildABod_Female_1_3.7z, 4.2 MB, https://blenderartists.org/t/build-a-bod-blender-pages/1146338). Original has 277 keys vs 0 in GLB. Attachment fetch failed in this lane; identified, not re-downloaded, not paid.
