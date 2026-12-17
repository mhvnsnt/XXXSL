extends SceneTree
## Eirie cuts proof: full-coverage saved labeled, Pond-style sparse cuts
## pictured individually front/close/side/back, walk + cloth pull.
const OUT := "/home/hatch/workspace/xxxsl-eirie-cuts-clean/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-eirie-cuts-clean/frames"
const Morphs := preload("res://league/authored_morphs.gd")
const Ground := preload("res://grounding_law.gd")
const SpawnWiringLib := preload("res://league/systems/spawn_wiring.gd")
const ClothPull := preload("res://league/systems/cloth_pull.gd")
const Equip := preload("res://league/creation/creator_fit_equip.gd")
var recording := false
var frame_no := 0
var tick := 0
var gate := {"idle_viol": 0, "walk_viol": 0, "frames": 0}
var label: Label
var cam: Camera3D

func _record() -> void:
	if recording and tick % 3 == 0:
		root.get_texture().get_image().save_jpg(FRAMES + "/f%04d.jpg" % frame_no, 0.87)
		frame_no += 1
func _shot(n: String) -> void:
	await process_frame; await process_frame
	print("SHOT ", n, " err=", root.get_texture().get_image().save_png(OUT + "/" + n + ".png"))
func _find(node: Node, type: String, out: Array) -> void:
	if node.is_class(type): out.append(node)
	for c in node.get_children(): _find(c, type, out)
func _hair_scissor(node: Node) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		for si in mi.get_surface_override_material_count():
			var m := mi.get_active_material(si)
			if m is StandardMaterial3D and ("hair" in m.resource_name.to_lower() or "lash" in m.resource_name.to_lower()):
				var d := (m as StandardMaterial3D).duplicate() as StandardMaterial3D
				d.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
				d.alpha_scissor_threshold = 0.08
				mi.set_surface_override_material(si, d)
	for c in node.get_children(): _hair_scissor(c)
func _load_glb(path: String) -> Node3D:
	var doc := GLTFDocument.new(); var state := GLTFState.new()
	print("GLB ", path, " err=", doc.append_from_file(path, state))
	return doc.generate_scene(state) as Node3D
func _spawn(world: Node3D) -> Dictionary:
	var holder := Node3D.new(); holder.rotation.y = PI
	world.add_child(holder)
	var inst := _load_glb("res://models/eirie_live_baked.glb")
	holder.add_child(inst)
	Morphs.apply_for_path(inst, "res://models/eirie_live_baked.glb")
	_hair_scissor(inst)
	var wiring: Dictionary = SpawnWiringLib.attach_all(inst, "eirie", "res://models/eirie_live_baked.glb")
	var skel: Skeleton3D = SpawnWiringLib.body_skeleton(inst)
	var equip = Equip.new()
	equip.setup(holder, inst, skel, "eirie", "res://creator_fit_registry.json")
	var aps: Array = []; _find(inst, "AnimationPlayer", aps)
	return {"holder": holder, "inst": inst, "players": aps, "skel": skel,
		"feet": Ground.find_bones(skel), "wiring": wiring, "equip": equip}
func _play(g: Dictionary, clip: String) -> void:
	for ap in g.players:
		for a in ap.get_animation_list():
			if a == clip or a.ends_with("/" + clip):
				ap.get_animation(a).loop_mode = Animation.LOOP_LINEAR
				ap.play(a); print("PLAY ", a)
func _by_id(equip, slot: String, id: String) -> Dictionary:
	for it in equip.slot_items(slot):
		if String(it.id) == id: return it
	print("MISSING ITEM ", slot, " ", id)
	return {}
func _sample(g: Dictionary, phase: String) -> void:
	var s := Ground.sole_y("eirie", g.skel, g.feet)
	gate.frames += 1
	if phase == "idle":
		if s.stance < -0.02 or s.stance > 0.03: gate.idle_viol += 1
	elif s.stance > 0.04: gate.walk_viol += 1
func _frames(g: Dictionary, n: int, phase: String, cloth = null, pull := -1.0) -> void:
	for t in n:
		tick += 1
		if cloth != null and pull >= 0.0: cloth.set_target(pull)
		await physics_frame
		if cloth != null: cloth.step(1.0 / 60.0)
		_sample(g, phase); _record()

