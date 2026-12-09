# BATTLE FIX REPORT — Sk1p Lucia (disc / animation / blend parity)

Date: 2026-12-07 (evening). Project: `siren_league_game/` (Godot 4.7.2).
Subject: Sk1p Lucia, source blend
`defect-study/texture-rerun/work/lucia-sk1p/lucia-sk1p.blend`.
Final GLB: `exports/lucia_sk1p.glb` = `siren_league_game/models/lucia_sk1p.glb`,
sha256 `c9fea00416a845b1c45c8338bce89555bb70f7dae7e317b79b25ba8f3c2a69e5`
(62,338,604 B). Working dir: `defect-study/battle-fix/`.

All three reported defects are fixed. The animation defect took four
root causes, stacked; each is documented below with its evidence.

---

## 1. DISC → glowing ring outline

`league/team_battle/team_battle.gd`:

- `_make_body` now builds **both** indicators per slot: the stand-in's
  solid disc (CylinderMesh r=0.55) and a thin ring (TorusMesh inner
  0.50 / outer 0.62, unshaded team-accent material, y=0.06, hidden by
  default).
- `_assign_body`: when a real model loads, disc + name label are
  hidden and the ring is shown; when the slot is a stand-in (model
  load fails), disc + label show and the ring hides. Both indicators
  are recoloured to the fielding team every rep.

Proof:
- Controlled shot in the battle scene itself
  (`tests/battle_fix_ringview.gd`, screenshot
  `screenshots/ring_view.png`): Lucia stands in a **gold ring
  outline** (hollow, field visible inside, no label); the stand-in
  slot next to her keeps its **solid disc + label**.
- Runtime state probe (`tests/battle_fix_ringprobe2.gd`) during a live
  demo: `has_model=true → disc_vis=false, ring_vis=true,
  label_vis=false`; stand-in pair: `disc_vis=true, ring_vis=false,
  label_vis=true`.
- One early demo-capture frame appeared to show a filled disc under a
  jogging model; steady-state state dumps and the controlled shot
  show the correct behaviour (that frame caught a rep transition —
  the previous rep's model is freed with `queue_free`, which renders
  until frame end, while the next rep's stand-in indicators are
  already set).

## 2. ANIMATION — runtime retarget deleted, clips baked into the GLB

### What was removed
The runtime bone-map retarget in `team_battle.gd` (UAL1 library
preload, `LUCIA_BONE_MAP`, `_build_lucia_library`, with the hip track
deliberately unmapped) is **deleted**. `team_battle` now finds the
GLB's own imported AnimationPlayer (`_wire_lucia_anim`), sets loop
mode on Idle/Walk/Jog_Fwd/Run, and plays the baked clips by name.
The verdict sequence now plays `Hit_Chest`, then the baked `Fall`
(bodies with a baked Fall skip the legacy scene-level tip-over).

### The bake (`battle-fix/bake_lucia_anims.py`, Blender 5.0.1)
Clips baked from UAL1_Standard.glb onto her 329-bone MHX rig:
Idle_Loop→**Idle** (61 f), Walk_Loop→**Walk** (33 f),
Jog_Fwd_Loop→**Jog_Fwd** (23 f), Hit_Chest→**Hit_Chest** (9 f),
Sprint_Loop→**Run** (17 f), Death01→**Fall** (58 f; UAL1 has no clip
named "Fall"). Hip translation: vertical only, scaled by leg-length
ratio 1.066, horizontal zeroed (in-place locomotion).

### Four root causes found and fixed
1. **Action name collision.** The baked action "Hit_Chest" clashed
   with the source action of the same name; name-based cleanup kept
   the source and deleted the bake (clip exported static, 2
   channels). Cleanup now tracks baked actions by object identity.
2. **Driven constraint mutes.** DEF-chest-1 carries a STRETCH_TO
   whose `mute` flag is *driven* (`not(x)` from rig properties;
   214 drivers on the rig). Python-set mutes were silently overridden
   at evaluation; the live volume-preserving stretch sheared the
   evaluated pose (column scales 0.479/4.356/0.479) and the exporter
   baked the shear in as scale channels (up to 4.386), exploding the
   head/hair subtree in-engine. Fix: **all 416 constraints removed**
   in the disposable bake copy (GLBs carry no constraints).
