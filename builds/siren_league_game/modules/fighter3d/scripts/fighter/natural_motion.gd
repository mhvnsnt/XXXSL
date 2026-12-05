class_name NaturalMotion
extends RefCounted

## THE NATURAL-MOTION LAYER — the life the clips don't carry.
##
## Runs AFTER RetargetBridge.apply() every frame (FighterModel.show_clip),
## on the pose the bridge just wrote. It never renames or edits bones or
## clips; it reads the same mapping profile the bridge uses and only
## adjusts the resulting pose. Three systems:
##
##  - BREATHING. Procedural micro-motion on the chest (spine_02 / spine_03
##    roles), a smaller share on the clavicles, and a slight neck
##    counter-tilt so the head stays calm while the chest rises. Rate and
##    depth follow EXERTION, estimated from the pelvis' own motion: fast
##    movement raises it slowly, a sudden stop (a hit landing, a
##    knockdown) spikes it and triggers a short gasp — one deeper, faster
##    breath — before it settles.
##  - JOINT LIMITS. The retarget-cleanup pass. Elbows and knees get
##    pole-vector clamps: they may only bend on their natural side
##    (knees backward, elbows forward) and only so far — the backwards /
##    crunched / folded bends a raw delta transfer can produce on a
##    differently-built rig are rebuilt onto the natural side. Neck,
##    head and spine segments get plain max-angle-from-rest clamps
##    (the same trick HairLimit uses for spring bones).
##  - JIGGLE. Soft-tissue bones — profile class "sway", plus unmapped
##    bones whose names say breast / pectoral / butt / glute — are handed
##    to the engine's own SpringBoneSimulator3D: Godot's built-in
##    spring-bone system, ported from V-Sekai's godot-vrm and
##    reproducing the VRM Consortium's spring-bone logic (MIT) — the same
##    system FighterModel already drives for hair pieces and cloth
##    tails. It is a SkeletonModifier, so it runs after the pose is
##    written and adds true verlet secondary motion (lag, overshoot,
##    bounce) that responds to movement and hits through the pose
##    stream itself. setup() builds it; there is nothing to do per frame.
##
## Hair / tail / cloth chains stay with the bridge's own procedural
## springs (and the polish work on them); this layer does not touch
## bones the bridge classes as tail / hair / cloth, face or helper.

const BREATH_MAX := 0.06 # radians of chest rise at full depth (spine_03 share)
const BREATH_WEIGHTS := {"spine_02": 0.35, "spine_03": 0.65,
		"clavicle_l": 0.3, "clavicle_r": 0.3, "neck_01": -0.25}
const BREATH_REST_HZ := 0.22 # ~13 breaths a minute, at rest
const BREATH_HARD_HZ := 0.62 # hard fighting
const KNEE_MAX := 2.45 # radians of bend from the thigh's line (~140 deg)
const ELBOW_MAX := 2.6 # ~149 deg
const LOCAL_LIMITS := {"neck_01": 1.0, "Head": 1.2, "spine_01": 0.85,
		"spine_02": 0.85, "spine_03": 0.85}
const SWAY_TOKENS := ["breast", "boob", "pectoral", "butt", "glute"]
const SWAY_STIFFNESS := 2.4
const SWAY_DRAG := 0.4
const SWAY_GRAVITY := 0.5
const SWAY_RADIUS := 0.05
const SWAY_MAX_BONES := 8

var _model: Skeleton3D
var _count: int = 0
var _rest_global: Array[Transform3D] = []
var _rest_local_q: Array[Quaternion] = []
var _parent: Array[int] = []
var _role_bone: Dictionary = {} # role -> model bone index
var _hinges: Array = [] # {bone, parent, child, pole: Vector3, max: float}
var _local_clamps: Array = [] # {bone, max}
var _breath: Array = [] # {bone, weight}
var springs: SpringBoneSimulator3D # null when the rig has no soft-tissue bones
var ok: bool = false

var _phase := 0.0
var _exertion := 0.0
var _peak := 0.0
var _gasp := 0.0
var _prev_pelvis := Vector3.INF
var _prev_speed := 0.0


