extends SceneTree
const AuthoredMorphsLib := preload("res://league/authored_morphs.gd")
## Dani Vega D0 visual-gate captures (2026-12-11): all-angle full body +
## zoomed face / crotch / hand crops, framed from skeleton bone positions.
## Run: xvfb-run godot --display-driver x11 --rendering-driver opengl3 \
##   --resolution 900x1200 --path . -s res://shoot_dani_vega.gd

const OUT_DIR := "/home/hatch/workspace/xxxsl-review/signings2"

func _init() -> void:
	_run()

func _run() -> void:
	var world := Node3D.new()
	root.add_child(world)
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.12, 0.13, 0.16)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.75, 0.78, 0.85)
	e.ambient_light_energy = 0.9
	env.environment = e
	world.add_child(env)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -30, 0)
	sun.light_energy = 1.6
	world.add_child(sun)
	var fill := DirectionalLight3D.new()
	fill.rotation_degrees = Vector3(-20, 140, 0)
	fill.light_energy = 0.5
	world.add_child(fill)
	var floor_mesh := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(30, 30)
	floor_mesh.mesh = plane
	var fmat := StandardMaterial3D.new()
	fmat.albedo_color = Color(0.25, 0.26, 0.3)
	floor_mesh.material_override = fmat
	world.add_child(floor_mesh)
	var cam := Camera3D.new()
	cam.fov = 40.0
	world.add_child(cam)
	cam.current = true

	var ps: PackedScene = load("res://models/dani_vega.glb")
	if ps == null:
		printerr("DANI FAIL load")
		quit(1)
		return
	var inst: Node3D = ps.instantiate()
	world.add_child(inst)
	print("DANI MORPHS set=", AuthoredMorphsLib.apply(inst, "dani-vega"))
	await process_frame
	await process_frame
	await process_frame

	var skel: Skeleton3D = _find_skeleton(inst)
	var bones := {}
	for bn in ["head", "pelvis", "Genitals", "hand.L", "hand.R", "foot.L"]:
		if skel != null:
			var idx := skel.find_bone(bn)
			if idx >= 0:
				bones[bn] = skel.global_transform * skel.get_bone_global_pose(idx).origin
	print("DANI BONES ", bones)

	# Full-body all-angle (front is ingame-d0-dani-vega.png via shoot_d0.gd;
	# back/left/right here).
	await _shot(cam, "dani-vega-d0-back.png", Vector3(0, 0.9, -3.4), Vector3(0, 0.9, 0))
	await _shot(cam, "dani-vega-d0-left.png", Vector3(3.4, 0.9, 0), Vector3(0, 0.9, 0))
	await _shot(cam, "dani-vega-d0-right.png", Vector3(-3.4, 0.9, 0), Vector3(0, 0.9, 0))
	# Zoomed crops. Front of model faces +Z in Godot glTF import.
	var head: Vector3 = bones.get("head", Vector3(0, 1.62, 0))
	await _shot(cam, "dani-vega-crop-face.png",
		head + Vector3(0.05, 0.06, 0.55), head + Vector3(0, 0.03, 0))
	var gen: Vector3 = bones.get("Genitals", Vector3(0, 0.92, 0))
	await _shot(cam, "dani-vega-crop-crotch.png",
		gen + Vector3(0, -0.05, 0.5), gen)
	var hl: Vector3 = bones.get("hand.L", Vector3(0.62, 0.95, 0))
	await _shot(cam, "dani-vega-crop-hand_l.png",
		hl + Vector3(0.05, 0.05, 0.45), hl)
	var hr: Vector3 = bones.get("hand.R", Vector3(-0.62, 0.95, 0))
	await _shot(cam, "dani-vega-crop-hand_r.png",
		hr + Vector3(-0.05, 0.05, 0.45), hr)
	print("DANI DONE")
	quit()

func _shot(cam: Camera3D, fname: String, pos: Vector3, target: Vector3) -> void:
	cam.position = pos
	cam.look_at(target, Vector3.UP)
	await process_frame
	await process_frame
	var img := root.get_texture().get_image()
	var err := img.save_png(OUT_DIR + "/" + fname)
	print("DANI SHOT ", fname, " err=", err)

func _find_skeleton(n: Node) -> Skeleton3D:
	# The 329-bone main skeleton (largest), not the hair rig.
	var best: Skeleton3D = null
	var stack: Array[Node] = [n]
	while not stack.is_empty():
		var c: Node = stack.pop_back()
		if c is Skeleton3D:
			var s := c as Skeleton3D
			if best == null or s.get_bone_count() > best.get_bone_count():
				best = s
		for ch in c.get_children():
			stack.append(ch)
	return best
