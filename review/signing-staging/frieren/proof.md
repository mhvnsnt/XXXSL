# Frieren — signing-wiring proof (Lane B, 2026-12-08)

- [x] D0: PASS at file level (D0_CHECKS.md) — `Frieren body` mesh carries `--GENITALS--` keys (`vag open`, `anus open`); outfit separate objects in `Cloth Frieren` collection.
- [x] MODEL EXPORT: models/frieren.glb — 15,821,284 B. Blender 4.2.9 headless, D0 state: kept only `Frieren body`, `eyes`, and the 5 hair meshes (Hair, hair back, Hair Locks front, Locks back, long hair); deleted 257 objects (outfit Dress/Shirt/Top shirt/Pants/boots/earrings, props Wand/Suit case/Plane.018, 225 Rigify widget meshes, 21 FONT rig-board labels, lights).
  - Image path repairs in the export copy only (source untouched): tex_eyes2.tga and tex_kami0.tga pointed at the author's external MMD folder; repointed to the identical files in the package's own Textures/TGA/. tex_suitcase.tga belonged to the deleted prop; Angads-Highlands.png is a scene backdrop, not a model texture.
- [x] PRESERVATION CHECK: PASS.
  - Bones: source `Frieren rig` 712 bones -> GLB skin `Frieren rig` 712 joints. EXACT.
  - Shape keys: body source 40 incl. Basis = 34 real morphs + 5 zero-deformation separator keys (`--MOUTH--`, `--EXPR--`, `--EYES CLOSED--`, `--EYELIDS--`, `--GENITALS--`); GLB body = 34 morph targets incl. `vag open` and `anus open`. EXACT for real keys; separators dropped by the glTF exporter by design (they carry no deformation). Eyes: source 5 incl. Basis -> GLB 4 morphs. EXACT.
  - Images: 14 image datablocks in source (incl. Render Result/Viewer Node junk and outfit/prop maps); GLB embeds 5 — exactly the maps used by the kept body/eyes/hair materials.
  - Physique lock: no mesh, morph or bone edits; deletions were outfit/prop/widget objects only.
- [x] GODOT CHECK: PASS — godot --headless --path siren_league_game --import completed for frieren.glb (imported .scn produced), then load-check (staging/frieren/load_check.gd): LOADCHECK PASS res://models/frieren.glb mesh_instances=7 blend_shapes=38 (34 body + 4 eyes, matches GLB) skeletons=1 bones=712 (matches source rig). (A pre-existing unrelated project error about modules/fighter3d splash.png appears on every headless run; it does not affect model loading.)

- [x] ROSTER FRAGMENT: staging/frieren/roster_row.json — status SIGNED, team "OPEN — free agent (boss pick)" per boss order.
- [x] STAT FRAGMENT: staging/frieren/stat_line.json — generated with league/stats/gen_stat_lines.py derivation (Slim, height_scale 0.94; overall basketball 53 / football 50).
- [x] ATTIRE: staging/frieren/attire.json copied from project — VERDICT: D0 bare-default entry present and correct (body_objects Frieren body + eyes, 5 hair objects); source attire sets present (mage_dress, earrings). Note: attire file team field says "Sleepy Hollow Mythics" (pre-existing attire-build data); roster fragment follows the boss's free-agent order.
- [x] REPO BINARIES: binaries-pieces/frieren PRESENT (3 files, 26M).