## Build the layer for one fighter. `profile` is the same mapping profile
## the bridge used. Returns false when the profile maps too little to
## work with (the caller then just skips the layer).
func setup(model: Skeleton3D, profile: Dictionary, base_count: int) -> bool:
	_model = model
	_count = mini(base_count, model.get_bone_count())
	var bones_map: Dictionary = profile.get("bones", {})
	_parent.resize(_count)
	_rest_global.resize(_count)
	_rest_local_q.resize(_count)
	var class_of: Array[String] = []
	class_of.resize(_count)
	for i in _count:
		_parent[i] = model.get_bone_parent(i)
		_rest_global[i] = model.get_bone_global_rest(i)
		_rest_local_q[i] = model.get_bone_rest(i).basis.get_rotation_quaternion()
		var entry: Variant = bones_map.get(model.get_bone_name(i), null)
		if entry == null and model.get_bone_name(i).contains("_"):
			entry = bones_map.get(model.get_bone_name(i).replace("_", ":"), null)
		if typeof(entry) == TYPE_DICTIONARY:
			if entry.has("role"):
				var role := StringName(entry["role"])
				if not _role_bone.has(role):
					_role_bone[role] = i
			elif entry.has("class"):
				class_of[i] = String(entry["class"])
	if _role_bone.size() < 10:
		return false
	# Character forward, from the feet: toes point forward at rest on
	# every rig family we ship. Skeleton space is the model's own space,
	# so directions measured here stay valid however the fighter turns.
	var fwd := Vector3.ZERO
	for side in ["l", "r"]:
		var foot: int = _role_bone.get(StringName("foot_" + side), -1)
		var ball: int = _role_bone.get(StringName("ball_" + side), -1)
		if foot >= 0 and ball >= 0:
			fwd += _rest_global[ball].origin - _rest_global[foot].origin
	fwd.y = 0.0
	if fwd.length() < 0.001:
		var pelvis: int = _role_bone.get(&"pelvis", -1)
		fwd = -_rest_global[pelvis].basis.z if pelvis >= 0 else Vector3.FORWARD
		fwd.y = 0.0
	fwd = fwd.normalized()
	# Hinges: knees bend backward (-forward), elbows forward (+forward).
	_add_hinge(&"calf_l", &"thigh_l", &"foot_l", -fwd, KNEE_MAX)
	_add_hinge(&"calf_r", &"thigh_r", &"foot_r", -fwd, KNEE_MAX)
	_add_hinge(&"lowerarm_l", &"upperarm_l", &"hand_l", fwd, ELBOW_MAX)
	_add_hinge(&"lowerarm_r", &"upperarm_r", &"hand_r", fwd, ELBOW_MAX)
	# Plain max-angle-from-rest clamps (neck, head, spine segments).
	for role in LOCAL_LIMITS:
		var b: int = _role_bone.get(StringName(role), -1)
		if b >= 0:
			_local_clamps.append({"bone": b, "max": float(LOCAL_LIMITS[role])})
	# Breathing shares per role.
	for role in BREATH_WEIGHTS:
		var b: int = _role_bone.get(StringName(role), -1)
		if b >= 0:
			_breath.append({"bone": b, "weight": float(BREATH_WEIGHTS[role])})
	# Jiggle: the engine's spring-bone simulator over the soft-tissue bones.
	var sway: Array[int] = []
	for i in _count:
		if class_of[i] == "sway":
			sway.append(i)
	for i in _count:
		if sway.size() >= SWAY_MAX_BONES:
			break
		if sway.has(i) or _role_of_has(i):
			continue
		# Bones the bridge springs itself (tail / hair / cloth) and face /
		# helper bones are not soft tissue; anything else whose name says
		# so is, even when the generator only classed it "rest".
		if class_of[i] in ["tail", "hair", "cloth", "face", "helper"]:
			continue
		var low := model.get_bone_name(i).to_lower()
		for tok in SWAY_TOKENS:
			if low.contains(tok):
				sway.append(i)
				break
	if not sway.is_empty():
		springs = SpringBoneSimulator3D.new()
		springs.name = "BodySprings"
		model.add_child(springs)
		springs.setting_count = sway.size()
		for s in sway.size():
			var b := sway[s]
			var len := 0.08
			var child := _first_child(b)
			if child >= 0:
				len = clampf(_rest_global[child].origin.distance_to(_rest_global[b].origin), 0.03, 0.2)
			springs.set_root_bone_name(s, model.get_bone_name(b))
			springs.set_end_bone_name(s, model.get_bone_name(b))
			springs.set_extend_end_bone(s, true)
			springs.set_end_bone_direction(s, SkeletonModifier3D.BONE_DIRECTION_PLUS_Y)
			springs.set_end_bone_length(s, len)
			springs.set_radius(s, SWAY_RADIUS)
			springs.set_stiffness(s, SWAY_STIFFNESS)
			springs.set_drag(s, SWAY_DRAG)
			springs.set_gravity(s, SWAY_GRAVITY)
	ok = true
	return true


