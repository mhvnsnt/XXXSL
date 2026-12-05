# Physics engines (external)

Blender's built-ins (rigid body, cloth, soft body — see `addons/SOURCE.md`)
cover in-viewport work. These three are for when you want a **real solver**
outside Blender: prototyping ragdoll behavior, generating reference motion,
or pre-baking sims to import as keyframes.

| Engine | What it is | License | Use it for |
|---|---|---|---|
| **PyBullet** | Bullet physics Python bindings; the robotics/games standard | zlib (permissive) | 3D ragdoll drops, contact tuning, quick iteration |
| **MuJoCo** | DeepMind's generalized-coordinate contact solver | Apache-2.0 | accurate jointed bodies, stable stacking/ragdolls |
| **Pymunk** | Chipmunk2D Python bindings | MIT | 2D ragdoll chains, UI/game-feel prototypes |

## Install

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Demos (all headless)

- `pybullet_ragdoll_demo.py` — box/sphere humanoid dropped in PyBullet,
  240 steps, prints final body positions. Syntax-checked; see environment
  note below (could not be runtime-verified on this VM).
- `mujoco_ragdoll_demo.py` — capsule humanoid in MuJoCo, gravity drop,
  prints final joint positions. **Verified 2026-10-14** (mujoco 3.15.0):
  torso settles at z=0.909, joints at rest — SETTLED.
- `pymunk_2d_demo.py` — 2D ragdoll chain in Pymunk, prints final
  segment positions. **Verified 2026-10-14** (pymunk 7.3.1): chain hangs
  straight, last segment at y=325 — SETTLED.

Run: `python <demo>.py`. Each prints PASS/FAIL-ish numbers (final
positions) — eyeball that the body fell and settled, not that it exploded.

## Environment note (2026-10-14)

This VM runs Python 3.12. PyBullet 3.2.7 publishes wheels only up to
cp311 and its source build fails here, so `pip install pybullet` does not
work on this machine — the PyBullet demo is provided syntax-checked but
not runtime-verified. On a Python 3.11 venv (or any machine with a
working pybullet install) it runs as written. MuJoCo and Pymunk install
clean on 3.12 and their demos are verified above.

## License notes

- PyBullet: zlib/libpng license — free for commercial use, no copyleft.
- MuJoCo: Apache-2.0 since DeepMind open-sourced it (2021).
- Pymunk: MIT. (Chipmunk2D itself is MIT too.)
- None of the engines are vendored here — `pip install` pulls them.

## When to reach for which

- Quick "drop the guy and see" → PyBullet.
- Joints must not explode under stress → MuJoCo.
- 2D game feel / UI physics → Pymunk.
- Final look-dev in Blender → bake the winner to keyframes and import.
