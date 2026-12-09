# Laura Matsuda — signing-wiring proof (Lane B, 2026-12-08)

- [x] D0: PASS at file level (D0_CHECKS.md) — one `Body ` mesh + separate Head, `Vagina Shape` / `Vagina Open` / `AnusOpen` keys, all clothing separate objects across Original/Alternative/Beach/Sport collections.
- [x] MODEL EXPORT: models/laura_matsuda.glb — 15,882,380 B (exact name required by the existing laura_matsuda.glb.import stub). Blender 4.2.9 headless, D0 state: kept `Body `, Head, ProceduralEye, Eyeborwns, Eyelashes, Mouth, Tongue, Hair; deleted 437 objects (all outfit/accessory/socks meshes, ~390 Rigify widget meshes, Plane/Circle props).
  - Exporter workaround (recorded): Blender 4.2.9's glTF exporter crashes on packed UDIM images (`__encode_from_image_tile` UnboundLocalError — it only reads UDIM tiles from disk, and Laura's 45 packed images had no files on disk). Fix used: saved a working copy to staging/laura/export_copy.blend and unpacked all packed images to staging/laura/textures/ (47 files) so the tile paths resolve; the acquisition source was never written to.
- [x] PRESERVATION CHECK: PASS.
  - Bones: source Rig_2.0 949 + metarig 174 -> GLB skins Rig_2.0 949 joints + metarig 174 joints. EXACT, both armatures.
  - Shape keys: Body source 41 incl. Basis = 36 real morphs + 4 zero-deformation separator keys (`-GEN-`, `-BODY-`, `-BREAST-`, `-GLUTES-`); GLB Body = 36 morph targets on every primitive, incl. Vagina Shape / Vagina Open / AnusOpen and all ~36 body-type/breast/glute dials. EXACT for real keys. Head 2->1 (BikiniCleavage), Eyelashes 2->1, Mouth 2->1, Tongue 2->1, ProceduralEye 4->3. All EXACT (Basis becomes the base mesh in glTF).
  - Images: 47 image datablocks in source (45 packed, mostly outfit/alt-material maps); GLB embeds 7 — the maps used by the kept body/head/hair materials (Body UDIM tiles split across 6 primitives).
  - Physique lock: no mesh, morph or bone edits; deletions were outfit/widget objects only.
- [x] GODOT CHECK: PASS — project import completed for laura_matsuda.glb (imported .scn hash matches the pre-existing stub 272dfcac…), then load-check (staging/laura/load_check.gd): LOADCHECK PASS res://models/laura_matsuda.glb mesh_instances=7 blend_shapes=42 (36 Body + 3 head-part + 3 eye, matches GLB morph total) skeletons=2 bones=1123 (949 Rig_2.0 + 174 metarig, matches source).

- [x] ROSTER FRAGMENT: staging/laura/roster_row.json — existing Atlanta Alphas row copied, status OWNED -> SIGNED, notes cite D0 PASS.
- [x] STAT LINE: already present in stat_lines.json (shipped Match 1 line) — verified, see staging/laura/stat_verification.json (overall basketball 70 / football 68). No new fragment.
- [x] ATTIRE: staging/laura/attire.json copied from project — VERDICT: D0 bare-default entry present and correct (Body /Head/ProceduralEye/Eyeborwns/Eyelashes/Mouth/Tongue + Hair); source attire sets present (original, alternative, bikini, beach, sport, socks_extras). Note: attire file team field says "Florida Fighters" (pre-existing attire-build data); the roster row of record is Atlanta Alphas per the boss's instruction and roster.json.
- [x] REPO BINARIES: binaries-pieces/laura PRESENT (11 files, 200M).
