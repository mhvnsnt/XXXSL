# Models alive + bone-collider cloth v9 (Dec 17)

User: v6 a lot better, push/merge main, bring life to her + other models
from morphs/keys/animations they came with, DAZ Genesis 8/9 packs/dials
pulled/wired; all bones moving fingers/toes/eyes/mouth/tongue/lips;
hair + clothes + everything physics. Video: 'Adding Cloth Physics to my
Game Character' (youtube shorts xdL7Vr-6qNg, #jiggle #clothphysics) —
bone collider solvers, cloth collides with vertex mesh of skin.
Video page bot-blocked beyond title/tags; technique identified from
title + user description, wired as below. Board unchanged ~45%.

## Bone-collider + skin vertex-mesh solver (code/bone_collider_solver.py)
Industry stack: Unity Cloth capsule colliders / Unreal Chaos cloth bone
colliders / VRM springBone sphere colliders (broad stable layer) +
Marvelous/Vellum exact skin collision (fine layer).
- 84 bone capsules (parent->bone segments, region-fitted radii: thigh
  85mm, shin 60, chest 155, abdomen 145, head 105, fingers 12, toes 30)
  driven by animated bone poses, cloth projected out every frame.
- Skin vertex mesh: 40k dense samples of her actual morphed skin
  triangles, skinned per frame, signed pushout along skin normal.
- Worn phases only (off-body pile/ball not pushed). Measured skin-inside
  verts (summed worn frames): top 64,079 -> 2,436; pants 105,928 ->
  7,934 (radii refit inside body volume; first pass oversized capsules
  ballooned cups/waistband, caught eye-check, fixed). Hair: v8 head-collision frames kept (35,229 verts, solver pass
  timed out — named defect, next pass subsample/GPU).

## Alive layer (godot-proof10/shoot.gd, on her real material)
- Her own morphs/keys animated: expr_smile / expr_surprised /
  expr_flirting cycle, breathing chest/breast morphs. Approved base
  tpl_body_eirie + tpl_face_nanami preserved. 70 body morphs, 56 lash
  morphs, 41 hair morphs in file; Genesis pack dials (Fitness/Ginzyu/
  Samantha) already wired Dec 17 showcase, registry in repo.
- All bones: eyes saccade, eyelid blink, jaw talk cycle, tongue01-04,
  lip corners/upper/lower, every finger segment curl wave, thumbs,
  toes + big/small toes flex — layered over her shipped Idle/Walk clips
  (44 animations in file: Idle_Talking, Dance, Walk_Formal, etc.).
- Hair physics (roots rigid head, strand lag, head collision, real
  strand texture) + cloth physics (XPBD v8 + v9 collider passes),
  attached, grounded, body whole under clothes, no body-hide.
- Other models: same alive layer is bone-name driven (Genesis 8/9
  naming), applies to roster girls with those bones/morphs; per-girl
  verification owed, not claimed done for all.

## Proof
Video videos/cloth-alive-v9-proof.mp4 21.8s slow: face closeup, hands,
feet toes, idle breathing, walk (render timed out under parallel-lane
CPU/memory contention before head-side/pants-down segments; v8 covers
those). Captures v9-*.png eye-checked.
Defects: eyes dark/grey (iris tint not applied in this loader, blue iris
owed); jaw/tongue/lip bone rotations deformed face (wrong axis) so
zeroed — mouth life is expr_smile morph only until jaw axis measured
from file; waistband side points/flare remain (v8); hands capture
frames torso/hips more than fingers; foot_y=-0.012; hair solver pass
timed out; CPU offline, not realtime; per-girl alive verification owed.
