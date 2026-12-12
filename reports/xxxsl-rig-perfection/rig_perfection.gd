class_name RigPerfection
extends RefCounted
## XXXSL rig/animation perfection runtime (audit items 4-9,11), pilot-first.
## Analytic two-bone IK (foot plant + hand contact), stride-matched locomotion
## speed, accel lean, blink/look-at face, hair-chain secondary spring.
## Applied AFTER AnimationPlayer advance, via global pose overrides.
## Preservation: never edits skeleton/morphs; overrides cleared each frame first.

var skel: Skeleton3D
var bones := {} # role -> bone idx
var _blink_t := 0.0
var _hair_vel := {}
var foot_slide_cm := 0.0 # measured last plant correction

const ROLES := {
	"pelvis": ["hip", "DEF-hips", "pelvis"],
	"spine": ["chestUpper", "DEF-spine.003", "spine_03", "chestLower"],
	"head": ["head", "DEF-head"],
	"l_thigh": ["lThighBend", "DEF-thigh.L"], "l_shin": ["lShin", "DEF-shin.L"],
	"l_foot": ["lFoot", "DEF-foot.L"],
	"r_thigh": ["rThighBend", "DEF-thigh.R"], "r_shin": ["rShin", "DEF-shin.R"],
	"r_foot": ["rFoot", "DEF-foot.R"],
	"l_upperarm": ["lShldrBend", "DEF-upper_arm.L"], "l_forearm": ["lForearmBend", "DEF-forearm.L"],
	"l_hand": ["lHand", "DEF-hand.L"],
	"r_upperarm": ["rShldrBend", "DEF-upper_arm.R"], "r_forearm": ["rForearmBend", "DEF-forearm.R"],
	"r_hand": ["rHand", "DEF-hand.R"],
	"l_eye": ["lEye", "DEF-eye.L"], "r_eye": ["rEye", "DEF-eye.R"],
}

func setup(s: Skeleton3D) -> Dictionary:
	skel = s
	for role in ROLES:
		for n in ROLES[role]:
			var i := skel.find_bone(n)
			if i >= 0:
				bones[role] = i
				break
	return bones

func clear_overrides() -> void:
	for i in skel.get_bone_count():
		skel.set_bone_global_pose_override(i, Transform3D.IDENTITY, 0.0, false)

func _gpos(role: String) -> Vector3:
	return (skel.global_transform * skel.get_bone_global_pose(bones[role])).origin

func _rotate_global(role: String, q: Quaternion) -> void:
	var i: int = bones[role]
	var gt := skel.global_transform * skel.get_bone_global_pose(i)
	var nt := Transform3D(Basis(q) * gt.basis, gt.origin)
	skel.set_bone_global_pose_override(i, skel.global_transform.affine_inverse() * nt, 1.0, true)

static func _arc(from: Vector3, to: Vector3) -> Quaternion:
	from = from.normalized(); to = to.normalized()
	var d := clampf(from.dot(to), -1.0, 1.0)
	if d > 0.9999: return Quaternion.IDENTITY
	if d < -0.9999:
		var ax := from.cross(Vector3.UP)
		if ax.length() < 0.01: ax = from.cross(Vector3.RIGHT)
		return Quaternion(ax.normalized(), PI)
	return Quaternion(from.cross(to).normalized(), acos(d))

## Analytic two-bone IK: root/mid/end roles, world target, pole direction.
func two_bone_ik(root: String, mid: String, end: String, target: Vector3, pole: Vector3, weight := 1.0) -> float:
	if not (bones.has(root) and bones.has(mid) and bones.has(end)): return -1.0
	var a := _gpos(root); var b := _gpos(mid); var c := _gpos(end)
	var l1 := a.distance_to(b); var l2 := b.distance_to(c)
	var to_t := target - a
	var dist := clampf(to_t.length(), 0.01, (l1 + l2) * 0.999)
	var dir := to_t.normalized()
	var goal := a + dir * dist
	goal = c.lerp(goal, weight)
	# desired mid position (law of cosines, pole side)
	var x := (l1 * l1 - l2 * l2 + dist * dist) / (2.0 * dist)
	var h := sqrt(maxf(l1 * l1 - x * x, 0.0))
	var pole_dir := (pole - dir * pole.dot(dir)).normalized()
	if pole_dir.length() < 0.01: pole_dir = Vector3.FORWARD
	var b_new := a + dir * x + pole_dir * h
	_rotate_global(root, _arc(b - a, b_new - a))
	b = _gpos(mid); c = _gpos(end)
	_rotate_global(mid, _arc(c - b, goal - b))
	return _gpos(end).distance_to(target)

