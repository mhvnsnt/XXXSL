# PILOT-1 REPORT — UAL clip on the Quaternius canonical base

Date: 2026-12-06/07 · Spec: `ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md` (mhvnsnt/XXXSL)
Clip: **Walk_Loop** (locomotion) · Target: Quaternius Superhero Female (canonical base)
Output: `pilot_female_walkloop.glb` · Pipeline: `retarget_pilot.py` (+ `render_after.py`)

## VERDICT: PASS — Pilot-1 proof complete for one locomotion clip

One UAL locomotion clip now plays on the canonical base, exported through
Blender's official glTF exporter, with the §5 preservation sheet green:
skeleton identical (hash-matched), geometry untouched by the retarget,
zero morphs before and after (the base ships none), rest pose renders
**pixel-identical** before/after, and the original file's hash unchanged.
This is Pilot-1 for ONE clip — per the spec, Pilot-1 completes when all
46 UAL clips pass; the pipeline below is the one that does them, and the
three exporter traps found are now written into it.

## 1. Environment check

| Tool | Status |
|---|---|
| Blender | **Was NOT installed.** Installed two ways: system **Blender 4.0.2** (`/usr/bin/blender`, apt — same version the original builder used) and the official **Blender 4.2.9 LTS** tarball from blender.org (Berkeley mirror) at `~/workspace/tools/blender-4.2.9/`. The pilot ran on 4.2.9. Headless Workbench rendering needed `libegl1` (apt) — installed. |
| Godot | **NOT installed** on this machine (no `godot`/`godot4` binary anywhere). Engine-side playback test is still owed — see Blockers. |
| Python glTF inspection | Hand-rolled parser (struct/json) — no pygltflib/trimesh on the box; sufficient for skeleton/morph/channel verification. |

## 2. Baseline preservation sheet — BEFORE (original, read-only)

File: `sources/quaternius-base-characters/quaternius-standard-female.glb`
- Size 1,012,184 B · **SHA-256 `d3c96c2af4423580cf8ebf07595a60f816c92280743a785e101acdfb943ebf39`** (matches RECOVERY_LEDGER byte count)
- Nodes 69 · skins 1 · **joints 65** (the canonical 65-joint skeleton, as specced)
- Joint name-list SHA-256: `b5f39b1eebc99435c86290b6d2970701c270330560c024e629f4a602d8974afa`
- Joint hierarchy SHA-256: `97a01245dc6139818ad66264623e3d32004d16f2937ba55dab48d31db48cdffc`
- Joints: root, pelvis, spine_01/02/03, neck_01, Head, clavicle/upperarm/lowerarm/hand ×2, full finger chains ×2 (01–03 + 04_leaf), thigh/calf/foot/ball(+leaf) ×2
- Meshes (3): Eyebrows 912 verts · Eyes 556 verts · Superhero_Female 7,376 verts
- **Morph targets: 0** (consistent with the recovery finding: all 112 recovered .glbs have zero morph targets — the dial layer lives in source packages, still MISSING per FULL_PACKAGE_RULE)
- Animations in file: **0**
- Shape keys (Blender import): 0 · Physics bodies in .glb: none (glTF carries none; physics profiles are engine-side per spec §1.5 — nothing to strip, nothing stripped)
- Blender-import note: the importer shows a 4th "Icosphere" object (42 verts) — the known Blender glTF importer artifact already flagged in the builder's FIXES audit; it is not in the .glb and does not export.

## 3. UAL clips — found, public, free

The repo's own DOWNLOAD_MANIFEST (Dec 3) records the original acquisition:
`animations-cc0/Universal_Animation_Library_Standard.zip`, 14,541,205 B,
Quaternius UAL 1 **Standard (free)**, from the **Godot Asset Store official
mirror**, CC0 1.0 verified from the zip's License.txt. That zip lived in
`downloads/` on the boss's machine — not on this VM, not in the repo
(the XXXSL `builds/` tree has no UAL folder; GitHub code search: 0 hits).

Re-acquired here, no login, from a public GitHub mirror of the official
itch.io Standard distribution (2025-06-10, glTF-only):
`J-Ponzo/gltf-universal-animation-library` → `pilot/ual_standard_gltf/`
- **46 animations** — exactly the repo's "46 UAL clips" count: A_TPose,
  Idle_Loop, Walk_Loop, Walk_Formal_Loop, Jog_Fwd_Loop, Sprint_Loop,
  Crouch_*, Jump_*, Dance_Loop, Death01, Punch_*, Sword_*, Pistol_*,
  Swim_*, Sitting_*, Spell_*, Push_Loop, Roll(+RM), Hit_Chest, Hit_Head, …
