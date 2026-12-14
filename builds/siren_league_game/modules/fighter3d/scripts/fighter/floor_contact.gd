class_name FloorContact
extends RefCounted

## FLOOR CONTACT — the solver-level floor clamp (see FLOOR_CONTACT.md).
##
## Runs AFTER RetargetBridge.apply() and NaturalMotion, every frame
## (FighterModel.show_clip). The stock 3D Fighter never needs this pass:
## its clips are authored on the one rig its fighters wear, and its
## logic-space root is hard-clamped to the floor plane. A retargeted rig
## can still land a foot a few centimetres under the mat (authoring
## differences, baked hierarchies, clip soles). This pass is the
## industry-standard answer for that case — a two-bone IK foot plant,
## the same job Godot's SkeletonIK3D / FABRIK modifiers do in-engine:
##
##  - Contact height uses FighterModel's own convention (the stock
##    _keep_feet_above_floor's CONTACT_BONES): a foot/ball bone's sole
##    height is its global-pose Y minus (its rest Y + SOLE_BELOW_ORIGIN).
##    Zero means the sole is exactly on the mat.
##  - If either contact bone of a leg reads below -PLANT_EPS, the leg is
##    planted: the ankle target is raised until the lowest sole touches,
##    the knee is placed by analytic two-bone IK (law of cosines, pole =
##    the leg's current bend direction, so knees keep their natural
##    side — the same limits NaturalMotion's hinge clamps enforce), and
##    thigh / calf / foot globals are written back exactly the way the
##    bridge writes poses. The pelvis is never touched: root motion is
##    the clip's, this pass only bends legs.
##  - A ball bone that is not a descendant of its foot (baked rigs parent
##    it to the root) is translated by the same ankle delta, so the toe
##    follows the plant instead of staying behind under the mat.
##
## Nothing here invents motion: a leg already on or above the mat is
## left exactly as the clip + bridge posed it.

const SOLE_BELOW_ORIGIN := 0.01 # FighterModel's convention, kept in step
const PLANT_EPS := 0.005 # skeleton-space metres of penetration tolerated

var _model: Skeleton3D
var _count: int = 0
var _parent: Array[int] = []
var _rest_global: Array[Transform3D] = []
var _contact_off: Dictionary = {} # bone index -> rest Y + SOLE_BELOW_ORIGIN
var _legs: Array = [] # {thigh, calf, foot, ball, l1, l2, ball_follows: bool, pole_rest: Vector3}
var _pelvis: int = -1
var _pelvis_rest_y: float = 0.0
var ok: bool = false


