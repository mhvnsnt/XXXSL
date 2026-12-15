extends SceneTree
## 2K26 tight-fit proof: actual extracted 2K26 slot parts on Dani/Eirie/Lilith,
## body-hide mesh swapped in, grounding law gate every frame.
const OUT := "/home/hatch/workspace/xxxsl-2k26-tight-fit-v2/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-2k26-tight-fit-v2/frames"
const Morphs := preload("res://league/authored_morphs.gd")
const Ground := preload("res://grounding_law.gd")
var gate := {}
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


func _apply_glb_weights(root_node: Node, path: String) -> void:
	# Godot ignores GLB mesh.weights; body_hide carries authored morph mix there.
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null: return
	var buf := f.get_buffer(f.get_length())
	if buf.size() < 20: return
	var ln := buf.decode_u32(12)
	var parsed: Variant = JSON.parse_string(buf.slice(20, 20 + ln).get_string_from_utf8())
	if not (parsed is Dictionary): return
	var meshes: Array = []
	_find(root_node, "MeshInstance3D", meshes)
	for m in (parsed as Dictionary).get("meshes", []):
		var weights: Array = m.get("weights", [])
		var names: Array = m.get("extras", {}).get("targetNames", [])
		for mi in meshes:
			for i in mini(weights.size(), names.size()):
				for j in mi.mesh.get_blend_shape_count():
					if String(mi.mesh.get_blend_shape_name(j)) == String(names[i]):
						mi.set_blend_shape_value(j, float(weights[i]))
	print("GLBWEIGHTS ", path, " meshes=", meshes.size())


func _glb_joint_names(path: String) -> Dictionary:
	# Godot GLTF skins carry EMPTY bind names, so name-remap via skin is a
	# no-op (v1 Dani face spike: extra hair bones shifted every bind after
	# head by +9). Read joint names straight from the GLB JSON instead.
	var out := {}
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null: return out
	var buf := f.get_buffer(f.get_length())
	if buf.size() < 20: return out
	var ln := buf.decode_u32(12)
	var parsed: Variant = JSON.parse_string(buf.slice(20, 20 + ln).get_string_from_utf8())
	if not (parsed is Dictionary): return out
	var nodes: Array = parsed.get("nodes", [])
	var skins: Array = parsed.get("skins", [])
	for n in nodes:
		if n.has("mesh") and n.has("skin"):
			var names: Array = []
			for j in skins[int(n["skin"])].get("joints", []):
				names.append(String(nodes[int(j)].get("name", "")))
			out[String(n.get("name", ""))] = names
	return out

const BODY := {"dani": "dani_vega_body", "eirie": "creatorpilot_body", "lilith": "lilith_body_fem"}
const FITTED := {"dani": "dani_2k26_thea_fitted", "eirie": "eirie_2k26_thea_fitted", "lilith": "lilith_2k26_thea_fitted"}

