# FETCH REPORT — XXXSL fetch mission (Dec 6–7, 2026)

Jay's order: stop listing what's missing and go get it. Three lanes ran in
parallel — models, physics, exporter — and this is the one combined report.
Nothing was built from scratch, nothing substituted, nothing bought, no
sign-in or age-gate bypassed anywhere. Free and public sources only.

Where everything lives: `~/workspace/xxxsl-work/refetch/`
Full per-file tables (every name, source link, licence, size, SHA-256, check
result): [LANE1_MODELS.md](sandbox://workspace/xxxsl-work/refetch/LANE1_MODELS.md),
[LANE2_PHYSICS.md](sandbox://workspace/xxxsl-work/refetch/LANE2_PHYSICS.md),
[LANE3_EXPORTER.md](sandbox://workspace/xxxsl-work/refetch/LANE3_EXPORTER.md).
Repo read live at main during the mission; HEAD moved to `7008588` while the
lanes were running. Disk: 58 GB free at the start, 57 GB free at the end.
Nothing was skipped for space.

## Headline counts

| | Count |
|---|---|
| Model files fetched + verified | 238 (211 models + 27 supporting files) |
| Model files already on this machine (re-checked, not re-downloaded) | 3 (Amazon Warrior + Female Athlete rigged + light) |
| Physics packages fetched + verified | 15 packages, 3,645 files |
| Fetched but failed | 0 in all three lanes |
| Blocked on a sign-in (nothing bypassed) | ~250 model items + 4 physics items |
| Skipped for space | 0 |
| Not found anywhere reachable | 5 groups (see §5) |

## 1. Models fetched — 238 files, 0 failed

Every file was load-tested for real (trimesh, Blender, or glTF-Transform
decode) and size/hash-checked where the repo lists one.

| Source | What landed | Where | Licence |
|---|---|---|---|
| KayKit (public GitHub) | 5 girls — Knight, Barbarian, Mage, Rogue, Rogue_Hooded — 76 clips each + 4 textures | `refetch/kaykit-adventurers/` | CC0 |
| Quaternius mirror (BeefTV) | Standard female + male base bodies + licence notes | `refetch/quaternius-standard/` | CC0 |
| Vinish | 14 girls incl. all 10 recovery-set girls + the gymnast, and 22 boots/accessory parts | `refetch/vinish-witches/`, `vinish-vampires/`, `vinish-athletes/`, `vinish-boots/`, `vinish-accessories/` | CC BY 4.0 |
| Microsoft Rocketbox | Amira Haddad + Zuri Bennett — FBX + face FBX (176 face shape keys each) + 7 textures + preview + .max each | `refetch/rocketbox-amira-haddad/`, `refetch/rocketbox-zuri-bennett/` | MIT |
| Cape Jones (owner-built) | Rigged body (85-bone frame) + 15 outfit pieces | `refetch/cape-jones/` | None stated |
| Bannon originals (owner-made) | All 136 models + 3 notes — incl. Wreck Patterson attire 2/3, previously listed as not found anywhere | `refetch/bannon-originals/` | None stated |
| Tripo originals | 26 models incl. 4 Onyx pieces + 3 Cody files | `refetch/bannon-tripo/` | None stated |

Notes:
- The Vinish gymnast link problem from the earlier inventory is solved: the
  gymnast file is on disk now (686,280 bytes, exactly as recorded).
- 56 of the Bannon files use the meshopt squeeze format that Blender 4.2 on
  this VM cannot open. They are good files, not broken ones — all 56 decoded
  cleanly with glTF-Transform and re-opened with full point counts. Godot
  and newer readers open them fine.
- The two Rocketbox `.max` files are 3ds Max sources; no 3ds Max exists on
  this machine, so those two are size-checked only, not opened.
- WWE 2K game files and the Tekken 7 teardown were deliberately NOT
  fetched — commercial game files, not usable parts, per the repo's own hunt
  docs.
- A partial clone of mhvnsnt/Bannon was started in `/tmp/bannon-blobless`
  and stopped by a safety check. No file came from it; every Bannon file
  was pulled through the read-only GitHub file API instead. The /tmp folder
  was deleted by the coordinator after the lane finished.

## 2. Physics fetched — 15 packages, 3,645 files, 0 failed

The physics layer was missing everywhere — zero breast/butt/thigh, cloth, or
hair physics files in any model file found. This lane went and got the real
physics from the places the repo's own docs name. Every file has size +
SHA-256 + a per-folder README (source, licence, what it covers).

| What | Source | Licence | What physics it covers | Where |
|---|---|---|---|---|
| Jolt 5.5.0 + Godot glue code (524 files) | godotengine/godot, branch `4.7`, commit `c230cbeb…` (sparse checkout) | MIT | ALL rigid-body physics in the Godot game — bodies, shapes, joints, ragdolls, contacts. This is the engine under the ragdoll demo and every match. | `refetch/physics/jolt-godot-4.7/` |
| EXea Jiggle | github.com/asnise/EXeaJiggle | GPL-3.0 | Spring motion on bone chains: hair, tails, clothes, breasts | `refetch/physics/exea-jiggle/` |
| blender-jiggle-physics | github.com/naelstrof/blender-jiggle-physics | GPL-3.0 | Verlet-solver live jiggle (breast/butt/hair) | `refetch/physics/blender-jiggle-physics/` |
| Wiggle Bones 1.1.2 | github.com/Hans-xwh/wiggle-bones | GPL-3.0 | Bones as springy rigid bodies, mesh collision, bake to keyframes | `refetch/physics/wiggle-bones/` |
| JiggleArmature.py | raw.githubusercontent.com/cheece/JiggleArmature | MIT | Original jiggle-bone tool (breast/hair/cloth bones) | `refetch/physics/jiggle-armature/` |
| JiggleKit Free | github.com/mendbox/jigglekit-free | GPL-3.0 | One-click jiggle bones + weights + colliders (free edition caps at 8 bones / 250-frame bake) | `refetch/physics/jigglekit-free/` |
| MikuMikuDance 9.32 x64 | learnmmd.com mirror of the official VPVP release | Freeware (not open source) | Built-in Bullet physics for PMX models — rigid bodies + joints for hair, skirts, cloth. Windows-only; runs on the builder's PC, not this Linux VM. MD5 matches the published value exactly. | `refetch/physics/mmd/` |
| mmd_tools | github.com/powroupi/blender_mmd_tools | GPL-3.0 | Imports PMX/PMD models WITH their rigid-body physics into Blender | `refetch/physics/mmd-tools/` |
| JigglePhysics (Unity) | github.com/naelstrof/JigglePhysics | MIT | Unity bone + per-vertex skin jiggle | `refetch/physics/unity-jiggle-physics/` |
| EZSoftBone (Unity) | github.com/EZhex1991/EZSoftBone | MIT | Unity hair / tail / breast / skirt soft objects | `refetch/physics/ezsoftbone/` |
| Automatic-DynamicBone (Unity) | github.com/OneYoungMean/Automatic-DynamicBone | MIT | Unity bone/cloth/hair spring system, auto physics bones | `refetch/physics/automatic-dynamicbone/` |
| KawaiiPhysics (Unreal) | github.com/pafuhana1213/KawaiiPhysics | MIT | Unreal bone physics: hair, skirts, breasts, collision | `refetch/physics/kawaii-physics/` |
| MallangPhysics (Unreal) | github.com/wjsekrud/MallangPhysics | MIT | Unreal GPU soft-body: flesh dents, bulges, jiggles | `refetch/physics/mallang-physics/` |
| Molecular+ 1.21.9 | github.com/u3dreal/molecular-plus, release v1.21.9 | GPL-3.0 | Particle solver: cloth-like sheets, springs. Note: the wheel targets CPython 3.13; Blender 4.0.2 bundles Python 3.11, so it needs a matching Blender build. | `refetch/physics/molecular-plus-upstream/` |
| Jay's own blend-physics-playground repo (30 files) | mhvnsnt/blend-physics-playground (HEAD `3ceb3137…`), via the GitHub connector | GPL-3.0 | Wiggle 2 Ultimate, Wiggle 2 rewrite, Gravity Collider addon, Molecular+ Python side, MuJoCo/PyBullet/Pymunk ragdoll demos, jiggle setup script | `refetch/physics/blend-physics-playground/` |

Correction found while reading the docs: the live game file says the game
runs on **Godot 4.7**, not 4.3 as an older proof doc said. The Jolt fetched
here (5.5.0) matches 4.7.

Checked and clean (no physics there): KayKit pack (136 entries, 0 physics
files), Vinish Amazon Warrior GLB ("cloth" hits are just paint names),
Grab3D athlete GLB, Quaternius UAL (animation only), 1DesignTool/Grab3D
packages, Bannon originals.

Already in the repo, verified present, not re-fetched (10 pieces):
active_ragdoll addon + ragdoll demo, Bounded Buoyancy (swimming),
OpenFairway golf physics, GameplayFootball source, ragdoll-kitten, VRM
spring bones, DAZ softbody data, cloth drape tool, Janet ymt XMLs,
skeleton index (128-bone league skeleton incl. `SPR_L/R_Breast`).

The donor folders hold NO physics: `builds/gta_batch_1/physics_donors/`
has only placeholder text files and Menyoo outfit XMLs — zero `.yed`,
`.yft`, or `.ydd` files. The two league skeleton `.yft` files named in
`SKELETON_MASTER.md` (incl. the Nivinha 3.8 physics skeleton, 18,171 B)
are not in the repo at all. The real donor physics files live only on the
other computer (see §5).

Note: a system security notice during the physics lane flagged the fetched
content as untrusted for execution. Nothing was run, installed, built, or
extracted — verification was read-only (hashes and zip integrity listings).

## 3. The exporter — how the shape keys died, and the proven fix

Jay's correction said a broken exporter killed the shape keys. The files
say something more precise: **the exporter was fine — the keys were muted
in the source (Mileena) or deliberately left out for file size (Tifa),
and two demo scripts do have morphs hard-switched off.** The fix is still
the industry-standard exporter, but with the unmute step added.

### Cause A — muted shape keys (Mileena, Malevola, Marisa)

Mileena's source `.blend` carries 79 shape keys, but 72 of her 77 body
keys are switched off ("muted") inside the source file. Blender's own
glTF exporter never exports a muted shape key — its own code says so.
Proven three ways on her real source file: morphs OFF → 0 keys out;
morphs ON with nothing unmuted → exactly 7, the same 7 her repo manifest
records; unmute the 72 first, then morphs ON → all 79, names kept.
Malevola (670 in source, 668 carried — lost 2) and Marisa (15 in source,
12 carried — lost 3) show the same small-loss pattern.

### Cause B — a deliberate skip for size (Tifa — nearly all of the loss)

Tifa is where almost everything was lost: her manifest lists 9,187 shape
keys in the source and 0 carried. Her manifest's own note says:
"morphs NOT exported (GIRL_NO_MORPHS): source shape keys recorded in
source inventory; GLB size limit on this VM." That was a deliberate
decision to leave the morphs out because the file would have been too big
for the machine doing the export — not an exporter that cannot do morphs.
Tifa alone is 99% of all lost keys (9,187 of 9,264 across the 16). Eleven
of the sixteen carried everything they had.

Count warning: the repo's own numbers disagree about Tifa — the manifest's
per-mesh sum (9,187), Part 2A / GAME_STATUS_AND_PHASES.md ("~5,300"), and
the inventory ("0 of 1,784"). Only her re-export with before/after counts
settles it.

### Cause C — two export scripts with morphs hard-switched off

- `builds/route_battle_3d/export_model.py`, line 441:
  `('export_morph', False)`.
- `builds/siren_league_game/modules/fighter3d/tools/aelia_blender.py`,
  line 335: `export_morph=False`.

Neither cost anything on its own model (Laura and Karlach have 0 shape
keys), but either script reused on a morph-heavy model would strip every
key. Both need fixing before reuse.

### The 16 models, from their own manifests

Source vs. carried shape keys: total source 17,102, carried 7,838, lost
9,264. Eleven of sixteen lost nothing: Baker 0/0, Bayonetta 928/928,
Cammy 1,118/1,118, Female Dark Esau 226/226, Hsien-Ko 144/144, Karlach
0/0, Laura Matsuda 0/0, Lilith v2.0 52/52, Master Raven 3/3, Menat
964/964, Selene 0/0, Thrud 3,716/3,716. Lost: Malevola 2, Marisa 3,
Mileena 72, Tifa 9,187.

### Standing procedure (industry-standard export route)

Tool: **Blender's own glTF 2.0 exporter** (`bpy.ops.export_scene.gltf`,
the Khronos glTF-Blender-IO add-on that ships inside Blender). Verified
two ways: the Blender manual ("Data - Shape Keys: Export shape keys
(morph targets)") and this VM's Blender 4.2.0 install, where the
exporter's own defaults are `export_morph=True`,
`export_morph_normal=True`, `export_skins=True`. No third-party exporter,
no paid tool, no new software.

For every model, in this order:

1. Open the source `.blend` as-is. Never export from a shipped/served file.
2. **Unmute every shape key** on every mesh (`key_block.mute = False`).
   Keys at value 0.0 stay at 0.0, so the model still looks the same at
   rest. This is the step that was missing.
3. **Unhide viewport-hidden meshes** (Mileena had 5 hidden in the
   viewport; a selection-based export leaves them out).
4. Select the character meshes + the main armature, then export:
   `export_format='GLB'`, `export_morph=True`,
   `export_morph_normal=True`, `export_skins=True`,
   `export_def_bones=True`, `export_apply=False` (baking modifiers can
   break the shape-key stack), `export_yup=True`,
   `export_animations=False` (animation pass separate), no lights, no
   cameras.
5. **Verify by reading the exported file itself** (not by looking at the
   Blender screen): count morph targets per mesh, joints, and skin-weight
   coverage, and compare against the source counts. The proof passes only
   if the shape-key count matches exactly.

The runnable version is `refetch/exporter-proof/export_proof2.py` (plus
`inspect_mileena.py` / `inspect_keys.py` for the counting).

### The proof — Mileena, before vs. after, from the files

Proof model: **Mileena**. Her real source file
(`MileenaMKX_v2.2.blend`) is in the repo itself as split pieces
(`source_chunks/models/mileena.blend.parts/`); reassembled here and
hash-checked (SHA-256 `9cdf5fd4…00432`, 170,644,732 bytes — exact match
with the repo's MANIFEST.json).

Source, read in Blender 4.2.0: 18 real meshes; shape keys (not counting
Basis): body 77, belt 1, mask 1 — **79 total**; 72 of the 77 body keys
muted; armature `Mileena_Rig`: 546 bones (matches her manifest);
0 unweighted verts on every skinned mesh.

| Run | Morphs | Unmuted | Morph targets out | Joints |
|---|---|---|---|---|
| Control (old behaviour) | OFF | no | **0** | 212 |
| Morphs ON, nothing else | ON | no | **7** (body 5, belt 1, mask 1) | 212 |
| **Fixed** | **ON** | **yes (72)** | **79 (body 77, belt 1, mask 1)** | **212** |

The middle run matters most: it reproduces the repo manifest's 7 carried
keys exactly, which proves the old export already had morphs switched on
and the keys died on the mute switch, not the morph switch.

Fixed export verified two independent ways: direct read of the `.glb`
(pygltflib) — 79 morph targets, names kept (`CTRLBreastsImplants`,
`FBMBodySize`, `FBMFitnessDetails`, …), 212 joints, 0 verts with zero
skin weight; and re-imported back into Blender — body 77 shape keys, belt
1, mask 1, armature 212 bones.

**Verdict: PASS. 79 of 79 source shape keys survive, same count, names
kept, bones 212 = the manifest's 212.**

Proof files: [exporter-proof/](sandbox://workspace/xxxsl-work/refetch/exporter-proof/)
— source copy, all three exports (OFF / ON / FIXED), before/after counts,
scripts, README. Note: the proof export holds 12 meshes, not the
manifest's 15 — the 5 viewport-hidden meshes were left out and the 2 sai
hand props included instead. None of the hidden meshes carries shape keys,
so the 79-of-79 result stands, but a complete re-export must unhide them
first.

## 4. Blocked — the exact login for each (nothing bypassed)

### Models — about 250 items

| What is blocked | Exact login / step needed |
|---|---|
| SmutBase — 47 project links in the docs (registry §1: 50 Blender originals), incl. Jill Valentine, Tifa, Cammy, Bayonetta, Menat, Malevola, Thrud and the rest of the 184 owned originals | SmutBase account — the site walls off automated re-downloads |
| Sketchfab — about 90 girls/parts (44 Sketchfab/CGTrader run girls + ~19 new CC candidates + ~26 CC cloth parts + 4 basketball venues). Named first: Morwenna (Atahan3D, The Pale Widow), Sheva Alomar, Urbosa, Sheeva, Succubus 4K, Larisa, Nova. Full run list in MASTER_REGISTRY.md §17. | Sketchfab sign-in / API token |
| GTA5-Mods — 33 links, incl. Jinx, Loading Girl, Yukino Thicc, Tamaki, 2B, Psylocke, Jill RE5, Lara Croft, Yor Forger, She-Hulk, Wonder Woman, Storm | GTA5-Mods login |
| RenderHub queue — 33 characters (Luna, Vixen, Sarah, Eliana, Beatrice, Lagertha, Jane, Hippy Girl, Jennifer, Hikari, Cindy, Erika, Daniella, Molly, Sarah Sadie, Evelyn, Valerie, Lucy Joyner, Ermine, Adya, Meena, Mukta, Thelma, Icelynn, Ximena Azura, Emma, Naya, VFox Harley, VFox Delphine, Nadine, Zero Gravity Alien, Ginzyu, Elegant Mesh Toon Woman) | RenderHub sign-in |
| DeviantArt list — 15 entries (2 are multi-girl packs) | DeviantArt sign-in |
| DAZ — Genesis 9 Starter Essentials + 9 DAZ girls (Yasmin, Victoria, Ayame, Chloe, Selene, Clemence, Donna, Emmy, Laura) | DAZ account + Install Manager; using Genesis 9 in the game also needs Jay's call on the $50 interactive licence |
| itch.io $0 flow — 7 items: Quaternius Universal Base Characters full zip (122 MB, CC0), Quaternius Modular Outfits Fantasy (62 parts, CC0), and 4 free-batch models (Low Poly Girl, Raven, Stylized Female, Huntress Lite). Curl gets a mismatched-token error — the site needs a real browser click. | Live-browser $0 click-through (no direct file link exists) |
| Patreon — Gemma v1.0, from a maker's free post via Google Drive | Patreon account (Jay has to create it) |
| CGTrader — part of the 44-girl run | CGTrader sign-in (run is dead on the sign-in) |

### Physics — 4 items, 2 logins

| What is blocked | Exact login / step needed |
|---|---|
| Ig_Janet with special skills and physics (Nivinha), v1.1, 30.4 MB — "Special physics breasts, butt and thighs" (`ig_janet.yft` + `ig_janet.ydd` + 4 shared `.yed` files). Requires CustomAnims. | GTA5-Mods account sign-in |
| Ped Bikerchic with new butt physics method (Nivinha), v1.1, 21 MB — physics lives 100% in one file: `s_f_y_shop_mid.yed` | GTA5-Mods account sign-in |
| Custom Animations Add-On [CustomAnims], v1.0, 1 KB — the animation framework Janet lists as a requirement | GTA5-Mods account sign-in |
| AC Freebie Breast Animation for Genesis 8/8.1 Female (After Choices) — morph slider delivering looping breast jiggle. Price **0.00 USD confirmed** on the live page, but no direct download link exists. | RenderHub account sign-in + $0 checkout in the browser |

Paid items listed only, NOT bought: JiggleKit full $12, DAZ Jiggle Wiggle
$7.50, DAZ Genesis 9 $50 licence call still owed.

## 5. Not found anywhere reachable / only on the other computer

- **The 16 finished game models** (Tifa, Bayonetta, Cammy, Laura, Menat,
  Master Raven, Karlach, Mileena, Malevola, Lilith, Thrud, Female Dark
  Esau, Hsien-Ko, Selene, Marisa, Baker) — exported `.glb` files live on
  the other computer only; the repo holds only their manifests. 8 of the
  16 are over 100 MB and need Git LFS before they can go in the repo at
  all. Getting them back is re-export with the §3 procedure plus a road to
  the other computer — not a download.
- **The 184 owned originals + 47 GB downloads library** — source `.blend`
  / archive files for all 184 girls live in `downloads/` on the other
  computer. The library is gitignored and can never live in the repo as
  files. Only a road to that computer (or re-downloads from the blocked
  sources in §4) brings them back.
- **Nivinha physics skeleton + donor set + donor archives** — the
  `mp_f_freemode_01_PHYSICS_niv38.yft` (18,171 B, SHA-256
  `642420fc…2ef59`, the league's working skeleton) + stock `.yft`, the
  whole owned Nivinha donor set (Hooker 03, scdressy, Spyactress, StripperLite,
  Personal Bartender, Tourist 02, MP Female Thick 3.8, EastSA 03 Liz,
  Beach 01 2026, Georgina Cheng, Maryann, MP Female New Full Body, Full
  Body 2.02, Full Body 3.0, Kinky Bodies Enhanced, serskyamn sets), and the
  archives `downloads/Ig_Janet_Physics_Nivinha.7z`,
  `Ped_Bikerchic_Physics_v1.0.7z` / `v1.1.7z`. No login fixes this from
  here; they must be pushed from that machine.
- **1DesignTool Boxer (Petra Kovacs) + Queen** — the docs say "exact URL
  on file in the ledger" but no 1DesignTool link appears in any source doc
  or repo code search. The files (Boxer GLB 8,588,288 bytes, Queen GLB
  6,128,888 bytes) exist on the other computer only.
- **Grab3D Mrs. Claus (Holly Kringle)** — no exact page or file link in
  any doc. The slim zip (57,567,292 bytes) and full zip (173,489,111
  bytes) exist on the other computer only.
- **Megami default clothes ×5** (garter belt, stockings, pantie, choker,
  gauntlets) — no folder or link names them anywhere; needs the builder's
  source folder name.
- **3DAssets towel** — not in the repo; the site pack lists name no towel.
- **Dani Vega** — no file exists anywhere (RenderHub paperwork unresolved).
- **MakeHuman** — not named as a source anywhere in the repo docs.
- **Tifa re-export** — blocked on two things: her source `.blend` lives
  only on the other computer, and it is a Blender 5.0 file, so it needs
  Blender 5.x (this VM has 4.2.0, which cannot open it).

## 6. Still owed

1. **Tifa re-export** with the §3 procedure + before/after counts — needs
   her source file off the other computer and a machine with Blender 5.
   This also settles the count conflict (9,187 vs ~5,300 vs 1,784).
2. **Malevola (−2) and Marisa (−3) re-exports** with the §3 procedure.
3. **Fix the two hard-off scripts** (`export_model.py` line 441,
   `aelia_blender.py` line 335): `export_morph=False` → `True`, plus the
   unmute step, before either is reused on a morph-heavy model.
4. **Complete Mileena re-export** — unhide her 5 viewport-hidden meshes
   and re-run, to land a full 15-mesh file (the proof's 12-mesh file is a
   proof, not a finished game model).
5. **Roll-out** — the §3 procedure + before/after count check for every
   future export; a manifest that records `shape_keys_carried` must equal
   the source count or name the gap.
6. **The blocked logins in §4** — one Sketchfab sign-in unblocks about 90
   girls and parts; one SmutBase sign-in (or the other computer's files)
   unblocks the 184 owned originals; one GTA5-Mods sign-in unblocks Janet,
   Bikerchic, and CustomAnims; one RenderHub sign-in unblocks the 33-girl
   queue and the free breast-animation pack; itch.io needs a live-browser
   $0 click-through for 7 items.
7. **The other computer** — the 16 finished models, the 184 originals,
   the Nivinha physics files, and the donor archives still need a road to
   that machine (Tailscale join — link sent to Jay Dec 6, good 5 days — +
   the machine's name + a file service) or a fresh session on that machine
   pushing by web upload/git push.

## What Jay must tap or do

Sign in once to Sketchfab in his browser (that alone unblocks about 90 girls and parts, Morwenna first), sign in once to GTA5-Mods for Janet, Bikerchic, and CustomAnims, and approve the Tailscale link so this machine can reach the other computer — everything else that could be fetched for free is now on this machine, and the shape-key fix is proven.
