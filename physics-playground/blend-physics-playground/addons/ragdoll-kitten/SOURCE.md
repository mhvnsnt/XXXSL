# Ragdoll Kitten — source

- **Source:** https://github.com/jelkotron/ragdoll_kitten (cloned 2026-10-14,
  package `ragdoll_kitten-1.0.0.zip` from the repo's `packages/` dir)
- **License:** GPL-3.0 (LICENSE vendored inside `ragdoll_kitten/`)
- **What:** pure-Python Blender addon. Builds rigid-body ragdolls on top of
  armatures using Blender's built-in Rigid Bodies + Rigid Body Constraints.
  Select bones (Pose Mode = selected bones, Object Mode = all visible bones),
  hit *Add Ragdoll* in Properties > Physics > Ragdoll Kitten, press Play and
  the character collapses. Includes constraint limit tuning, mesh
  approximation (snap hitboxes to the deform mesh), animation/simulation
  blending ("Wiggles"), and hooks to pin bones to objects.
- **Install:** Edit > Preferences > Add-ons > Install from Disk, pick
  `addons/ragdoll-kitten/ragdoll_kitten-1.0.0.zip`
  (or zip the `ragdoll_kitten/` folder yourself), then enable it.
  Panel lives at Properties > Physics > Ragdoll Kitten with an armature
  selected. Needs a Rigid Body World in the scene (the addon prompts you).
- **Verified:** 2026-10-14 — enabled clean in Blender 4.0.2 headless;
  `bpy.types.PoseBone.ragdoll` property present after registration.
- **Pairs with:** the Quaternius CC0 rigs in `examples/quaternius/` and the
  drill in `practice/04-ragdoll-lab.md`.
