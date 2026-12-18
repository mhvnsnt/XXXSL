extends SceneTree
## Cloth v5: garments attached to animated body (skinned base layer in sim,
## cloth physics on top), rendered UNSKINNED in holder space -- v4 fed sim
## world positions through skinning again (double transform = floating).
## Pants pulled DOWN off legs/feet. Body whole, no hide.
const OUT := "/home/hatch/workspace/xxxsl-cloth-realism/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-cloth-realism/frames_v6"
const META := "/home/hatch/workspace/xxxsl-cloth-realism/cloth_v6_meta.json"
var recording := false
var frame_no := 0
var tick := 0
var cam: Camera3D
var label: Label
var garments := {}
var skel: Skeleton3D
var players: Array = []
var holder: Node3D
var hand_mi: MeshInstance3D
var hand_track: Array = []
var indent_track: Array = []
var body_meshes: Array = []
var cur_t := 0.0
var clip_t := {"Idle_Loop": 0.0, "Walk_Loop": 0.0}
var prev_anim := ""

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
func _anim_at(t: float) -> String:
	if (t >= 4.0 and t < 8.0) or t >= 28.0: return "Walk_Loop"
	return "Idle_Loop"
func _fabric_mat(color: Color, denim: bool) -> ShaderMaterial:
	var sh := Shader.new()
	sh.code = """
shader_type spatial;
render_mode cull_disabled;
uniform vec4 albedo : source_color;
uniform float denim;
void fragment() {
	vec2 g = UV * 900.0;
	float weave = 0.96 + 0.04 * sin(g.x * 6.2831) * sin(g.y * 6.2831);
	float twill = 0.92 + 0.08 * sin((UV.x + UV.y) * 1400.0);
	float stitch = smoothstep(0.46, 0.5, abs(fract(UV.x * 160.0) - 0.5));
	float pat = mix(weave, twill, denim);
	ALBEDO = albedo.rgb * pat * (0.97 + 0.03 * stitch);
	ROUGHNESS = 0.82;
	SPECULAR = 0.10;
}
"""
	var m := ShaderMaterial.new(); m.shader = sh
	m.set_shader_parameter("albedo", color)
	m.set_shader_parameter("denim", 1.0 if denim else 0.0)
	return m
func _make_garment(name: String, color: Color, denim: bool, meta: Dictionary) -> void:
	var g: Dictionary = meta.garments[name]
	var f := FileAccess.open("/home/hatch/workspace/xxxsl-cloth-realism/cloth_v6_" + name + "_frames.bin", FileAccess.READ)
	var data := f.get_buffer(f.get_length()).to_float32_array()
	var mi := MeshInstance3D.new()
	mi.material_override = _fabric_mat(color, denim)
	holder.add_child(mi)
	var idx := PackedInt32Array()
	for tri in g.idx: idx.append_array([int(tri[0]), int(tri[1]), int(tri[2])])
	var uvs := PackedVector2Array(); uvs.resize(int(g.verts))
	for i in int(g.verts):
		uvs[i] = Vector2(g.uv[i][0], g.uv[i][1])
	garments[name] = {"mi": mi, "data": data, "verts": int(g.verts), "idx": idx, "uvs": uvs}
	print("GARMENT ", name, " verts=", g.verts, " frames=", data.size() / (int(g.verts) * 3))

func _make_hair(meta: Dictionary) -> void:
	var g: Dictionary = meta.hair
	var f := FileAccess.open("/home/hatch/workspace/xxxsl-cloth-realism/cloth_v6_hair_frames.bin", FileAccess.READ)
	var data := f.get_buffer(f.get_length()).to_float32_array()
	var mi := MeshInstance3D.new()
	var hm := StandardMaterial3D.new()
	hm.albedo_color = Color(0.62, 0.10, 0.08)
	hm.roughness = 0.55
	hm.cull_mode = BaseMaterial3D.CULL_DISABLED
	mi.material_override = hm
	holder.add_child(mi)
	var idx := PackedInt32Array()
	for tri in g.idx: idx.append_array([int(tri[0]), int(tri[1]), int(tri[2])])
	var uvs := PackedVector2Array(); uvs.resize(int(g.verts))
	for i in int(g.verts):
		uvs[i] = Vector2(g.uv[i][0], g.uv[i][1])
	garments["hair"] = {"mi": mi, "data": data, "verts": int(g.verts), "idx": idx, "uvs": uvs}
	print("HAIR verts=", g.verts, " frames=", data.size() / (int(g.verts) * 3))