func _role_of_has(bone: int) -> bool:
	for role in _role_bone:
		if _role_bone[role] == bone:
			return true
	return false


func _first_child(bone: int) -> int:
	for i in _count:
		if _parent[i] == bone:
			return i
	return -1


## Register one pole-clamped hinge (knee / elbow).
func _add_hinge(role: StringName, parent_role: StringName, child_role: StringName,
		bend_ref: Vector3, max_angle: float) -> void:
	var b: int = _role_bone.get(role, -1)
	var p: int = _role_bone.get(parent_role, -1)
	var c: int = _role_bone.get(child_role, -1)
	if b < 0 or p < 0 or c < 0:
		return
	var parent_dir := (_rest_global[b].origin - _rest_global[p].origin).normalized()
	var n := parent_dir.cross(bend_ref)
	if n.length() < 0.2:
		var head: int = _role_bone.get(&"Head", -1)
		var pelvis: int = _role_bone.get(&"pelvis", -1)
		var up := Vector3.UP
		if head >= 0 and pelvis >= 0:
			up = (_rest_global[head].origin - _rest_global[pelvis].origin).normalized()
		n = parent_dir.cross(up)
		if n.length() < 0.2:
			return
	n = n.normalized()
	# Orient the pole so a positive rotation about it bends toward bend_ref.
	if (Basis(n, 0.4) * parent_dir).dot(bend_ref) <= parent_dir.dot(bend_ref):
		n = -n
	_hinges.append({"bone": b, "parent": p, "child": c, "pole": n, "max": max_angle})


## One frame, after the bridge: joint limits first (they guard everything
## else), then breathing on the cleaned pose.
func apply(delta: float) -> void:
	if not ok:
		return
	var dt := delta if delta > 0.0 else 1.0 / 60.0
	_update_exertion(dt)
	_apply_hinges()
	_apply_local_clamps()
	_apply_breathing(dt)


## Exertion from the pelvis' own motion: sustained speed builds it, a
## sudden stop (hit, knockdown) spikes it and starts a gasp.
func _update_exertion(dt: float) -> void:
	var pelvis: int = _role_bone.get(&"pelvis", -1)
	if pelvis < 0:
		return
	var pos := _model.get_bone_global_pose(pelvis).origin
	if _prev_pelvis.is_finite():
		var speed := pos.distance_to(_prev_pelvis) / dt
		if _prev_speed > 1.2 and speed < 0.35 * _prev_speed:
			_exertion = 1.0
			_gasp = 1.0
		_peak = maxf(_peak * exp(-dt / 1.2), speed)
		_prev_speed = speed
	_prev_pelvis = pos
	_gasp = maxf(_gasp - dt, 0.0)
	var target := clampf(_peak * 0.35, 0.0, 1.0)
	_exertion = move_toward(_exertion, target,
			dt * (1.2 if target > _exertion else 0.15))


