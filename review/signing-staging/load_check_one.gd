extends SceneTree
func _init():
	var p = OS.get_cmdline_user_args()[0]
	if not ResourceLoader.exists(p):
		print("LOADCHECK ", p, " MISSING"); quit(); return
	var r = ResourceLoader.load(p)
	if r == null:
		print("LOADCHECK ", p, " FAIL null"); quit(); return
	var inst = r.instantiate()
	var meshes=0; var bones=0; var blends=0; var stack=[inst]
	while not stack.is_empty():
		var n = stack.pop_back()
		if n is MeshInstance3D and n.mesh != null:
			meshes+=1; blends+=n.mesh.get_blend_shape_count()
		if n is Skeleton3D: bones+=n.get_bone_count()
		for c in n.get_children(): stack.append(c)
	print("LOADCHECK ", p, " PASS meshes=", meshes, " bones=", bones, " blendshapes=", blends)
	quit()
