# INVENTORY — physics-playground pull (2026-12-03)

Source: `mhvnsnt/blend-physics-playground` (private, branch `main`, HEAD
`25a255a`) — pulled read-only through the GitHub connector into
`physics-playground/blend-physics-playground/`. Nothing on GitHub was changed.

**Totals:** 1,131 files in the repo (109 folders, ~71.8 MB). **1,115 files
pulled and byte-size-verified (~43 MB on disk).** 16 files could not be
returned by the connector (10 over its ~1 MB per-file limit, 5 large DAZ
soft-body JSONs it returns nothing for, 1 symlink) — full list with sizes in
[NOT-PULLED.md](NOT-PULLED.md). The repo's big character model (Scarlett) was
never in git by design — she lives in TeraBox (`terabox/Scarlett.md` explains
how scenes link her in).

## What the repo is

The user's Blender physics proving ground: pose, jiggle, cloth, soft-body,
and ragdoll experiments on rigged characters, practiced here first and then
landed on real models. Seven guided practice labs (`practice/01–07`), two
ready playground scenes, and a four-layer physics stack plus a full
character pipeline (generate → rig → bind → deform → jiggle).

## The physics stack (addons/, all vendored with licenses)

- **Wiggle 2** (`addons/wiggle_2_ultimate.py` + `addons/wiggle2-rewrite/`) —
  per-bone spring/"jiggle bone" physics: stiffness/damping/gravity per bone,
  stiff base → loose tip. This is THE jiggle engine of the repo.
- **Bone Physics / Gravity Collider** (`tools/bone-physics/`, GPL-3.0) —
  builds cloth-based colliders around bones so jiggling hair/chains/body
  parts don't clip through the body.
- **Ragdoll Kitten** (`addons/ragdoll-kitten/`) — rigid-body ragdolls on
  armatures: generate hitboxes, drop the character, bake, blend back.
- **Molecular+** (`addons/molecular-plus/`) — particle solver addon
  (includes a prebuilt Linux wheel).
- **VRM addon** (`addons/vrm-addon/`, MIT) — VRM import/export with
  **spring bones**: portable hair/cloth/tail jiggle that round-trips to
  game engines.
- **DAZ Importer / Diffeomorphic** (`addons/daz-importer/`) — imports DAZ
  Genesis 1–9 characters into Blender with rigs, morphs/shape keys, FACS
  face rigs, dForce and soft-body data (the 5 big soft-body JSONs are in
  NOT-PULLED.md).
- **BlenRig 6** (`addons/blenrig/`, GPL-3.0) — full pro character rigging
  system: biped rig, mesh-deform cage, corrective shape keys, facial rig,
  hundreds of guide images (most of the repo's file count). Its two biggest
  data files (biped .blend, bone-shapes JSON) are in NOT-PULLED.md.
- Blender built-ins used throughout: Cloth, Soft Body, Rigid Body sims.

## External engines (tools/physics-engines/)

Headless ragdoll/solver demos outside Blender: **PyBullet** (3D ragdoll
drops), **MuJoCo** (accurate jointed-body contact; demo verified settling),
**Pymunk** (2D ragdoll chains) — for prototyping and pre-baking sims.

## Key scripts, scenes, examples

- `scripts/setup_jiggle_bones.py` — run in Blender: auto-configures jiggle
  on selected bone chains (stiff base, loose tip).
- `scripts/build_demo_scene.py` / `build_scarlett_stage.py` — generate the
  playground scenes headlessly.
- `scenes/demo_playground.blend` + `scenes/scarlett_playground.blend` —
  ready scenes: open, press Play, watch the spring chain swing.
- `examples/pantera-tail/` — the reference jiggle implementation: 5-bone
  tail rig + Wiggle 2 recipe with proof renders and video
  (`rig_tail_wiggle.py`, `render_tail_wiggle_video.py`).
- `examples/quaternius/` — six CC0 rigged practice characters (Warrior,
  Ranger, Rogue, Wizard, Cleric, Monk). Their FBX files are in
  NOT-PULLED.md (over the size limit); README + license pulled fine.
- `practice/` — labs: 01 posing, 02 jiggle bones, 03 cloth/soft-body/
  rigid-body, 04 ragdoll, 05 binding/weights, 06 rigging, 07 soft-body
  deformation.
- `tools/character-gen/mb-lab/` — MB-Lab parametric character generator
  install script. `tools/FREE-SOURCES.md` — free rig/model sources.
- `docs/` — no-data-loss rules, DAZ pipeline notes, pro-rig study notes
  (Blender Studio Rain/Spring CC-BY rigs — pointers, not downloads).

## How it serves the league project

This is a ready-made special-physics toolkit for the league models, in the
exact environment the league already works in (Blender + DAZ/Genesis):

- **Jiggle physics for every league girl:** Wiggle 2 + `setup_jiggle_bones.py`
  give per-bone spring physics (breast/butt/hair/tail chains) with the
  proven stiff-base → loose-tip recipe — the same "special physics" the
  league's ALL_MODELS_PHYSICS_RIGGING plan calls for, and Bone Physics
  colliders keep it from clipping the body.
- **Tackles and falls:** Ragdoll Kitten + the PyBullet/MuJoCo demos are the
  ragdoll-hit pipeline for football tackles and fighting knockdowns — sim in
  the playground, bake, and carry the motion to the models.
- **Uniforms and cloth:** the cloth/soft-body labs (03, 07) cover jersey,
  skirt, and flesh deformation behavior for the sports kits.
- **DAZ girls plug straight in:** Diffeomorphic imports the project's
  Genesis 8/9 girls with morphs and soft-body data, so the DAZ roster gets
  the same physics treatment as the Blender originals; VRM spring bones are
  the export path if jiggle needs to travel to a game format.
- **One caution from the repo itself:** Wiggle 2's `bake()` has a known
  Blender 4.0 API issue — physics runs live, but baking for game export
  needs a patch first (recorded in `addons/SOURCE.md`).

## The other two playground repos (not pulled — say the word)

- **mhvnsnt/physics-playground-pwa** — "Physics Playground" mobile PWA:
  touch physics demos, drills, and a 3D model viewer (web app, not Blender).
- **mhvnsnt/Physics-sandbox-playground-** — TypeScript physics sandbox:
  "Throw, toss, knock over, stretch, real physics" (browser sandbox game).
(Also nearby: `mhvnsnt/ragdoll-wrestler` — a public physics-playground
variant with touch demos and a model viewer.)
