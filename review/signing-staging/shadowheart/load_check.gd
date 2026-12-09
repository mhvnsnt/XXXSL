extends SceneTree
# Lane A load-check: ResourceLoader-loads models/shadowheart.glb and prints node/bone/morph counts.
func _init():
	var path := "res://models/shadowheart.glb"
	var res = ResourceLoader.load(path)
	if res == null:
		print("LOADCHECK shadowheart FAIL: ResourceLoader returned null for ", path)
		quit(1)
		return
	var inst = res.instantiate()
	var bones := 0
	var morphs := 0
	var meshes := 0
	var stack: Array = [inst]
	while not stack.is_empty():
		var n = stack.pop_back()
		if n is Skeleton3D:
			bones += n.get_bone_count()
		if n is MeshInstance3D and n.mesh != null:
			meshes += 1
			morphs += n.mesh.get_blend_shape_count()
		for c in n.get_children():
			stack.append(c)
	print("LOADCHECK shadowheart PASS nodes=", inst.get_child_count(), " meshes=", meshes, " bones=", bones, " morphs=", morphs)
	quit(0)