## Build the pass for one fighter from the same mapping profile the
## bridge used. Returns false when a leg chain is not fully mapped
## (the caller then just skips the pass).
func setup(model: Skeleton3D, profile: Dictionary, base_count: int) -> bool:
	_model = model
	_count = mini(base_count, model.get_bone_count())
	var bones_map: Dictionary = profile.get("bones", {})
	var role_bone: Dictionary = {}
	_parent.resize(_count)
	_rest_global.resize(_count)
	for i in _count:
		_parent[i] = model.get_bone_parent(i)
		_rest_global[i] = model.get_bone_global_rest(i)
		var entry: Variant = bones_map.get(model.get_bone_name(i), null)
		if entry == null and model.get_bone_name(i).contains("_"):
			entry = bones_map.get(model.get_bone_name(i).replace("_", ":"), null)
		if typeof(entry) == TYPE_DICTIONARY and entry.has("role"):
			var role := StringName(entry["role"])
			if not role_bone.has(role):
				role_bone[role] = i
	_pelvis = role_bone.get(&"pelvis", -1)
	if _pelvis >= 0:
		_pelvis_rest_y = _rest_global[_pelvis].origin.y
	for side in ["l", "r"]:
		var thigh: int = role_bone.get(StringName("thigh_" + side), -1)
		var calf: int = role_bone.get(StringName("calf_" + side), -1)
		var foot: int = role_bone.get(StringName("foot_" + side), -1)
		var ball: int = role_bone.get(StringName("ball_" + side), -1)
		if thigh < 0 or calf < 0 or foot < 0:
			continue
		for b in [foot, ball]:
			if b >= 0:
				_contact_off[b] = _rest_global[b].origin.y + SOLE_BELOW_ORIGIN
		# Rest bend direction of the knee, for the IK pole fallback.
		var hip := _rest_global[thigh].origin
		var knee := _rest_global[calf].origin
		var ankle := _rest_global[foot].origin
		var axis := (ankle - hip)
		var pole := (knee - hip) - axis * ((knee - hip).dot(axis) / maxf(axis.length_squared(), 0.0001))
		# Vestigial-leg guard (mirror bridge D9): stub legs (Esau
		# l1+l2=0.112 m under a 0.73 m pelvis) read "under floor" on
		# every clip swing and the plant rotated her thighs 48-87 deg
		# (root defect R4, 2026-12-14). They are not floor legs.
		if _pelvis_rest_y > 0.0 and hip.distance_to(knee) + knee.distance_to(ankle) < 0.5 * _pelvis_rest_y:
			continue
		# Non-direct chain guard (2026-12-14 leg-spike root cause):
		# Laura/Lilith carry intermediate DEF/drv bones between thigh,
		# calf and foot. The IK writes calf/foot globals directly, so
		# the intermediate bones keep the old pose and their segments
		# stretch into spikes on knockdown. A leg whose chain is not
		# thigh->calf->foot parent-direct is not planted by this pass;
		# the clip pose stands (centimetres of sole dip beat a spike).
		if _parent[calf] != thigh or _parent[foot] != calf:
			continue
		_legs.append({
			"thigh": thigh, "calf": calf, "foot": foot, "ball": ball,
			"l1": hip.distance_to(knee), "l2": knee.distance_to(ankle),
			"ball_follows": ball >= 0 and _is_descendant(ball, foot),
			"pole_rest": pole,
		})
	ok = not _legs.is_empty()
	return ok


func _is_descendant(bone: int, ancestor: int) -> bool:
	var p := _parent[bone]
	while p >= 0 and p < _count:
		if p == ancestor:
			return true
		p = _parent[p]
	return false


## Sole height of a contact bone, skeleton space (0 = on the mat,
## negative = through it). -INF for an unmapped bone.
func contact_height(bone: int) -> float:
	if not _contact_off.has(bone):
		return -INF
	return _model.get_bone_global_pose(bone).origin.y - float(_contact_off[bone])


## The lowest sole height across both legs, skeleton space.
func min_contact_height() -> float:
	_model.force_update_all_bone_transforms()
	var lowest := INF
	for leg in _legs:
		lowest = minf(lowest, contact_height(int(leg["foot"])))
		if int(leg["ball"]) >= 0:
			lowest = minf(lowest, contact_height(int(leg["ball"])))
	return lowest


## One frame, after the bridge and the natural-motion layer: plant any
## leg whose sole is under the mat.
func apply() -> void:
	if not ok:
		return
	_model.force_update_all_bone_transforms()
	# Pelvis-down guard (same 55% rule as FighterModel): knockdown /
	# getup soles are sideways; planting then fights the clip.
	if _pelvis >= 0 and _pelvis_rest_y > 0.0 \
			and _model.get_bone_global_pose(_pelvis).origin.y < 0.55 * _pelvis_rest_y:
		return
	for leg in _legs:
		var h := contact_height(int(leg["foot"]))
		if int(leg["ball"]) >= 0:
			h = minf(h, contact_height(int(leg["ball"])))
		if h < -PLANT_EPS:
			# Raise cap: this pass fixes centimetres, never re-poses a leg.
			_plant_leg(leg, minf(-h, 0.3 * (float(leg["l1"]) + float(leg["l2"]))))


