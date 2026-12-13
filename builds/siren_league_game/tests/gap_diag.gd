extends Node
## FIGHT GAP DIAGNOSTIC — measures, per fighter, the pose facts behind the
## six FIGHT_COMPARISON gaps: guard arm carriage + idle sway + head pitch
## (gap 1/4), knee flexion in crouch + knockdown hold (gaps 2/3), leg
## lengths + stance-foot speeds (gap 5). No fight scene: FighterModels are
## stepped by hand at 60 Hz, exactly like the capture runners.
## Run: xvfb-run godot --path . res://tests/gap_diag.tscn
## Env: DIAG_IDS="jin,laura,karlach" (default), DIAG_OUT=<dir for json>

const STEP := 1.0 / 60.0
var _out := {}

func _ready() -> void:
	var gs = get_node("/root/GameState")
	var want := ["jin", "laura", "karlach"]
	var env_ids := OS.get_environment("DIAG_IDS")
	if env_ids != "":
		want = env_ids.split(",")
	var datas := {}
	var all_ids := []
	for c in gs.roster:
		all_ids.append(String(c.id))
		if String(c.id) in want:
			datas[String(c.id)] = c
	print("DIAG roster size=", gs.roster.size(), " ids=", all_ids)
	# Animation library listing (from the first model built).
	var first := true
	for id in want:
		if not datas.has(id):
			print("DIAG MISSING roster id: ", id)
			continue
		var model := FighterModel.new()
		add_child(model)
		model.build(datas[id])
		if first:
			first = false
			var libs := {}
			for lib_name in model.player.get_animation_library_list():
				var lib := model.player.get_animation_library(lib_name)
				var names := []
				for a in lib.get_animation_list():
					names.append("%s(%.2f)" % [a, lib.get_animation(a).length])
				libs[String(lib_name)] = names
			_out["libraries"] = libs
			print("DIAG libraries: ", JSON.stringify(libs))
		_out[id] = _measure(model, id)
		print("DIAG ", id, ": ", JSON.stringify(_out[id]))
		model.queue_free()
		await get_tree().process_frame
	var out_dir := OS.get_environment("DIAG_OUT")
	if out_dir == "":
		out_dir = "/tmp/gap_diag"
	DirAccess.make_dir_recursive_absolute(out_dir)
	var f := FileAccess.open(out_dir + "/diag.json", FileAccess.WRITE)
	f.store_string(JSON.stringify(_out, "\t"))
	print("DIAG DONE -> ", out_dir + "/diag.json")
	get_tree().quit(0)


func _role_bone(model: FighterModel, profile: Dictionary, role: String) -> int:
	var bones: Dictionary = profile.get("bones", {})
	for bone_name in bones:
		var e: Variant = bones[bone_name]
		if typeof(e) == TYPE_DICTIONARY and e.get("role", "") == role:
			var idx := model.skeleton.find_bone(bone_name)
			if idx < 0 and String(bone_name).contains(":"):
				idx = model.skeleton.find_bone(String(bone_name).replace(":", "_"))
			return idx
	return -1


func _gp(model: FighterModel, idx: int) -> Transform3D:
	return model.skeleton.get_bone_global_pose(idx)