func _spawn(world: Node3D, slug: String, model: String, x: float) -> Dictionary:
	var holder := Node3D.new(); holder.position = Vector3(x, 0, 0); holder.rotation.y = PI
	world.add_child(holder)
	var inst := _load_glb("res://models/" + model + ".glb")
	holder.add_child(inst)
	Morphs.apply_for_path(inst, "res://models/" + model + ".glb")
	_hair_scissor(inst)
	var meshes: Array = []; _find(inst, "MeshInstance3D", meshes)
	for mi in meshes:
		var n := (mi as Node).name.to_lower()
		# body-hide swap: original body off, body_hide mesh (below) on
		if n == BODY[slug] and OS.get_environment("NO_HIDE") != "1": (mi as MeshInstance3D).visible = false
		if slug == "dani" and "eyelash" in n: (mi as MeshInstance3D).visible = false
		if slug == "lilith" and ("gown" in n or "corset" in n or "loincloth" in n or n.ends_with("top") or "shoulderpads" in n or "sleeves" in n or "veil_shoulders" in n or "veil_head" in n):
			(mi as MeshInstance3D).visible = false
		if slug == "lilith":
			for i in mi.mesh.get_blend_shape_count():
				var nm := String(mi.mesh.get_blend_shape_name(i))
				if nm == "DAZ" or nm == "Top_Squish_THICC": mi.set_blend_shape_value(i, 1.0)
	var skels: Array = []; _find(inst, "Skeleton3D", skels)
	var skel: Skeleton3D = null
	for s in skels:
		if skel == null or (s as Skeleton3D).get_bone_count() > skel.get_bone_count(): skel = s
	var extras: Array = [FITTED[slug], slug + "_body_hide"]
	if OS.get_environment("NO_HIDE") == "1": extras = [FITTED[slug]]
	if OS.get_environment("NO_FITTED") == "1": extras = [slug + "_body_hide"]
	if OS.get_environment("ORIG_ONLY") == "1": extras = []
	for extra in extras:
		var gear := _load_glb("res://models/" + extra + ".glb")
		# Lilith rig-lift compensation: fitted/body_hide render 0.27m low vs
		# original skeleton (Lilith_RIG lift 0.3015 vs exported root 0.028);
		# without this her eyes float and boot feet sink under floor.
		if slug == "lilith": gear.position.y += float(OS.get_environment("GEAR_LIFT")) if OS.get_environment("GEAR_LIFT") != "" else 0.27
		holder.add_child(gear)
		Morphs.apply_for_path(gear, "res://models/" + model + ".glb")
		_apply_glb_weights(gear, "res://models/" + extra + ".glb")
		_hair_scissor(gear)
		var joint_map := _glb_joint_names("res://models/" + extra + ".glb")
		var gmeshes: Array = []; _find(gear, "MeshInstance3D", gmeshes)
		for mi in gmeshes:
			(mi as MeshInstance3D).skeleton = (mi as Node).get_path_to(skel)
			if mi.skin != null and OS.get_environment("NO_REMAP") != "1":
				var jnames: Array = joint_map.get(String(mi.name), [])
				if jnames.is_empty() and joint_map.size() > 0: jnames = joint_map.values()[0]
				var miss := 0
				for bi in mini(mi.skin.get_bind_count(), jnames.size()):
					var idx := skel.find_bone(String(jnames[bi]))
					if idx >= 0:
						mi.skin.set_bind_bone(bi, idx)
						mi.skin.set_bind_name(bi, String(jnames[bi]))
						if OS.get_environment("BIND_REST") == "1": mi.skin.set_bind_pose(bi, skel.get_bone_global_rest(idx).affine_inverse())
					else: miss += 1
				print("BINDREMAP ", slug, " ", extra, " mesh=", mi.name, " binds=", mi.skin.get_bind_count(), " joints=", jnames.size(), " miss=", miss)
			if slug == "lilith":
				for i in mi.mesh.get_blend_shape_count():
					var nm := String(mi.mesh.get_blend_shape_name(i))
					if nm == "DAZ" or nm == "Top_Squish_THICC": mi.set_blend_shape_value(i, 1.0)
			if slug == "eirie":
				for i in mi.mesh.get_blend_shape_count():
					if String(mi.mesh.get_blend_shape_name(i)) in ["tpl_body_eirie", "tpl_face_nanami"]: mi.set_blend_shape_value(i, 1.0)
		print("EXTRA ", slug, " ", extra, " meshes=", gmeshes.size())
	var aps: Array = []; _find(inst, "AnimationPlayer", aps)
	return {"holder": holder, "players": aps, "slug": slug, "skel": skel, "feet": Ground.find_bones(skel)}

func _play(g: Dictionary, clip: String) -> void:
	for ap in g.players:
		var full := ""
		for a in ap.get_animation_list():
			if a == clip or a.ends_with("/" + clip): full = a
		if full == "":
			print("NOCLIP ", g.slug, " ", clip); continue
		ap.get_animation(full).loop_mode = Animation.LOOP_LINEAR
		ap.play(full); print("PLAY ", g.slug, " ", full)

