# Lucia movement pilot — fixes 1-6 (Dec 11, 2026)
Proof: lucia_movement_pilot.mp4 (7.8s, 960x540, H.264 yuv420p faststart, 637,098 B)
Side-by-side: lucia_old_vs_new.mp4 (1920x540, 1,182,428 B), old_vs_new.png
Sequence: Idle -> Walk -> Jog_Fwd -> Idle -> Hit_Chest -> Idle, 0.25s blends.
Applied: (1) global-space retarget, 22 bone pairs, rest-pose delta alignment,
pelvis mapped (old code: raw local rotation copy, hips unmapped = puppet fold);
(2) ground travel at clip speeds Walk 1.35 / Jog 2.6 m/s, no bob, no disc;
(3) soft joint limits (shin/forearm/neck/head, exponential resistance,
overextension allowed under force — Jay 15:44 nuance);
(4) state blending 0.25s crossfade between clips;
(5) foot ground IK in pelvis-height form (lowest foot/toe planted >=0.02m) —
full two-bone IK + hand-to-ball NOT done, owed;
(6) fixed 60Hz physics tick, max 8 steps, Jolt (project settings).
Frame audit: 234 frames @30fps, bright, no backdrop/disc, limbs moving,
feet grounded; mean consecutive-frame diff 0.41 (small subject; idle frames
near-still by design). Old-vs-new still: old legs/arms fold, new upright.
Honest gaps: Lucia GLB skin materials carry no texture/color (white/clay in
proof — source fault, skin fix owed, not hidden); full-project Godot import
crashes on this machine (import cache was cleaned), pilot ran in minimal
project with symlinked whole files; game-project integration (team_battle
retarget replacement) owed next, tables in movement_tables.json;
tackle/fall/get-up not in sequence (fixes 7-8); Jay's eyes final authority.
Files: project/pilot.gd, project/main.tscn, movement_tables.json, videos, sheet.png.
