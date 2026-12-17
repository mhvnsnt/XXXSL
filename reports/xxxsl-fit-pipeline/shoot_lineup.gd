extends SceneTree
## Permanent fit pipeline proof: Dani / Eirie / Lilith lineup, each wearing
## knee-high socks auto-fitted to HER OWN legs by fit_pipeline.py, equipped
## through the creator socks slot (DEFAULT BASE FIT). Idle -> walk -> idle.
const OUT := "/home/hatch/workspace/xxxsl-fit-pipeline/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-fit-pipeline/frames"
const Morphs := preload("res://league/authored_morphs.gd")
const Ground := preload("res://grounding_law.gd")
const SpawnWiringLib := preload("res://league/systems/spawn_wiring.gd")
var recording := false
var frame_no := 0
var tick := 0
var girls: Array = []
var gate := {"idle_viol": 0, "walk_viol": 0, "frames": 0}

func _record() -> void:
	if recording and tick % 2 == 0:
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

func _spawn(world: Node3D, slug: String, model: String, socks: String, x: float) -> Dictionary:
	var holder := Node3D.new(); holder.rotation.y = PI; holder.position.x = x
	world.add_child(holder)
	var inst := _load_glb(model); holder.add_child(inst)
	Morphs.apply_for_path(inst, model)
	_hair_scissor(inst)
	SpawnWiringLib.attach_all(inst, slug, model)
	var skel: Skeleton3D = SpawnWiringLib.body_skeleton(inst)
	if slug == "lilith":  # legs visible for fit proof: hide gown/loincloth
		var meshes: Array = []; _find(inst, "MeshInstance3D", meshes)
		for mi in meshes:
			var n := String(mi.name).to_lower()
			if "gown" in n or "loincloth" in n: mi.visible = false
	# creator slot equip: socks fitted to this girl, DEFAULT BASE FIT
	var gear := _load_glb(socks); holder.add_child(gear)
	SpawnWiringLib.remap_gear(gear, skel, socks)
	var aps: Array = []; _find(inst, "AnimationPlayer", aps)
	return {"slug": slug, "holder": holder, "players": aps, "skel": skel,
			"feet": Ground.find_bones(skel)}

func _play(g: Dictionary, clip: String) -> void:
	for ap in g.players:
		for a in ap.get_animation_list():
			if a == clip or a.ends_with("/" + clip):
				ap.get_animation(a).loop_mode = Animation.LOOP_LINEAR
				ap.play(a); print("PLAY ", g.slug, " ", a)

func _sample(phase: String) -> void:
	gate.frames += 1
	for g in girls:
		var s := Ground.sole_y(g.slug, g.skel, g.feet)
		if phase == "idle":
			if s.stance < -0.02 or s.stance > 0.03: gate.idle_viol += 1
		elif s.stance > 0.04: gate.walk_viol += 1

func _creator_ui() -> void:
	var layer := CanvasLayer.new(); root.add_child(layer)
	var panel := PanelContainer.new()
	panel.position = Vector2(18, 18)
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.05, 0.05, 0.08, 0.88); sb.corner_radius_top_left = 8
	sb.corner_radius_top_right = 8; sb.corner_radius_bottom_left = 8
	sb.corner_radius_bottom_right = 8
	sb.content_margin_left = 14; sb.content_margin_right = 14
	sb.content_margin_top = 10; sb.content_margin_bottom = 10
	panel.add_theme_stylebox_override("panel", sb)
	var label := Label.new()
	label.text = "CREATOR  >  SOCKS / STOCKINGS\n" \
		+ "> Knee-High Socks — DEFAULT BASE FIT (fitted per body)\n" \
		+ "  Thigh-High Stockings — DEFAULT BASE FIT\n" \
		+ "  Ankle Socks — DEFAULT BASE FIT\n" \
		+ "  Wear variants: loose / pulled / sexy (labeled)"
	label.add_theme_font_size_override("font_size", 17)
	label.add_theme_color_override("font_color", Color(0.95, 0.85, 0.45))
	panel.add_child(label); layer.add_child(panel)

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
	var cam := Camera3D.new(); cam.fov = 42.0; world.add_child(cam)
	girls.append(_spawn(world, "dani", "res://models/dani_anim.glb",
			"res://models/dani_knee_high_socks_fitted.glb", -1.15))
	girls.append(_spawn(world, "eirie", "res://models/eirie_live_baked.glb",
			"res://models/eirie_knee_high_socks_fitted.glb", 0.0))
	girls.append(_spawn(world, "lilith", "res://models/lilith_anim.glb",
			"res://models/lilith_knee_high_socks_fitted.glb", 1.15))
	for g in girls: _play(g, "Idle_Loop")
	for t in 40: await physics_frame
	for g in girls:
		var before := Ground.ground(g.slug, g.holder, g.skel, g.feet)
		print("GROUND ", g.slug, " sole_before=", snappedf(before.stance, 0.001))
	await physics_frame; await physics_frame
	for g in girls:
		var v := Ground.verify(g.slug, g.skel, g.feet)
		print("VERIFY ", g.slug, " stance=", snappedf(v.stance, 0.001), " pass=", v.pass)
	_creator_ui()
	cam.look_at_from_position(Vector3(0, 1.05, -4.3), Vector3(0, 0.90, 0), Vector3.UP)
	await _shot("lineup-idle-front")
	cam.look_at_from_position(Vector3(0.3, 0.45, -2.5), Vector3(0, 0.32, 0), Vector3.UP)
	await _shot("lineup-legs-front-close")
	cam.look_at_from_position(Vector3(-2.9, 0.55, -0.9), Vector3(0, 0.35, 0), Vector3.UP)
	await _shot("lineup-legs-side-close")
	cam.look_at_from_position(Vector3(0.3, 0.55, 2.6), Vector3(0, 0.35, 0), Vector3.UP)
	await _shot("lineup-legs-back-close")
	recording = true
	cam.look_at_from_position(Vector3(0, 1.05, -4.3), Vector3(0, 0.90, 0), Vector3.UP)
	for t in 45:
		tick += 1; await physics_frame; _sample("idle"); _record()
	for g in girls: _play(g, "Walk_Loop")
	for t in 90:
		tick += 1; await physics_frame; _sample("walk"); _record()
		var f := float(t) / 90.0
		cam.look_at_from_position(Vector3(lerpf(0.0, 1.6, f), 0.85, -4.0),
				Vector3(0, 0.75, 0), Vector3.UP)
	await _shot("lineup-walk")
	for g in girls: _play(g, "Idle_Loop")
	cam.look_at_from_position(Vector3(0, 1.05, -4.3), Vector3(0, 0.90, 0), Vector3.UP)
	for t in 40:
		tick += 1; await physics_frame; _sample("idle"); _record()
	recording = false
	await _shot("lineup-settle-front")
	print("GATE frames=", gate.frames, " idle_viol=", gate.idle_viol,
			" walk_viol=", gate.walk_viol)
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
