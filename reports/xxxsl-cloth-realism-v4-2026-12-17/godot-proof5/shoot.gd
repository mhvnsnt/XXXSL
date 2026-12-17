extends SceneTree
## Cloth realism redo: REAL landed Eirie clean cuts (full-coverage +
## Pond sparse top), XPBD frames from code/cloth_xpbd_real.py, body
## whole (no hide anywhere), grounded idle/walk, slow closeups.
const OUT := "/home/hatch/workspace/xxxsl-cloth-realism/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-cloth-realism/frames_v4"
const META := "/home/hatch/workspace/xxxsl-cloth-realism/cloth_v4_meta.json"
var recording := false
var frame_no := 0
var tick := 0
var cam: Camera3D
var label: Label
var garments := {}  # name -> {mi, meta, data:PackedFloat32Array, verts}
var skel: Skeleton3D
var players: Array = []
var holder: Node3D
var hand_mi: MeshInstance3D
var hand_track: Array = []
var indent_track: Array = []
var body_meshes: Array = []
var cur_t := 0.0

func _record() -> void:
	if recording and tick % 3 == 0:
		root.get_texture().get_image().save_jpg(FRAMES + "/f%04d.jpg" % frame_no, 0.88)
		frame_no += 1
func _shot(n: String) -> void:
	await process_frame; await process_frame
	print("SHOT ", n, " err=", root.get_texture().get_image().save_png(OUT + "/" + n + ".png"))
func _find(node: Node, type: String, out: Array) -> void:
	if node.is_class(type): out.append(node)
	for c in node.get_children(): _find(c, type, out)
func _load_glb(path: String) -> Node3D:
	var doc := GLTFDocument.new(); var state := GLTFState.new()
	print("GLB ", path, " err=", doc.append_from_file(path, state))
	return doc.generate_scene(state) as Node3D
func _play(clip: String) -> void:
	for ap in players:
		for a in ap.get_animation_list():
			if a == clip or a.ends_with("/" + clip):
				ap.get_animation(a).loop_mode = Animation.LOOP_LINEAR
				ap.play(a); print("PLAY ", a)
func _fabric_mat(color: Color) -> ShaderMaterial:
	var sh := Shader.new()
	sh.code = """
shader_type spatial;
render_mode cull_disabled;
uniform vec4 albedo : source_color;
void fragment() {
	vec2 g = UV * 420.0;
	float weave = 0.965 + 0.035 * sin(g.x * 6.2831) * sin(g.y * 6.2831);
	float stitch = smoothstep(0.46, 0.5, abs(fract(UV.x * 90.0) - 0.5));
	ALBEDO = albedo.rgb * weave * (0.96 + 0.04 * stitch);
	ROUGHNESS = 0.78;
	SPECULAR = 0.12;
}
"""
	var m := ShaderMaterial.new(); m.shader = sh
	m.set_shader_parameter("albedo", color)
	return m
func _make_garment(name: String, color: Color, meta: Dictionary) -> void:
	var g: Dictionary = meta.garments[name]
	var f := FileAccess.open("/home/hatch/workspace/xxxsl-cloth-realism/cloth_v4_" + name + "_frames.bin", FileAccess.READ)
	var data := f.get_buffer(f.get_length()).to_float32_array()
	var mi := MeshInstance3D.new()
	mi.skeleton = NodePath("../Skeleton3D")
	mi.material_override = _fabric_mat(color)
	holder.add_child(mi)
	var idx := PackedInt32Array()
	for tri in g.idx: idx.append_array([int(tri[0]), int(tri[1]), int(tri[2])])
	var uvs := PackedVector2Array(); uvs.resize(int(g.verts))
	var bones := PackedInt32Array(); bones.resize(int(g.verts) * 4)
	var weights := PackedFloat32Array(); weights.resize(int(g.verts) * 4)
	for i in int(g.verts):
		uvs[i] = Vector2(g.uv[i][0], g.uv[i][1])
		for k in 4:
			bones[i * 4 + k] = int(g.joints[i][k])
			weights[i * 4 + k] = float(g.weights[i][k])
	garments[name] = {"mi": mi, "meta": g, "data": data, "verts": int(g.verts), "idx": idx, "uvs": uvs, "bones": bones, "weights": weights}
	print("GARMENT ", name, " verts=", g.verts, " frames=", data.size() / (int(g.verts) * 3))
