extends SceneTree
## Probe: print a GLB's node tree + skeleton, and the UAL Idle_Loop track paths.
## Run: godot --path . -s tests/model_probe.gd -- <glb res path>

func _init() -> void:
	var args := OS.get_cmdline_user_args()
	var path: String = args[0] if args.size() > 0 else "res://models/menat.glb"
	var ps := load(path) as PackedScene
	if ps == null:
		print("PROBE FAIL: cannot load ", path)
		quit(1)
		return
	var inst := ps.instantiate()
	_dump(inst, 0)
	var skel := _find_skel(inst)
	if skel:
		print("SKELETON name=", skel.name, " bones=", skel.get_bone_count())
		var names: Array[String] = []
		for i in mini(30, skel.get_bone_count()):
			names.append(skel.get_bone_name(i))
		print("first bones: ", names)
		for want in ["pelvis", "Head", "upperarm_l", "thigh_l", "spine_01"]:
			print("  has ", want, ": ", skel.find_bone(want) != -1)
	var lib := load("res://modules/fighter3d/assets/animations/UAL1_Standard.glb") as AnimationLibrary
	if lib:
		var idle := lib.get_animation("Idle_Loop")
		print("Idle_Loop length=", idle.length, " tracks=", idle.get_track_count(), " loop_mode=", idle.loop_mode)
		for t in mini(6, idle.get_track_count()):
			print("  track: ", idle.track_get_path(t))
	quit()

func _find_skel(n: Node) -> Skeleton3D:
	if n is Skeleton3D:
		return n
	for c in n.get_children():
		var r := _find_skel(c)
		if r:
			return r
	return null

func _dump(n: Node, depth: int) -> void:
	print("  ".repeat(depth), n.name, " [", n.get_class(), "]")
	for c in n.get_children():
		_dump(c, depth + 1)
