# Rig audit item 3 — Eirie live-morph pilot (2026-12-11)

Audit: `RIG_ANIMATION_PERFECTION_AUDIT.md` item 3, Genesis girls get live
morphs (creator-pilot pattern). Pilot girl: Eirie. No repo push; parent lands.

## Result
- `eirie_live.glb` 92,552,024 B, SHA-256
  `5c924942b13fcd6ff2cb7bd0949c71fb7fbf5063c8fa14f35d085f38ae8d5dbf`
- `eirie_live.blend` SHA-256
  `ecfab216f50e3efe07571dca6ad8ad568c43c3f981483b08bbe82190bd940788`
- Built by `build_eirie_live.py` (Blender 5.3.1) from
  `xxxsl-create-lane/creator_pilot_eirie.blend`, plus the DAZ Genesis 8
  Starter Essentials expression morphs held in `xxxsl-eirie-build/daz-lib`.
- Also copied into the game tree for capture/landing:
  `models/eirie_live.glb` (+ Godot `.import` + extracted textures from
  `--headless --import`) and `shoot_eirie_live.gd` at project root.
  Existing `models/eirie.glb` untouched.

## Morphs: 0 -> 167 live slots
Old `eirie.glb`: 188 joints, 1 mesh, 0 morph targets, morphs baked dead.
New: 274 joints total (188 body + 61 lashes + 25 hair, same as creator pilot),
3 meshes, targets body 70 / lashes 56 / hair 41 = 167 slots.
- 14 template morphs (8 bodies, 6 faces: eirie/arzu/nanami/anemi/meena/mukta
  + gymbo x2 bodies)
- 26 SY200 face sliders, 22 SY200 body sliders (creator 69-dial set)
- 8 NEW expression morphs from DAZ eJCM files: expr_afraid, expr_angry,
  expr_flirting, expr_frown, expr_shock, expr_smile, expr_smile_open,
  expr_surprised (2,007-3,121 deltas each, 0 out-of-bounds), transferred to
  lashes by nearest body vertex (creator-pilot conform pattern).
- Authored default weights in GLB: `tpl_body_eirie=1`, `tpl_face_nanami=1`
  on all 3 meshes (user new look 2026-12-10: kept body, Nanami face).
  Original face stays selectable `tpl_face_eirie=0` (template-piece rule).
- Red Toulouse hair + blue iris baked as glTF `baseColorFactor`
  (Hair-1/Base-1 0.95,0.32,0.16; Irises-1 0.35,0.62,1.0 — creator
  default_recipe tints). Note: Blender MixRGB multiply does NOT export;
  baseColorFactor patch in build script is the working route.

## Preservation (preservation_check.py, PASS)
Creator pilot -> eirie_live: joint names identical all 3 skins, inverse-bind
matrices hash-identical, vertex counts identical, material list identical,
all 151 pilot morph targets retained, 16 expression slots added.
Body skin IBM also identical to old baked `eirie.glb` (839f54f1...), so
animation bakes/retarget profiles for the 188-joint G8 skeleton still apply.
No physique change: defaults reproduce the approved new look.

## Captures inspected by eye (captures/, Godot 4.7.2)
- eirie-live-front.png / -back.png: clean, red hair, Nanami face, Eirie body,
  skin textured, no chalk/black/white-eye defects.
- eirie-live-face.png: blue iris, lashes, freckles, purple eyeshadow (Eirie
  skin), hairline clean.
- eirie-live-face-smile.png / -face-angry.png: expression morphs move mouth/
  cheeks/brows visibly but SUBTLY. Honest limit: eJCM delta morphs only;
  DAZ eCTRL face-bone formulas and HD (.dhdm) detail are not applied, so
  expressions are weaker than DAZ. Face-bone formula layer is the follow-up
  for audit item 8, not claimed here.
- eirie-live-body-dial.png: body_body_thicker + body_breasts_huge at 1.0,
  dials clearly live in-engine.
- eirie-live-face-original.png: tpl_face_eirie swap-back captured.
- Godot morph AABB is inflated (2.06 m); capture face framing uses measured
  1.60 m head centre. Spawn must apply authored profile (Godot ignores GLB
  weights): snippet in `authored_profile_eirie_live.json`.

## Recipe for the other seven (Arzu, Nanami, Anemi, Meena, Mukta, Gymbo x2)
Same base blend pattern per girl: her skin textures on the G8 body, her
tpl_body/tpl_face defaults at 1.0 (Gymbo body-only), same 48 SY200 sliders,
same 8 expressions, hair/lashes conformed by nearest-vertex transfer.
Each needs her own skin binding (packs in xxsl-g8build/*-lib) and captures.
Eirie pilot proves the pattern; seven remain to build, not claimed done.

## Landing list for parent
- models/eirie_live.glb (92.5 MB, pieces+manifest route) + .import/textures
- shoot_eirie_live.gd, captures/*.png (7)
- authored profile entry for eirie -> eirie_live.glb once spawn switches
- this report + build script + preservation.json
