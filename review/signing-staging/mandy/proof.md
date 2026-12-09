# Mandy — signing-wiring proof (Lane C, 2026-12-08)

- Status: SIGNED. Team: OPEN — free agent (boss pick).
- Source: mandy.rar → ext-mandy/mandy.blend (hobossy). Intake §1: PROVEN BARE, Tier S-.
- Preservation (source intake JSON vs existing project GLB):
  - Bones: main MHX armature 387 → GLB skin joints 387. MATCH. (Source file total 423 includes a stray 36-bone head prop, correctly not in the main skin.)
  - Shape keys: source 722 in file (556 on body) → GLB 647 morph target names (Godot: 647 blend shapes). Delta: keys on meshes not carried into the export set (head prop / particle-hair head) plus Basis keys.
  - Images: source 94 (93 packed) → GLB embeds 19 images.
  - GLB: models/mandy.glb = 221,887,316 B (~212 MB) — oversized; optimization route as per Valentina note, dedicated pass.
- Godot check: PASS — meshes=8, bones=387, blendshapes=647.
- Attire JSON: already in project (cropped tank/jean shorts + bikini over D0).
- Binaries pieces: BUILT in staging/mandy/pieces/ — mandy.rar, 496,893,944 B, 24 pieces x 20 MiB, sha256 2870fd4f71b3ccc538dcd5e6f9210ef85e86cb8877b2d6448a2c747e12dba35e (matches intake hash record). Reassembly re-hash VERIFY PASS.
