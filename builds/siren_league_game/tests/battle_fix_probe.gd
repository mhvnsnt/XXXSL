extends SceneTree
## Probe: dump imported scene structure + Idle track paths + hair
## skeleton bone poses before/after playing Idle. Run under Xvfb.

func _init() -> void:
	call_deferred("_boot")

func _boot() -> void:
	var ps := load("res://models/lucia_sk1p.glb") as PackedScene
	var inst := ps.instantiate()
	root.add_child(inst)
	await process_frame
	await process_frame
	_dump_tree(inst, 0)
	var ap := _find_ap(inst)
	print("[Probe] AP root_node=", ap.root_node, " path=", ap.get_path())
	for lib_name in ap.get_animation_library_list():
		var lib := ap.get_animation_library(lib_name)
		print("[Probe] library '", lib_name, "': ", lib.get_animation_list())
	var idle := ap.get_animation("Idle")
	print("[Probe] Idle tracks: ", idle.get_track_count())
	for t in idle.get_track_count():
		print("[Probe]   track ", t, " type=", idle.track_get_type(t),
			" path=", idle.track_get_path(t))
	var hair_skel := _find_skel_by_bone(inst, "hair ponytail 01")
	var lucia_skel := _find_skel_by_bone(inst, "hip")
	print("[Probe] hair skel=", hair_skel, " lucia skel=", lucia_skel)
	_print_hair(hair_skel, "BEFORE play")
	ap.play("Idle")
	ap.seek(0.0, true)
	ap.pause()
	await process_frame
	await process_frame
	_print_hair(hair_skel, "AFTER Idle@0")
	quit(0)

func _print_hair(skel: Skeleton3D, tag: String) -> void:
	if skel == null:
		print("[Probe] ", tag, ": no hair skeleton")
		return
	for i in skel.get_bone_count():
		var gp := skel.get_bone_global_pose(i)
		print("[Probe] ", tag, " bone ", skel.get_bone_name(i),
			" global origin=", gp.origin)

func _find_ap(n: Node) -> AnimationPlayer:
	if n is AnimationPlayer:
		return n
	for c in n.get_children():
		var f := _find_ap(c)
		if f != null:
			return f
	return null

func _find_skel_by_bone(n: Node, bone: String) -> Skeleton3D:
	if n is Skeleton3D and (n as Skeleton3D).find_bone(bone) != -1:
		return n
	for c in n.get_children():
		var f := _find_skel_by_bone(c, bone)
		if f != null:
			return f
	return null

func _dump_tree(n: Node, depth: int) -> void:
	var pad := ""
	for i in depth:
		pad += "  "
	print("[Probe] ", pad, n.name, " (", n.get_class(), ")")
	for c in n.get_children():
		_dump_tree(c, depth + 1)
