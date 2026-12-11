# Rig audit item 3 — Genesis seven live-morph rebuilds (2026-12-11)

Recipe: Eirie pilot (xxxsl-rig3-eirie-live/EIRIE_LIVE_MORPH_PILOT.md).
All seven built from eirie_live.blend, Eirie red/blue tints removed,
own skin binding from each girl's old game GLB, defaults her tpl_body
(+tpl_face except Gymbo body-only), Toulouse hair/lashes template.
Morphs 70/56/41=167, joints 274, preservation PASS all seven
(joint names+IBM identical to eirie_live, defaults in GLB weights).
5 inspected captures each (front/back/face/smile/body-dial).
GLBs copied to game tree models/<slug>_live.glb, Godot import OK.
Old GLBs untouched. No repo push; parent lands batched.

| Girl | GLB bytes | SHA-256 |
|---|---|---|
| arzu | 59,340,896 | 82cfd1047d774667af9c52ba2c8dc090a9f6c2f358dc11127c7b137596f21d7b |
| nanami | 67,482,764 | 9c2cfaca5555c323e3e63c113efb10defdd04d6827b7b1da22b129120ef4e399 |
| anemi | 47,711,692 | 696f4f7feb9f754e411f7364ddeecbc6078f547b4c1f150f935199a97d933c2f |
| meena | 83,518,176 | e8f2023c8245be2e67208ae03140c3a441d60ebafcb76c41961bee003daa8c2b |
| mukta | 84,485,184 | c25271b0f59ec25b3a62826c2a83861729a27b746364f7f9e2e43419afb8d766 |
| gymbo-fantasy | 46,787,256 | 558c066dd06388b039f1c954ae7546d145da385eebdd4ee5ed504085e6c02239 |
| gymbo-bodybuilder | 46,787,256 | 0a27938a3ac540cdda9a2a1551b1efde3fdf0d61d402713f5e42d5b8b1588643 |

Gaps: Anemi diffuse-only (no bump/mouth in source; bump nodes removed,
Teeth bound to FACE as her old GLB). Gymbo skin = authored G8F base.
Smile subtle (eJCM limit, audit item 8). Spawn switch + authored
profile merge owed at landing.
