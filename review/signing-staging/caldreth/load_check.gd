extends SceneTree

# Load-check: ResourceLoader-loads one GLB, instantiates it, prints counts.
# Usage: godot --headless --path <project> --script <this file> -- <res:// path>

func _init() -> void:
	var args := OS.get_cmdline_user_args()
	if args.is_empty():
		print("LOADCHECK FAIL no path arg")
		quit(1)
		return
	var path: String = args[0]
	var res: Resource = ResourceLoader.load(path)
	if res == null:
		print("LOADCHECK FAIL could not load ", path)
		quit(1)
		return
	var scene := res as PackedScene
	if scene == null:
		print("LOADCHECK FAIL not a PackedScene: ", path)
		quit(1)
		return
	var root := scene.instantiate()
	var meshes := 0
	var blend_shapes := 0
	var skeletons := 0
	var bones := 0
	var stack: Array = [root]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is MeshInstance3D:
			meshes += 1
			var m := (n as MeshInstance3D).mesh
			if m != null:
				blend_shapes += m.get_blend_shape_count()
		if n is Skeleton3D:
			skeletons += 1
			bones += (n as Skeleton3D).get_bone_count()
		for c in n.get_children():
			stack.append(c)
	print("LOADCHECK PASS ", path, " mesh_instances=", meshes, " blend_shapes=", blend_shapes, " skeletons=", skeletons, " bones=", bones)
	quit(0)
