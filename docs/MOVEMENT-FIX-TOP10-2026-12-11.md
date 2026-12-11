# Movement fix — top 10 industry-standard fixes (Dec 11, 2026)

Jay's words, Dec 11 15:42 CST: biggest problem in all his games is skeleton
animations, rigs, and physics clashing — models spaz, flop, twist, and fold
like a broken action figure being slung around, instead of clean, realistic,
alive movement like WWE 2K26 or GTA. Fix starting today in XXXSL, then
Bannon, then Western Heart — all characters, all games. If it doesn't move
right, it's unplayable.

This is the researched fix plan. No game code changed in this pass.
Execution lanes follow this order.

## Where we stand today (real numbers)

- Movement library: **2,542 of 2,548 clips** converted and checked (99.8%).
  Clips are not the shortage.
- Movement proven on girls: **3 of 13** checked (Lucia, Frieren, Katarin) —
  23% row. Physics wired on girls: **3 of 234** (1% row). Physics code 70%:
  Jolt proven, ragdoll pilot checked on 3 girls; soft-body owed.
- Dec 8 match proof was rejected: frozen/floating figures, backdrop, no ball,
  no tackle, no locomotion. Run-2 diagnosis: display mode presented ~1 new
  frame per 20 seconds under software rendering on this small machine —
  proof runs must account for that (headless checks + short captures, or a
  bigger free machine), or "frozen" is the capture, not the girl.
- Known faults from diagnosis work: backdrop plane taint (Laura), retarget
  dropping arm/thigh motion, floating bob/disc under girls, tackle math with
  no collision/momentum/fall/get-up, HUD/labels covering play.

The puppet look is almost never one bug. Commercial games stack ten systems;
we have some, partial, or missing. Ranked by impact for OUR pipeline:

---

## 1. Bones matched right, starting pose matched right
[retarget bone mapping + rest/T-pose alignment]

- **What breaks, Jay's words:** arms/legs twist wrong, one limb doesn't move,
  girl stands crooked before anything plays. A clip made on one skeleton
  played on another without matching bones and starting pose = puppet.
- **Industry way:** every engine has one standard human skeleton profile and
  a bone map per character. Godot: `SkeletonProfileHumanoid` + `BoneMap` +
  Rest Fixer in the importer; bone names AND bone rests must match, unmapped
  tracks removed, position tracks kept only for root/scale bones — Godot docs
  warn leaving them changes body shape unpredictably. Unreal: IK Rig +
  IK Retargeter, same idea. WWE 2K/GTA: one master skeleton, every body
  fitted to it.
- **Us today:** retarget dropping arm/thigh motion is a named fault; girls
  come from many sources (SmutBase, DAZ Genesis 8, WWE, Tekken) with different
  rigs, names, rests. 2,542 clips exist; proven on only 3 girls.
- **Fix steps:** one XXXSL master profile; per-girl BoneMap saved in repo;
  importer Rest Fixer on; remove unmapped/unimportant tracks; audit script
  reports unmapped bones per girl (silent failures are the norm — a BoneMap
  naming bones that don't exist errors nowhere). Laura Matsuda is the CMU
  2,514-clip fit/showcase girl per Jay's order.
- **Proof:** idle + walk + one hit clip on pilot girl, bright full body,
  moving video; frame audit: arms swing, thighs drive, no crooked rest.
- **First:** Lucia (proven, battle-tested) as pilot, then Frieren/Katarin,
  then clean-batch girls.

## 2. Feet planted, body moves at the clip's real speed
[root motion vs in-place + ground contact]

- **What breaks:** floating, skating, bobbing over a disc, feet sliding —
  the Dec 8 rejected proof exactly.
- **Industry way:** measure each clip's true ground speed (planted foot stops
  sliding at exactly one speed; retargeted body speed scales with
  `motion_scale`), drive the character at that speed, or use root motion for
  one-shot moves (dodge, tackle, get-up) where feet must stay planted.
  Gameplay code owns velocity; animation presents it.
- **Us today:** floating bob/disc named fault; tackle math has no momentum.
- **Fix steps:** per-clip speed table for locomotion set; controller speed =
  measured clip speed × motion_scale; root-motion clips flagged for
  tackle/fall/get-up; kill the bob/disc helpers.