func _set_frame(name: String, fr: int) -> void:
	var G: Dictionary = garments[name]
	var nv: int = G.verts
	var data: PackedFloat32Array = G.data
	var total_frames := data.size() / (nv * 3)
	fr = clampi(fr, 0, total_frames - 1)
	var verts := PackedVector3Array(); verts.resize(nv)
	var base := fr * nv * 3
	for i in nv:
		verts[i] = Vector3(data[base + i * 3], data[base + i * 3 + 1], data[base + i * 3 + 2])
	var normals := PackedVector3Array(); normals.resize(nv)
	var idx: PackedInt32Array = G.idx
	for t in range(0, idx.size(), 3):
		var a := idx[t]; var b := idx[t + 1]; var c := idx[t + 2]
		var n := (verts[b] - verts[a]).cross(verts[c] - verts[a])
		normals[a] += n; normals[b] += n; normals[c] += n
	for i in nv: normals[i] = normals[i].normalized()
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = normals
	arrays[Mesh.ARRAY_TEX_UV] = G.uvs
	arrays[Mesh.ARRAY_INDEX] = idx
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	(G.mi as MeshInstance3D).mesh = mesh
func _frames(n: int, sim_t0: float, sim_t1: float) -> void:
	var ap: AnimationPlayer = players[0]
	for t in n:
		tick += 1
		var st := lerpf(sim_t0, sim_t1, float(t) / maxf(n - 1, 1))
		cur_t = st
		var fr := int(st * 20.0)
		var anim := _anim_at(st)
		if anim != prev_anim:
			ap.play(anim); prev_anim = anim
		var a := ap.get_animation(anim)
		a.loop_mode = Animation.LOOP_LINEAR
		# clip clock exactly as pose dump: accumulated time in this anim
		var ct := 0.0
		if anim == "Walk_Loop":
			ct = clampf(st - 4.0, 0.0, 4.0) + maxf(st - 28.0, 0.0)
		else:
			ct = clampf(st, 0.0, 4.0) + clampf(st - 8.0, 0.0, 20.0)
		ap.seek(fmod(ct, a.length), true)
		if indent_track.size() > 0:
			var amt: float = float(indent_track[clampi(fr, 0, indent_track.size() - 1)])
			for mi in body_meshes:
				for si in mi.mesh.get_blend_shape_count():
					var nm: String = mi.mesh.get_blend_shape_name(si)
					# localised dent at band + bulge above/below
					if nm == "body_waist_sides": mi.set_blend_shape_value(si, amt * 0.85)
					elif nm == "body_waist_depth": mi.set_blend_shape_value(si, amt * 0.70)
					elif nm == "body_belly_curve": mi.set_blend_shape_value(si, amt * 0.45)
		if hand_mi and hand_track.size() > 0:
			var hp: Array = hand_track[clampi(fr, 0, hand_track.size() - 1)]
			hand_mi.position = Vector3(float(hp[0]), float(hp[1]), float(hp[2]))
			hand_mi.visible = st > 10.9 and st < 28.0
		for name in garments:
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
	var doc := GLTFDocument.new(); var state := GLTFState.new()
	print("GLB err=", doc.append_from_file("res://models/eirie_live_baked.glb", state))
	var inst := doc.generate_scene(state) as Node3D
	holder.add_child(inst)
	var meshes: Array = []; _find(inst, "MeshInstance3D", meshes)
	for mi in meshes:
		var m := mi as MeshInstance3D
		if m.mesh == null: continue
		if m.name.contains("Toulouse") or m.name.contains("Hair"):
			m.visible = false
			print("HIDE original hair mesh ", m.name)
			continue
		body_meshes.append(m)
		for si in m.mesh.get_blend_shape_count():
			var nm: String = m.mesh.get_blend_shape_name(si)
			if nm == "tpl_body_eirie" or nm == "tpl_face_nanami":
				m.set_blend_shape_value(si, 1.0)
	var skels: Array = []; _find(inst, "Skeleton3D", skels)
	skel = skels[0]
	_find(inst, "AnimationPlayer", players)
	var meta: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(META))
	_make_garment("top", Color(0.78, 0.16, 0.38), false, meta)
	_make_garment("pants", Color(0.13, 0.22, 0.48), true, meta)
	_make_hair(meta)
	var tl: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/xxxsl-cloth-realism/cloth_v6_timeline.json"))
	hand_track = tl.hand
	indent_track = tl.indent
	hand_mi = MeshInstance3D.new()
	var sm := SphereMesh.new(); sm.radius = 0.030; sm.height = 0.060
	var hm := StandardMaterial3D.new(); hm.albedo_color = Color(0.72, 0.50, 0.38)
	sm.material = hm; hand_mi.mesh = sm; hand_mi.visible = false
	holder.add_child(hand_mi)
	# ground exactly as pose dump (holder_y from dump)
	var pm: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/xxxsl-cloth-realism/bone_poses_v5.json"))
	holder.position.y = float(pm.holder_y)
	for t in 20: await physics_frame
	var foot_y := 10.0
	for bn in ["lFoot", "rFoot", "lToe", "rToe"]:
		var bi := skel.find_bone(bn)
		if bi >= 0:
			foot_y = minf(foot_y, (skel.global_transform * skel.get_bone_global_pose(bi)).origin.y)
	print("VERIFY foot_y=", snappedf(foot_y, 0.001))
	recording = true
	label.text = "Head closeup idle front: hair roots on scalp"
	cam.look_at_from_position(Vector3(0.28, 1.72, -1.05), Vector3(0, 1.66, 0), Vector3.UP)
	await _frames(140, 0.0, 3.95); await _shot("v6-head-idle-front")
	label.text = "Head closeup walk front: hair attached, no side float"
	cam.look_at_from_position(Vector3(0.30, 1.70, -1.10), Vector3(0, 1.64, 0), Vector3.UP)
	await _frames(200, 4.0, 7.95); await _shot("v6-head-walk-front")
	label.text = "Head closeup walk side"
	cam.look_at_from_position(Vector3(1.05, 1.70, -0.25), Vector3(0, 1.64, 0), Vector3.UP)
	await _frames(200, 4.0, 7.95); await _shot("v6-head-walk-side")
	label.text = "Head closeup idle back: back coverage"
	cam.look_at_from_position(Vector3(-0.30, 1.72, 1.05), Vector3(0, 1.64, 0), Vector3.UP)
	await _frames(140, 8.0, 10.95); await _shot("v6-head-idle-back")
	label.text = "Idle front: top, hair, pants attached"
	cam.look_at_from_position(Vector3(0.55, 1.15, -2.5), Vector3(0, 1.02, 0), Vector3.UP)
	await _frames(120, 0.0, 3.95); await _shot("v6-idle-front")
	label.text = "Walk: garments and hair follow body"
	cam.look_at_from_position(Vector3(1.15, 1.05, -2.9), Vector3(0, 0.95, 0), Vector3.UP)
	await _frames(160, 4.0, 7.95); await _shot("v6-walk")
	label.text = "Pants pulled DOWN over hips and thighs"
	cam.look_at_from_position(Vector3(0.8, 1.0, -2.9), Vector3(0, 0.88, 0), Vector3.UP)
	await _frames(160, 11.0, 14.45); await _shot("v6-pants-down-thighs")
	label.text = "Pants down past knees to ankles, off feet"
	cam.look_at_from_position(Vector3(0.8, 0.75, -2.9), Vector3(0, 0.55, 0), Vector3.UP)
	await _frames(160, 14.5, 17.95); await _shot("v6-pants-down-ankles")
	label.text = "Top off, redress, walk attached"
	cam.look_at_from_position(Vector3(0.7, 1.1, -2.9), Vector3(0, 0.98, 0), Vector3.UP)
	await _frames(200, 20.0, 27.95); await _shot("v6-redressed")
	label.text = "Walk redressed"
	cam.look_at_from_position(Vector3(-1.1, 1.1, -3.0), Vector3(0, 0.95, 0), Vector3.UP)
	await _frames(160, 28.0, 31.95); await _shot("v6-walk2")
	recording = false
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
