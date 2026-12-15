# WWE 2K fitting method -> Dani/Eirie/Lilith (2026-12-14)
Staged durably, no repo push. User order: stop hand-making pieces that
don't fit; look at how WWE 2K fits clothing perfectly and use 2K pieces.

## How 2K pieces fit (studied held Alexa/Bianca attire GLBs)
- Separate slot meshes: M_Jacket, M_Brassiere, M_Bottoms, M_Tights,
  M_L/R_Kneepad, M_L/R_Wrist, M_Shoes, M_Hair, M_Pierce.
- Every piece skinned to the SAME 175/232-joint skeleton as the body,
  JOINTS/WEIGHTS identical in kind to body skinning, ZERO morph targets.
- Perfect CAS fit is not runtime fitting: pieces are authored on the one
  base body at a small clearance, and body regions under clothing are
  hidden/replaced (Bianca ships no body/head mesh at all; Alexa body is
  a separate slot). Same skeleton + authored clearance + body-hide.
- Cross-body equivalent used here (proven fixlane method, generalized):
  measured landmark Z-warp, torso/leg cross-section girth profile vs
  source body, arm-direction rotation blended by original arm weights,
  brassiere/tights front corrections, nearest-vertex weight transfer to
  the target girl's own body (same-skeleton weights equivalent), own
  gown/corset hidden where attire covers. No bones stripped.

## Applied
- Dani <- Bianca attire (jacket/brassiere/tights/shoes)
- Eirie <- Alexa attire (jacket/brassiere/bottoms skirt/tights/kneepads/
  wrist/shoes), fitted to her authored tpl body (hips ~0.68m)
- Lilith <- Alexa attire, own gown/corset hidden, wings/tail kept
Fitted GLBs godot-proof/models/{dani_2k_bianca,eirie_2k_alexa,
lilith_2k_alexa}_fitted.glb (2.5-2.8MB, sha256 in session log).
Script fit2k.py (Blender 5.3.1). Godot proof shoot_fit.gd rebinding
attire meshes to each girl's anim skeleton.

## Proof (inspected by eye)
Blender captures/{dani,eirie,lilith}-2k-front/34.png; Godot
captures/{dani,eirie,lilith}-fitted-front/side.png, lineup-fitted-idle.png;
videos/2k-fitting-walk.mp4 (450 frames idle->walk->idle, sha256
3076d503...5863c). Sleeves on arms, tights/skirt seated, boots/kneepads
tracking through walk.

## Honest remaining
- Jacket front panels sit open/behind torso on Dani/Lilith in Godot idle
  (weight transfer at shoulder/chest seam); brassiere small on Dani.
- Feet poke through boot fronts; Eirie skirt/jacket stretched wide over
  her authored hips (authored-clearance limit of a slim source piece).
- Rest/idle/walk proof only; no cloth sim on these pieces yet, not
  spawn-wired; parent lands + wires. Next tier: body-hide masks per slot
  (true 2K method) + per-vertex clearance push on jacket panels.