- **Proof:** walk/run across court, side view, feet plant without slide;
  consecutive frames differ, feet grounded.

## 3. Joints that can't fold backwards
[joint limits / constraint ranges]

- **What breaks:** knees/elbows fold wrong, spine twists like wet paper —
  Jay's "bending and folding." Most broken ragdolls are limits too loose.
- **Industry way:** every physics joint gets human angle limits: hinge knees/
  elbows one way, ball-and-socket shoulders/hips capped swing+twist, spine
  small ranges. Unreal Physics Asset and Unity Character Joint do exactly
  this; GTA/Euphoria adds motors pulling joints toward the animation pose.
- **Us today:** ragdoll pilot on 3 girls only; limits not standardized per
  girl; physics-on-girls row 1%.
- **Fix steps:** one limits table (degrees per joint) in repo, applied to
  every girl's physical skeleton; test pose suite: fall forward/back/side,
  tackle hit — screenshot extremes, no fold past human range.
- **Proof:** fall/tackle video, limbs stop at human angles.

## 4. Blending between moves, no snapping
[animation state machine + blend times]

- **What breaks:** girl pops from pose to pose, freezes mid-move, T-pose
  flashes — slung-around puppet.
- **Industry way:** AnimationTree state machine + blend spaces (idle/walk/run
  by speed), crossfades 0.1–0.3 s, layered upper body, filtered OneShots
  (unfiltered layers snap unlisted bones to RESET in glTF — filters define
  layers), transitions actually set to auto-advance (default never fires —
  silent failure). WWE 2K: huge state graph, every move blends in/out.
- **Us today:** rep flow is frame-driven timers, no await on animations
  (run-2 diagnosis); frozen poses in proof.
- **Fix steps:** standard tree per girl (locomotion blend space, hit/fall/
  get-up states, upper-body layer), blend-time table, audit transitions fire.
- **Proof:** idle→walk→run→hit→fall→get-up continuous video, no pops/freezes.

## 5. Feet and hands land where they should
[IK — inverse kinematics, pole targets]

- **What breaks:** feet through floor/hovering on steps, hands miss ball/
  opponent, knees bend sideways.
- **Industry way:** two-bone IK for legs/arms with pole targets (knee/elbow
  direction), foot placement raycasts + pelvis height adjust, hand IK to
  ball/grapple points. Godot: `TwoBoneIK3D` SkeletonModifiers in order;
  Unreal: Foot IK / Control Rig. Halo used IK post-processing in 2001;
  standard ever since.
- **Us today:** no foot/hand IK named in physics row; ball not wired (0/4
  row until wired), gear fitted 0%.
- **Fix steps:** foot IK both legs, pelvis offset clamp, hand-to-ball IK for
  carrier, pole targets from rest pose; IK weight fades during ragdoll.
- **Proof:** walk over court lines/steps, carry ball, feet flat, hands on ball.

## 6. Physics stepped steady, solved enough times
[fixed timestep/substeps + solver iterations]

- **What breaks:** spaz/jitter/explosion — physics exploding looks like
  flopping; frame-rate-dependent movement.
- **Industry way:** fixed physics tick (60 Hz standard), substeps for
  ragdolls, solver iterations raised for joint chains (Jolt default 4
  position / 8 velocity; complex joints 8–12), Baumgarte stabilization tuned
  (1.0 fast but unstable), CCD/speculative contacts for fast limbs. Jolt is
  the commercial-grade solver (MIT) — already our engine.
- **Us today:** Jolt 5.5.0 via Godot, proven 5/0 checks; settings not
  standardized/documented per project; display proof at ~0.05 fps on this
  machine makes physics look frozen regardless.
- **Fix steps:** project settings sheet in repo: 60 Hz tick, max steps,
  solver iterations 8–12 for ragdoll scenes, margins, sleep thresholds;
  proof captures at fixed-fps or on bigger free machine.
- **Proof:** same fall at 30/60/120 fps looks the same; no jitter at rest.

## 7. Body shapes that actually collide
[collision capsules per bone + self-collision rules]