func _gate(girls: Array, phase: String) -> void:
	for g in girls:
		var s := Ground.sole_y(g.slug, g.skel, g.feet)
		var st: Dictionary = gate.get(g.slug, {"idle_viol": 0, "walk_viol": 0, "min_stance": 9.0, "max_idle_stance": -9.0, "frames": 0})
		st.frames += 1
		st.min_stance = minf(st.min_stance, s.stance)
		if phase == "idle":
			st.max_idle_stance = maxf(st.max_idle_stance, s.stance)
			if s.stance < -0.02 or s.stance > 0.03: st.idle_viol += 1
		else:
			if s.stance > 0.04: st.walk_viol += 1
		gate[g.slug] = st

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
		roster = roster.filter(func(en): return en[0] == only)
		roster[0][2] = 0.0
	var girls: Array = []
	for entry in roster: girls.append(_spawn(world, entry[0], entry[1], entry[2]))
	for g in girls: _play(g, "Idle_Loop")
	for t in 40: await physics_frame
	for g in girls:
		var before := Ground.ground(g.slug, g.holder, g.skel, g.feet)
		print("GROUND ", g.slug, " sole_before=", snappedf(before.stance, 0.001), " holder_y=", snappedf(g.holder.position.y, 0.001))
	await physics_frame; await physics_frame
	for g in girls:
		var v := Ground.verify(g.slug, g.skel, g.feet)
		print("VERIFY ", g.slug, " sole_L=", snappedf(v.L, 0.001), " sole_R=", snappedf(v.R, 0.001), " stance=", snappedf(v.stance, 0.001), " pass=", v.pass)
	for i in girls.size():
		var x: float = roster[i][2]
		cam.look_at_from_position(Vector3(x, 1.05, -3.4), Vector3(x, 0.92, 0), Vector3.UP)
		await _shot(roster[i][0] + "-26-front")
		cam.look_at_from_position(Vector3(x, 1.62, -0.85), Vector3(x, 1.58, 0), Vector3.UP)
		await _shot(roster[i][0] + "-26-face")
		cam.look_at_from_position(Vector3(x - 3.4, 1.05, 0), Vector3(x, 0.92, 0), Vector3.UP)
		await _shot(roster[i][0] + "-26-side")
		cam.look_at_from_position(Vector3(x + 0.55, 1.35, -1.35), Vector3(x, 1.18, 0), Vector3.UP)
		await _shot(roster[i][0] + "-26-torso-close")
		cam.look_at_from_position(Vector3(x + 0.55, 0.65, -1.5), Vector3(x, 0.55, 0), Vector3.UP)
		await _shot(roster[i][0] + "-26-legs-close")
	cam.look_at_from_position(Vector3(0, 1.25, -6.4 if roster.size() > 1 else -3.6), Vector3(0, 0.95, 0), Vector3.UP)
	await _shot("lineup-26-idle")
	cam.look_at_from_position(Vector3(0, 1.25, -6.4), Vector3(0, 0.95, 0), Vector3.UP)
	await process_frame
	if OS.get_environment("QUICK") == "1":
		print("QUICK DONE")
		quit()
		return
	recording = true
	for t in 90: await physics_frame; _gate(girls, "idle"); _record()
	for g in girls: _play(g, "Walk_Loop")
	for t in 300: await physics_frame; _gate(girls, "walk"); _record()
	for g in girls: _play(g, "Idle_Loop")
	for t in 60: await physics_frame; _gate(girls, "idle"); _record()
	recording = false
	await _shot("lineup-26-settle")
	var gate_pass := true
	for slug in gate:
		var st: Dictionary = gate[slug]
		var ok: bool = st.idle_viol == 0 and st.walk_viol == 0
		gate_pass = gate_pass and ok
		print("GATE ", slug, " frames=", st.frames, " idle_viol=", st.idle_viol, " walk_viol=", st.walk_viol, " min_stance=", snappedf(st.min_stance, 0.001), " max_idle_stance=", snappedf(st.max_idle_stance, 0.001), " pass=", ok)
	print("GROUNDING_GATE ", "PASS" if gate_pass else "FAIL")
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
