# LANE 2 — PHYSICS FILES (fetch mission, Dec 6, 2026, evening)

Plain-language report. No building, no substitutes, nothing bought, no
sign-in bypassed. Free and public sources only.

## What this lane did, in one paragraph

The physics layer was missing everywhere — zero breast/butt/thigh, cloth or
hair physics files in any model file found. This lane went and got the real
physics from the places the repo's own docs name. The big win: the exact
physics engine the league's game runs on (Jolt 5.5.0, the version inside
Godot 4.7), plus every free jiggle-bone tool the repo's physics hunt lists
for Blender, the MMD physics program and its Blender bridge, the free
Unity/Unreal jiggle systems the hunt lists as reference, the particle
solver Molecular+, and all the physics files from Jay's own
blend-physics-playground repo. What could NOT be got: the two GTA girl
physics packs (Janet and BikerChic) and the animation add-on they need —
those sit behind a GTA5-Mods sign-in — plus one free DAZ breast-motion
pack behind a RenderHub sign-in, and the physics files that only exist on
the other computer. Every blocked item names its exact gate below.

Disk: 58 GB free at the start, 58 GB free at the end. About 265 MB fetched
in total. Nothing was skipped for space.

## A correction found while reading the docs

The repo's live game file (`builds/siren_league_game/project.godot`) says
the game runs on **Godot 4.7**, not 4.3 (an older proof doc said 4.3). The
Jolt engine fetched here matches 4.7 — version 5.5.0, read from the source
itself.

## 1. FETCHED + VERIFIED — 15 packages, 3,645 files

Every file below was checked: size, SHA-256 hash, and opened/inspected to
confirm it is what it claims to be. All live under
`~/workspace/xxxsl-work/refetch/physics/<folder>/`, each with its own
README (source URL as named in the repo doc, licence, what physics it
covers).

### 1a. The engine the league runs on — Jolt (Godot 4.7)

| File | Source | Licence | What physics it covers | Size | SHA-256 (key file) | Check |
|---|---|---|---|---|---|---|
| `jolt-godot-4.7/` — Jolt 5.5.0 source + Godot's Jolt glue code, 524 files | github.com/godotengine/godot, branch `4.7`, commit `c230cbeb…` (sparse checkout of `thirdparty/jolt_physics` + `modules/jolt_physics` only) | MIT | ALL rigid-body physics in the Godot game — bodies, shapes, joints, ragdolls, contacts. This is the engine under the ragdoll demo and every match. | 4.7 MB source + 908 KB glue code | `Core.h`: `ac12ce5d…f75dfd7ae6` (full hash in the folder README) | VERIFIED — version 5.5.0 read from `Core.h` (`JPH_VERSION_MAJOR 5, MINOR 5, PATCH 0`); 6 Godot backport patches present; LICENCE present |

### 1b. Blender jiggle tools — breast / butt / hair / cloth motion in Blender