- **What breaks:** limbs pass through body/floor/each other, tackle with no
  contact — math verdict, no hit.
- **Industry way:** 10–15 capsules (head, chest, pelvis, upper/lower arms/
  legs), layers/masks so limbs don't fight their neighbours but hit floor/
  opponent/ball; tackle = real impulse at contact point with momentum.
- **Us today:** tackle math no collision/momentum/fall is a named fault;
  balls 0% until wired.
- **Fix steps:** capsule set generated from skeleton with per-girl radii
  (thick bodies need real radii, not defaults), layer table, tackle impulse
  + fall trigger on contact.
- **Proof:** tackle video: contact, momentum transfer, fall, get-up.

## 8. Falls that fight back, then get up
[active ragdoll blend + get-up]

- **What breaks:** fully limp flop or instant snap back to standing.
- **Industry way:** blended/active ragdoll — physics weight ramps in on hit,
  joint motors (PD controllers: torque toward target pose) keep some muscle,
  balance/protective reactions (Euphoria in GTA IV/V, Red Dead), then
  get-up animation blended from the actual fallen pose (face-up/face-down
  variants). Halo 2/3 blended ragdoll is the baseline standard.
- **Us today:** ragdoll pilot 3 girls; Active Ragdoll v0.2.0 licence unstated
  — verify before use, do not ship on unknown licence.
- **Fix steps:** physics blend weight per state (hit 0.3→fall 1.0→get-up
  ramp down), motor stiffness table, two get-up clips minimum, licence
  check or build on Godot PhysicalBoneSimulator3D directly.
- **Proof:** hit→stumble→fall→get-up video, never limp-fold, never snap.

## 9. Hair, cloth, and soft parts follow, don't lead
[secondary motion spring/jiggle tuning]

- **What breaks:** jiggle exploding or rigid statue; hair/cloth clipping.
- **Industry way:** spring-bone chains with stiffness/damping/gravity per
  chain, collision spheres, tuned after main motion is clean — secondary
  motion is seasoning, never the meal. Blender Dynamic Physics / spring
  bones in engine; soft-body only where it earns cost.
- **Us today:** physics code 70%, soft-body owed (only Roku ships a solver),
  Genesis 8 girls bald/no physics — hair+physics batch A in progress.
- **Fix steps:** spring preset table (hair, cloth, soft tissue), max angle
  clamps, tune on pilot girl at game speed, copy preset per girl.
- **Proof:** run/turn/jump video, follow-through settles, no explosion/clip.

## 10. Same size, same units, clean import every time
[scale/units/bone roll + import settings]

- **What breaks:** giant/tiny girls, twisted bones from bad roll, scale
  baked into clips changing body shape.
- **Industry way:** meters, Y-up glTF, applied scale 1.0, bone roll
  consistent, importer settings saved per source type, motion_scale set from
  measured height. Exporter rule already covers our side: Blender's own
  glTF exporter, morphs on, counts verified.
- **Us today:** girls from many sources/scales; measurements exist for 23/109
  (Dec 8), rest owed; backdrop plane taint shows import junk rides along.
- **Fix steps:** import checklist + audit script (height, scale, roll, stray
  planes/props removed in source), measurements filled as girls enter.
- **Proof:** lineup video, all girls true heights, no stray geometry.

---

## Rollout order

1. **XXXSL pilot: Lucia** (proven, battle-proven). Fixes 1–6 on her first:
   BoneMap/rest, clip speeds, joint limits, state tree, foot IK, physics
   settings sheet. Proof video per fix, frame-audited: limbs moving, ball,
   tackle, fall, grounded feet, non-frozen consecutive frames.
2. **XXXSL batch:** Frieren + Katarin, then clean-batch girls as they land
   (clean 6→36), same preset tables — per-girl work becomes BoneMap +
   capsules + check, not reinvention. Laura gets CMU fit showcase.
3. **Bannon:** same tables ported; WWE women already in library are the
   test set; male library owed. Note Bannon is not XXXSL — separate roster,
   same movement system.
