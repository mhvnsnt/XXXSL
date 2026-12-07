# Real-Time Cutscene & Performance System (boss, 2026-12-06)

Goal in the boss's words: cutscenes like GTA's, but rendered **in real time in the game**, with physics live — so if a tackle (or any gameplay event) interrupts the scene, the characters react with real physics, real reactions and real expressions, and play continues from there. Scenes are set up where necessary; they are never pre-rendered movies.

## Architecture

1. **One world, no scene switch.** Cutscenes run on the same models, rigs, kits and physics as gameplay (Godot + Jolt). A cutscene is a *performance layer* driving the same characters: authored animation clips + the subtle-life stack (breathing, blinks, eye darts, expression blends, hair/cloth dynamics) — see the Roku GIF study: that stack is the reference for how alive a standing character must look.
2. **Interruptible by design.** Every scene defines interrupt windows. A gameplay event (tackle, hit, grab) hands control to physics: active ragdoll / physical animation blending takes the body from the performed pose, the face switches to a reaction expression set (startle → impact → pain/anger), and the scene either aborts to gameplay or resumes from a recovery node. No teleporting back to a canned pose: recovery animations start from where physics left her.
3. **Expression & reaction system.** Faces are data: FACS/shape-key blends driven by events (idle life, dialogue beats, impacts, exertion, wins/losses). Reactions are layered over body animation, never baked into it, so the same tackle reads differently per character (personality weights per girl, tied to PER_PLAYER_IDENTITY profiles).
4. **Physics always on.** Hair, cloth, soft-body and accessories simulate during scenes exactly as in gameplay. A scene never freezes the sim.
5. **Authoring.** Scenes are set up where necessary: trigger, cast, performance clips, camera, interrupt windows, reaction sets, resume/abort branches. Built in the same pipeline as the animation retarget system (ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md); performance clips are authored/retargeted onto the canonical rig and play on every model under the preservation rule.

## Reference study

The gifdoozer Roku GIF and the Sk1p Lucia page video are the first two reverse-engineering targets: frame extraction → timing sheet (blinks, looks, expression beats, settles) → recreation on the actual model in Blender → the timing sheet becomes the spec for the in-engine subtle-life layer.
