extends Node
## Physics wiring pilot (headless). Run:
##   godot --headless --path . res://tests/physics_ragdoll_pilot_test.tscn
## Wires the in-project standard physics layer (addons/active_ragdoll:
## ActiveRagdoll + RagdollBuilder + RagdollProfile, Jolt engine) onto
## clean in-game bodies NOT in the model fix queue, one girl at a time:
##   Frieren (pilot, Rigify DEF- chain), Katarin (DAZ chain),
##   Lucia Sk1p (ARP chain).
## Per girl it proves, in-engine:
##   1. PRESERVATION BEFORE/AFTER: skeleton bone names + rests and every
##      mesh's blend-shape (morph) list are byte-identical snapshots
##      before wiring and after the full simulation; the GLB file's
##      SHA-256 is unchanged (the layer is additive nodes only).
##   2. The builder creates all 15 humanoid physical bones on her own
##      skeleton's bone names (weight-bearing deform chain per girl).
##   3. REACTION: after start()+collapse() over a floor, the hips body
##      falls, the body settles (hips height stable over the last
##      second), and the thigh's physical body travels with the
##      collapse (the whole chained body simulates, not just the hips).
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

const GIRLS := [
	{
		"slug": "frieren", "glb": "res://models/frieren.glb",
		"height": 12.358,
		"slots": {
			"Hips": "DEF-spine", "Spine": "DEF-spine.001",
			"Chest": "DEF-spine.002", "UpperChest": "DEF-spine.003",
			"Neck": "DEF-spine.004", "Head": "DEF-spine.006",
			"LeftUpperArm": "DEF-upper_arm.L", "LeftLowerArm": "DEF-forearm.L",
			"LeftHand": "DEF-hand.L",
			"RightUpperArm": "DEF-upper_arm.R", "RightLowerArm": "DEF-forearm.R",
			"RightHand": "DEF-hand.R",
			"LeftUpperLeg": "DEF-thigh.L", "LeftLowerLeg": "DEF-shin.L",
			"LeftFoot": "DEF-foot.L", "LeftToes": "DEF-toe.L",
			"RightUpperLeg": "DEF-thigh.R", "RightLowerLeg": "DEF-shin.R",
			"RightFoot": "DEF-foot.R", "RightToes": "DEF-toe.R",
		},
	},
	{
		"slug": "katarin", "glb": "res://models/katarin.glb",
		"height": 1.958,
		"slots": {
			"Hips": "pelvis", "Spine": "abdomenLower",
			"Chest": "abdomenUpper", "UpperChest": "chestLower",
			"Neck": "neckLower", "Head": "head",
			"LeftUpperArm": "lShldrBend", "LeftLowerArm": "lForearmBend",
			"LeftHand": "lHand",
			"RightUpperArm": "rShldrBend", "RightLowerArm": "rForearmBend",
			"RightHand": "rHand",
			"LeftUpperLeg": "lThighBend", "LeftLowerLeg": "leftShin",
			"LeftFoot": "lFoot", "LeftToes": "lToe",
			"RightUpperLeg": "rThighBend", "RightLowerLeg": "rightShin",
			"RightFoot": "rFoot", "RightToes": "rToe",
		},
	},
	{
		"slug": "lucia_sk1p", "glb": "res://models/lucia_sk1p.glb",
		"height": 1.801,
		"slots": {
			"Hips": "DEF-spine", "Spine": "DEF-spine-1",
			"Chest": "DEF-chest", "UpperChest": "DEF-chest-1",
			"Neck": "neck", "Head": "head",
			"LeftUpperArm": "upper_arm.bend.L",
			"LeftLowerArm": "forearm.bend.L", "LeftHand": "hand0.L",
			"RightUpperArm": "upper_arm.bend.R",
			"RightLowerArm": "forearm.bend.R", "RightHand": "hand0.R",
			"LeftUpperLeg": "thigh.bend.L", "LeftLowerLeg": "shin.L",
			"LeftFoot": "foot.L", "LeftToes": "toe.L",
			"RightUpperLeg": "thigh.bend.R", "RightLowerLeg": "shin.R",
			"RightFoot": "foot.R", "RightToes": "toe.R",
		},
	},
]


func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1


func _sha256(path: String) -> String:
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null:
		return ""
	var ctx := HashingContext.new()
	ctx.start(HashingContext.HASH_SHA256)
	while not f.eof_reached():
		ctx.update(f.get_buffer(1 << 20))
	return ctx.finish().hex_encode()


func _largest_skeleton(model: Node) -> Skeleton3D:
	# Mirror fighter_model.gd: the body skeleton is the one with most bones.
	var best: Skeleton3D = null
	for cand in model.find_children("*", "Skeleton3D", true, false):
		var cs := cand as Skeleton3D
		if best == null or cs.get_bone_count() > best.get_bone_count():
			best = cs
	return best


func _snapshot(model: Node) -> Dictionary:
	var snap := {"bones": PackedStringArray(), "rests": [], "morphs": {}}
	var skels := model.find_children("*", "Skeleton3D", true, false)
	if skels.size() > 0:
		var sk := _largest_skeleton(model)
		for i in sk.get_bone_count():
			snap["bones"].append(sk.get_bone_name(i))
			(snap["rests"] as Array).append(sk.get_bone_rest(i))
	for mi in model.find_children("*", "MeshInstance3D", true, false):
		var mesh := (mi as MeshInstance3D).mesh
		if mesh is ArrayMesh:
			var am := mesh as ArrayMesh
			var names := PackedStringArray()
			for i in am.get_blend_shape_count():
				names.append(am.get_blend_shape_name(i))
			snap["morphs"][String(model.get_path_to(mi))] = "|".join(names)
	return snap


