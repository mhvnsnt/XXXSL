# Rig/Animation Perfection — pilot + standard (Dec 12, 2026)
User correction applied: NEVER strip bones/helper bones. A second standard
skeleton sits ALONGSIDE hers (role-map overlay + retarget registry); every
individual bone she ships with — hair, physics, fingers, face, helpers — stays
kept, live and driven. Supersedes audit item 4's strip plan.

## Built
- `rig_perfection.gd` (installed `league/systems/rig_perfection.gd`): analytic
  two-bone IK, foot plant w/ ground-height callable + lift fade + slide measure,
  hand contact IK, stride-matched locomotion speed, accel lean (spine additive),
  blink morphs + eye look-at, hair/skirt chain secondary spring. Applied after
  AnimationPlayer via global pose overrides; skeleton/morphs never edited
  (preservation by construction, overrides cleared per frame).
- `retarget_registry.json`: 50 held GLBs measured (joints/morphs/anims/family):
  daz_g8 39, rigify_def 10, ue_ual2_cmu 1. 29 models >250 joints — kept whole
  under never-strip law; standard overlay maps roles for retargeting instead.
  Families documented: pelvis convention, spine, twist, fingers, A-pose arm
  compensation (+49.5° vs UAL T-pose, hub-measured).

## Pilot proof (Eirie baked, 188 bones, 45 clips, in-engine captures inspected)
- All 17 standard roles resolved on her skeleton.
- Foot IK on step: end-effector error ~0.0000002 m both feet; correction
  18.2 cm (that was her float above ground — root-height offset in shooter).
- Hand IK to ball: error 0.068 m (target at reach limit), arm visibly reaches
  and contacts ball in capture; lean + look-at applied.
- Captures: pilot-walk-noik, pilot-walk-footik-step, pilot-idle-handik-lean,
  pilot-face-closeup. Log: pilot.log.

## Honest defects seen by eye
1. Walk capture arms buried in torso: baked clips carry the 49.5° arm
   overshoot (UAL T-pose delta over Genesis A-pose rest). Hub load-time
   correction exists; baked GLBs need universal re-bake with compensation —
   ranked #1 rollout item, pilot first then all girls, preservation-checked.
2. Pilot bald D0 (pack ships no hair): hair spring proven only by code path +
   Tekken swing-bone lane; needs haired girl (Lucia hobossy 362 hair joints)
   as second pilot.
3. Blink: baked pilot has no expression morphs; blink/look-at code ready,
   proof needs live-morph girl (eirie_live 167 dials) merged with clips.
4. fighter3d binary/scene layer still missing (audit item 10): IK module is
   engine-level, drops into combat when layer lands; load errors in pilot.log
   are that missing layer, pre-existing.

## Universal rollout order
1. Re-bake arm compensation pilot→Genesis eight→all baked, contact sheets.
2. Live-morph + clip merge (face proof: blink/expressions/look-at).
3. Haired pilot hair-spring + cloth, collision values per teardown.
4. Foot IK + stride speed wired into hub/Route Battle locomotion, slide budget
   measured per clip; turn-in-place + cut plants from CMU core.
5. Hand IK contact targets: grapple/tackle/ball carry/throw.
6. Registry profile test per family (Laura pattern) for every new girl.
No repo push (parent lands).
