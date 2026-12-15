extends SceneTree
const OUT := "/home/hatch/workspace/xxxsl-2k-fitting/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-2k-fitting/frames"
const Morphs := preload("res://league/authored_morphs.gd")
var recording := false
var frame_no := 0

func _record() -> void:
	if not recording: return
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
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file(path, state)
	print("GLB ", path, " err=", err)
	return doc.generate_scene(state) as Node3D

func _spawn(world: Node3D, slug: String, model: String, x: float) -> Dictionary:
	var holder := Node3D.new(); holder.position = Vector3(x, 0, 0); holder.rotation.y = PI
	world.add_child(holder)
	var inst := _load_glb("res://models/" + model + ".glb")
	holder.add_child(inst)
	Morphs.apply_for_path(inst, "res://models/" + model + ".glb")
	_hair_scissor(inst)
	if slug == "lilith":
		var meshes: Array = []; _find(inst, "MeshInstance3D", meshes)
		for mi in meshes:
			var n := (mi as Node).name.to_lower()
			if "gown" in n or "corset" in n or "loincloth" in n or n.ends_with("top") or "shoulderpads" in n or "sleeves" in n or "veil_shoulders" in n:
				(mi as MeshInstance3D).visible = false
	if slug == "lilith":
		var ms: Array = []; _find(inst, "MeshInstance3D", ms)
		for mi in ms:
			if mi.mesh != null:
				for i in mi.mesh.get_blend_shape_count():
					var nm := String(mi.mesh.get_blend_shape_name(i))
					if nm == "DAZ" or nm == "Top_Squish_THICC":
						mi.set_blend_shape_value(i, 1.0)
	var skels: Array = []; _find(inst, "Skeleton3D", skels)
	var skel: Skeleton3D = null
	for s in skels:
		if skel == null or (s as Skeleton3D).get_bone_count() > skel.get_bone_count(): skel = s
	var gear := _load_glb("res://models/" + slug + "_2k_" + ("bianca" if slug=="dani" else "alexa") + "_fitted.glb")
	holder.add_child(gear)
	var gmeshes: Array = []; _find(gear, "MeshInstance3D", gmeshes)
	for mi in gmeshes:
		(mi as MeshInstance3D).skeleton = (mi as Node).get_path_to(skel)
	print("SPAWN ", slug, " bones=", skel.get_bone_count(), " gear_meshes=", gmeshes.size())
	var aps: Array = []; _find(inst, "AnimationPlayer", aps)
	return {"holder": holder, "players": aps, "slug": slug}

func _play(g: Dictionary, clip: String) -> void:
	for ap in g.players:
		var full := ""
		for a in ap.get_animation_list():
			if a == clip or a.ends_with("/" + clip): full = a
		if full == "":
			print("NOCLIP ", g.slug, " ", clip, " ", ap.get_animation_list().slice(0, 10)); continue
		ap.get_animation(full).loop_mode = Animation.LOOP_LINEAR
		ap.play(full); print("PLAY ", g.slug, " ", full)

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
	var cam := Camera3D.new(); cam.fov = 40.0; world.add_child(cam)
	var roster := [["dani", "dani_anim", 1.9], ["lilith", "lilith_anim", 0.0], ["eirie", "eirie_live_baked", -1.9]]
	var only := OS.get_environment("ONLY")
	if only != "":
		roster = roster.filter(func(e): return e[0] == only)
		roster[0][2] = 0.0
	var girls: Array = []
	for entry in roster: girls.append(_spawn(world, entry[0], entry[1], entry[2]))
	for g in girls: _play(g, "Idle_Loop")
	for t in 40: await physics_frame
	# solo front + side per girl
	for i in girls.size():
		var x: float = roster[i][2]
		cam.look_at_from_position(Vector3(x, 1.05, -3.4), Vector3(x, 0.92, 0), Vector3.UP)
		await _shot(roster[i][0] + "-fitted-front")
		cam.look_at_from_position(Vector3(x - 3.4, 1.05, 0), Vector3(x, 0.92, 0), Vector3.UP)
		await _shot(roster[i][0] + "-fitted-side")
	cam.look_at_from_position(Vector3(0, 1.25, -6.4 if roster.size() > 1 else -3.6), Vector3(0, 0.95, 0), Vector3.UP)
	await _shot("lineup-fitted-idle")
	recording = true
	for t in 90: await physics_frame; _record()
	for g in girls: _play(g, "Walk_Loop")
	for t in 300: await physics_frame; _record()
	for g in girls: _play(g, "Idle_Loop")
	for t in 60: await physics_frame; _record()
	recording = false
	await _shot("lineup-fitted-settle")
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
