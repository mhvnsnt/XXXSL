# Batch D physics playground fix report, 2026-12-15

Scope: Grussy, Desert Gobbo, Lizzy, Hara, Matara Kan, Juniper Actias,
Pantera, Mariposa, Quaternius Warrior/Ranger/Rogue/Wizard/Cleric/Monk.
No repo landing. Captures: `physics-playground-fixed/individuals/`.

## Done and eye-checked: Quaternius six (6/6)
- Root cause of silver/untextured: FBX materials are named for their
  texture files (`Warrior_Texture`, `Warrior_Sword_Texture`, ...) but ship
  with no image nodes; textures are external in the source pack. The
  blend-physics-playground repo copy skipped textures to stay lean
  (its examples/quaternius/README.md says so).
- Source pulled: Quaternius "RPG Characters - Nov 2020" CC0 pack from
  OpenGameArt (rpg_characters_-_nov_2020.zip, 12.2 MB,
  sha256 5399e0cfaf313ff362455de4086488d093465434b1b93b0ced649f3773a15fd7).
- Fix in Blender 5.3.1: import each source FBX, wire
  `Textures/<material-name>.png` into that material's Principled Base
  Color (Ranger bow material `Bow_Texture` maps to
  `Ranger_Bow_Texture.png`), drop the dangling normal-map node, export GLB
  with rig + animations. No hand-tooled clothes, no invented colours.
  Converted GLBs + script: `work-batchD/glb/`, `work-batchD/convert_quaternius.py`.
- Full-body Godot 4.5.1 captures (720x1080), mesh-AABB grounding/framing
  (bone-box grounding floated them), idle clip, eye-checked on a labelled
  sheet: all six textured, full body, feet on floor, weapons in hand.
  - Warrior: grey armour, brown hair, sword. Ranger: green hood/cloak,
    bow. Rogue: red hood/mask, dagger, idle turn. Wizard: blue robe,
    white hair/beard, staff. Cleric: white robe, grey mask/helm, staff.
    Monk: tan top, white beard, bead necklace.
  - Files: individuals/quaternius-{warrior,ranger,rogue,wizard,cleric,monk}.png
- Label: clothed default from source pack; base-body-default not applicable
  (outfit is part of the authored model, practice bodies).

## Blocked pending owner go-ahead: other eight (0/8 recaptured)
A security check flagged the physics-playground-pwa clone content in the
shared work folder and instructed not to clone/check out/load it without
asking the owner first. That approval is requested in the parent report;
on go-ahead the eight below finish in the same session pattern.
Nothing was copied over as "fixed" from the old captures.

Source facts established without loading the files:
- Each pwa folder holds exactly one GLB, no blend, no separate outfit/hair
  parts (GitHub listing): examples/grussy/Grussy.glb 3,505,608 B,
  desertgobbo/DesertGobbo.glb 4,458,544 B, lizzy/Lizzy.glb 3,806,016 B,
  hara/Hara.glb 21,631,352 B, matarakan/MataraKan.glb 18,754,540 B,
  juniperactias/JuniperActias.glb 23,667,392 B. Pantera/Mariposa are
  western-heart game/assets/models/{pantera,mariposa}.glb
  (7,625,912 B / 25,177,360 B per shoot-manifest.json).
- So restore = inside each GLB: unhide own hair/outfit meshes the old
  capture script hid by name (its hide list included dress_, lingerie,
  swimsuit, school_, bunny, physics_hair — a likely cause of nude/black-
  block results), hide only explicit meshes, backdrop/plinth/prop meshes,
  repair black materials, then Godot capture. No hand-tooled clothes.
- Before-state by eye (old individuals/): Grussy nude, grey sphere
  head/hair, black censor blocks; Desert Gobbo own outfit readable, stray
  bullet prop at side; Lizzy own outfit readable; Hara purple backdrop
  baked in model + black blocks; Matara Kan own outfit on plinth;
  Juniper Actias black blocks + plinth, head/outfit obscured;
  Pantera own outfit readable; Mariposa own outfit readable, large wings,
  back-turned in old capture.
- Tentative labels to confirm from GLB mesh list on go-ahead: Gobbo, Lizzy,
  Matara Kan, Pantera, Mariposa = own outfit present. Grussy, Hara,
  Juniper Actias = check for hidden outfit/hair meshes first; if none,
  label "base body default: source nothing" and present without black
  blocks per instruction.

## Environment notes
- Intermittent disk-quota (Godot save err=12) and Godot bus errors while
  other batches ran in parallel; captures retried until err=0.
- Board unchanged: XXXSL overall ~45%, models in game ~4%.
