# Eirie arms phasing hips + self-collision spawn wiring (2026-12-15)
Staged durably in ~/workspace/xxxsl-eirie-selfcol-spawn/, NO repo push
(parent lands). Glitch-sexy variant (top exactly as user approved,
fishnet fixed) used for proof.

## Why user still saw phasing (root cause)
1. Fishnet-fix proof never attached SelfCollisionV2 at all — arms
   phased through hips at rest and walking in that proof/video.
2. SpawnWiring.attach_all() had NO multi-skeleton remap, so the
   hair/eyelash fix also was not in the spawn path.
3. Earlier margin -0.018 (18mm flesh contact allowed) still read as
   phasing. Tuning by eye this lane: +0.006 chicken-winged elbows up;
   settled margin=-0.004, shoulder cap 24deg, elbow cap 16deg.
4. Modifier order: MovementIdentity now attaches BEFORE
   SelfCollisionV2, so collision correction is the final pose layer
   and nothing re-poses arms back into the hips after it.

## What changed (league/systems/spawn_wiring.gd, sha256 8e0aca76...)
- attach_all(inst, model_key, glb_path): step 0 remaps every own
  mesh sitting on a skeleton copy (hair, eyelashes) onto the animated
  body skeleton by bone name, bind poses reset to body global rest
  inverse. Applies to EVERY girl with a multi-skeleton GLB.
- SpawnWiring.remap_gear(gear, body_skel, glb_path): fitted gear
  retargeted by name, authored bind poses kept.
- SelfCollisionV2 margin/caps above, attached last.
- Proof spawns ONLY through attach_all() + remap_gear().

## Measured proof (Godot 4.7.2, 450 frames idle->walk->idle)
- Baseline (BASELINE=1, no wiring): captures show hands buried in
  hips at rest (eirie-baseline-idle-arms-close-r.png, inspected).
- Fixed: raw arm penetration max 0.133m on 450/450 frames ->
  residual max 0.004m (= 4mm flesh-contact margin), correction
  max 16.4deg. Hands/forearms visibly outside hips/thighs in idle
  front, idle arms-close R/L, idle side, walk arms-close R/L,
  settle front — all inspected by eye.
- Grounding: VERIFY stance sole 0.002m pass=true; gate walk_viol=0,
  idle_viol=3/450 (brief settle frames; baseline run 0 — identity
  sway, named not hidden).
- Video videos/eirie-selfcol-spawn-walk.mp4 15s sha256 f1a3f296...

## All-girls audit (AUDIT=1, audit.log)
- dani: skeletons=1 remapped=0 chains=1 self_collision=false
  (rig not DAZ-named; per-girl collider fit owed) identity=true
- lilith: skeletons=1 remapped=0 chains=22 self_collision=false
  (same) identity=true
- eirie: skeletons=3 remapped=2 (hair 25 binds miss=0, eyelashes
  61 binds miss=0) self_collision=true identity=true

## Honest remaining
- Arms rest abducted vs slim-body clip — necessary clearance for
  her hip width; elbows bent naturally, no chicken-wing at final
  tuning, hands clear in every closeup.
- Self-collision colliders are mesh-fitted to Eirie/DAZ names only;
  Dani/Lilith and other rigs still need per-girl collider fits
  before self_collision can attach (remap + physics + identity
  already apply to all). Genesis girls sharing DAZ bone names get
  it automatically, but collider radii are Eirie-fitted — per-girl
  radius fits owed before claiming clearance on them.
- Parent: land updated spawn_wiring.gd over game tree, pass glb_path
  at every attach_all spawn site (hub/match/creator), re-check
  hub/match in-engine. Center fishnet seam rough (prior lane note).
