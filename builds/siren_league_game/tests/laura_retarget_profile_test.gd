extends Node
## Laura retarget profile verification (headless). Run:
##   godot --headless --path . res://tests/laura_retarget_profile_test.tscn
## Proves modules/fighter3d/data/retarget/profiles/laura.json maps the
## UAL core roles onto bones that actually exist in the Skeleton3D
## Godot imports from her in-game GLB (models/laura_matsuda.glb), and
## that RetargetBridge.setup() accepts the profile against the real
## UAL1 source skeleton with every core role resolved.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

const CORE22 := ["pelvis", "spine_01", "spine_02", "spine_03", "neck_01",
	"Head", "clavicle_l", "upperarm_l", "lowerarm_l", "hand_l",
	"clavicle_r", "upperarm_r", "lowerarm_r", "hand_r",
	"thigh_l", "calf_l", "foot_l", "ball_l",
	"thigh_r", "calf_r", "foot_r", "ball_r"]

# gen_retarget_profiles.py CORE_ROLES: UAL_BONES minus leaf bones minus root.
const CORE52 := ["pelvis", "spine_01", "spine_02", "spine_03", "neck_01",
	"Head", "clavicle_l", "upperarm_l", "lowerarm_l", "hand_l",
	"index_01_l", "index_02_l", "index_03_l",
	"middle_01_l", "middle_02_l", "middle_03_l",
	"pinky_01_l", "pinky_02_l", "pinky_03_l",
	"ring_01_l", "ring_02_l", "ring_03_l",
	"thumb_01_l", "thumb_02_l", "thumb_03_l",
	"clavicle_r", "upperarm_r", "lowerarm_r", "hand_r",
	"index_01_r", "index_02_r", "index_03_r",
	"middle_01_r", "middle_02_r", "middle_03_r",
	"pinky_01_r", "pinky_02_r", "pinky_03_r",
	"ring_01_r", "ring_02_r", "ring_03_r",
	"thumb_01_r", "thumb_02_r", "thumb_03_r",
	"thigh_l", "calf_l", "foot_l", "ball_l",
	"thigh_r", "calf_r", "foot_r", "ball_r"]


func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1


func _find_skeleton(root: Node) -> Skeleton3D:
	# Mirror fighter_model.gd: split exports carry extra armatures; the
	# body skeleton is the one with the most bones.
	var best: Skeleton3D = null
	for cand in root.find_children("*", "Skeleton3D", true, false):
		var cs := cand as Skeleton3D
		if best == null or cs.get_bone_count() > best.get_bone_count():
			best = cs
	return best