| File | Source | Licence | What physics it covers | Size | SHA-256 | Check |
|---|---|---|---|---|---|---|
| `exea-jiggle/EXeaJiggle-main.zip` (21 files in zip) | github.com/asnise/EXeaJiggle, branch `main` — also listed at extensions.blender.org/add-ons/exea-jiggle/ | GPL-3.0 | Spring motion on bone chains: hair, tails, clothes, breasts. Stiffness/Damping/Gravity per layer, bakes to keyframes. Blender 4.2+/5.x. | 10,442,102 B | `c87d9536…32e1b3f` | VERIFIED — zip opens clean |
| `blender-jiggle-physics/blender-jiggle-physics-main.zip` (15 files) | github.com/naelstrof/blender-jiggle-physics, branch `main` | GPL-3.0 | Wiggle 2 fork with a Verlet solver; live jiggle in the viewport (breast/butt/hair). | 39,002 B | `d50a9cfc…0d8caaa3d` | VERIFIED — zip opens clean |
| `wiggle-bones/wiggle-bones-main.zip` (32 files) | github.com/Hans-xwh/wiggle-bones, branch `main` — listing page extensions.blender.org/add-ons/wiggle-bones/ (v1.1.2, Sept 7, 2026, read live) | GPL-3.0 | Bones as springy rigid bodies in real time; mesh collision (friction, bounce, stickiness); bake to keyframes. Blender 5.x refactor of Wiggle 2. | 5,797,343 B | `75789f31…07cac3167` | VERIFIED — zip opens clean; `physics_engine.py`, `wiggle_core.py`, `blender_manifest.toml` present inside |
| `jiggle-armature/JiggleArmature.py` (1 file) | raw.githubusercontent.com/cheece/JiggleArmature/master/JiggleArmature.py | MIT | The original jiggle-bone tool for Blender (breast/hair/cloth bones). Reference implementation. | 29,797 B | `f9c2ff0c…63df111d` | VERIFIED — file whole; opens with the 2019 Simón Flores copyright header |
| `jigglekit-free/jigglekit-free-main.zip` (42 files) | github.com/mendbox/jigglekit-free, branch `main` — maker page mendboxstudio.com/addons | GPL-3.0 | One-click jiggle bones + weights + colliders for hair, tails, ears, chest, belly, hips, cloth flaps. Free edition caps at 8 bones / 250-frame bake. | 12,386,918 B | `31f1d2b9…78f5b` | VERIFIED — zip opens clean |

### 1c. MMD — the freeware program + its Blender bridge

| File | Source | Licence | What physics it covers | Size | SHA-256 | Check |
|---|---|---|---|---|---|---|
| `mmd/MikuMikuDanceE_v932x64.zip` (88 files) | learnmmd.com mirror of the official VPVP release (official home: sites.google.com/view/vpvp/) — MMD 9.32, Dec 10, 2019 | Freeware (not open source) | Built-in Bullet physics for PMX models — rigid bodies + joints for hair, skirts, cloth, soft parts, in real time. Any PMX girl brings her physics with her. | 6,799,642 B | `92c043f3…78e1324a` | VERIFIED — MD5 `dbc41b5d2edbc15cc48c55260157cd8d` matches the MD5 published for this exact file; zip opens clean. Windows-only program — runs on the builder's PC, not this Linux VM. |
| `mmd-tools/blender_mmd_tools-dev_test.zip` (90 files) | github.com/powroupi/blender_mmd_tools, branch `dev_test` (the repo's default branch) | GPL-3.0 | Imports PMX/PMD models WITH their rigid-body physics and joints into Blender as a rigid-body rig — the bridge into the league's Blender pipeline. | 220,827 B | `c1206b7f…0140f` | VERIFIED — zip opens clean |

### 1d. Unity + Unreal reference systems (free, open source)

These are not the league's engine (the league runs Godot/Blender), but the
repo's hunt lists them as the free reference systems for how jiggle should
feel. Fetched whole, as named.

| File | Source | Licence | What physics it covers | Size | SHA-256 | Check |
|---|---|---|---|---|---|---|
| `unity-jiggle-physics/JigglePhysics-main.zip` (560 files) | github.com/naelstrof/JigglePhysics, branch `main` | MIT | Unity bone + per-vertex skin jiggle (the best-known free Dynamic Bone alternative). | 38,884,917 B | `3157e803…a44899` | VERIFIED — zip opens clean |
| `ezsoftbone/EZSoftBone-master.zip` (118 files) | github.com/EZhex1991/EZSoftBone, branch `master` | MIT | Unity kinetic simulator: hair / tail / breast / skirt soft objects. | 7,520,317 B | `f8d0a6ad…c0172359` | VERIFIED — zip opens clean |
| `automatic-dynamicbone/Automatic-DynamicBone-master.zip` (951 files) | github.com/OneYoungMean/Automatic-DynamicBone, branch `master` | MIT | Unity bone/cloth/hair spring system with auto-generated physics bones and colliders. Big zip because it ships demo scenes/media. | 99,048,161 B | `499b4bef…bdfbd45` | VERIFIED — zip opens clean |
| `kawaii-physics/KawaiiPhysics-master.zip` (697 files) | github.com/pafuhana1213/KawaiiPhysics, branch `master` | MIT | Unreal bone physics: hair, skirts and breasts sway, sphere/capsule/plane collision. UE 4.27–5.8. | 37,864,043 B | `140e3970…f7119c` | VERIFIED — zip opens clean |
| `mallang-physics/MallangPhysics-main.zip` (464 files) | github.com/wjsekrud/MallangPhysics, branch `main` | MIT | Unreal GPU soft-body: hands/objects dent, bulge and drag flesh; flesh jiggles. UE 5.6–5.8. Most advanced free soft-body reference in this lane. | 47,863,201 B | `96226f41…bdc5ca8a7` | VERIFIED — zip opens clean |

### 1e. Molecular+ particle solver (Blender cloth-like sheets + springs)

| File | Source | Licence | What physics it covers | Size | SHA-256 | Check |
|---|---|---|---|---|---|---|
| `molecular-plus-upstream/molecular-plus_1.21.9_313_linux.zip` (12 files) | github.com/u3dreal/molecular-plus, release v1.21.9 (2026-04-05) | GPL-3.0 | Particle solver: self-colliding particles, cloth-like sheets, granular material, links/springs between particles. | 298,467 B | `6e480925…428716` | VERIFIED — size matches the release page's asset size exactly; zip opens clean; compiled solver wheel inside. Note: the wheel targets CPython 3.13; Blender 4.0.2 bundles Python 3.11, so it needs a matching Blender build (per Jay's own repo note). |

