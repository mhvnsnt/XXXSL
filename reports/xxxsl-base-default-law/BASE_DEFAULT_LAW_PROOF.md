# Base Default Law Proof — WWE attires are pieces, never models

User law (2026-12-11): "If it can't go base default the models can't get into the game, that's law for all."

## Finding
- Bianca Belair 2019 GLB: clothes + hair only (M_Hair, M_Jacket, M_Brassiere, M_Tights, M_Shoes, M_Pierce). No body, no head. Cannot go base default alone.
- Alexa Bliss 2019 GLB: clothes + hair plus M_Body/M_Head/eyes/teeth meshes. Still registered as swappable pieces only, never as a model; body/head hidden in proof renders.
- Dani Vega is the bare base body: D0 default proven, attires swap on/off over her.

## Captures (inspected by eye, Blender Workbench material view)
- dani-bare-default.png — Dani bare base default, clean.
- dani-alexa-attire-on.png / dani-alexa-attire-off.png — Alexa clothes+hair on Dani, then off back to bare.
- dani-bianca-attire-on.png / dani-bianca-attire-off.png — Bianca clothes+hair on Dani, then off back to bare.
- alexa-attire-alone.png / bianca-attire-alone.png — attires alone; Bianca visibly headless/bodiless.

## Honest fit state
Proof fit at scale 0.96, shoulder pose Y 1.15 rad: torso, skirt/tights, boots and hair sit on Dani. Empty sleeves offset above her A-pose arms. Per-body delta-transfer refit owed before in-game wear; this lane proves default + swap, not final fit.

Registry: registry.json. No repo push (parent lands).