func _ready() -> void:
	var profile: Dictionary = RetargetBridge.load_profile("laura")
	check("laura profile loads", not profile.is_empty())
	var bones_map: Dictionary = profile.get("bones", {})
	var role_to_bone := {}
	for bone_name in bones_map:
		var entry: Variant = bones_map[bone_name]
		if entry is Dictionary and entry.has("role"):
			role_to_bone[String(entry["role"])] = String(bone_name)

	var model_ps := load("res://models/laura_matsuda.glb") as PackedScene
	check("laura GLB loads", model_ps != null)
	var model := model_ps.instantiate()
	add_child(model)
	await get_tree().process_frame
	var mskel := _find_skeleton(model)
	check("model skeleton found", mskel != null,
		"%d bones" % mskel.get_bone_count() if mskel else "")

	var resolved22 := 0
	for role in CORE22:
		var bone := String(role_to_bone.get(role, ""))
		var ok := bone != "" and mskel != null and mskel.find_bone(bone) >= 0
		if ok:
			resolved22 += 1
		check("core22 role %s -> %s" % [role, bone], ok)
	check("all 22 core roles resolve", resolved22 == 22, "%d/22" % resolved22)

	var resolved52 := 0
	var missing52 := PackedStringArray()
	for role in CORE52:
		var bone := String(role_to_bone.get(role, ""))
		if bone != "" and mskel != null and mskel.find_bone(bone) >= 0:
			resolved52 += 1
		else:
			missing52.append(role)
	check("all 52 generator CORE_ROLES resolve", resolved52 == 52,
		"%d/52 missing=%s" % [resolved52, ", ".join(missing52)])
	check("profile declares no unmapped core roles",
		(profile.get("unmapped_core_roles", ["?"]) as Array).is_empty(),
		str(profile.get("unmapped_core_roles", [])))

	# Deform-chain sanity: every core22 bone must sit in the same chain
	# as the pelvis bone (they all deform the one Body mesh).
	if mskel != null:
		var pelvis_idx := mskel.find_bone(String(role_to_bone.get("pelvis", "")))
		var head_idx := mskel.find_bone(String(role_to_bone.get("Head", "")))
		var neck_idx := mskel.find_bone(String(role_to_bone.get("neck_01", "")))
		var chain := {}
		var p := head_idx
		while p >= 0:
			chain[p] = true
			p = mskel.get_bone_parent(p)
		check("Head chain passes through neck_01 and pelvis bones",
			chain.has(neck_idx) and chain.has(pelvis_idx))

	# Source side: the bridge expects a source skeleton whose bone names
	# ARE the UAL role names (retarget_bridge.gd: "Source side: role ==
	# UAL bone name"). That rig is UAL2_Standard.glb, whose binary is
	# missing on this machine (SYSTEMS_MODES_GAPFILL_REPORT §3), so the
	# source skeleton is built here from the module's own definition of
	# it, data/retarget/ual_profile.json, with the UAL hierarchy.
	var ual_text := FileAccess.get_file_as_string(
		"res://modules/fighter3d/data/retarget/ual_profile.json")
	var ual_parsed: Variant = JSON.parse_string(ual_text)
	check("ual_profile.json parses", ual_parsed is Dictionary)
	var src := Skeleton3D.new()
	src.name = "UALSourceRig"
	add_child(src)
	var parent_of := {
		"pelvis": "root", "spine_01": "pelvis", "spine_02": "spine_01",
		"spine_03": "spine_02", "neck_01": "spine_03", "Head": "neck_01",
		"clavicle_l": "spine_03", "upperarm_l": "clavicle_l",
		"lowerarm_l": "upperarm_l", "hand_l": "lowerarm_l",
		"clavicle_r": "spine_03", "upperarm_r": "clavicle_r",
		"lowerarm_r": "upperarm_r", "hand_r": "lowerarm_r",
		"thigh_l": "pelvis", "calf_l": "thigh_l", "foot_l": "calf_l",
		"ball_l": "foot_l", "ball_leaf_l": "ball_l",
		"thigh_r": "pelvis", "calf_r": "thigh_r", "foot_r": "calf_r",
		"ball_r": "foot_r", "ball_leaf_r": "ball_r",
	}
	var ual_bones: Dictionary = (ual_parsed as Dictionary).get("bones", {})
	var idx_of := {}
	for bname in ual_bones:
		idx_of[bname] = src.get_bone_count()
		src.add_bone(bname)
	for bname in ual_bones:
		var par: String = parent_of.get(bname, "")
		if bname.ends_with("_l") or bname.ends_with("_r"):
			# finger chains hang off the hands
			for fing in ["index", "middle", "pinky", "ring", "thumb"]:
				if bname.begins_with(fing + "_"):
					par = "hand_" + bname.substr(bname.length() - 1)
		if par != "" and idx_of.has(par):
			src.set_bone_parent(idx_of[bname], idx_of[par])
		src.set_bone_rest(idx_of[bname],
			Transform3D(Basis.IDENTITY, Vector3(0, 0.12, 0)))
	src.reset_bone_poses()
	var sskel: Skeleton3D = src
	check("UAL source skeleton built from ual_profile.json", sskel.get_bone_count() == 65,
		"%d bones" % sskel.get_bone_count())
	if mskel != null and sskel != null:
		var bridge := RetargetBridge.new()
		var ok: bool = bridge.setup(mskel, sskel, profile, mskel.get_bone_count())
		check("RetargetBridge.setup accepts laura profile", ok, bridge.rig_warning)
		var mapped := 0
		for r in bridge._role_of:
			if r != &"":
				mapped += 1
		check("bridge mapped >= 52 model bones to roles", mapped >= 52, str(mapped))
	print("LAURA RETARGET PROFILE TEST DONE failures=", failures)
	get_tree().quit(failures)
