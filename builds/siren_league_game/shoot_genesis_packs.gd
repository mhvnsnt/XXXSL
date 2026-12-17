extends SceneTree
## Genesis packs wiring proof: dials on/off front+side, AC breast anim frames.
## Run from siren_league_game with models copied in:
## xvfb-run godot --display-driver x11 --rendering-driver opengl3 --resolution 700x1050 --path . -s res://shoot_genesis_packs.gd
const OUT := "/home/hatch/workspace/genesis-wiring-dec17/proof"
var world: Node3D
var cam: Camera3D

func _init() -> void:
	_run()

func _stage() -> void:
	world = Node3D.new(); root.add_child(world)
	var env := WorldEnvironment.new(); var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.12, 0.13, 0.16)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.8, 0.82, 0.88); e.ambient_light_energy = 1.0
	env.environment = e; world.add_child(env)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-35, -30, 0); sun.light_energy = 1.2
	world.add_child(sun)
	cam = Camera3D.new(); cam.fov = 40; world.add_child(cam)

func _load(path: String) -> Node3D:
	var doc := GLTFDocument.new(); var state := GLTFState.new()
	var err := doc.append_from_file(path, state)
	if err != OK:
		push_error("load fail " + path + " " + str(err)); return null
	var node := doc.generate_scene(state) as Node3D
	world.add_child(node)
	return node

func _set_dials(model: Node, dials: Dictionary) -> int:
	var count := 0
	var stack: Array = [model]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is MeshInstance3D:
			var mi := n as MeshInstance3D
			if mi.mesh:
				for i in mi.mesh.get_blend_shape_count():
					var nm := String(mi.mesh.get_blend_shape_name(i))
					if dials.has(nm):
						mi.set_blend_shape_value(i, float(dials[nm])); count += 1
		for c in n.get_children(): stack.append(c)
	return count

func _shot(name: String, side: bool = false, close: bool = false) -> void:
	if close:
		cam.position = Vector3(0.55, 1.35, 0.85) if side else Vector3(0, 1.35, 1.05)
		cam.look_at(Vector3(0, 1.28, 0))
	elif side:
		cam.position = Vector3(3.4, 0.95, 0); cam.look_at(Vector3(0, 0.9, 0))
	else:
		cam.position = Vector3(0, 0.95, 3.4); cam.look_at(Vector3(0, 0.9, 0))
	await process_frame; await process_frame
	var img := root.get_texture().get_image()
	img.save_png(OUT + "/" + name + ".png")
	print("SHOT ", name)

func _run() -> void:
	_stage()
	# --- G8 creator pilot + pack dials
	var g8: Node3D = null
	if not ("g9only" in OS.get_cmdline_user_args()):
		g8 = _load("/home/hatch/workspace/genesis-wiring-dec17/out/creator_pilot_eirie_genesis_packs_compact.glb")
	if g8:
		_set_dials(g8, {"tpl_body_eirie": 1.0, "tpl_face_nanami": 1.0})
		await _shot("g8_pilot_dials_off_front")
		var n := _set_dials(g8, {"Fitness base body morph-0xa615922": 1.0, "Fitness Fake Boobs Morph": 1.0, "Fitness Fake Butts Morph": 1.0})
		print("g8 fitness dials set ", n)
		await _shot("g8_fitness_on_front")
		await _shot("g8_fitness_on_side", true)
		_set_dials(g8, {"Fitness base body morph-0xa615922": 0.0, "Fitness Fake Boobs Morph": 0.0, "Fitness Fake Butts Morph": 0.0,
			"Ginzyu Body-0xaa96ac9": 1.0, "Ginzyu Head-0xaa96a82": 1.0})
		await _shot("g8_ginzyu_on_front")
		_set_dials(g8, {"Ginzyu Body-0xaa96ac9": 0.0, "Ginzyu Head-0xaa96a82": 0.0,
			"Samantha Body Morph-0xa9a7b45": 1.0, "Samantha Head Morph-0xa9a7b45": 1.0})
		await _shot("g8_samantha_on_front")
		# AC breast animation: pectoral bone rotation/x spline (degrees)
		_set_dials(g8, {"Samantha Body Morph-0xa9a7b45": 0.0, "Samantha Head Morph-0xa9a7b45": 0.0})
		var skels: Array = []
		var stack: Array = [g8]
		while not stack.is_empty():
			var nd: Node = stack.pop_back()
			if nd is Skeleton3D: skels.append(nd)
			for c in nd.get_children(): stack.append(c)
		var curve := [[0.0,0.0],[0.1,7.64],[0.133,8.55],[0.2,-0.76],[0.267,-9.31],[0.333,-2.68],[0.4,4.72],[0.5,0.37],[0.6,-5.65],[0.7,-2.98],[0.8,1.15],[0.867,2.53],[1.0,0.0]]
		for fi in 48:
			var t := float(fi) / 47.0
			var deg := 0.0
			for k in curve.size() - 1:
				if t >= curve[k][0] and t <= curve[k+1][0]:
					deg = lerpf(curve[k][1], curve[k+1][1], (t - curve[k][0]) / maxf(curve[k+1][0] - curve[k][0], 0.001))
			for sk in skels:
				for bn in ["lPectoral", "rPectoral"]:
					var bi: int = (sk as Skeleton3D).find_bone(bn)
					if bi >= 0:
						(sk as Skeleton3D).set_bone_pose_rotation(bi, Quaternion(Vector3.RIGHT, deg_to_rad(deg)))
			await _shot("ac_breast_%02d" % fi, true, true)
		g8.queue_free(); await process_frame
	# --- G9 morphlib v2
	var g9 := _load("/home/hatch/workspace/genesis-wiring-dec17/out/genesis9_morphlib_v2_compact.glb")
	if g9:
		await _shot("g9_morphlib_dials_off_front")
		var n2 := _set_dials(g9, {"Amana": 1.0})
		print("g9 amana set ", n2)
		await _shot("g9_amana_on_front")
		_set_dials(g9, {"Amana": 0.0, "IMPLANTS": 1.0, "Big 3": 1.0})
		await _shot("g9_implants_clothedchest_on_front")
		await _shot("g9_implants_clothedchest_on_side", true)
		_set_dials(g9, {"IMPLANTS": 0.0, "Big 3": 0.0, "Samantha Body Morph-0xa9a7f48": 1.0, "Samantha Head Morph-0xa9a7f48": 1.0})
		await _shot("g9_samantha_on_front")
		_set_dials(g9, {"Samantha Body Morph-0xa9a7f48": 0.0, "Samantha Head Morph-0xa9a7f48": 0.0,
			"fem saria": 1.0, "g9 femenine boobs": 1.0, "g9 femenine thick booty": 1.0})
		await _shot("g9_kemel_on_front")
		await _shot("g9_kemel_on_side", true)
	var top := _load("/home/hatch/workspace/genesis-wiring-dec17/out/topa2_g9_piece.glb")
	if top and g9:
		_set_dials(g9, {"fem saria": 0.0, "g9 femenine boobs": 0.0, "g9 femenine thick booty": 0.0})
		await _shot("g9_topa2_worn_front", false, true)
		await _shot("g9_topa2_worn_side", true, true)
	print("PROOF DONE")
	quit()
