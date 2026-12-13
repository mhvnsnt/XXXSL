class_name RagdollBlend
extends RefCounted

## GAP 3 — KNOCKDOWN FOLD.
##
## The clips' own knockdown pose is a held frame: the body goes down in
## one authored shape and stays rigid in it. This layer gives the downed
## body real physics so it settles and folds on the mat instead of
## planking: a PhysicalBoneSimulator3D (built by the vendored
## godot-active-ragdoll builder, MIT) over the model's core bones,
## blended in only while she is down and back out for the get-up.
##
## Bone names come from HER OWN retarget profile: the humanoid ragdoll
## template is translated role-by-role into her bone names. No bone is
## renamed, no clip is touched — the same mapping-profile rule as the
## retarget bridge. The physical bones collide only with the stage
## (layer 1); the fighters themselves are code-driven Node3Ds with no
## physics bodies, so nothing else can shove the ragdoll.
##
## The blend is the simulator's modifier influence: it ramps up as she
## lands, holds below 1.0 so the clip pose still anchors the body (no
## drift, no sinking through the mat), and ramps out across the get-up.

const MAX_INFLUENCE := 0.85
const RISE_RATE := 5.0 # influence per second, going down
const FALL_RATE := 2.8 # influence per second, getting up
const BONE_LAYER := 1 << 10
const STAGE_MASK := 1

var simulator: PhysicalBoneSimulator3D
var ok := false
var _influence := 0.0
var _target := 0.0
var _bones: Array[PhysicalBone3D] = []


## Build the ragdoll for one fighter from her retarget profile.
## Returns false (layer skipped) when too few core roles are mapped.
func setup(model: Skeleton3D, profile: Dictionary) -> bool:
	var role_bone := {} # role -> her bone name
	var bones_map: Dictionary = profile.get("bones", {})
	for bone_name in bones_map:
		var e: Variant = bones_map[bone_name]
		if typeof(e) == TYPE_DICTIONARY and e.has("role"):
			role_bone[String(e["role"])] = String(bone_name)
	var specs := {}
	# Spine chain: each present role's capsule runs to the next present
	# role; the head ends in a fixed-length capsule.
	var chain := ["pelvis", "spine_01", "spine_02", "spine_03", "neck_01", "Head"]
	var spine_specs := {
		"pelvis": {"radius": 0.12, "mass": 11.0, "joint": "", "limits": [], "group": "spine"},
		"spine_01": {"radius": 0.11, "mass": 7.0, "joint": "cone", "limits": [20, 15], "group": "spine"},
		"spine_02": {"radius": 0.11, "mass": 7.0, "joint": "cone", "limits": [15, 12], "group": "spine"},
		"spine_03": {"radius": 0.12, "mass": 8.0, "joint": "cone", "limits": [12, 10], "group": "spine"},
		"neck_01": {"radius": 0.05, "mass": 1.5, "joint": "cone", "limits": [30, 25], "group": "head"},
		"Head": {"radius": 0.10, "mass": 5.0, "joint": "cone", "limits": [40, 45], "group": "head"},
	}
	var present: Array[String] = []
	for role in chain:
		if role_bone.has(role):
			present.append(role)
	if present.size() < 3 or not role_bone.has("pelvis"):
		return false
	for k in present.size():
		var role := present[k]
		var spec: Dictionary = (spine_specs[role] as Dictionary).duplicate()
		if role == "Head":
			spec["to"] = 0.18
		elif k + 1 < present.size():
			spec["to"] = role_bone[present[k + 1]]
		else:
			spec["to"] = 0.15
		specs[role_bone[role]] = spec
	# Arms and legs.
	for side in ["l", "r"]:
		var ua: String = role_bone.get("upperarm_" + side, "")
		var la: String = role_bone.get("lowerarm_" + side, "")
		var ha: String = role_bone.get("hand_" + side, "")
		if ua != "" and la != "":
			specs[ua] = {"to": la, "radius": 0.05, "mass": 2.5, "joint": "cone",
					"limits": [95, 40], "hang": 40.0, "group": "arms"}
			specs[la] = {"to": ha if ha != "" else 0.22, "radius": 0.045, "mass": 1.6,
					"joint": "hinge", "limits": [0, 140], "group": "arms"}
		var th: String = role_bone.get("thigh_" + side, "")
		var ca: String = role_bone.get("calf_" + side, "")
		var fo: String = role_bone.get("foot_" + side, "")
		var ba: String = role_bone.get("ball_" + side, "")
		if th != "" and ca != "":
			specs[th] = {"to": ca, "radius": 0.075, "mass": 9.0, "joint": "cone",
					"limits": [55, 20], "group": "legs"}
			specs[ca] = {"to": fo if fo != "" else 0.35, "radius": 0.055, "mass": 4.0,
					"joint": "hinge", "limits": [0, 140], "group": "legs"}
		if fo != "":
			specs[fo] = {"to": ba if ba != "" else 0.14, "radius": 0.045, "mass": 1.0,
					"joint": "cone", "limits": [25, 10], "group": "legs"}
	if specs.size() < 10:
		return false
	var rp := RagdollProfile.new()
	rp.bones = specs
	rp.friction = 0.9
	rp.linear_damp = 0.15
	rp.angular_damp = 0.9
	var res := RagdollBuilder.build(model, rp, "KnockdownRagdoll")
	if res == null or res.simulator == null:
		return false
	simulator = res.simulator
	for bone_name in res.bones:
		var pb := res.bones[bone_name] as PhysicalBone3D
		if pb:
			pb.collision_layer = BONE_LAYER
			pb.collision_mask = STAGE_MASK
			_bones.append(pb)
	simulator.active = false
	simulator.influence = 0.0
	ok = true
	return true


## Fighter-facing switch: true while she is down on the mat.
func set_down(down: bool) -> void:
	_target = MAX_INFLUENCE if down else 0.0


## Advance the blend. Call every rendered frame.
func update(delta: float) -> void:
	if not ok or simulator == null:
		return
	var rate := RISE_RATE if _target > _influence else FALL_RATE
	_influence = move_toward(_influence, _target, rate * maxf(delta, 0.0))
	simulator.influence = _influence
	var should_run := _influence > 0.003
	if should_run and not simulator.active:
		simulator.active = true
	elif not should_run and simulator.active:
		simulator.active = false
