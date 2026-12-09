extends SceneTree
## Probe 2: per-mesh global AABBs at rest and at Fall@0.95 / Idle@0.
## Identifies exactly which mesh instance explodes. Run under Xvfb.

func _init() -> void:
	call_deferred("_boot")

func _boot() -> void:
	var ps := load("res://models/lucia_sk1p.glb") as PackedScene
	var inst := ps.instantiate()
	root.add_child(inst)
	await process_frame
	await process_frame
	_dump_aabbs(inst, "REST")
	var ap := _find_ap(inst)
	ap.play("Idle")
	ap.seek(0.0, true)
	ap.pause()
	await process_frame
	await process_frame
	_dump_aabbs(inst, "Idle@0")
	ap.play("Fall")
	ap.seek(ap.get_animation("Fall").length * 0.95, true)
	ap.pause()
	await process_frame
	await process_frame
	_dump_aabbs(inst, "Fall@0.95")
	quit(0)

func _dump_aabbs(n: Node, tag: String) -> void:
	if n is MeshInstance3D:
		var mi := n as MeshInstance3D
		var aabb := mi.global_transform * mi.get_aabb()
		print("[Probe2] ", tag, " mesh '", mi.name, "' skin=", mi.skin != null,
			" skel=", mi.skeleton, " aabb pos=", aabb.position, " size=", aabb.size)
	for c in n.get_children():
		_dump_aabbs(c, tag)

func _find_ap(n: Node) -> AnimationPlayer:
	if n is AnimationPlayer:
		return n
	for c in n.get_children():
		var f := _find_ap(c)
		if f != null:
			return f
	return null
