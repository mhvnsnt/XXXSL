extends SceneTree
## Probe 3: flag bones whose GLOBAL pose basis is not a pure rotation
## (column lengths != 1) at rest and under animation. Run under Xvfb.

func _init() -> void:
	call_deferred("_boot")

func _boot() -> void:
	var ps := load("res://models/lucia_sk1p.glb") as PackedScene
	var inst := ps.instantiate()
	root.add_child(inst)
	await process_frame
	await process_frame
	var skel := _find_skel(inst)
	_check(skel, "REST")
	var ap := _find_ap(inst)
	for clip in ["Idle", "Jog_Fwd", "Fall"]:
		ap.play(clip)
		ap.seek(ap.get_animation(clip).length * 0.33, true)
		ap.pause()
		await process_frame
		await process_frame
		_check(skel, clip + "@0.33")
	quit(0)

func _check(skel: Skeleton3D, tag: String) -> void:
	var bad := []
	for i in skel.get_bone_count():
		var b := skel.get_bone_global_pose(i).basis
		var lens := [b.x.length(), b.y.length(), b.z.length()]
		for l in lens:
			if l < 0.95 or l > 1.05:
				bad.append("%s lens=%s" % [skel.get_bone_name(i),
					"%.2f/%.2f/%.2f" % lens])
				break
	print("[Probe3] ", tag, " non-rigid bones: ", bad.size())
	for b in bad:
		print("[Probe3]   ", b)

func _find_ap(n: Node) -> AnimationPlayer:
	if n is AnimationPlayer:
		return n
	for c in n.get_children():
		var f := _find_ap(c)
		if f != null:
			return f
	return null

func _find_skel(n: Node) -> Skeleton3D:
	if n is Skeleton3D:
		return n
	for c in n.get_children():
		var f := _find_skel(c)
		if f != null:
			return f
	return null
