# Lucia (hobossy) — signing-wiring proof (Lane C, 2026-12-08)

- Status: SIGNED. Team: OPEN — free agent (boss pick).
- Source: lucia-hobossy.rar → ext-lucia-hobossy/Lucia.blend (hobossy). Intake §2: PROVEN BARE, Tier S-.
- Preservation (source intake JSON vs existing project GLB):
  - Bones: main MHX armature 765 → GLB skin joints 765. MATCH. (Source total 801 includes separate hair-rig armatures.)
  - Shape keys: source 921 in file (556 on shared body) → GLB 649 morph target names (Godot: 649). Delta: morph-follow keys duplicated across the 7 card-hair variants and wardrobe pieces collapse/not all carried; body dial set present.
  - Images: source 105 (104 packed) → GLB embeds 16 images.
  - GLB: models/lucia_hobossy.glb = 235,684,852 B (~225 MB) — oversized; optimization route as per Valentina note, dedicated pass.
- Godot check: PASS — meshes=8, bones=765, blendshapes=649.
- Attire JSON: already in project (cropped tank/jean shorts over D0).
- Binaries pieces: BUILT in staging/lucia-hobossy/pieces/ — lucia-hobossy.rar, 562,672,552 B, 27 pieces, sha256 c275401f081797f900ae65033529586eb39d20a98e55fc19af5bbaec12bcfe8a (matches intake hash record). Reassembly VERIFY PASS.