func _measure(model: FighterModel, id: String) -> Dictionary:
	var sk := model.skeleton
	var profile := RetargetBridge.load_profile(id)
	var r := {}
	var roles := {}
	for role in ["pelvis", "spine_01", "spine_02", "spine_03", "neck_01", "Head",
			"upperarm_l", "lowerarm_l", "hand_l", "upperarm_r", "lowerarm_r", "hand_r",
			"thigh_l", "calf_l", "foot_l", "ball_l", "thigh_r", "calf_r", "foot_r", "ball_r",
			"clavicle_l", "clavicle_r"]:
		roles[role] = _role_bone(model, profile, role)
	r["roles_found"] = roles.values().count(-1) == 0
	# Leg length (rest): thigh origin -> calf origin -> foot origin.
	sk.force_update_all_bone_transforms()
	var leg := 0.0
	for chain in [["thigh_l", "calf_l", "foot_l"], ["thigh_r", "calf_r", "foot_r"]]:
		var a := sk.get_bone_global_rest(roles[chain[0]]).origin
		var b := sk.get_bone_global_rest(roles[chain[1]]).origin
		var c := sk.get_bone_global_rest(roles[chain[2]]).origin
		leg = maxf(leg, a.distance_to(b) + b.distance_to(c))
	r["leg_len"] = leg
	r["pelvis_rest_y"] = sk.get_bone_global_rest(roles["pelvis"]).origin.y
	# --- Guard idle: 5 s, sample sway + arm carriage + head pitch. ---
	var pelvis_pts: Array[Vector3] = []
	var arm_samples := []
	var head_pitch: Array[float] = []
	for step in 300:
		model.show_clip(&"fight/guard", -1.0, 1.0, STEP)
		if step % 10 == 0:
			sk.force_update_all_bone_transforms()
			pelvis_pts.append(_gp(model, roles["pelvis"]).origin)
			arm_samples.append(_arm_stats(model, roles))
			head_pitch.append(_head_pitch(model, roles))
	r["guard"] = {
		"pelvis_sway_x": _std(pelvis_pts, 0), "pelvis_sway_z": _std(pelvis_pts, 2),
		"pelvis_bob_y": _std(pelvis_pts, 1),
		"arm": _avg_arms(arm_samples), "head_pitch_deg": _avg(head_pitch)}
	# --- Walk: stance-foot speed at playback 1.0 (gap 5). ---
	r["walk"] = _walk_stats(model, roles)
	# --- Crouch: max knee flexion (gap 2). ---
	r["crouch_knee_deg"] = _max_knee(model, roles, &"fight/crouch_guard", 120)
	# --- Knockdown hold: hip/knee flexion in the held last frame (gap 3). ---
	model.show_clip(&"ual2/Hit_Knockback", model.clip_length(&"ual2/Hit_Knockback"), 1.0, STEP)
	sk.force_update_all_bone_transforms()
	r["knockdown"] = {
		"knee_l": _knee_deg(model, roles, "l"), "knee_r": _knee_deg(model, roles, "r"),
		"pelvis_y": _gp(model, roles["pelvis"]).origin.y}
	# --- GAP 0 root motion: source truth -> model skeleton -> world. ---
	r["rootmotion"] = _rootmotion(model, roles)
	return r


func _world_pelvis_y(model: FighterModel, roles: Dictionary) -> float:
	var sk := model.skeleton
	sk.force_update_all_bone_transforms()
	var p := _gp(model, roles["pelvis"]).origin
	return (sk.global_transform * p).y


func _rootmotion(model: FighterModel, roles: Dictionary) -> Dictionary:
	var out := {}
	var bridge = model.get("_bridge")
	var src_sk: Skeleton3D = bridge.get("_source") if bridge else null
	var kd_len := model.clip_length(&"ual2/Hit_Knockback")
	for i in 30: # settle the cross-fade onto the held last frame
		model.show_clip(&"ual2/Hit_Knockback", kd_len, 1.0, STEP)
	if src_sk:
		src_sk.force_update_all_bone_transforms()
		var sp := src_sk.find_bone("pelvis")
		var sr := src_sk.find_bone("root")
		if sp >= 0:
			out["src_pelvis_y"] = src_sk.get_bone_global_pose(sp).origin.y
			out["src_pelvis_rest_y"] = src_sk.get_bone_global_rest(sp).origin.y
		if sr >= 0:
			var rp := src_sk.get_bone_global_pose(sr)
			out["src_root_y"] = rp.origin.y
			out["src_root_pitch_deg"] = rad_to_deg(rp.basis.get_euler().x)
	out["kd_pelvis_skel_y"] = _gp(model, roles["pelvis"]).origin.y
	out["kd_pelvis_world_y"] = _world_pelvis_y(model, roles)
	var body: Node3D = model.get("_body")
	out["kd_body_lift_y"] = body.position.y if body else -1.0
	# Get-up: world pelvis at the first frame (mat level) and the last (standing).
	var lay_len := model.clip_length(&"ual2/LayToIdle")
	for i in 10:
		model.show_clip(&"ual2/LayToIdle", 0.05, 1.0, STEP)
	out["getup_start_world_y"] = _world_pelvis_y(model, roles)
	if body:
		out["getup_start_lift_y"] = body.position.y
	for i in 30:
		model.show_clip(&"ual2/LayToIdle", lay_len, 1.0, STEP)
	out["getup_end_world_y"] = _world_pelvis_y(model, roles)
	if body:
		out["getup_end_lift_y"] = body.position.y
	# Guard world height for reference (standing pelvis in world units).
	for i in 30:
		model.show_clip(&"fight/guard", -1.0, 1.0, STEP)
	out["guard_world_y"] = _world_pelvis_y(model, roles)
	return out


