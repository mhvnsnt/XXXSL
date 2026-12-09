# Valentina — signing-wiring proof (Lane C, 2026-12-08)

- Status: SIGNED (roster_row.json + stat_line.json in staging). Team: OPEN — free agent (boss pick).
- Source: valentina-unpacked.blend (Aviamorra, Genesis 9 / MHX). Intake §4: PROVEN BARE, Tier S.
- Preservation (source intake JSON vs existing project GLB):
  - Bones: source armature 579 → GLB skin joints 579. MATCH.
  - Shape keys: source 816 in file (635 on body) → GLB 808 morph target names (Godot: 808 blend shapes). Near-complete; delta is Basis/duplicate-name keys not exported as targets.
  - Images: source 58 (0 packed in original blend; texture pack landed separately 2026-12-07, sha256-verified) → GLB embeds 18 images.
  - GLB: models/valentina.glb = 300,838,384 B (~287 MB) — GROSSLY OVERSIZED. Recorded, not re-exported (load check passes). Recommended optimization route: re-export with Draco mesh compression + texture resize to max 2048px / WebP-basis encoding, or split textures external; expected order-of-magnitude reduction, do as a dedicated optimization pass with before/after preservation recount.
- Godot check: --import exit 0; load check PASS — meshes=11, bones=579, blendshapes=808.
- Attire JSON: already in project league/data/attires/valentina.json (dress + accessories over D0).
- Binaries pieces: already in repo (binaries-pieces/valentina) — not rebuilt.