func _set_frame(name: String, fr: int) -> void:
	var G: Dictionary = garments[name]
	var g: Dictionary = G.meta
	var nv: int = G.verts
	var data: PackedFloat32Array = G.data
	var total_frames := data.size() / (nv * 3)
	fr = clampi(fr, 0, total_frames - 1)
	var verts := PackedVector3Array(); verts.resize(nv)
	var base := fr * nv * 3
	var yoff := 0.0
	if name == "pants_cotton":
		yoff = 0.049
	elif name == "pants":
		if cur_t > 10.0 and cur_t < 13.0: yoff = 0.049 * (cur_t - 10.0) / 3.0
		elif cur_t >= 13.0 and cur_t < 19.0: yoff = 0.049
		elif cur_t >= 19.0 and cur_t < 22.0: yoff = 0.049 * (22.0 - cur_t) / 3.0
	for i in nv:
		verts[i] = Vector3(data[base + i * 3], data[base + i * 3 + 1] + yoff, data[base + i * 3 + 2])
	var normals := PackedVector3Array(); normals.resize(nv)
	var idx: PackedInt32Array = G.idx
	for t in range(0, idx.size(), 3):
		var a := idx[t]; var b := idx[t + 1]; var c := idx[t + 2]
		var n := (verts[b] - verts[a]).cross(verts[c] - verts[a])
		normals[a] += n; normals[b] += n; normals[c] += n
	for i in nv: normals[i] = normals[i].normalized()
	var uvs: PackedVector2Array = G.uvs
	var bones: PackedInt32Array = G.bones
	var weights: PackedFloat32Array = G.weights
	if (name == "pants" and cur_t > 9.9 and cur_t < 22.1) or name == "pants_cotton":
		bones = PackedInt32Array(); bones.resize(nv * 4)
		weights = PackedFloat32Array(); weights.resize(nv * 4)
		for i in nv: weights[i * 4] = 1.0
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = normals
	arrays[Mesh.ARRAY_TEX_UV] = uvs
	arrays[Mesh.ARRAY_BONES] = bones
	arrays[Mesh.ARRAY_WEIGHTS] = weights
	arrays[Mesh.ARRAY_INDEX] = idx
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	(G.mi as MeshInstance3D).mesh = mesh
func _frames(n: int, sim_t0: float, sim_t1: float) -> void:
	for t in n:
		tick += 1
		var st := lerpf(sim_t0, sim_t1, float(t) / maxf(n - 1, 1))
		cur_t = st
		var fr := int(st * 20.0)
		if indent_track.size() > 0:
			var amt: float = float(indent_track[clampi(fr, 0, indent_track.size() - 1)])
			for mi in body_meshes:
				for si in mi.mesh.get_blend_shape_count():
					var nm: String = mi.mesh.get_blend_shape_name(si)
					if nm == "body_waist_sides": mi.set_blend_shape_value(si, amt * 0.55)
					elif nm == "body_waist_depth": mi.set_blend_shape_value(si, amt * 0.45)
					elif nm == "body_belly_curve": mi.set_blend_shape_value(si, amt * -0.25)
		if hand_mi and hand_track.size() > 0:
			var hp: Array = hand_track[clampi(fr, 0, hand_track.size() - 1)]
			hand_mi.position = Vector3(float(hp[0]), float(hp[1]), float(hp[2]))
			hand_mi.visible = st > 9.9 and st < 22.0
		for name in garments:
			(garments[name].mi as MeshInstance3D).visible = name != "pants_cotton" or st > 15.9
			_set_frame(name, fr)
		await physics_frame
		_record()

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

	holder = Node3D.new(); holder.rotation.y = PI
	world.add_child(holder)
	var inst := _load_glb("res://models/eirie_live_baked.glb")
	holder.add_child(inst)
	# authored morphs: body + Nanami face, whole body, no hide
	var meshes: Array = []; _find(inst, "MeshInstance3D", meshes)
	for mi in meshes:
		var m := mi as MeshInstance3D
		if m.mesh == null: continue
		body_meshes.append(m)
		for si in m.mesh.get_blend_shape_count():
			var nm: String = m.mesh.get_blend_shape_name(si)
			if nm == "tpl_body_eirie" or nm == "tpl_face_nanami":
				m.set_blend_shape_value(si, 1.0)
	var skels: Array = []; _find(inst, "Skeleton3D", skels)
	skel = skels[0]
	# garment skeleton path: garments added to holder, body skeleton under inst
	_find(inst, "AnimationPlayer", players)
	_play("Idle_Loop")
	var meta: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(META))
	_make_garment("top", Color(0.78, 0.16, 0.38), meta)
	_make_garment("pants", Color(0.13, 0.22, 0.48), meta)
	_make_garment("pants_cotton", Color(0.75, 0.72, 0.66), meta)
	# fix skeleton paths to body skeleton
	var skel_path := holder.get_path_to(skel)
	for name in garments:
		(garments[name].mi as MeshInstance3D).skeleton = skel_path
	var tl: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/xxxsl-cloth-realism/cloth_v4_timeline.json"))
	hand_track = tl.hand
	indent_track = tl.indent
	hand_mi = MeshInstance3D.new()
	var sm := SphereMesh.new(); sm.radius = 0.030; sm.height = 0.060
	var hm := StandardMaterial3D.new(); hm.albedo_color = Color(0.72, 0.50, 0.38)
	sm.material = hm; hand_mi.mesh = sm; hand_mi.visible = false
	holder.add_child(hand_mi)
	# ground: settle idle, shift holder so lowest foot bone sits on floor
	for t in 40: await physics_frame
	var foot_y := 10.0
	for bn in ["lFoot", "rFoot", "lToe", "rToe"]:
		var bi := skel.find_bone(bn)
		if bi >= 0:
			foot_y = minf(foot_y, (skel.global_transform * skel.get_bone_global_pose(bi)).origin.y)
	print("FOOT_Y before=", foot_y)
	holder.position.y -= foot_y - 0.02
	for t in 20: await physics_frame
	foot_y = 10.0
	for bn in ["lFoot", "rFoot", "lToe", "rToe"]:
		var bi := skel.find_bone(bn)
		if bi >= 0:
			foot_y = minf(foot_y, (skel.global_transform * skel.get_bone_global_pose(bi)).origin.y)
	print("VERIFY foot_y=", snappedf(foot_y, 0.001))

	recording = true
	label.text = "Rest: denim pants shell, no leg clip"
	cam.look_at_from_position(Vector3(0.55, 1.05, -1.9), Vector3(0, 1.0, 0), Vector3.UP)
	await _frames(90, 0.0, 2.95); await _shot("v4-pants-rest-close")
	label.text = "Walk: pants follow legs, shell collision"
	_play("Walk_Loop")
	cam.look_at_from_position(Vector3(0.95, 1.0, -2.6), Vector3(0, 0.95, 0), Vector3.UP)
	await _frames(150, 3.0, 6.95); await _shot("v4-pants-walk")
	_play("Idle_Loop")
	label.text = "Waistband indentation in soft tissue (pants on)"
	cam.look_at_from_position(Vector3(1.55, 1.22, -0.85), Vector3(0, 1.16, 0), Vector3.UP)
	await _frames(120, 7.0, 9.95); await _shot("v4-waistband-indent")
	label.text = "Take the pants off: indentation releases"
	cam.look_at_from_position(Vector3(0.8, 1.05, -2.7), Vector3(0.1, 0.95, 0), Vector3.UP)
	await _frames(150, 10.0, 12.95); await _shot("v4-pants-takeoff")
	label.text = "Denim thrown down: stiff folds, thick pile"
	cam.look_at_from_position(Vector3(0, 0.9, -2.8), Vector3(0, 0.45, 0), Vector3.UP)
	await _frames(150, 13.0, 15.95); await _shot("v4-denim-pile")
	label.text = "Cotton variant: softer crumple, thinner pile"
	await _frames(150, 16.0, 18.95); await _shot("v4-material-variants")
	label.text = "Put the pants back on"
	cam.look_at_from_position(Vector3(0.55, 1.05, -2.4), Vector3(0, 1.0, 0), Vector3.UP)
	await _frames(150, 19.0, 21.95); await _shot("v4-pants-redressed")
	label.text = "Top pull: halter neck loop, no knot on this piece"
	cam.look_at_from_position(Vector3(0.45, 1.38, -1.9), Vector3(0, 1.32, 0), Vector3.UP)
	await _frames(150, 22.0, 24.95); await _shot("v4-top-pull")
	label.text = "Walk"
	_play("Walk_Loop")
	cam.look_at_from_position(Vector3(0.9, 1.1, -3.1), Vector3(0, 0.92, 0), Vector3.UP)
	await _frames(150, 25.0, 27.95); await _shot("v4-walk")
	_play("Idle_Loop")
	recording = false
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
