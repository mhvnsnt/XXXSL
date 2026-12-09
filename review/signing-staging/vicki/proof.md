# Vicki — signing-wiring proof (Lane C, 2026-12-08)

- Status: SIGNED. Team: OPEN — free agent (boss pick).
- Source: vicki.rar → ext-vicki/vicki.blend (hobossy). Intake §3: PROVEN BARE, Tier S-. Recorded defect: MASK modifier on body (finger-hiding) — harvest-time fix, not a base problem.
- Preservation (source intake JSON vs existing project GLB):
  - Bones: main MHX armature 387 → GLB skin joints 387. MATCH. (Source total 423 includes extra prop armature.)
  - Shape keys: source 809 in file (557 on body) → GLB 734 morph target names (Godot: 734 blend shapes).
  - Images: source 95 (94 packed) → GLB embeds 19 images.
  - GLB: models/vicki.glb = 273,325,144 B (~261 MB) — oversized; optimization route as per Valentina note, dedicated pass.
- Godot check: PASS — meshes=8, bones=387, blendshapes=734.
- Attire JSON: already in project (tank/shorts + bikini over D0).
- Binaries pieces: BUILT in staging/vicki/pieces/ — vicki.rar, 523,652,238 B, 25 pieces, sha256 f5b865b388f7dd66d872087c6ce6b95a8a61f57ef43c523cf17f76f07b1ce996 (matches intake hash record). Reassembly VERIFY PASS.