## Foot plant: ground height callable(x,z)->y; weight fades when foot lifts.
func foot_ik(side: String, ground: Callable, ankle_h := 0.09) -> float:
	var foot := side + "_foot"
	if not bones.has(foot): return -1.0
	var p := _gpos(foot)
	var gy: float = ground.call(p.x, p.z) + ankle_h
	var lift := p.y - gy
	var w := clampf(1.0 - lift / 0.40, 0.0, 1.0)
	if w <= 0.01: return lift
	var target := Vector3(p.x, gy, p.z)
	foot_slide_cm = absf(lift) * 100.0
	var fwd := -skel.global_transform.basis.z
	return two_bone_ik(side + "_thigh", side + "_shin", foot, target, fwd, w)

func hand_ik(side: String, target: Vector3, weight := 1.0) -> float:
	var back := skel.global_transform.basis.z - Vector3.UP * 0.4
	return two_bone_ik(side + "_upperarm", side + "_forearm", side + "_hand", target, back, weight)

## Locomotion: speed that matches clip stride (no skating), lean from accel.
static func stride_speed(stride_m: float, clip_len_s: float) -> float:
	return stride_m / maxf(clip_len_s, 0.01)

func accel_lean(accel: float, max_deg := 12.0) -> void:
	if not bones.has("spine"): return
	var ang := deg_to_rad(clampf(accel * 2.2, -max_deg, max_deg))
	var axis := skel.global_transform.basis.x.normalized()
	_rotate_global("spine", Quaternion(axis, ang))

## Face: blink via morphs whose names match; look-at via eye bones.
func blink(meshes: Array, delta: float) -> float:
	_blink_t += delta
	var phase := fmod(_blink_t, 3.7)
	var w := 0.0
	if phase < 0.22: w = sin(phase / 0.22 * PI)
	for mi in meshes:
		if mi is MeshInstance3D:
			for k in mi.get_blend_shape_count():
				var n := String(mi.mesh.get_blend_shape_name(k)).to_lower()
				if "blink" in n or "eyesclosed" in n or "eye_close" in n:
					mi.set_blend_shape_value(k, w)
	return w

func look_at(target: Vector3, max_deg := 22.0) -> void:
	for role in ["l_eye", "r_eye"]:
		if not bones.has(role): continue
		var p := _gpos(role)
		var fwd := -skel.global_transform.basis.z
		var want := (target - p).normalized()
		var q := _arc(fwd, want)
		var lim := deg_to_rad(max_deg)
		if q.get_angle() > lim:
			q = Quaternion(q.get_axis(), lim)
		_rotate_global(role, q)

## Hair/cloth secondary: lag-rotate chain roots against body velocity.
func hair_spring(vel: Vector3, delta: float, stiffness := 6.0) -> int:
	var n := 0
	for i in skel.get_bone_count():
		var name := skel.get_bone_name(i).to_lower()
		if not ("hair" in name or "ponytail" in name or "skirt" in name): continue
		var parent := skel.get_bone_parent(i)
		if parent >= 0 and "hair" in skel.get_bone_name(parent).to_lower(): continue
		n += 1
		var prev: Vector3 = _hair_vel.get(i, Vector3.ZERO)
		var lag := prev.lerp(-vel * 0.06, clampf(delta * stiffness, 0.0, 1.0))
		_hair_vel[i] = lag
		if lag.length() > 0.001:
			var axis := lag.cross(Vector3.UP)
			if axis.length() > 0.001:
				var gt := skel.global_transform * skel.get_bone_global_pose(i)
				var nt := Transform3D(Basis(Quaternion(axis.normalized(), clampf(lag.length(), 0.0, 0.5))) * gt.basis, gt.origin)
				skel.set_bone_global_pose_override(i, skel.global_transform.affine_inverse() * nt, 1.0, true)
	return n