- Source rig: Rigify-style DEF- names, **53 joints** (root, DEF-hips,
  DEF-spine.001–.003, DEF-neck/head, DEF-shoulder/upper_arm/forearm/hand,
  5 finger chains ×3 segs, DEF-thigh/shin/foot/toe) — NOT name-identical
  to the base's 65-joint UE-style rig, so a mapping table is required
  (the "shared bone-name bridge" in the repo docs is the Godot BoneMap
  route; in Blender the bridge is mapping table A below).

## 4. Retarget run

- Mapping table A (source → canonical): **53 of 53 source joints mapped**
  (hips→pelvis, spine.001/.002/.003→spine_01/02/03, shoulder→clavicle,
  f_index/f_middle/f_pinky/f_ring→index/middle/pinky/ring, toe→ball, …).
  Target bones with no source counterpart: the 12 leaf bones
  (`*_04_leaf_*`, `ball_leaf_*`) — left at rest, preserved, per §2.
- Method: world-space delta retargeting, `W_tgt(t) = W_tgt_rest ·
  (W_src_rest⁻¹ · W_src(t))`, computed with pure matrix math per frame;
  pelvis/root translation deltas scaled by leg-length ratio
  **1.0556** (target ÷ source). Two-phase bake (sample, then write keys
  with no depsgraph updates in between).
- Clip: Walk_Loop, frames 0–32 (33 keys, 24 fps source timing).
- Export: Blender official glTF exporter, `ACTIONS` mode,
  `export_optimize_animation_size=False`, on a COPY
  (`work/base_copy.glb`, hash-verified identical to the original).
  Originals untouched — original SHA-256 re-verified after the run.

### Three exporter traps found and fixed in the script (do not regress)
1. **`pose_position='REST'` poisons export.** The before-render step set
   the armature to REST; the exporter samples evaluated bone *matrices*,
   which REST mode pins to rest — the clip exported as a constant pose
   (0/195 channels varying) while the Action itself was correct.
   Fix: render step restores the previous pose mode; export forces POSE.
2. **Default `optimize_animation_size` collapses keys** (33 keys in the
   Action → 2 in the file). Fix: optimize OFF for pilot exports.
3. **ACTIONS mode exports every Action in the file** — the first export
   shipped all 46 UAL actions (targeting bones that don't exist in the
   base). Fix: purge all non-pilot actions before export.

## 5. AFTER preservation sheet (exported `pilot_female_walkloop.glb`)

- Size 1,177,972 B · SHA-256 `f04d112662f9419ca506e4f87af39d8bafabe1665af0bcd4fd0cf8f079c3ebad`
- Joints: **65** · name-list hash **identical** (`b5f39b1e…`) · hierarchy hash **identical** (`97a01245…`)
- Meshes: Eyebrows 912 ✓ · Eyes 556 ✓ · Superhero_Female **7,380** (Δ +4)
  — **control-tested**: a plain import→export round-trip of the untouched
  base produces the same 7,380 (Blender glTF seam re-split). Retarget
  delta to geometry: **0**. The +4 is a round-trip artifact, not a change
  made by animation work; flagged here per the checklist, not hidden.
- Morph targets: **0 = 0** ✓ · Shape keys: 0 = 0 ✓
- Animations: **1** — `UAL_Walk_Loop_on_QuaterniusFemale`, 195 channels
  (65 bones × TRS), 33 keys each, **192/195 channels varying** (the 3
  constant channels are scale, correctly 1.0 throughout). Sampled values
  are a real walk cycle: thigh_l 32 unique rotation keys, pelvis bob
  present, arm swing counter-phase.
- Rest-pose renders (Workbench, fixed rig, 256×256, front +
  three-quarter): **pixel-identical before/after** — mean |diff| 0.000,
  0.00% pixels changed. (An earlier 95% "diff" was a background-world
  mismatch between the two render scripts, fixed and re-run.)
- Animated-frame renders at frames 1/9/17 (`work/anim_frame*.png`) all
  differ from each other — the clip visibly plays on the base.
- Original file: SHA-256 unchanged after the run ✓

## 6. Blockers / what's next

- **Godot playback test: NOT done — Godot is not installed on this
  machine.** Next action: install Godot 4.x (official binary), import
  `pilot_female_walkloop.glb`, confirm the clip plays in-engine and the
  hair/outfit toggle path still works. Owner: whoever runs the Godot
  route; the file is ready.
- **Batch the remaining 45 UAL clips** through `retarget_pilot.py`
  (change `--clip`); each gets the same before/after sheet. A_TPose
  should be skipped (it's a pose, not a clip).
- **In-engine physics** (cloth/hair/soft-body) is a per-girl profile
  layer, not in any .glb — nothing was or could be verified at file
  level; it enters at the Godot step above.
- Pilot-2 (Tifa stress test) remains blocked on her bigger-RAM
  re-export (~5,300 shape keys), per spec — unrelated to this run.

📊 Animations line: UAL pilot proof 1/46 clips fully verified
(canonical base). Overall game % unchanged — percentages move on
in-engine proof, and the Godot test is still owed.
