# Eirie arms clipping + hair floating fix (2026-12-15)
Staged durably in ~/workspace/xxxsl-eirie-arms-hair/, NO repo push (parent lands).
Same Eirie (approved red hair/Nanami face) + actual 2K26 Thea set +
body_hide as tight-fit v2. No bones stripped, physique untouched.

## Root causes (measured, not guessed)
1. HAIR FLOATS / HEAD GOES BALD: eirie_live_baked.glb carries THREE
   skeletons. Body = 188 joints (animated). Eyelashes = 61-joint copy.
   Toulouse hair = 25-joint copy (hip..head subset). Idle/Walk channels
   target ONLY the body skeleton nodes, so hair/eyelashes stay frozen at
   rest pose while the head bobs/turns/sways under them in walk: hair
   floats on an invisible body, scalp shows. Any proof that just plays
   the clip reproduces it; spring tuning could never fix a mesh that
   receives no animation at all.
2. HANDS/ARMS CLIP BODY: no self-collision avoidance was attached in
   the tight-fit proof (or spawn path for this clip set). UAL idle/walk
   arm swing is authored for a slim body; Eirie's tpl_body_eirie hips
   are ~0.37m half-width, so forearms/hands pass through hips/thighs.
   Baseline measured with mesh-fitted colliders: max penetration
   0.127m, penetrating on 450/450 frames idle+walk (captures/
   eirie-baseline-idle-arms-close.png: hands buried in hips).

## Fix (shoot_eirie.gd, parent wiring must apply both at spawn)
1. Hair + eyelash skin binds remapped BY BONE NAME onto the main
   animated skeleton (bind pose = main-skeleton global rest inverse),
   same pattern as fitted-gear remap. BINDREMAP hair binds=25 miss=0.
   Hair now rides head/neck/chest bones rigidly (Toulouse ships no
   hair-chain bones, weighted to head/face bones; rigid attach is the
   authored behaviour, no fake spring added).
2. SelfCollisionV2 SkeletonModifier3D attached (league/systems/
   self_collision_v2.gd, colliders fitted to her morphed mesh),
   margin=-0.018 (flesh contact allowed, no hover), max_leg_deg=4.
   Instant attack, smoothed release; shoulder+elbow correction max
   15.7deg. BASELINE=1 env disables both fixes for before/after.

## Measured proof (Godot 4.7.2 in-engine, 450 frames idle->walk->idle)
- Baseline: arm pen max 0.127m, 450/450 frames penetrating.
- Fixed: raw pen max 0.127m -> residual max 0.018m (= the allowed
  flesh-contact margin; at margin=0 residual was 0.000m, 0 frames,
  arms read slightly raised, so margin tuned for natural hang).
- Grounding gate: idle_viol=0 walk_viol=0, stance sole 0.004m.
- Video videos/eirie-arms-hair-fixed.mp4 (15s, sha256 cc88ba90...):
  idle/walk/settle frames inspected by eye (captures/video-*.jpg):
  hands swing OUTSIDE hips/thighs, hair seated on head through walk,
  feet planted with shadow contact.
- Closeups inspected: fixed idle/walk arms-close (hands fully visible
  outside body, wristbands seated), walk face (hair on scalp, approved
  face), idle side (hand clear of thigh in profile, hair profile
  seated). Baseline arms-close kept for before/after.

## Honest remaining
- Hair is rigid to head (no chain bones in source); long-hair spring
  still owed for girls whose hair ships chains. Short Toulouse bob
  reads correct rigid.
- Arms rest slightly abducted vs slim-body clip (necessary clearance
  for her hips; 15.7deg max correction). Elbow bend natural, no
  double-joint read in closeups.
- Pre-existing, not this lane: brassiere cups small/under-bust peek,
  fishnet skin patches inner thigh, boot-top gold rim flare.
- Not spawn-wired: parent lands shoot_eirie.gd pattern into spawn
  wiring (hair/eyelash remap for EVERY girl with multi-skeleton GLB,
  SelfCollisionV2 attach + margin/leg settings), re-checks hub/match.
  Other Genesis girls likely share the multi-skeleton hair defect.

## Files
- shoot_eirie.gd (sha256 0d15a0fa...), baseline.log, fixed.log
- captures/eirie-{baseline,fixed}-*.png, captures/video-*.jpg
- videos/eirie-arms-hair-fixed.mp4
- models/ = copies/symlink of tight-fit v2 Eirie set (no new GLB;
  fix is runtime wiring, source GLB unchanged)
