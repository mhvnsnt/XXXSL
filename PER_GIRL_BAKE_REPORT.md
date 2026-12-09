# PER-GIRL BAKE REPORT — core clip set onto Frieren + Katarin

Date: 2026-12-08 (America/Chicago) · Lane: CMU batch-2 completion +
per-girl animation bake · Method: the proven Lucia bake
(`bake_lucia_anims.py`) generalised — world-space rotation-delta
transfer composed down each girl's own hierarchy, rests from
edit-bone matrix_local, two-phase bake, evaluated-pose verification
per clip, NLA_TRACKS export (UAL) / ACTIONS export (CMU). Blender
5.3.1. Originals read-only; every output is a NEW file
(ADD_NOT_REPLACE). Scripts: `animations/per-girl-bake/`
(`bake_girl_anims.py`, `retarget_cmu_girl.py`,
`compare_preservation.py`, `control_roundtrip.py`).

## What was baked

Core set per girl = UAL set (46 clips, A_TPose skipped → 45) baked
into the girl's own GLB + CMU core clips (02_02 walk, 02_03 run/jog,
09_01 run — all already exported/verified in batch 2) retargeted
from BVH onto her rig as per-girl clip GLBs.

| Girl | UAL clips in GLB | CMU core clips | Output |
|---|---|---|---|
| Frieren | 45/45 | 3/3 | `models/frieren_baked.glb` (62,430,432 B, sha256 b19559b84ad5235e…) + `models/anims/cmu_girls/frieren_cmu_*.glb` |
| Katarin | 45/45 | 3/3 | `models/katarin_baked.glb` (261,036,256 B, sha256 a3e2719ca3c058f1…) + `models/anims/cmu_girls/katarin_cmu_*.glb` |

(In the game project `~/workspace/xxxsl-game/siren_league_game/`.)

## Playback proof (in-engine, seek-sample pose change)

New test `tests/anim_playback_girls_test` (extends the
anim_playback_test approach to EVERY clip): **120 PASS / 0 FAIL**
(Godot 4.7.2 headless, rc=0; log in the lane's durable logs).
- Frieren: 45 clips present; 42 move the skeleton; Katarin: same.
- The 3 non-moving clips per girl are `Pistol_Aim_Down/Neutral/Up` —
  authored hold poses, static in the SOURCE too (bake-time source
  swing measured 0.000 rad on the UAL rig for each, both girls).
  Faithful, not broken.
- CMU core: all 6 girl-clip GLBs move their girl's skeleton
  (pos_delta 29.5–76.9 Frieren; 392–475 Katarin, her rig's units).
- Regression: original `anim_playback_test` still 12/12 PASS.

## Preservation (before/after, per spec §5)

Pure-Python GLB compare of original vs baked (bones, parents, mesh
counts, vertex counts, morph-target counts):
- Frieren: bones 712/712 names+parents identical; morph targets
  identical on all 7 meshes (34/34, 4/4, 0…). Katarin: bones 308/308
  identical; morphs 270/270 identical.
- Vertex counts: small increases on some meshes (Frieren +82/+6/+1/
  +2/+2; Katarin +5/+14). CONTROL-TESTED: a no-op import→export
  round-trip of each untouched original produces the EXACT same
  counts — the deltas are the Blender glTF exporter's seam-split
  artifact (same precedent as the pilot's documented 7376→7380),
  zero retarget contribution. Verdict: **preservation PASS** both
  girls, all 8 output GLBs.

## Frieren CMU root-motion defect — found, fixed by convention

First Frieren CMU run FAILED the exploded-pose gate (joint radius
15.8 units). Probe of the exported file showed the real cause: her
rig is DISJOINT — limb/head DEF chains are not descendants of the
pelvis bone (they hang off the ORG/spine_fk control chain), so CMU
horizontal root travel (pelvis walked 13 units) tore the head chain
away (jaw 17.9 units from pelvis). Fix = the game's established
in-place convention (Lucia bake: game root moves the girl, clips
keep vertical only), applied as `--inplace` for Frieren and recorded
in each result JSON. Re-run: radius 5.6–6.0, pelvis in the standing
band, exported-file probe shows the farthest bone at 8.97 at
mid-walk vs 9.2 at rest — body stays together. Katarin's contiguous
DAZ chain took batch-1-style root motion and passed all gates
(radius 1.006) — left as exported.
Note: the sanity gates in `retarget_cmu_girl.py` are expressed
relative to rig height (Frieren's rig is 13.7 units tall, pelvis
rest z 6.21) with the same semantics as batch 1's absolute gates.

## Remaining gaps (named exactly)

1. CMU shelf beyond the 3-clip core (walk/run) is NOT baked per
   girl — it plays on the canonical base; per-girl bake of the full
   2,542-clip shelf is batch work not yet done for any girl
   (including Lucia, who has UAL-6 only).
2. The baked GLBs are NEW files (`*_baked.glb`); swapping them in as
   the canonical `models/frieren.glb` / `models/katarin.glb` is a
   landing decision for the model lane / landing agent.
3. Frieren/Katarin UAL bakes carry the same cross-chain caveat as
   any disjoint-rig bake: hip vertical delta drives the DEF-spine
   torso chain; shoulder/head chains are rotation-anchored to rest
   ancestors. Seek-sample proof passes; a visual QA render pass is
   still owed.
4. Batch-2's 6 floor-gate failures (01_05, 79_77, 89_05, 104_01,
   104_18, 138_54) remain unexported — gates not loosened.
5. Midna/Marisa/Mandy/Lucia-hobossy/Vicki/Laura GLBs untouched —
   the fix-pass lane owns those exports.

## Animation-playback coverage the evidence supports

Playback proof now covers the core set on **3 of 3 clean in-engine
girls** (Lucia Sk1p pilot + Frieren + Katarin): UAL 45/45 clips
present per girl with 42 moving + 3 faithful-static, plus CMU
walk/run core moving on both new girls, preservation PASS on all.
Against the systems pass's scale (Animation playback 55% when only
Lucia + canonical samples were proven), this lane's evidence
supports **~65%** for animation playback: per-girl proof is done
for every clean body that exists; the missing 35% is the full CMU
shelf per girl, paired clips, and match-scene integration proof.