4. **Western Heart:** same system, Pantera first; canon unchanged (Jin only
   soul JIN, Devil Jay's way). Unreal side uses IK Rig/Retargeter +
   Physics Asset equivalents of the same ten fixes.
5. **Physique Lab favorites** (Adri/Kimiko/Pond) get fixes 1,4,5,9 for
   life/motion; Dream Girl is hand-drawn, out of scope.

## Tools, licence, cost (free first, nothing paid without Jay)

- Godot 4.x + Jolt Physics — MIT, free. Built-in Jolt module noted
  experimental in 4.4 docs; extension maintenance mode — pin version, record.
- Blender own glTF exporter — free, standing rule.
- UAL1 Quaternius clips — CC0. CMU mocap — free research use, fit on Laura.
- Active Ragdoll v0.2.0 — licence unstated, verify before any use.
- Unreal Engine most recent — free tier, Jay's engine rule (not Unity).
- Euphoria/NaturalMotion — commercial, Rockstar-internal; we rebuild the
  pattern (motors + blend + get-up) in our code, never copy theirs.

## Sources

- Godot retargeting docs: https://docs.godotengine.org/en/4.3/tutorials/assets_pipeline/retargeting_3d_skeletons.html
- Godot Jolt docs: https://docs.godotengine.org/en/4.4/tutorials/physics/using_jolt_physics.html
- Ragdoll/active-ragdoll overview: https://en.wikipedia.org/wiki/Ragdoll_physics and https://realisticragdollengine.com/ragdoll-physics/
- Godot animation practice (clip speed measurement, layer filters, silent failures): https://skillsafe.ai/skill/@scenario-labs/scenario-godot-animation/
- Jolt settings/iterations: https://www.strayspark.studio/blog/godot-46-jolt-physics-migration-guide
- Our evidence: tracker board Dec 11, game-proof/run2-diagnosis.md Dec 8,
  rejected Dec 8 match proof, diagnosis fault list in summary records.
  Note: fix-anim-read/DIAGNOSIS.md was not found on this machine Dec 11 —
  read original before quoting it; faults above are from tracker/diagnosis
  files present here.

---

## Addendum Dec 11 15:44 CST — limits are not hard walls
[Euphoria/Endorphin procedural movement, soft joint limits, overextension, breaking]

Jay's correction, plain: "joints that can't fold backwards" is only half of
it. Real bodies bend, overextend, and sometimes break past their limits, and
sometimes that looks correct and sometimes it looks broken. GTA/Euphoria/
Endorphin get this right. Agents keep getting it wrong because they can't
see it and don't know what correct is supposed to look like. This addendum
fixes the standard. Patterns rebuilt in our own code only — never copied
code, files, or assets from commercial games.

### How Euphoria/Endorphin actually work
[Dynamic Motion Synthesis, DMS behaviours, muscle simulation]

- **Not canned clips, a simulated body with a nervous system** [procedural
  animation / DMS]: NaturalMotion's DMS simulates motor control, muscles,
  biomechanics, and senses in real time; Euphoria is the runtime version,
  Endorphin the offline authoring version that bakes results to clips.
  Characters protect their heads, roll with punches, brace when falling,
  try to regain balance — behaviour, not playback.
- **Behaviours are directed goals** [adaptive behaviours]: an animator/
  engineer tunes goals (stay upright, brace, grab, cling, stumble, get up)
  and strength parameters; the body solves how, differently every time.
  Game sends current animation pose in, Euphoria seeds its skeleton from
  it, takes over, hands back to animation when done — handover both ways,
  no pop.
- **GTA/RAGE use** [Euphoria in RAGE]: first shipped GTA IV, blended with
  mocap in Red Dead Redemption 2; reactions depend on where hit and how
  hard, balance recovery, grabbing, bracing. Signature = self-preservation:
  the character fights the fall before going limp.
- **Our rebuild pattern:** animation target pose + PD muscle motors per
  joint (torque = stiffness × angle error − damping × angular velocity)
  + balance/protective behaviour states + soft limits below. Same pattern,
  our code, Godot/Jolt.

### Soft-limit model — three zones, not one wall
[soft joint limits, stiffness/damping near limits]

Every joint gets three zones. Numbers are starting ranges from human range-
of-motion references + engine practice, tuned on pilot girl, recorded per
joint in the limits table:

1. **Free zone** [normal range of motion]: knee flex 0–135°, elbow flex
   0–140/150°, hip flex 0–120° / extend 0–30°, shoulder flex/abduct to
   180° / extend 40–60°, neck rotate 60–80°/side, lumbar flex ~60° total
   across segments (small per bone). Inside here: muscle motors only,
   no limit force.
2. **Soft zone** [soft limit spring]: past free range, resistance rises
   like a real ligament/muscle stretch. Jolt supports this natively:
   `mLimitsSpringSettings` — frequency (Hz) + damping ratio (0 none,
   1 critical) makes limits soft; spring pulls joint back, harder the
   further past. Starting tune: limit spring 10–20 Hz, damping ratio
   0.7–1.0 for knees/elbows/spine; 5–10 Hz shoulders/hips (more give).
   Natural hyperextension lives here: knee/elbow 5–10° past straight is
   normal in many people, up to ~15° elbow in some women — allow it under
   load, spring brings it back. Hard-wall at 0° looks robotic and wrong.
3. **Hard stop / break zone** [overextension + break threshold]: absolute
   cap beyond soft zone (starting: knee/elbow +15–20° past straight,
   spine per-segment caps compounding, neck caps) that physics may not
   cross in normal play. Crossing it only via a deliberate break event:
   huge impulse (tackle at speed, fall from height) triggers injury/break
   state — joint limit widens or motor strength drops, girl reacts
   (grab injury, limp, stay down), then get-up variant. Breaking is a
   game state with a reaction, never a silent fold. If no break system
   is wired for that move, hard stop holds — a fold with no reaction
   always reads broken.

Muscle strength also fades with state: fresh = stiff motors, fight balance;
stunned/exhausted = gains drop, body gives more, soft zone reached easier;
knocked out = motors near zero, pure ragdoll but limits still hold.
That fade is most of "alive vs sack of flour."

### When past-limits looks correct vs broken

**Correct-looking overextension — all must hold:**
- A visible force caused it: tackle contact, fall landing, hit impulse —
  cause on screen before the bend.
- Brief: peak past-limit lasts a fraction of a second, spring/muscles
  pull it back; body reacts (brace, grab, stumble step, roll).
- Right direction: knee/elbow hyperextend slightly under load, spine
  arches/rounds with momentum — never sideways fold, never twist against
  joint type (hinge stays hinge).
- Whole body agrees: pelvis/chest momentum, arms counter-balance, feet
  step to recover. One limb bending alone while body ignores it = broken.
- Settles into a believable pose or get-up, not a held fold.

**Broken-looking — any one fails it:**
- Sustained fold/twist held frames with no force causing it.
- Wrong direction: knee/elbow folding backwards far, forearm rolling
  around itself (known failure: ball-joint substitute for hinge lets
  elbow fold back 50–130° under load — hinges must be true hinges with
  other axes locked).
- No reaction: body doesn't brace, grab, step, or even notice.
- Snapping through the limit instantly or oscillating/spazzing at it
  (spring too stiff, damping too low, timestep too coarse).
- Limbs through body/floor while bent — collision missing.
- Same fold every time regardless of hit direction/speed — canned, dead.

### Visual reference standard — agents must SEE correct
[reference library + side-by-side frame audit; Jay's eyes final authority]

Jay is right: agents claimed clean without knowing what clean looks like.
New rule for every movement claim:

1. **Reference library in repo** [reference clips/stills]: curated public
   reference set per move — real sports footage stills/clips we may study
   (tackle, fall, get-up, stumble, brace) + our own Jay-approved proofs.
   Each entry: what correct looks like, joint extremes acceptable, what
   broken version looks like. Study pattern only; no commercial assets
   copied into games.
2. **Side-by-side audit before claiming clean:** proof video frames next
   to reference frames, same move phase (contact, peak bend, recovery,
   settle). Checklist per proof, all must pass:
   - cause visible before any past-limit bend;
   - peak bend direction/amount within soft zone or break state declared;
   - duration of past-limit < ~0.3 s unless break/injury state;
   - reaction present (brace/grab/step/roll) or limp reason stated;
   - feet grounded or airborne reason visible; no slide/float/disc;
   - no limb-through-body/floor; hinge joints stay hinge;
   - consecutive frames differ (not frozen), no pops/T-pose flash;
   - settle/get-up believable, face-up/face-down variant matches pose.
3. **Numbers beside pictures:** audit logs max joint angle past free
   range, duration, impulse/state at peak — measured, not vibes.
4. **Jay's eyes are final authority.** Agent audit passing means "ready
   for Jay," never "fixed." Fixed = Jay watched it move and said clean.
   Rejected proof goes into reference library as broken example with
   Jay's words why, so agents learn the standard.

### How this changes fixes 3 / 7 / 8

- **Fix 3 (joint limits)** becomes soft-limit model above: limits table
  gains free range, soft spring Hz/damping, hard cap, break threshold
  per joint. True hinges for knee/elbow (other axes locked), ball joints
  shoulder/hip/neck/spine with swing+twist caps. Lucia pilot tunes first.
- **Fix 7 (collision capsules)** gains cause requirement: tackle impulse
  at contact point is what licenses overextension; capsule radii real
  per girl so contact timing/direction reads true. No contact = no bend.
- **Fix 8 (active ragdoll)** gains behaviour states, Euphoria-pattern:
  balance fight → brace/grab → stumble step → fall → protect head →
  settle → get-up from actual pose; muscle gains fade by state
  (fresh/stunned/out); break/injury state wired or hard caps hold.
- **Rollout unchanged:** Lucia pilot (XXXSL) tunes table + reference
  audit, Frieren/Katarin + clean batch inherit, Bannon test set (WWE
  women; break/injury states fit wrestling), Western Heart Pantera first
  (Unreal Physics Asset angular limits + motor equivalents, same zones).
  Three bases, one standard, never regress.

### Addendum sources
- Computer Graphics World, Euphoria/DMS behaviours, handover, protect/
  brace/balance: https://www.cgw.com/Publications/CGW/2007/Volume-30-Issue-6-June-2007-/Mind-Expansion.aspx
- PSU interview NaturalMotion, DMS/endorphin vs euphoria: https://www.psu.com/news/psu-interviews-naturalmotion/
- AWN, euphoria announcement, motor control/muscles/biomechanics: http://www.awn.com/news/naturalmotion-announces-euphoria-next-gen-game-platforms
- Jolt hinge limits + soft limit spring: https://jrouwe.github.io/JoltPhysics/class_hinge_constraint_settings.html
- Jolt SpringSettings frequency/damping, hard vs soft: https://jrouwe.github.io/JoltPhysicsDocs/4.0.2/class_spring_settings.html
- Active ragdoll PD motors, stiffness/damping: https://interactiveprimer.com/concepts/computer-science/computer-animation/physics-rigid/ragdolls-and-articulated-bodies
- Physics-based character control, PD actuator: https://interactiveprimer.com/concepts/computer-science/computer-animation/procedural/physics-based-character-control
- Hinge-vs-ball failure (elbow folds 50–130°), protective reflexes: https://gamecrew.ai/techniques/unity/active-ragdoll-falls
- Human ROM references: https://www.mystphysio.com/normal-joint-range-of-motion-variations/ and https://www.physio-pedia.com/w/index.php?title=Range_of_Motion_Normative_Values&diff=prev&oldid=384262

## Addendum Dec 11 15:44 CST — Jay nuance: soft limits, reference proof
Joint limits are not hard walls. GTA/Euphoria/Endorphin pattern: bones bend,
overextend, and break past limits; past-limits can look CORRECT under impact/
tackle/fall or broken as puppet fold. Use soft limits with resistance/stiffness
rising near the limit, overextension allowed under real force with muscle-like
procedural reaction (pattern rebuilt in our code, never copied), break/fold
only where force justifies it. Proof must include side-by-side reference
comparison (what clean looks like vs ours, frame audit); Jay's eyes are final
authority — agents cannot see correct vs broken reliably alone.
Lucia pilot executed Dec 11: see movement-pilot/LUCIA-PILOT-REPORT.md.