### 1f. Jay's own physics repo — pulled, not re-downloaded

| Files | Source | Licence | What physics it covers | Size | Check |
|---|---|---|---|---|---|
| `blend-physics-playground/` — 30 files | Jay's own private repo `mhvnsnt/blend-physics-playground` (HEAD `3ceb3137…` at fetch time), pulled through the GitHub connector | GPL-3.0 | Blender jiggle bones (`wiggle_2_ultimate.py`, 66,180 B; `wiggle2-rewrite/wiggle_2.py`, 65,681 B), Gravity Collider bone-physics addon (`tools/bone-physics/`, keeps jiggling bones from clipping the body), Molecular+ Python side (11 files), ragdoll demos for MuJoCo / PyBullet / Pymunk (`tools/physics-engines/`), `scripts/setup_jiggle_bones.py` (auto jiggle setup). Upstreams recorded in the folder README: n30z3n/blender-wiggle-bones-v3 v3.2.0, Labhatorian/blender-wiggle-2, MiniEval/Bone-Physics, u3dreal/molecular-plus v1.21.9. | ~400 KB text | VERIFIED — every file fetched through the connector; size matches the repo listing per file; SHA-256 per file in the folder README / lane manifest. The compiled Molecular wheel (278,660 B in that repo) was NOT pulled through the text tool; the same wheel is verified inside the upstream release zip in §1e. |

## 2. CHECKED — looked for physics, none there

- **KayKit Character Pack** (`KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0`,
  GitHub, CC0): full file tree read — 136 entries, **0 files** matching
  physics/spring/cloth/soft-body/jiggle. Models + animations only.
- **Vinish Amazon Warrior GLB** (on this VM, `free-bases/amazon-warrior.glb`):
  JSON chunk read — no physics, no extensions, no extras. The word "cloth"
  appears only as paint names (`Cloth_Ochre`, `Cloth_Teal`…), not physics.
- **Grab3D Female Athlete GLB** (on this VM): JSON chunk read — no physics
  keywords at all.
- **Quaternius Universal Animation Library**: animation clips only, no
  physics. Already in the repo as `source_chunks/asset_packs/` parts.
- **1DesignTool Queen / Boxer, Grab3D packages**: single GLB downloads, no
  physics companion named in any repo doc.
- **Bannon originals** (`mhvnsnt/Bannon`): whole-body GLBs; no physics
  companion named in any doc.

## 3. ALREADY IN THE XXXSL REPO — verified present, not re-fetched

Checked against the Dec 6 repo tree (4,038 files). These physics pieces are
already in the repo, so this lane did not fetch them again:

