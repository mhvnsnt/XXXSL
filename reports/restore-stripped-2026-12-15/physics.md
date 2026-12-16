# Physics extensions proof (2026-12-15)
Godot 4.5.1, Jolt Physics engine, in-engine video physics-proof.mp4.b64 (base64; decode to mp4, sha256 in manifest below).
- Jolt RigidBody3D balls with bounce/friction colliding floor StaticBody + character capsule collider.
- SoftBody3D cloth sheet pinned top corners, impulse at frame 60/150 (video cut at 39 frames/15fps=2.6s under shared-CPU render load; cloth fall/swing visible, impulse beat not reached).
- Verlet spring-bone chains (5 strands x 9) anchored at head, gravity/wind, distance constraints, capsule body collision + floor clamp - the hair/cloth spring system to wire onto restored rigs' hair/skirt bone chains (profiles in physics-playground content/profiles/).
- Adri idle animation playing, grounded, sway/turn driving chain anchors.
Caveat: proof uses Adri served GLB for render speed; restored Adri blend (1458 keys) landed binaries-pieces/adri-restored/. Full per-rig spring wiring onto each restored character is next step, using their hair/cloth bone chains + profiles.
