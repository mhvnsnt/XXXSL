# Hub fix — arms + procedural shapes (2026-12-11)
No repo push (parent lands). Game file edited:
`siren_league_game/league/hub_world/hub_world.gd` (only file).
Before-copy: `hub_world.gd.before` in this folder.

## 1. Arms: root cause (plain)
Left/right were NOT swapped. The baked girls' clips were retargeted
wrong at bake time: the UAL source rig rests in a T-pose (arms
straight out sideways), the Genesis girls rest in an A-pose (upper
arm already 49.5° below horizontal). The bake applied the full
T-pose→pose rotation on top of the A-pose, so every clip drops the
arms 49.5° too far: they rotate past vertical, into and across the
torso. Measured, not guessed:
- Rest upper-arm direction (eirie_baked.glb): 49.5° below horizontal.
- Baked vs UAL upper-arm direction error: 49.5° in Idle, Walk,
  Sprint, Idle_Talking, Dance, Sword_Idle, Punch alike, both arms.
- Idle hand positions before fix (Godot, headless): lHand x=-0.12
  (left hand on the RIGHT side of her body), rHand x=+0.14 — arms
  crossed through the torso, which is why they looked swallowed.

## 2. Arms: fix
`_fix_arm_tracks()` in hub_world.gd, applied to every baked clip of
every hub girl at load (player, guests, walker): constant +49.5°
correction about the parent collar bone's local X axis on the
lShldrBend/rShldrBend rotation tracks (same sign both sides; the
right collar's local X is mirrored). Constant is correct because
the bake error is constant. Idempotent (fixed-animation registry),
so shared clip resources are corrected once.
- After fix, idle hands: lHand x=+0.26, rHand x=-0.21 (at her
  sides); walk hands x=+0.21/-0.21 swinging. Verified numerically
  for all 5 hub girls (eirie/arzu/nanami/anemi/gymbo-fantasy —
  identical skeleton/clips) and visually (captures/armfix_*.png:
  idle arms at sides, walk swing, talking hands-to-hips, no twist).
- Honest scope: this fixes the hub. The baked GLBs themselves still
  carry the bad clips, so any other scene playing them without this
  correction still shows swallowed arms. Proper permanent fix =
  re-bake with rest-pose compensation, or lift _fix_arm_tracks into
  a shared helper every scene calls. Ranked below.

## 3. World shapes: what was removed / replaced
All with the already-pulled PBR models in assets/env_models +
env_pbr; nothing new downloaded, nothing bought.
- White pyramid snow peak (procedural cone) → coast_rocks_01
  massif stretched tall + two shoulder rocks + island trees.
  (Old beach rocks were also placed at scale 1.0 = 59 m slab;
  now scaled 0.14–0.18 with y-lift.)
- Blue foreground walls (flat door slabs at spawn) → gate
  furniture: concrete road barriers + planter boxes flanking,
  chainlink fence panel behind, smaller sign above.
- Torus pool + blue box (plaza centre) → bronze whale statue on a
  concrete-PBR plinth ringed with planter boxes.
- Pads/signs: district pads thinner, tint much closer to the PBR
  texture (less flat colour), signs smaller/lower; every district
  now dressed with real props — chainlink fences + benches + trees
  on courts/fields (football/soccer/basketball/tennis/baseball),
  barriers + fences + planters on gym/arena/mascot/skate/bmx/pool,
  rocks/trees/bench on beach, rocks/trees on snow. Plaza gets
  4 trees, 4 benches, planters.
- Remaining procedural geometry is only textured ground/roads/pads,
  the sea plane, floodlight poles/heads and the statue plinth —
  all PBR-textured or small fixtures, no backdrop shapes.

## 4. Proof
- captures/armfix_idle.png / armfix_walk.png /
  armfix_idle_talking.png — Eirie + Arzu close, arms natural
  (lightweight 2-girl shooter, same correction code path values).
- Full-hub --proof (proof13.log, exit 0, all 6 shots) captures
  close-ups + wide into res://screenshots/, copied to captures/:
  hubworld_pbr_idle (spawn: no blue walls, no torus, no pyramid;
  whale statue, benches, planters, barriers, rock peak north,
  player+guests arms at sides), hubfix_player_idle_close,
  hubfix_guest_talking_close (hands-to-hips, natural),
  hubworld_pbr_walk, hubfix_player_walk_close, hubfix_hub_wide
  (districts dressed, rock massif at snow lot). Inspected by eye.
  Getting there took proof trims worth knowing: --proof loads
  2 guests and no walker, env props cast no shadows, instance
  counts trimmed — full hub + a neighbouring Blender lane
  (~2.5 GB) OOM-killed the 6 GB VM cell repeatedly (proof2-12).
  Game mode itself is untrimmed. Final tint pass (darker
  asphalt/grass/plaza) shot idle+close in proof14 before another
  neighbour OOM; remaining shots are from proof13.
- diag_hubfix.gd in game root is the lightweight proof shooter;
  parent may delete it on landing (copy staged here).

## 5. Ranked next steps
1. Re-bake baked girls with rest-pose compensation (kills the bug
   in every scene, not just hub), or share _fix_arm_tracks.
2. Eyeball captures/ with the user; paving/asphalt still read
   blue-grey under sky ambient if he wants another tint pass.
3. Real district structures (arena/stadium shells, court markings,
   goals/hoops) — props now mark the lots, buildings still owed.
4. Idle stance legs read wide (UAL idle + wide hips); optional
   thigh correction if the user calls it.