- `builds/siren_league_game/addons/active_ragdoll/` — the active-ragdoll
  addon (main file 82,330 B) + `modules/ragdoll_demo/` (demo, probes,
  README). The ragdoll demo the status doc calls proven.
- `builds/siren_league_game/addons/bounded_buoyancy/` — water/buoyancy
  physics addon + demos (vendored; swimming physics).
- `builds/siren_league_game/addons/openfairway/physics/` — golf ball
  physics (C# files: BallPhysics, Aerodynamics, BounceCalculator…).
- `builds/gameplayfootball/` — open-source soccer game source
  (BazkieBumpercar, Unlicense) — built and a match plays, per its own
  BUILD_AND_RUN.md.
- `physics-playground/blend-physics-playground/addons/ragdoll-kitten/` —
  Blender ragdoll addon (source: github.com/jelkotron/ragdoll_kitten,
  GPL-3.0, per its own SOURCE.md).
- `physics-playground/blend-physics-playground/addons/vrm-addon/…/spring_bone1/`
  — VRM spring bones (hair/breast jiggle).
- `physics-playground/blend-physics-playground/addons/daz-importer/data/softbody/`
  — DAZ soft-body data (Genesis 3/8/9, MHX, Rigify2).
- `builds/siren_league_game/modules/fighter3d/tools/cloth_drape.gd` —
  cloth drape tool.
- `builds/codewalker_inventory/ymt_xml/` — CodeWalker XML exports of the
  Nivinha donor peds' info cards, including Janet's (12,776 B, read and
  inspected: clothing-variation data with per-part expression-set slots —
  the record of the setup, NOT the physics values themselves).
- `builds/league_skeleton/` — `SKELETON_MASTER.md` + `bone_names.json`
  (the 128-bone league skeleton, incl. the two breast bones
  `SPR_L/R_Breast` the physics drives).

### The donor folders — what is actually in them (important)

`builds/gta_batch_1/physics_donors/` in the repo was walked folder by
folder. It holds **only** placeholder text files and Menyoo outfit XMLs
(`BikeChic.xml`, `Janet.xml` — spawn/outfit lists, not physics). There are
**zero** `.yed`, `.yft` or `.ydd` physics files in it, and the two league
skeleton `.yft` files named in `SKELETON_MASTER.md`
(`mp_f_freemode_01_STOCK.yft`, 15,668 B;
`mp_f_freemode_01_PHYSICS_niv38.yft`, 18,171 B, SHA-256
`642420fcab0a7f653567a137d8c605005be5788d7f868b81a18d56a528a2ef59`)
are **not in the repo at all**. The real donor physics files live only on
the other computer — see §4c.

## 4. BLOCKED — with the exact gate for each

### 4a. Blocked on a GTA5-Mods account sign-in (one login covers all three)

The download buttons on these pages need a signed-in GTA5-Mods account.
The listing pages were read live to confirm they are free and current; the
files were NOT downloaded (no bypass attempted).

| Item | Page (verified live Dec 6, 2026) | What it is | Size / version |
|---|---|---|---|
| Ig_Janet with special skills and physics (Nivinha) | gta5-mods.com/player/my-ig-janet-with-special-skills-and-physics | "Special physics breasts, butt and thighs" — whole new donor girl (`ig_janet.yft` 18,800 B + `ig_janet.ydd` 10,053,614 B + 4 shared `.yed` files). Requires CustomAnims. | v1.1, 30.4 MB, 7,696 downloads, updated Oct 16, 2024 |
| Ped Bikerchic with new butt physics method (Nivinha) | gta5-mods.com/player/ped-bikerchic-with-new-butt-physics-method | "Special physics in the butt" — v1.1 adds 3 phases and jiggle. Physics lives 100% in one file: `s_f_y_shop_mid.yed` (Low 9,480 / Med 9,478 / Hard 9,451 B). | v1.1, 21 MB, 6,308 downloads, updated Nov 11, 2023 |
| Custom Animations Add-On [CustomAnims] | gta5-mods.com/misc/custom-animations-add-on-customanims | The animation framework Janet lists as a requirement (empty container that custom `.ycd` clips drop into). | v1.0, 1 KB, 71,645 downloads, May 2022 |

### 4b. Blocked on a RenderHub account sign-in + $0 checkout

| Item | Page (verified live Dec 6, 2026) | What it is | Gate |
|---|---|---|---|
| AC Freebie Breast Animation for Genesis 8/8.1 Female (After Choices) | renderhub.com/after-choices/ac-freebie-breast-animation-for-genesis-8-8-1-female | Morph slider that delivers looping breast jiggle for DAZ Genesis 8/8.1 Female. | Price **0.00 USD** confirmed on the live page — but the download needs a signed-in RenderHub account and a $0 checkout in the browser. No direct download link exists on the page; none was guessed. |

### 4c. Only on the other computer — no login can fix this from here

These physics files exist, but only in `downloads/` on the builder's
machine. This VM cannot reach that machine (no network name or address for
it exists in any repo file). They need to be pushed from that computer.

- Nivinha 3.8 physics skeleton: `mp_f_freemode_01_PHYSICS_niv38.yft`
  (18,171 B, SHA-256 `642420fc…2ef59` — the league's working skeleton,
  breast/butt/thigh physics) + stock `mp_f_freemode_01_STOCK.yft`
  (15,668 B, SHA-256 `4099f901…cbc9e9`). Source pack on that machine:
  `downloads/MP-Female-Breast-Physics-Butt-Thighs_NivBody_3.8.zip`.
- The whole owned Nivinha donor set (per `PHYSICS_HUNT.md` + `PACK_README.md`):
  Hooker 03, scdressy, Spyactress (Special Jiggle Xmas), StripperLite,
  Personal Bartender, Tourist 02, MP Female Thick 3.8, EastSA 03 Liz,
  Beach 01 2026, Georgina Cheng, Maryann, MP Female New Full Body, Full
  Body 2.02, Full Body 3.0, Kinky Bodies Enhanced, serskyamn sets.
- The donor archives themselves: `downloads/Ig_Janet_Physics_Nivinha.7z`
  and `downloads/Ped_Bikerchic_Physics_v1.0.7z` /
  `Ped_Bikerchic_Physics_v1.1.7z` (their full file lists are in the repo at
  `builds/gta_batch_1/listings/`; the archives are not).

### 4d. Paid items — listed only, NOT bought (per the rules)

- JiggleKit full version, $12 (free edition fetched instead — §1b).
- Jiggle Wiggle: A Tool for DAZ (BloodyBooger, RenderHub), $7.50.
- DAZ Genesis 9 base figure: $50 Interactive Licence call still owed
  (the figure itself is a $0 product, but using it in the game needs the
  licence decision).

## 5. COUNTS

- **Fetched + verified: 15 packages, 3,645 files** (Jolt 524 files; 13 zips
  holding 3,091 files; 1 single .py; 30 files from Jay's own repo).
  Full SHA-256 list: see the tables above and each folder's README.
- **Failed: 0.** Every download attempted completed and passed its check.
  (One route note: the Blender Extensions download API would not serve the
  Wiggle Bones file to a script, so it was fetched from the maker's own
  GitHub repo instead — same source, same licence, verified.)
- **Blocked on a login: 4 items, 2 logins** — GTA5-Mods account (Janet,
  Bikerchic, CustomAnims) and RenderHub account (AC Freebie breast
  animation, $0.00).
- **Blocked on the other computer only: the Nivinha physics skeleton +
  the whole owned donor set + the donor archives** (see §4c).
- **Checked, no physics there: 5 sources** (KayKit pack, Vinish GLB,
  Grab3D GLB, Quaternius UAL, 1DesignTool/Grab3D packages).
- **Already in the repo, verified present: 10 physics pieces** (§3).

## 6. What Jay must tap or do

**Sign in once to GTA5-Mods in his browser and download Janet, Bikerchic
and CustomAnims — or have the other computer's copies of those same files
pushed — and sign in once to RenderHub for the free breast-animation pack;
everything else in this lane is already fetched and verified.**
