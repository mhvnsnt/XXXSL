# Soft-body / squish / jiggle tool family — catalogue (Jay Dec 11 16:48 + 16:50 CST)
Jay: "Stuff like this in the repo and on the models and all else not mentioned or gotten yet" + "And get all this" (7 videos).

## Videos Jay sent
1. https://youtu.be/clXy-Rzx20g — "Grand Theft Auto VI Jiggle physics (Lucia)" (Xylo). Reference bar: GTA VI Lucia jiggle.
2. https://youtu.be/uXpUckdw0Xo — "SquishyFX Big Update: New Fat Jiggle in Real Time – No Bake Needed" (Auron3d). Sent twice.
3. https://youtu.be/7-Y9yxA9dB0 — "It's That Easy!? GENIUS 3D Technique: Create Fabric and Folds in Seconds!" (2AM). Fabric/fold sculpting technique.
4. https://youtu.be/9hNmJYqKQys — "Hack ANY 3D Art Style w/ this Reverse Engineering Method!" (2AM). Art-style reverse-engineering method.
5. https://youtu.be/7DAFS8sga2k — MasahiroUshiyama (Japanese): joint segmentation lines on polygon models — elbow/knee/finger one-direction joint topology. Deformation topology reference.
6. https://youtu.be/VfhFlsRk6kk — "Tutorial: Jiggle effect in 1 click no proxy needed!" (Auron3d, SquishyFX).

## SquishyFX itself
- Maker auron3d, Superhive (formerly Blender Market): https://superhivemarket.com/products/squishyfx
- **$15.00 full, free limited version available.** Blender 4.2 LTS–5.3, Win/mac/Linux, free lifetime updates. NOT bought — Jay's call.
- Six effects: Squish, Squish & Inflate, Squish Organic, Fat Jiggle (hit-strength reactive, works on bone-weight/DAZ masks), Ripple/Slap Wave, Penetration; Soft Bodies mutual squish (meshes squish each other); 14 presets; bake to Shape Keys; export Alembic/OBJ seq/PC2 for Unreal/Unity/Godot/DAZ.
- Same maker family: SpringFX (bone physics) $0–15, GanzoFX $14.99, ShapeKeyFX $20, bundle SpringFX+SquishyFX+GanzoFX $24.99. All paid = Jay's call.

## Free equivalents — got / already have
- **Wiggle Bones 1.1.2** (Hans_Xwh, GPL-3.0, Blender 4.5+/5.0) — ALREADY INSTALLED ~/.config/blender/5.2/scripts/addons/wiggle_bones. Springy bone rigid bodies, collision mesh/collection, friction/bounce/stick, bake. Source github.com/Hans-xwh/wiggle-bones.
- **Wiggle 2 variants** already installed (wiggle_2_pr116.py, wiggle_2_ultimate.py).
- **Geometry Nodes squish (Blender built-in nodes)** — tested this lane on Eirie: collider sphere presses glute, verts pushed out of collider with smoothstep falloff. Proof MP4 in this folder. Blender-only live; bake to shape keys/clips for game.
- **Blender built-in Soft Body + Collision, Cloth, Mesh/Surface Deform, Lattice** — in Blender, $0, bakeable.
- **Jiggle Physics 4.5.3** (naelstrof fork of Wiggle 2, Verlet, Unity Jiggle solver, extensions.blender.org, free/GPL) — OWED: extensions CDN blocked curl download ("Your request was blocked"); get via Blender Extensions UI/browser lane. Note github naelstrof/JigglePhysics is the Unity original, not the Blender fork.
- **JiggleKit Free** (Mendbox, Gumroad/GitHub, 8 bones/250-frame bake limit, Blender 4.2–5.x) — owed, free tier.
- **Dynamic Physics / BoneDynamics Pro** (morelewd, $15–50) — paid, Jay's call.
- **Squish by Xeofrios** (Gumroad $5+, GN rig deforms) — paid, Jay's call.

## Game side (Godot/Jolt)
- Live in game now: Jolt rigid/ragdoll pilot, spring bones on Eirie (belly/breast/butt values in checkpoint physics-values.json), active_ragdoll addon.
- SquishyFX/GN squish is Blender-live; reaches game as baked shape-key clips / PC2 / Alembic, or approximated live by spring bones + Jolt soft-body. Godot has SoftBody3D (built-in) — wireable on girls for belly/butt/breast volumes; not yet wired, named honestly.
- Tackle/ball-hit squish in game = spring bones + hit impulse now; true mesh squish = baked clips per move.

## Not yet gotten (owed list)
SquishyFX free limited (Superhive account/browser), Jiggle Physics extension (browser/UI), JiggleKit Free, Godot SoftBody3D wiring, fabric/folds technique applied to clothing, joint-topology check on league girls, art-style reverse-engineering method documented.