func _run() -> void:
	DirAccess.make_dir_recursive_absolute(OUT)
	DirAccess.make_dir_recursive_absolute(FRAMES)
	var world := Node3D.new(); root.add_child(world)
	var env := WorldEnvironment.new(); var e := Environment.new()
	e.background_mode = Environment.BG_COLOR; e.background_color = Color(0.10, 0.11, 0.14)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.82, 0.84, 0.90); e.ambient_light_energy = 0.8
	e.tonemap_mode = Environment.TONE_MAPPER_ACES
	env.environment = e; world.add_child(env)
	var sun := DirectionalLight3D.new(); sun.rotation_degrees = Vector3(-50, -30, 0)
	sun.light_energy = 1.15; sun.shadow_enabled = true; world.add_child(sun)
	var floor_mi := MeshInstance3D.new(); var plane := PlaneMesh.new()
	plane.size = Vector2(40, 40)
	var fm := StandardMaterial3D.new(); fm.albedo_color = Color(0.24, 0.25, 0.29)
	plane.material = fm; floor_mi.mesh = plane; world.add_child(floor_mi)
	cam = Camera3D.new(); cam.fov = 40.0; world.add_child(cam)
	var layer := CanvasLayer.new(); root.add_child(layer)
	label = Label.new(); label.position = Vector2(24, 18)
	label.add_theme_font_size_override("font_size", 28)
	layer.add_child(label)

	var g := _spawn(world)
	_play(g, "Idle_Loop")
	await _frames(g, 40, "idle")
	Ground.ground("eirie", g.holder, g.skel, g.feet)
	await _frames(g, 20, "idle")
	Ground.ground("eirie", g.holder, g.skel, g.feet)
	var v := Ground.verify("eirie", g.skel, g.feet)
	print("VERIFY stance=", snappedf(v.stance, 0.001), " pass=", v.pass)
	print("SDF contact_deform=", g.wiring.get("contact_deform") != null)
	g.equip.equip("socks", _by_id(g.equip, "socks", "eirie_knee_high_socks"))

	var cuts := [
		["full_coverage", "SAVED CUT: FULL-COVERAGE (DEFAULT BASE FIT)"],
		["pond_sparse_triangle", "POND SPARSE TRIANGLE + HIGH-V THONG"],
		["micro_string", "MICRO TRIANGLE + TIE-SIDE CHEEKY"],
		["bandeau_tanga", "BANDEAU + TANGA"],
		["halter_gstring", "HALTER SCOOP + G-STRING"],
		["teardrop_brazilian", "TEARDROP + BRAZILIAN"],
	]
	recording = true
	for c in cuts:
		var cid: String = c[0]
		label.text = c[1]
		g.equip.equip("top", _by_id(g.equip, "top", "eirie_" + cid + "_top"))
		g.equip.equip("bottom", _by_id(g.equip, "bottom", "eirie_" + cid + "_bottom"))
		print("CUT ", cid, " ", g.equip.equipped_label())
		cam.look_at_from_position(Vector3(0, 1.05, -3.3), Vector3(0, 0.92, 0), Vector3.UP)
		await _frames(g, 90, "idle"); await _shot("cut-" + cid + "-front")
		cam.look_at_from_position(Vector3(0.25, 1.38, -1.45), Vector3(0, 1.22, 0), Vector3.UP)
		await _frames(g, 60, "idle"); await _shot("cut-" + cid + "-close")
		cam.look_at_from_position(Vector3(-2.4, 1.0, -0.4), Vector3(0, 0.88, 0), Vector3.UP)
		await _frames(g, 90, "idle"); await _shot("cut-" + cid + "-side")
		cam.look_at_from_position(Vector3(0.3, 1.0, 2.6), Vector3(0, 0.9, 0), Vector3.UP)
		await _frames(g, 90, "idle"); await _shot("cut-" + cid + "-back")

	# walk + cloth pull on Pond sparse cut
	label.text = "POND SPARSE cut: walk + cloth pull/release"
	g.equip.equip("top", _by_id(g.equip, "top", "eirie_pond_sparse_triangle_top"))
	g.equip.equip("bottom", _by_id(g.equip, "bottom", "eirie_pond_sparse_triangle_bottom"))
	_play(g, "Walk_Loop")
	cam.look_at_from_position(Vector3(0.9, 1.1, -3.2), Vector3(0, 0.92, 0), Vector3.UP)
	await _frames(g, 180, "walk"); await _shot("cut-pond-walk")
	_play(g, "Idle_Loop")
	var top_meshes: Array = []; _find(g.equip.equipped["top"].node, "MeshInstance3D", top_meshes)
	var cloth = ClothPull.new(); cloth.setup(top_meshes[0])
	cam.look_at_from_position(Vector3(0.42, 1.42, -1.6), Vector3(0, 1.30, 0), Vector3.UP)
	for t in 30:
		await _frames(g, 1, "idle", cloth, smoothstep(0.0, 1.0, float(t) / 30.0))
	await _shot("cut-pond-top-pulled")
	await _frames(g, 12, "idle", cloth, 1.0)
	for t in 36:
		await _frames(g, 1, "idle", cloth, 0.0)
	await _shot("cut-pond-after-release")
	print("CLOTH_METRICS ", cloth.metrics, " broken=", cloth.broken)
	recording = false
	print("GATE frames=", gate.frames, " idle_viol=", gate.idle_viol, " walk_viol=", gate.walk_viol)
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
