# NOT PULLED — blend-physics-playground files the connector couldn't return

Pulled 2026-12-03 via the GitHub MCP connector (`get_file_contents`, read-only).
1,115 of 1,131 files landed byte-size-verified. These 16 did not — the
connector refuses files over ~1 MB ("too large to display"), returns nothing
for the big DAZ soft-body JSONs, and can't resolve one symlink. They still
exist in `mhvnsnt/blend-physics-playground` on GitHub (branch `main`) and can
be fetched with a normal `git clone` on a machine with repo access.

| Path | Size (bytes) | Why |
|---|---|---|
| addons/blenrig/blenrig_biped/blenrig_biped.blend | 3,326,403 | over connector size limit |
| addons/blenrig/boneShapes/blenrig_shapes.json | 5,922,719 | over connector size limit |
| addons/vrm-addon/io_scene_vrm/common/mtoon0.blend | 1,073,340 | over connector size limit |
| examples/pantera-tail/tail_rig_proof_center.png | 1,211,526 | over connector size limit |
| examples/quaternius/Cleric.fbx | 2,780,796 | over connector size limit |
| examples/quaternius/Monk.fbx | 2,136,076 | over connector size limit |
| examples/quaternius/Ranger.fbx | 2,570,556 | over connector size limit |
| examples/quaternius/Rogue.fbx | 2,195,004 | over connector size limit |
| examples/quaternius/Warrior.fbx | 2,622,956 | over connector size limit |
| examples/quaternius/Wizard.fbx | 2,831,164 | over connector size limit |
| addons/daz-importer/data/softbody/softbody-genesis3-female.json | 521,226 | connector returned nothing (large text) |
| addons/daz-importer/data/softbody/softbody-genesis3-male.json | 512,201 | connector returned nothing (large text) |
| addons/daz-importer/data/softbody/softbody-genesis8-female.json | 494,686 | connector returned nothing (large text) |
| addons/daz-importer/data/softbody/softbody-genesis8-male.json | 490,406 | connector returned nothing (large text) |
| addons/daz-importer/data/softbody/softbody-genesis9.json | 739,934 | connector returned nothing (large text) |
| addons/daz-importer/data/facs/vmd.json | 4,412 | symlink in the repo — connector can't resolve its target |