func _snap_equal(a: Dictionary, b: Dictionary) -> bool:
	if a["bones"] != b["bones"]:
		return false
	var ra: Array = a["rests"]
	var rb: Array = b["rests"]
	if ra.size() != rb.size():
		return false
	for i in ra.size():
		if ra[i] != rb[i]:
			return false
	return a["morphs"] == b["morphs"]


func _profile_for(slots: Dictionary, unit: float) -> RagdollProfile:
	var tpl := RagdollProfile.humanoid()
	var p := RagdollProfile.new()
	p.bones = {}
	for tpl_name in tpl.bones:
		var spec: Dictionary = (tpl.bones[tpl_name] as Dictionary).duplicate()
		var to: Variant = spec.get("to", 0.15)
		if to is String:
			spec["to"] = String(slots.get(to, to))
		else:
			spec["to"] = float(to) * unit
		spec["radius"] = float(spec.get("radius", 0.05)) * unit
		p.bones[String(slots[tpl_name])] = spec
	return p


func _run_girl(g: Dictionary, floor_body: StaticBody3D) -> void:
	var slug := String(g["slug"])
	var height := float(g["height"])
	var unit := height / 1.75
	var hash_before := _sha256(String(g["glb"]))
	var ps := load(String(g["glb"])) as PackedScene
	check(slug + ": GLB loads", ps != null)
	if ps == null:
		return
	var model := ps.instantiate()
	model.position = Vector3(0, height * 0.35, 0)
	add_child(model)
	await get_tree().process_frame
	await get_tree().process_frame
	var skels := model.find_children("*", "Skeleton3D", true, false)
	check(slug + ": skeleton found", skels.size() > 0)
	if skels.is_empty():
		model.queue_free()
		return
	var skel := _largest_skeleton(model)
	var before := _snapshot(model)
	var profile := _profile_for(g["slots"], unit)
	var ar := ActiveRagdoll.create(skel, profile)
	check(slug + ": builder created 15 physical bones", ar.bones.size() == 15,
		"%d bones" % ar.bones.size())
	var hips_name := String(g["slots"]["Hips"])
	var hips := ar.bones.get(hips_name) as PhysicalBone3D
	check(slug + ": hips body present (" + hips_name + ")", hips != null)
	var thigh_pb := ar.bones.get(String(g["slots"]["LeftUpperLeg"])) as PhysicalBone3D
	var thigh_build_pos := thigh_pb.global_position if thigh_pb else Vector3.ZERO
	ar.start()
	for i in 12:
		await get_tree().physics_frame
	ar.collapse()
	var y0 := hips.global_position.y if hips else 0.0
	var y240 := 0.0
	for i in 300:
		await get_tree().physics_frame
		if i == 239 and hips:
			y240 = hips.global_position.y
	var y1 := hips.global_position.y if hips else 0.0
	check(slug + ": hips fell under gravity + collapse",
		y1 < y0 - 0.4 * unit, "y %.3f -> %.3f" % [y0, y1])
	check(slug + ": body settled (hips stable over last 1 s)",
		absf(y1 - y240) < 0.05 * unit, "y240 %.3f y300 %.3f" % [y240, y1])
	# Limb-body reaction: the thigh's physical body travelled with the
	# collapse (it is a live Jolt body chained to the hips, not a prop).
	var thigh_travel := 0.0
	if thigh_pb:
		thigh_travel = thigh_pb.global_position.distance_to(thigh_build_pos)
	check(slug + ": thigh physical body reacted (travelled with collapse)",
		thigh_travel > 0.5 * unit, "travel %.3f" % thigh_travel)
	# NOTE (not gated): in these bare test scenes Godot 4.7.2's
	# PhysicalBoneSimulator3D does not write body transforms back into
	# Skeleton3D.get_bone_global_pose (verified with a minimal 2-bone
	# repro, headless and xvfb, both modifier callback modes). The
	# mesh-follow write-back must be re-verified in a full game scene
	# (AnimationPlayer + rendering loop, the addon demo's architecture).
	var thigh_idx := skel.find_bone(String(g["slots"]["LeftUpperLeg"]))
	if thigh_idx >= 0:
		print("INFO ", slug, ": skeleton thigh pose delta vs rest = ",
			skel.get_bone_global_pose(thigh_idx).origin.distance_to(
				skel.get_bone_global_rest(thigh_idx).origin))
	ar.stop()
	var after := _snapshot(model)
	check(slug + ": PRESERVATION bones+rests+morphs identical after wiring+sim",
		_snap_equal(before, after),
		"%d bones, %d morph meshes" % [before["bones"].size(), before["morphs"].size()])
	check(slug + ": GLB file SHA-256 unchanged", _sha256(String(g["glb"])) == hash_before)
	model.queue_free()
	await get_tree().process_frame
	await get_tree().process_frame


func _ready() -> void:
	var floor_body := StaticBody3D.new()
	var floor_shape := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(60, 1, 60)
	floor_shape.shape = box
	floor_body.add_child(floor_shape)
	floor_body.position = Vector3(0, -0.5, 0)
	add_child(floor_body)
	for g in GIRLS:
		await _run_girl(g, floor_body)
	print("PHYSICS RAGDOLL PILOT TEST DONE failures=", failures)
	get_tree().quit(failures)
