# Lucia (Sk1p) — signing-wiring proof (Lane C, 2026-12-08)

- Status: SIGNED. Team: OPEN — free agent (boss pick).
- Source: lucia-sk1p.blend (Sk1p 3D). Intake §5: PROVEN BARE, Tier A. Bone-driven face, no expression keys — donor recipient, not donor.
- Preservation (source intake JSON vs existing project GLB):
  - Bones: source armatures total 337 → GLB 2 skins, 338 joints total (Godot skeleton bones=339 across both skeletons). MATCH within skin-split overhead.
  - Shape keys: source 397 in file (120 on body) → GLB 119 morph target names (Godot: 119). The exported set is the body/clothing dial set; remaining source keys sit on meshes outside the export set.
  - Images: source 50 (0 packed in blend; texture pack landed 2026-12-07, sha256-verified) → GLB embeds 20 images.
  - GLB: models/lucia_sk1p.glb = 62,338,604 B (~59 MB). Reasonable size.
  - Animations: GLB carries 6 (source preview turntable set).
- Godot check: PASS — meshes=4, bones=339, blendshapes=119.
- Attire JSON: already in project (street set + bikini over D0).
- Binaries pieces: already in repo (binaries-pieces/lucia-sk1p) — not rebuilt.
