extends SceneTree
## Parts proof capture: the CGTrader hard gear (sport cycling helmet +
## protective knee pads, converted from the repo-landed masters in
## models/parts/) fitted onto Lucia (Sk1p) at her skeleton's head and
## knee joints, framed front-on like shoot_d0.gd.
## Run: xvfb-run godot --display-driver x11 --rendering-driver opengl3 \
##   --resolution 800x1200 --path . -s res://shoot_parts.gd

const OUT := "/home/hatch/workspace/xxxsl-review/signings2/parts-proof-lucia.png"

func _init() -> void:
	_run()

func _find_bone(skel: Skeleton3D, keys: Array) -> int:
	for key in keys:
		for i in skel.get_bone_count():
			if skel.get_bone_name(i).to_lower() == key:
				return i
	for key in keys:
		for i in skel.get_bone_count():
			if skel.get_bone_name(i).to_lower().contains(key):
				return i
	return -1

func _bone_pos(skel: Skeleton3D, idx: int) -> Vector3:
	return (skel.global_transform * skel.get_bone_global_rest(idx)).origin

func _run() -> void:
	var world := Node3D.new()
	world.name = "PartsStage"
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

	var ps: PackedScene = load("res://models/lucia_sk1p.glb")
	if ps == null:
		printerr("PARTS FAIL load lucia_sk1p.glb")
		quit(1)
		return
	var girl: Node3D = ps.instantiate()
	world.add_child(girl)
	await process_frame
	await process_frame

	var skels: Array = []
	_collect_skel(girl, skels)
	if skels.is_empty():
		printerr("PARTS FAIL no skeleton")
		quit(1)
		return
	var skel := skels[0] as Skeleton3D
	print("PARTS skeleton bones=", skel.get_bone_count())
	var head_i := _find_bone(skel, ["head"])
	var knee_l_i := _find_bone(skel, ["knee_l", "knee.l", "kneel", "leftknee", "knee_left"])
	var knee_r_i := _find_bone(skel, ["knee_r", "knee.r", "kneer", "rightknee", "knee_right"])
	if knee_l_i < 0 or knee_r_i < 0:
		# Fall back to shin/calf bones: their joint origin IS the knee.
		var shin_l := _find_bone(skel, ["shin_l", "shin.l", "calf_l", "calf.l", "lowerleg_l", "leg_l", "leg.l"])
		var shin_r := _find_bone(skel, ["shin_r", "shin.r", "calf_r", "calf.r", "lowerleg_r", "leg_r", "leg.r"])
		knee_l_i = shin_l
		knee_r_i = shin_r
	print("PARTS bones head=", head_i, " knee_l=", knee_l_i, " knee_r=", knee_r_i)
	if head_i < 0 or knee_l_i < 0 or knee_r_i < 0:
		for i in skel.get_bone_count():
			print("PARTS bone ", i, " ", skel.get_bone_name(i))
		printerr("PARTS FAIL bone lookup")
		quit(1)
		return
	var head_pos := _bone_pos(skel, head_i)
	var knee_l_pos := _bone_pos(skel, knee_l_i)
	var knee_r_pos := _bone_pos(skel, knee_r_i)
	# Disambiguate by world X: her left is +X when facing +Z.
	if knee_l_pos.x < knee_r_pos.x:
		var t := knee_l_pos
		knee_l_pos = knee_r_pos
		knee_r_pos = t
	print("PARTS head_pos=", head_pos, " knee_l=", knee_l_pos, " knee_r=", knee_r_pos)

	# Part GLBs are loaded through GLTFDocument (runtime import): they were
	# converted after the editor's import scan, and this route needs no
	# .godot/imported entry.
	var helmet: Node3D = _load_gltf("res://models/parts/cgt_sport_cycling_helmet.glb")
	var pad_l: Node3D = _load_gltf("res://models/parts/cgt_knee_pad_l.glb")
	var pad_r: Node3D = _load_gltf("res://models/parts/cgt_knee_pad_r.glb")
	if helmet == null or pad_l == null or pad_r == null:
		printerr("PARTS FAIL load part glbs")
		quit(1)
		return
	helmet.position = head_pos + Vector3(0, 0.09, 0.005)
	world.add_child(helmet)
	# Fit rotation: the pad masters' convex shell faces -Z as converted;
	# worn, the shell fronts the kneecap, so each pad is yawed 180 degrees.
	pad_l.position = knee_l_pos + Vector3(0, -0.02, 0.012)
	pad_l.rotation.y = PI
	world.add_child(pad_l)
	pad_r.position = knee_r_pos + Vector3(0, -0.02, 0.012)
	pad_r.rotation.y = PI
	world.add_child(pad_r)
	await process_frame
	await process_frame
	await process_frame

	for label in ["helmet", "pad_l", "pad_r"]:
		var part: Node3D = {"helmet": helmet, "pad_l": pad_l, "pad_r": pad_r}[label]
		var pmeshes: Array[MeshInstance3D] = []
		_collect_meshes(part, pmeshes)
		var pbox := AABB()
		var pfirst := true
		for mi in pmeshes:
			var b: AABB = mi.global_transform * mi.get_aabb()
			if pfirst:
				pbox = b
				pfirst = false
			else:
				pbox = pbox.merge(b)
		print("PARTS aabb ", label, " center=", pbox.get_center(), " size=", pbox.size)

	var meshes: Array[MeshInstance3D] = []
	_collect_meshes(girl, meshes)
	var box := AABB()
	var first := true
	for mi in meshes:
		var b: AABB = mi.global_transform * mi.get_aabb()
		if first:
			box = b
			first = false
		else:
			box = box.merge(b)
	if first or box.size.y < 0.1:
		print("PARTS FALLBACK framing raw box=", box)
		box = AABB(Vector3(-1.25, 0.0, -0.3), Vector3(2.5, 1.85, 0.6))
	floor_mesh.position.y = box.position.y - 0.01
	var center := box.get_center()
	var aspect := 800.0 / 1200.0
	var half_fov_rad := deg_to_rad(cam.fov * 0.5)
	var dist_y := (box.size.y * 0.5) / tan(half_fov_rad)
	var dist_x := (box.size.x * 0.5) / (tan(half_fov_rad) * aspect)
	var dist: float = max(dist_y, dist_x) * 1.18 + box.size.z
	cam.position = Vector3(center.x, center.y, center.z + dist)
	cam.look_at(Vector3(center.x, center.y, center.z), Vector3.UP)

	await process_frame
	await process_frame
	var img := root.get_texture().get_image()
	var err := img.save_png(OUT)
	print("PARTS SHOT err=", err, " out=", OUT, " girl_h=", snappedf(box.size.y, 0.01))
	print("PARTS DONE")
	quit()

func _load_gltf(path: String) -> Node3D:
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file(path, state)
	if err != OK:
		printerr("PARTS FAIL gltf ", path, " err=", err)
		return null
	var node := doc.generate_scene(state)
	return node as Node3D

func _collect_skel(n: Node, out: Array) -> void:
	if n is Skeleton3D:
		out.append(n)
	for c in n.get_children():
		_collect_skel(c, out)

func _collect_meshes(n: Node, out: Array[MeshInstance3D]) -> void:
	if n is MeshInstance3D and n.visible:
		out.append(n)
	for c in n.get_children():
		_collect_meshes(c, out)