3. **Connected bones.** 22 bones with `use_connect=True` (toes,
   forearms + bend/twist/FK/IK helpers, thigh twist, foot/toe rev)
   have their pose location silently ignored by Blender (head pinned
   to the parent's tail) — toe.R's evaluated global was off by
   0.3445 m. Fix: disconnect all bones via EDIT mode in the bake copy
   (rest matrices unchanged; only pose-location semantics change).
4. **Full-matrix world delta tears distal bones off the chain**
   (found in run 15; the decisive one). Run 14's transfer,
   `desired = tgt_rest · (src_rest⁻¹ · src_pose)` per bone
   independently, passes Blender self-verification yet is wrong: the
   delta's translation encodes the *source* bone head's whole
   trajectory in source-rest axes (toe |T| = 0.87, hand 0.82, finger
   1.00 at a jog frame), so applying it to the target's rest global
   displaces the head from its own parent chain — toes landed
   0.85 m from their feet and forearms planked across the body in
   every engine, while Blender (comparing against the same wrong
   desired) reported 1e-05 agreement. The glTF exporter and ACTIONS /
   NLA export modes were both exonerated (channel values match
   Blender's evaluated locals exactly). **Fix: rotation-only
   world-frame delta transfer** — each mapped bone's global rotation
   is `q_src_pose · q_src_rest⁻¹ · q_tgt_rest`; translations come
   from composing the target hierarchy itself, so every head stays
   attached to its parent. This is the pilot's rotation-delta method
   with chain composition.

### Verification (final build)
- Blender evaluated-pose check per clip: max error ~1.1e-05 against
  the solved poses.
- Pure-glTF composition check (`gltf_compose_check.py`, no engine):
  Jog_Fwd@0.33 toe.R y=0.408 next to foot.R y=0.422 (was −0.411,
  0.85 m below its foot); Fall@0.62 hip y=0.141 (collapsed).
- Godot bone-rigidity probe (`tests/battle_fix_probe3.gd`):
  **0 non-rigid bones** at rest, Idle, Jog_Fwd, Fall (was 122 in
  Fall on the corrupt build).
- In-engine height table (Godot capture driver, bone origins, m):

  | sample | hip | foot.L/R | toe.L/R | read |
  |---|---|---|---|---|
  | Idle@0 | 1.010 | 0.099 / 0.109 | 0.045 / 0.056 | both feet planted |
  | Walk@0.30 | 1.052 | 0.103 / 0.305 | 0.031 / 0.178 | left planted, right swinging |
  | Walk@0.80 | 1.052 | 0.311 / 0.105 | 0.183 / 0.033 | opposite phase |
  | Jog@0.08 | 0.851 | 0.111 / 0.363 | 0.027 / 0.256 | push-off |
  | Jog@0.33 | 1.079 | 0.429 / 0.418 | 0.308 / 0.407 | flight phase |
  | Jog@0.58 | 0.853 | 0.338 / 0.113 | 0.231 / 0.034 | landing |
  | Run@0.40 | 1.055 | 0.513 / 0.300 | 0.402 / 0.286 | sprint flight |
  | Hit_Chest@0.45 | 0.997 | 0.093 / 0.106 | 0.040 / 0.053 | planted, reacting |
  | Fall@0.30 | 0.718 | 0.107 / 0.139 | 0.067 / 0.053 | going down |
  | Fall@0.62 | 0.141 | 0.090 / 0.171 | 0.159 / 0.245 | on the floor |
  | Fall@0.95 | 0.141 | 0.065 / 0.028 | 0.133 / 0.096 | settled |

- Screenshots (`screenshots/battle_fix/`): `walk_1..4`, `jog_1..4`,
  `run_1`, `hit_1`, `fall_1..3` — posture and ground contact are
  correct, no sliding aids needed (in-place clips), no inversion, no
  limb errors. One residual cosmetic: a slight skin pinch at the
  knee at deep flexion (walk_2, jog_2) — MHX twist-helper bones
  (thigh.twist / shin twist family) follow their parents rigidly in
  the GLB; in the source rig they are constraint-driven, and glTF
  has no constraint channel. Named as a **format limit**, visible
  only as a small crease at strong knee bend.

### Preservation (before/after, vs the pre-battlefix GLB)
- Skins: Lucia 329 joints, Hair_Rig 9 joints — names identical;
  inverse-bind max abs diff 4.9e-07 / 4.9e-06.
- World×IBM deviation over all 338 joints: worst 1e-05, **0 joints
  > 1e-4**.
- Morphs identical (body 119 shape keys); images 20 = 20; materials
  20 = 20; nodes 344 = 344. (100 node *local* rest TRS values differ
  — non-deform helper bones (knee poles, eyelid drivers, hair
  ponytail chain) whose stored pose was constraint-driven; the
  world×IBM invariant above is what skinning uses, and it is
  unchanged.)

## 3. BLEND PARITY DIFF — battle model vs source D0

Reference: source blend rendered with the keep list only
(`battle-fix/render_source.py`, Workbench/texture shading;
`battle-fix/source_renders/source_full.png`, `source_close.png`)
vs the in-engine model at the same framings
(`screenshots/battle_fix/rest_full.png`, `rest_close.png`,
`parity_full.png`, `parity_close.png`). Mesh/material inventory is
identical (see §2 preservation).

| item | source (D0) | in-engine | cause | verdict |
|---|---|---|---|---|
| Body mesh (" Mesh", 18,291 v, 119 keys) | present, all 15 material regions | present, all 15 regions | — | match |
| Skin textures (Torso/Face/Legs/Arms + bump/spec maps) | textured | textured, same 20 images | — | match |
| Skin tone rendering | mid-brown | pale/washed in capture stage | **scene lighting** (capture stage sun 1.6 + ambient 0.85, filmic; battle scene lighting differs) | not a model defect |
| Eyes — gaze | irises high in the openings (author's stored D0 eye pose) | same upward gaze | source pose, kept | match |
| Eyes — iris/pupil/sclera | visible through clear cornea/moisture shells | **were all-white**; now visible (light irises, pupils, lashes) | **material twin gap**: EyeMoisture-4 + Cornea-3 carry `KHR_materials_transmission` = 1; Godot 4 does not implement glTF transmission, so the shells imported opaque white | **FIXED** (`patch_eye_materials.py`: transmission removed, shells are faint BLEND film, alpha 0.08 / 0.10) |
| EyeMoisture-5 (lash mesh region) | flagged INVIS in source (DazMaterialType) | was default opaque | material twin gap | **FIXED** (alpha 0.0, BLEND) |
| EyeMoisture-4 texture | none in source (clear film) | none | source fact | match (not a defect) |
| Cornea texture | no baseColor in source (normal only) | same | source fact | match |
| Teeth / tongue (Teeth-3, MouthMapD) | present | present | — | match |
| Lips (Lips-3) | present | present | — | match |
| Eyelashes (" Eyelashes", "Genesis 8 Female Eyelashes", Lashes mesh) | present, alpha lashes | present, BLEND/MASK alpha as authored | — | match |
| Brows | part of Face texture (no separate brow mesh in source) | same | source fact | match |
| Fingernails / toenails (Fingernails-3, Toenails-3) | present | present | — | match |
| Genitalia / Anus regions (Genitalia-1, Anus-2) | present | present | — | match |
| Hair (" Hair Mesh", CP_Lousia Hair, 2 prims: 27_Hair02 + normal, 7_HairBase) | ponytail, skinned to Hair_Rig (9 joints) | present, same bounds and bind | — | match |
| Hair colour/detail | hair-card textures | same textures | — | match |
| Cheek smudge in capture close-ups | absent | small dark patch on right cheek | **scene lighting / shadow** in the capture stage (hard sun angle; not in geometry or textures — inventory identical) | not a model defect |
| Knee pinch at deep flexion | constraint-driven twist helpers | slight crease (walk_2, jog_2) | **format limit** (glTF has no constraint channel; helpers follow rigidly) | limit, cosmetic |

## 4. Regression checks
- `tests/team_battle_test.tscn`: **33 PASS / 0 failures** (unchanged
  from baseline).
- `tests/menu_playthrough.gd`: **14 PASS / 0 failures** — hub → team
  pick → series match 1 (rep 1 attacker body is a real model;
  "Lucia baked GLB animation library wired") → match 2 → back to
  hub, 8 screenshots (`pt_*`).
- Pre-existing project errors unchanged (fighter3d missing binaries:
  UAL2_Standard.glb, fight_anims.res, splash.png — not part of this
  task).

## 5. Files
- Bake: `defect-study/battle-fix/bake_lucia_anims.py` (run-15 log:
  `bake_run15.log`; scene: `baked_scene.blend`).
- GLB tools: `prune_glb_anims.py`, `patch_eye_materials.py`,
  `compare_glb.py`, `check_binds.py`, `gltf_compose_check.py`.
- Probes (project `tests/`): `battle_fix_capture.gd`,
  `battle_fix_probe3.gd`, `battle_fix_ringview.gd/.tscn`,
  `battle_fix_ringprobe2.gd/.tscn`.
- Deployed GLB sha256:
  `c9fea00416a845b1c45c8338bce89555bb70f7dae7e317b79b25ba8f3c2a69e5`
  (identical at `exports/lucia_sk1p.glb` and
  `siren_league_game/models/lucia_sk1p.glb`).