## Analytic two-bone IK plant: raise the ankle by `raise` (keeping its
## X/Z), place the knee on the leg's current bend side, and write the
## three leg bones' globals back as locals — the bridge's own pattern.
func _plant_leg(leg: Dictionary, raise: float) -> void:
	var thigh: int = leg["thigh"]
	var calf: int = leg["calf"]
	var foot: int = leg["foot"]
	var ball: int = leg["ball"]
	var l1: float = leg["l1"]
	var l2: float = leg["l2"]
	var hip := _model.get_bone_global_pose(thigh).origin
	var knee_cur := _model.get_bone_global_pose(calf).origin
	var ankle := _model.get_bone_global_pose(foot).origin
	var target := ankle + Vector3(0.0, raise, 0.0)
	var to := target - hip
	var dist := clampf(to.length(), absf(l1 - l2) + 0.001, (l1 + l2) * 0.9995)
	if to.length() > 0.0001:
		target = hip + to.normalized() * dist
	var dir := (target - hip).normalized()
	var a := (l1 * l1 - l2 * l2 + dist * dist) / (2.0 * dist)
	var hgt := sqrt(maxf(l1 * l1 - a * a, 0.0))
	var pole := (knee_cur - hip) - dir * (knee_cur - hip).dot(dir)
	if pole.length() < 0.001:
		pole = (leg["pole_rest"] as Vector3) - dir * (leg["pole_rest"] as Vector3).dot(dir)
	if pole.length() < 0.001:
		pole = Vector3.FORWARD - dir * Vector3.FORWARD.dot(dir)
	pole = pole.normalized()
	var knee := hip + dir * a + pole * hgt
	# Thigh: rotate its global basis to aim at the new knee; origin fixed.
	var thigh_glob := _model.get_bone_global_pose(thigh)
	var q1 := _arc_quat((knee_cur - hip).normalized(), (knee - hip).normalized())
	_set_global(thigh, Transform3D((Basis(q1) * thigh_glob.basis).orthonormalized(), hip))
	_model.force_update_all_bone_transforms()
	# Calf: origin on the new knee, basis aimed at the target ankle.
	var calf_glob := _model.get_bone_global_pose(calf)
	var q2 := _arc_quat((ankle - knee_cur).normalized(), (target - knee).normalized())
	_set_global(calf, Transform3D((Basis(q2) * calf_glob.basis).orthonormalized(), knee))
	_model.force_update_all_bone_transforms()
	# Foot: origin on the target, orientation exactly as posed.
	var foot_glob := _model.get_bone_global_pose(foot)
	_set_global(foot, Transform3D(foot_glob.basis, target))
	_model.force_update_all_bone_transforms()
	# Ball parented outside the foot (baked rigs): ride the same delta.
	if ball >= 0 and not bool(leg["ball_follows"]):
		var ball_glob := _model.get_bone_global_pose(ball)
		_set_global(ball, Transform3D(ball_glob.basis, ball_glob.origin + (target - ankle)))
		_model.force_update_all_bone_transforms()


## Write a desired global pose back as a local pose (rest scale kept),
## exactly the bridge's / NaturalMotion's write-back.
func _set_global(bone: int, desired: Transform3D) -> void:
	var p := _parent[bone]
	var parent_glob := Transform3D.IDENTITY
	if p >= 0 and p < _count:
		parent_glob = _model.get_bone_global_pose(p)
	var local := parent_glob.affine_inverse() * desired
	_model.set_bone_pose_position(bone, local.origin)
	_model.set_bone_pose_rotation(bone, Quaternion(local.basis.orthonormalized()))
	_model.set_bone_pose_scale(bone, _model.get_bone_rest(bone).basis.get_scale())


## Shortest-arc quaternion taking direction `from` to direction `to`
## (NaturalMotion's helper, same math).
static func _arc_quat(from: Vector3, to: Vector3) -> Quaternion:
	var axis := from.cross(to)
	var d := clampf(from.dot(to), -1.0, 1.0)
	if axis.length() < 0.0001:
		return Quaternion.IDENTITY if d > 0.0 else Quaternion(Vector3.UP, PI)
	return Quaternion(axis.normalized(), acos(d))