## Pole clamps: rebuild any knee / elbow bend that goes past its limit or
## onto the wrong side, rotating the bone's global pose about the pole.
func _apply_hinges() -> void:
	for h in _hinges:
		var b: int = h["bone"]
		var p: int = h["parent"]
		var c: int = h["child"]
		var n: Vector3 = h["pole"]
		var joint := _model.get_bone_global_pose(b)
		var parent_pos := _model.get_bone_global_pose(p).origin
		var child_pos := _model.get_bone_global_pose(c).origin
		var pdir := (joint.origin - parent_pos).normalized()
		var bdir := (child_pos - joint.origin).normalized()
		if pdir.length() < 0.5 or bdir.length() < 0.5:
			continue
		var phi := atan2(pdir.cross(bdir).dot(n), pdir.dot(bdir))
		var clamped := clampf(phi, -0.03, float(h["max"]))
		if absf(clamped - phi) < 0.001:
			continue
		var want := Basis(n, clamped) * pdir
		var arc := _arc_quat(bdir, want)
		if arc == Quaternion.IDENTITY:
			continue
		_rotate_bone_global(b, arc)


## Max-angle-from-rest clamps in local space (HairLimit's trick).
func _apply_local_clamps() -> void:
	for e in _local_clamps:
		var b: int = e["bone"]
		var max_a: float = e["max"]
		var rest := _rest_local_q[b]
		var pose := _model.get_bone_pose_rotation(b)
		var angle := rest.angle_to(pose)
		if angle > max_a:
			_model.set_bone_pose_rotation(b, rest.slerp(pose, max_a / angle))


## Breathing: rotate each breath bone about the body's current right
## axis, through its own origin. Inhale lifts the chest forward and up;
## the neck share is negative so the head stays calm.
func _apply_breathing(dt: float) -> void:
	if _breath.is_empty():
		return
	var freq := lerpf(BREATH_REST_HZ, BREATH_HARD_HZ, _exertion)
	_phase += dt * TAU * freq
	var v := sin(_phase)
	var shaped := signf(v) * pow(absf(v), 0.8)
	var depth := lerpf(1.0, 0.6, _exertion) * (1.5 if _gasp > 0.0 else 1.0)
	var thigh_l: int = _role_bone.get(&"thigh_l", -1)
	var thigh_r: int = _role_bone.get(&"thigh_r", -1)
	var right := Vector3.RIGHT
	if thigh_l >= 0 and thigh_r >= 0:
		right = (_model.get_bone_global_pose(thigh_r).origin
				- _model.get_bone_global_pose(thigh_l).origin).normalized()
	if right.length() < 0.5:
		return
	for e in _breath:
		var ang := shaped * depth * BREATH_MAX * float(e["weight"])
		if absf(ang) < 0.00005:
			continue
		_rotate_bone_global(e["bone"], Quaternion(right, ang))


## Rotate one bone's global pose about an axis through its own origin,
## writing the result back as a local pose (rest scale preserved, like
## the bridge's own write-back).
func _rotate_bone_global(b: int, q: Quaternion) -> void:
	var cur := _model.get_bone_global_pose(b)
	var desired := Transform3D(Basis(q) * cur.basis, cur.origin)
	var p := _parent[b]
	var parent_glob := Transform3D.IDENTITY
	if p >= 0 and p < _count:
		parent_glob = _model.get_bone_global_pose(p)
	var local := parent_glob.affine_inverse() * desired
	_model.set_bone_pose_position(b, local.origin)
	_model.set_bone_pose_rotation(b, Quaternion(local.basis.orthonormalized()))
	_model.set_bone_pose_scale(b, _model.get_bone_rest(b).basis.get_scale())


## Shortest-arc quaternion taking direction `from` to direction `to`.
static func _arc_quat(from: Vector3, to: Vector3) -> Quaternion:
	var axis := from.cross(to)
	var d := clampf(from.dot(to), -1.0, 1.0)
	if axis.length() < 0.0001:
		return Quaternion.IDENTITY if d > 0.0 else Quaternion(Vector3.UP, PI)
	return Quaternion(axis.normalized(), acos(d))
