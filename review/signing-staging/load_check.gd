extends SceneTree
func _init():
	var paths = ["res://models/valentina.glb","res://models/mandy.glb","res://models/lucia_hobossy.glb","res://models/lucia_sk1p.glb","res://models/vicki.glb","res://models/roku_gifdoozer.glb"]
	for p in paths:
		if not ResourceLoader.exists(p):
			print("LOADCHECK ", p, " MISSING")
			continue
		var r = ResourceLoader.load(p)
		if r == null:
			print("LOADCHECK ", p, " FAIL null resource")
			continue
		var inst = r.instantiate()
		var meshes = 0; var skels = 0; var bones = 0; var blends = 0
		var stack = [inst]
		while not stack.is_empty():
			var n = stack.pop_back()
			if n is MeshInstance3D and n.mesh != null:
				meshes += 1
				blends += n.mesh.get_blend_shape_count()
			if n is Skeleton3D:
				skels += 1; bones += n.get_bone_count()
			for c in n.get_children(): stack.append(c)
		print("LOADCHECK ", p, " PASS meshes=", meshes, " skeletons=", skels, " bones=", bones, " blendshapes=", blends)
	quit()
