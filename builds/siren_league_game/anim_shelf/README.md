# Animation shelf

Shared animation libraries for the league game, kept separate from any one
module so every host system (fighter, grapple, sports modes) can draw from
the same shelf.

## quaternius_ual/ — WIRED
Quaternius **Universal Animation Library [Standard]**, CC0 (public domain —
see `quaternius_ual/…/License.txt`). Extracted from
`downloads/animations-cc0/Universal_Animation_Library_Standard.zip`.
The Godot-ready build is
`quaternius_ual/Animation Library[Standard]/Godot/AnimationLibrary_Godot_Standard.glb`
— the load test loads it and counts its animations. Unity/Unreal FBX builds
ride along in the same folder for the Lyra-later host.

## KayKit — INCOMING
KayKit animation packs (CC0) had not landed when this wiring pass closed.
Intended level on arrival: WIRED here, same as Quaternius — extract into
`anim_shelf/kaykit/`, add to the load test, mark verified.
