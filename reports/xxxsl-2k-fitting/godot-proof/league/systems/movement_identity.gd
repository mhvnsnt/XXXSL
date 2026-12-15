class_name MovementIdentity
extends SkeletonModifier3D
## Per-character movement identity: additive pose layer over the shared
## default Idle/Walk clips (user-approved default stance, Dec 13 2026).
## Same pattern as WWE 2K stance variants / Tekken character stances and
## UE AnimGraph additive layers: one locomotion set, per-girl posture,
## hip sway/roll, stride length, arm swing, bounce, head carriage, tempo.
## Runs after AnimationPlayer, before skinning. No bones stripped, clips
## untouched; profile values live in animation_profiles.json.
## Skeleton space: facing -Z, pitch=X, yaw=Y, roll=Z (verified in proof).

var profile: Dictionary = {}
var mode := "idle" # "idle" | "walk"
var phase := 0.0 # walk cycle 0..1, set by the locomotion driver
var _touched: Array[int] = []
var _roles := {}

const CANDIDATES := {
	"hip": ["hip", "pelvis"],
	"chest": ["chestUpper", "DEF-chest-1", "chest-1", "chest"],
	"head": ["head"],
	"thigh_l": ["lThighBend", "ThighBend.l", "thigh.bend.L", "thigh.L"],
	"thigh_r": ["rThighBend", "ThighBend.r", "thigh.bend.R", "thigh.R"],
	"arm_l": ["lShldrTwist", "ShldrBend.l", "upper_arm.bend.L", "upper_arm.L"],
	"arm_r": ["rShldrTwist", "ShldrBend.r", "upper_arm.bend.R", "upper_arm.R"],
	# parallel deform chains that also carry mesh weights on DAZ/Rigify rigs
	"arm_l2": ["lShldrBend", "ShldrTwist.l", "upper_arm.bend.twk.L", "upper_arm.twist.L"],
	"arm_r2": ["rShldrBend", "ShldrTwist.r", "upper_arm.bend.twk.R", "upper_arm.twist.R"],
	"thigh_l2": ["leftThighTwist", "ThighTwist.l", "thigh.bend.twk.L", "thigh.twist.L"],
	"thigh_r2": ["rightThighTwist", "ThighTwist.r", "thigh.bend.twk.R", "thigh.twist.R"],
}

func setup(p: Dictionary) -> void:
	profile = p
	var sk := get_skeleton()
	if sk == null:
		return
	for role in CANDIDATES:
		_roles[role] = -1
		for cand in CANDIDATES[role]:
			var idx := sk.find_bone(cand)
			if idx >= 0:
				_roles[role] = idx
				if idx not in _touched:
					_touched.append(idx)
				break
	print("IDENTITY roles=", _roles)

func _rot(role: String, axis: Vector3, deg: float) -> void:
	if absf(deg) < 0.001:
		return
	var idx: int = _roles.get(role, -1)
	if idx < 0:
		return
	var sk := get_skeleton()
	var gp := sk.get_bone_global_pose(idx)
	var rot := Basis(axis, deg_to_rad(deg))
	sk.set_bone_global_pose_override(idx, Transform3D(rot * gp.basis, gp.origin), 1.0, true)

func _lift(role: String, dy: float) -> void:
	if absf(dy) < 0.0001:
		return
	var idx: int = _roles.get(role, -1)
	if idx < 0:
		return
	var sk := get_skeleton()
	var gp := sk.get_bone_global_pose(idx)
	sk.set_bone_global_pose_override(idx, Transform3D(gp.basis, gp.origin + Vector3(0, dy, 0)), 1.0, true)

func _process_modification() -> void:
	var sk := get_skeleton()
	if sk == null or profile.is_empty():
		return
	if _roles.is_empty():
		setup(profile) # get_skeleton() is null until modifier enters tree
		if _roles.is_empty():
			return
	# clear last frame's overrides first or corrections accumulate
	for idx in _touched:
		sk.set_bone_global_pose_override(idx, Transform3D.IDENTITY, 0.0, false)
	var t := Time.get_ticks_msec() / 1000.0
	# constant carriage: posture + head, idle and walk alike
	_rot("chest", Vector3.RIGHT, float(profile.get("posture_pitch_deg", 0.0)))
	_rot("head", Vector3.RIGHT, float(profile.get("head_pitch_deg", 0.0)))
	_rot("head", Vector3.BACK, float(profile.get("head_tilt_deg", 0.0)))
	if mode == "walk":
		var s := sin(TAU * phase)
		var c := cos(TAU * phase)
		_rot("hip", Vector3.UP, float(profile.get("hip_sway_deg", 0.0)) * s)
		_rot("hip", Vector3.BACK, float(profile.get("hip_roll_deg", 0.0)) * c)
		_rot("chest", Vector3.UP, -float(profile.get("chest_counter_deg", 0.0)) * s)
		var stride := float(profile.get("stride_add_deg", 0.0))
		_rot("thigh_l", Vector3.RIGHT, stride * s)
		_rot("thigh_l2", Vector3.RIGHT, stride * s)
		_rot("thigh_r", Vector3.RIGHT, -stride * s)
		_rot("thigh_r2", Vector3.RIGHT, -stride * s)
		var arm := float(profile.get("arm_swing_add_deg", 0.0))
		_rot("arm_l", Vector3.RIGHT, -arm * s)
		_rot("arm_l2", Vector3.RIGHT, -arm * s)
		_rot("arm_r", Vector3.RIGHT, arm * s)
		_rot("arm_r2", Vector3.RIGHT, arm * s)
		_lift("hip", float(profile.get("bounce_m", 0.0)) * absf(sin(TAU * phase)))
	else:
		var sway := float(profile.get("idle_sway_deg", 0.0)) * sin(TAU * 0.14 * float(profile.get("idle_tempo", 1.0)) * t)
		_rot("hip", Vector3.BACK, sway)
		_rot("chest", Vector3.BACK, -sway * 0.6)
		_rot("head", Vector3.UP, sway * 1.5)
		var w := float(profile.get("stance_width_deg", 0.0))
		_rot("thigh_l", Vector3.BACK, w)
		_rot("thigh_l2", Vector3.BACK, w)
		_rot("thigh_r", Vector3.BACK, -w)
		_rot("thigh_r2", Vector3.BACK, -w)