func _arm_stats(model: FighterModel, roles: Dictionary) -> Dictionary:
	# Angle of each upper arm from straight-down, and fist height vs shoulder.
	var out := {}
	for side in ["l", "r"]:
		var ua := _gp(model, roles["upperarm_" + side]).origin
		var la := _gp(model, roles["lowerarm_" + side]).origin
		var hand := _gp(model, roles["hand_" + side]).origin
		var dir := (la - ua).normalized()
		out["down_" + side] = rad_to_deg(acos(clampf(dir.dot(Vector3.DOWN), -1.0, 1.0)))
		out["hand_h_" + side] = hand.y - ua.y # fist height relative to shoulder joint
	return out


func _avg_arms(samples: Array) -> Dictionary:
	var out := {}
	for k in ["down_l", "down_r", "hand_h_l", "hand_h_r"]:
		var s := 0.0
		for smp in samples:
			s += float(smp[k])
		out[k] = s / maxf(samples.size(), 1.0)
	return out


func _head_pitch(model: FighterModel, roles: Dictionary) -> float:
	var sk := model.skeleton
	var rest := sk.get_bone_global_rest(roles["Head"])
	var pose := _gp(model, roles["Head"])
	var rf := (-rest.basis.z).normalized()
	var pf := (-pose.basis.z).normalized()
	return rad_to_deg(asin(clampf(pf.y, -1.0, 1.0)) - asin(clampf(rf.y, -1.0, 1.0)))


func _walk_stats(model: FighterModel, roles: Dictionary) -> Dictionary:
	# Play walk_guard at speed 1.0 with the model node still; a foot in its
	# stance phase (near its lowest height) moves backward at the ground
	# speed the clip implies. Report the mean stance speed per foot.
	var sk := model.skeleton
	var prev := {}
	var speeds := {"l": [], "r": []}
	var min_y := {"l": INF, "r": INF}
	var hist := []
	for step in 240:
		model.show_clip(&"fight/walk_guard", -1.0, 1.0, STEP)
		sk.force_update_all_bone_transforms()
		var cur := {}
		for side in ["l", "r"]:
			var p := _gp(model, roles["foot_" + side]).origin
			cur[side] = p
			min_y[side] = minf(min_y[side], p.y)
		hist.append(cur)
		if prev.has("l"):
			for side in ["l", "r"]:
				var p: Vector3 = cur[side]
				if p.y < min_y[side] + 0.03:
					var back: float = ((prev[side] as Vector3).z - p.z) / STEP # model faces -Z; stance foot moves +Z
					if back > 0.05:
						speeds[side].append(back)
		prev = cur
	var out := {}
	for side in ["l", "r"]:
		var arr: Array = speeds[side]
		var s := 0.0
		for v in arr:
			s += float(v)
		out["stance_speed_" + side] = s / maxf(arr.size(), 1.0)
		out["samples_" + side] = arr.size()
	return out


func _knee_deg(model: FighterModel, roles: Dictionary, side: String) -> float:
	var t := _gp(model, roles["thigh_" + side]).origin
	var c := _gp(model, roles["calf_" + side]).origin
	var f := _gp(model, roles["foot_" + side]).origin
	var a := (t - c).normalized()
	var b := (f - c).normalized()
	return 180.0 - rad_to_deg(acos(clampf(a.dot(b), -1.0, 1.0)))


func _max_knee(model: FighterModel, roles: Dictionary, clip: StringName, steps: int) -> float:
	var m := 0.0
	for step in steps:
		model.show_clip(clip, -1.0, 1.0, STEP)
		if step % 5 == 0:
			model.skeleton.force_update_all_bone_transforms()
			m = maxf(m, maxf(_knee_deg(model, roles, "l"), _knee_deg(model, roles, "r")))
	return m


func _std(pts: Array, axis: int) -> float:
	if pts.size() < 2:
		return 0.0
	var mean := 0.0
	for p in pts:
		mean += p[axis]
	mean /= pts.size()
	var v := 0.0
	for p in pts:
		v += (p[axis] - mean) * (p[axis] - mean)
	return sqrt(v / pts.size())


func _avg(a: Array) -> float:
	var s := 0.0
	for v in a:
		s += float(v)
	return s / maxf(a.size(), 1.0)
