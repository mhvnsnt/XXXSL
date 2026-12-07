# blend-physics-playground — Jay's own Blender physics repo (pulled, not re-downloaded)

- **What this is:** the physics files already inside Jay's own private repo
  `mhvnsnt/blend-physics-playground`, pulled here through the GitHub
  connector (his own repo — no login bypass, the connector is authorised).
  These are the build-phase physics tools the hunt doc (`PHYSICS_HUNT.md`
  §2) says are already in his hands.
- **Source:** `https://github.com/mhvnsnt/blend-physics-playground`
  (repo HEAD at fetch time: `3ceb313794c5e1af7b09b813c9aef47354128cb5`).
  Each file was fetched individually and its size checked against the
  repo listing; SHA-256 per file is in the lane report.
- **Contents (30 files):**
  - `addons/wiggle_2_ultimate.py` (66,180 B) — Wiggle 2 jiggle bones,
    GPL-3.0. Upstream: `github.com/n30z3n/blender-wiggle-bones-v3`
    (v3.2.0). Per-bone spring physics for Blender armatures.
  - `addons/wiggle2-rewrite/wiggle_2.py` (65,681 B) + `README.md` +
    `LICENSE` — Wiggle 2 rewrite, GPL-3.0. Upstream:
    `github.com/Labhatorian/blender-wiggle-2`. Full-bone collision.
  - `addons/molecular-plus/SOURCE.md` + `molecularplus/` (11 Python
    files) — Molecular+ particle solver, GPL-3.0. Upstream:
    `github.com/u3dreal/molecular-plus` v1.21.9. The compiled wheel is
    NOT in this folder — it is in the upstream release asset next door
    (`../molecular-plus-upstream/`).
  - `tools/bone-physics/` (5 files + `LICENSE`) — Gravity Collider addon,
    GPL-3.0. Upstream: `github.com/MiniEval/Bone-Physics`. Gravity +
    collider workflow so jiggling bones do not clip the body.
  - `tools/physics-engines/` (5 files) — MuJoCo ragdoll demo, PyBullet
    ragdoll demo, Pymunk 2D demo + requirements + README. Free
    open-source physics engines used as ragdoll practice.
  - `scripts/setup_jiggle_bones.py` (3,191 B) — auto-configures jiggle on
    selected bone chains.
  - `tools/FREE-SOURCES.md`, `addons/SOURCE.md` — the repo's own source
    notes (kept verbatim).
- **What physics it covers:** Blender jiggle bones (breast / butt / hair /
  cloth), bone colliders, particle/cloth sheets, ragdoll demos (MuJoCo,
  PyBullet, Pymunk).
- **Verified:** every file fetched through the connector, size matches the
  repo listing for that file. The wheel file
  (`molecular_core-1.21.9-cp313-cp313-linux_x86_64.whl`, 278,660 B in the
  repo) was NOT pulled through the connector (binary via the text tool);
  the same wheel arrives inside the upstream release zip in
  `../molecular-plus-upstream/`, verified there.
