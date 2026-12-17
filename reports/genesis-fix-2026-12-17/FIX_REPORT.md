# Fix Dec 17, 2026 evening — AC breast direction + implants on Eirie

User verdict Dec 17 16:23 CST on the AC breast animation proof: animating
in the wrong direction, broken. Also ordered: all Breast Implants pack
variants shown on Eirie.

## AC breast animation — what was wrong, fix

Old driver set bone pose rotation to a bare `Quaternion(Vector3.RIGHT, deg)`.
In Godot 4 that is the bone's absolute local rotation, not a delta on rest,
so it discarded the pectoral rest orientation: breasts collapsed into the
chest at every frame, even 0 deg. Numeric proof (full skinning, Eirie dials
on, pectoral-weighted centroid vs rest): old driver displaced centroid
~30 cm up/back even at 0 deg (dy +215 mm, dz -240 mm).

Axis/sign proven from source: Genesis8Female.dsf pectoral orientation gives
DAZ local X = (0.933, 0, -/+0.360); GLB bone-local X is exactly -DAZ X.
DAZ rotation/x positive = drop. Correct driver, same sign both sides:

```gdscript
rest_q = skeleton.get_bone_rest(bi).basis.get_rotation_quaternion()
skeleton.set_bone_pose_rotation(bi, rest_q * Quaternion(Vector3.RIGHT, deg_to_rad(-deg)))
```

Fixed: 28 mm drop at +8.55 deg peak, 31 mm lift at -9.31 deg, lateral
<=2.4 mm. Full 31-point TCB spline. Proof video front closeup 2 cycles then
side closeup 2 cycles, 3.5 s/cycle, red hair (old blonde defect fixed),
eye-checked at peaks. Corrected spec:
`builds/siren_league_game/league/data/genesis_packs/ac_breast_animation.json`;
driver `builds/siren_league_game/league/tools/shoot_ac_breast_fixed.gd`.
Warning: grep other drivers for bare `set_bone_pose_rotation` deltas — same
bug breaks any bone driven that way.
Defects: bone rotation only as in source, no soft-body follow-through;
slight breast-top flattening at peak lift; side view near arm partly
occludes profile, front is clearest judge; hair tint flat red multiply.

## Breast Implants G9 on Eirie — all variants

Exact pack dials: BREAST IMPLANT 00-05 (id = label) and BREAST IMPLANT 06
whose source modifier id is IMPLANTS (the mismatch behind the morphlib
dial name; no 8th variant). Preset 05 uses 0.9310345; pictures at 1.0.

Transferred G9 -> Eirie G8 pilot (tpl_body_eirie + tpl_face_nanami, red
hair, blue iris) as 7 creator dials, group "Breast Implants G9 on Eirie"
in player_creator.json (body sliders 28->35). Injector
`builds/siren_league_game/league/tools/inject_implants_eirie.py`
regenerates creator_pilot_eirie_implants_g9.glb (39.4 MB, sha256
c38b36f4...b550, local only per quota; creator pilot model path must point
at the regenerated GLB for implant keys to resolve — it is a superset,
71 original dials verified identical + 7 new, bones/skins unchanged).
Mapping error (active verts, aligned space): mean 2.9-3.3 cm, p95
5.6-6.3 cm, max 7.0-11.6 cm (05 worst).

Eye-checked front+side per variant, captioned exact dial names, no
spikes/holes/clipping, recognisably Eirie: 00 lifted/round, 01 softer
lift, 02 bigger/rounder, 03 most projected/pointed, 04 large/high/round,
05 extreme by pack design (16.5 cm delta, apex z 38.3 cm, elongated side,
smooth/symmetric — pack truth, named), 06 large/projected fuller lower
half. Minor: slight lower-edge faceting (pilot density, pre-existing),
areola stretch worst on 05.

## Board

Overall ~45%, models in game ~4% — unchanged; percentages move on
spawn/match play proof.
