extends SceneTree

func _init() -> void:
	var lib := load("res://modules/fighter3d/assets/animations/UAL1_Standard.glb") as AnimationLibrary
	if lib == null:
		print("LIB FAIL")
		quit(1)
		return
	print("anims: ", lib.get_animation_list())
	for nm in ["Idle_Loop", "Idle_Talking_Loop", "Idle_Loop_02"]:
		if lib.has_animation(nm):
			var a := lib.get_animation(nm)
			print(nm, " len=", a.length, " loop=", a.loop_mode, " tracks=", a.get_track_count())
			var paths: Array[String] = []
			for t in a.get_track_count():
				paths.append(str(a.track_get_path(t)))
			print("  first paths: ", paths.slice(0, 5))
			print("  unique roots: ", _roots(paths))
	quit()

func _roots(paths: Array[String]) -> Array:
	var seen := {}
	for p in paths:
		seen[p.split(":")[0]] = true
	return seen.keys()
