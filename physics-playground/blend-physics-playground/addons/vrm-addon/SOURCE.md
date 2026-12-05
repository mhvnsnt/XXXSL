# VRM Addon for Blender — source

- Source: https://github.com/saturday06/VRM-Addon-for-Blender
- Vendored tag: `2_7_0` (the last 2.x line — legacy addon layout
  `io_scene_vrm/`, `bl_info` blender minimum (2, 83, 0), so it runs on
  Blender 4.0.2. The 4.x line is Blender 4.2+ Extensions-platform only
  (`src/io_scene_vrm`) and will NOT install on 4.0.x.)
- License: **MIT** (LICENSE-MIT.txt vendored; original copyright iCyP 2018).
- What: VRM (0.x and 1.0) import/export for Blender.
- **Why it's here — SPRING BONES (jiggle physics):** VRM models carry
  spring-bone chains (hair, chest, tails, loose clothing) with stiffness,
  gravity, and collider-sphere definitions. This addon imports those chains
  into Blender (`io_scene_vrm/editor/spring_bone1/`) and exports them back,
  so spring-bone jiggle authored in Blender survives the round trip to
  VRM runtimes (games, VTuber apps). It's the standards-based cousin of the
  Wiggle 2 jiggle workflow in `practice/02-jiggle-bone-lab.md`: same idea
  (bone chains + springs), portable file format.
- Verified: enables cleanly in Blender 4.0.2 headless
  (`io_scene_vrm` module, `enabled=True`). Spring-bone import path not yet
  exercised against a real .vrm file in this repo.
- Install: Edit > Preferences > Add-ons > Install from Disk, pick the
  `addons/vrm-addon/io_scene_vrm/` folder (or zip it first), enable
  "Import-Edit-Export VRM". Find it under File > Import-Export.
