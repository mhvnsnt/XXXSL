extends SceneTree
## Eirie live-morph pilot captures: default new look, face crop, expression
## extremes, body-dial extreme, back. Morphs set by name on every mesh.
const OUT := "/home/hatch/workspace/xxxsl-rig3-eirie-live/captures"
var world: Node3D
var cam: Camera3D
var inst: Node3D

func _init() -> void:
	_run()

func _set_morphs(vals: Dictionary) -> int:
	var n := 0
	var stack: Array = [inst]
	while stack.size() > 0:
		var node: Node = stack.pop_back()
		if node is MeshInstance3D:
			var mi := node as MeshInstance3D
			for i in mi.get_blend_shape_count():
				var nm := String(mi.mesh.get_blend_shape_name(i))
				mi.set_blend_shape_value(i, float(vals.get(nm, 0.0)))
				n += 1
		for c in node.get_children():
			stack.append(c)
	return n

func _shot(name: String, center: Vector3, dist: float, back := false) -> void:
	var z := center.z - dist if back else center.z + dist
	cam.position = Vector3(center.x, center.y, z)
	cam.look_at(center, Vector3.UP)
	await process_frame
	await process_frame
	await process_frame
	var img := root.get_texture().get_image()
	var err := img.save_png(OUT + "/" + name + ".png")
	print("SHOT ", name, " err=", err)

func _run() -> void:
	world = Node3D.new()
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
	cam = Camera3D.new()
	cam.fov = 40.0
	world.add_child(cam)
	cam.current = true

	var ps: PackedScene = load("res://models/eirie_live.glb")
	if ps == null:
		printerr("FAIL load eirie_live.glb")
		quit(1)
		return
	inst = ps.instantiate()
	world.add_child(inst)
	await process_frame
	await process_frame

	var base := {"tpl_body_eirie": 1.0, "tpl_face_nanami": 1.0}
	print("MORPH SLOTS SET ", _set_morphs(base))
	await process_frame
	# AABB
	var meshes: Array = []
	var stack: Array = [inst]
	while stack.size() > 0:
		var node: Node = stack.pop_back()
		if node is MeshInstance3D:
			meshes.append(node)
			print("MESH ", node.name, " blend_shapes=", (node as MeshInstance3D).get_blend_shape_count())
		for c in node.get_children():
			stack.append(c)
	var box := AABB()
	var first := true
	for mi in meshes:
		var b: AABB = mi.global_transform * mi.get_aabb()
		box = b if first else box.merge(b)
		first = false
	print("AABB ", box)
	floor_mesh.position.y = box.position.y - 0.01
	var center := box.get_center()
	var dist: float = (box.size.y * 0.5) / tan(deg_to_rad(20.0)) * 1.18 + box.size.z
	# Mesh AABB is morph-inflated (2.06 m); head centre measured ~1.60 m.
	var face_center := Vector3(center.x, box.position.y + 1.60, center.z)

	await _shot("eirie-live-front", center, dist)
	await _shot("eirie-live-back", center, dist, true)
	await _shot("eirie-live-face", face_center, 0.55)
	var v := base.duplicate()
	v["expr_smile_open"] = 1.0
	_set_morphs(v)
	await _shot("eirie-live-face-smile", face_center, 0.55)
	v = base.duplicate()
	v["expr_angry"] = 1.0
	_set_morphs(v)
	await _shot("eirie-live-face-angry", face_center, 0.55)
	v = base.duplicate()
	v["body_body_thicker"] = 1.0
	v["body_breasts_huge"] = 1.0
	_set_morphs(v)
	await _shot("eirie-live-body-dial", center, dist)
	# Original Eirie face template piece check
	v = {"tpl_body_eirie": 1.0, "tpl_face_eirie": 1.0}
	_set_morphs(v)
	await _shot("eirie-live-face-original", face_center, 0.55)
	print("CAPTURE DONE")
	quit()
