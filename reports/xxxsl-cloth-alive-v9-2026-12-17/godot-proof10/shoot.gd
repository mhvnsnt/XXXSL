extends SceneTree
## Cloth v5: garments attached to animated body (skinned base layer in sim,
## cloth physics on top), rendered UNSKINNED in holder space -- v4 fed sim
## world positions through skinning again (double transform = floating).
## Pants pulled DOWN off legs/feet. Body whole, no hide.
const OUT := "/home/hatch/workspace/xxxsl-cloth-realism/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-cloth-realism/frames_v9"
const META := "/home/hatch/workspace/xxxsl-cloth-realism/cloth_v8_meta.json"
var recording := false
var frame_no := 0
var tick := 0
var cam: Camera3D
var label: Label
var garments := {}
var skel: Skeleton3D
var players: Array = []
var holder: Node3D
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
	vec2 g = UV * 2600.0;
	float weave = 0.96 + 0.04 * sin(g.x * 6.2831) * sin(g.y * 6.2831);
	float twill = 0.92 + 0.08 * sin((UV.x + UV.y) * 1400.0);
	float stitch = smoothstep(0.46, 0.5, abs(fract(UV.x * 520.0) - 0.5)) * smoothstep(0.46, 0.5, abs(fract(UV.y * 520.0) - 0.5));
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
	var path := "/home/hatch/workspace/xxxsl-cloth-realism/cloth_v9_" + name + "_frames.bin"
	var mi := MeshInstance3D.new()
	mi.material_override = _fabric_mat(color, denim)
	holder.add_child(mi)
	var idx := PackedInt32Array()
	for tri in g.idx: idx.append_array([int(tri[0]), int(tri[1]), int(tri[2])])
	var uvs := PackedVector2Array(); uvs.resize(int(g.verts))
	for i in int(g.verts):
		uvs[i] = Vector2(g.uv[i][0], g.uv[i][1])
	garments[name] = {"mi": mi, "path": path, "verts": int(g.verts), "idx": idx, "uvs": uvs}
	print("GARMENT ", name, " verts=", g.verts)

func _hair_mat(tex_path: String, thresh: float) -> StandardMaterial3D:
	var img := Image.load_from_file(tex_path)
	var hm := StandardMaterial3D.new()
	if img: hm.albedo_texture = ImageTexture.create_from_image(img)
	hm.albedo_color = Color(0.95, 0.32, 0.16)
	hm.roughness = 0.55
	hm.cull_mode = BaseMaterial3D.CULL_DISABLED
	hm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	hm.alpha_scissor_threshold = thresh
	return hm
func _make_hair(meta: Dictionary) -> void:
	var g: Dictionary = meta.hair
	var path := "/home/hatch/workspace/xxxsl-cloth-realism/cloth_v9_hair_frames.bin"
	var uvs := PackedVector2Array(); uvs.resize(int(g.verts))
	for i in int(g.verts): uvs[i] = Vector2(g.uv[i][0], g.uv[i][1])
	var mats := [_hair_mat("res://models/hair_strands_1024.png", 0.05), _hair_mat("res://models/hair_base_1024.png", 0.15)]
	for pi in g.prim_idx.size():
		var mi := MeshInstance3D.new()
		mi.material_override = mats[mini(pi, 1)]
		holder.add_child(mi)
		var idx := PackedInt32Array()
		for tri in g.prim_idx[pi]: idx.append_array([int(tri[0]), int(tri[1]), int(tri[2])])
		garments["hair" + str(pi)] = {"mi": mi, "path": path, "verts": int(g.verts), "idx": idx, "uvs": uvs}
	print("HAIR verts=", g.verts, " surfaces=", g.prim_idx.size(), " textured")
func _set_frame(name: String, fr: int) -> void:
	var G: Dictionary = garments[name]
	var nv: int = G.verts
	fr = clampi(fr, 0, 639)
	var f := FileAccess.open(G.path, FileAccess.READ)
	f.seek(fr * nv * 12)
	var data := f.get_buffer(nv * 12).to_float32_array()
	f.close()
	var verts := PackedVector3Array(); verts.resize(nv)
	var base := 0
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

func _rot(bone: String, axis: Vector3, ang: float) -> void:
	var bi := skel.find_bone(bone)
	if bi < 0: return
	var q := skel.get_bone_pose_rotation(bi)
	skel.set_bone_pose_rotation(bi, q * Quaternion(axis.normalized(), ang))
func _alive(t: float) -> void:
	# breathing + expression morphs (her own keys)
	var br := 0.5 + 0.5 * sin(t * 1.9)
	var expr := {"expr_smile": clampf(sin(t*0.55),0.0,1.0)*0.35, "body_chest_width": br*0.05, "body_breast_size": br*0.03}
	for mi in body_meshes:
		for si in mi.mesh.get_blend_shape_count():
			var nm: String = mi.mesh.get_blend_shape_name(si)
			if expr.has(nm): mi.set_blend_shape_value(si, expr[nm])
	# eyes saccade + blink (eyelid bones), jaw/lips/tongue talk cycle
	var look := sin(t*0.9)*0.08; var looky := sin(t*1.7)*0.07
	for e in ["lEye","rEye"]: _rot(e, Vector3.UP, look); _rot(e, Vector3.RIGHT, looky)
	var blink := pow(maxf(sin(t*2.6),0.0), 24.0)
	for e in ["lEyelidUpper","rEyelidUpper"]: _rot(e, Vector3.RIGHT, blink*0.10)
	var talk := maxf(sin(t*3.1),0.0) * clampf(sin(t*0.55+1.2),0.0,1.0)
	_rot("lowerJaw", Vector3.RIGHT, talk*0.0)
	for i in 4: _rot("tongue0"+str(i+1), Vector3.RIGHT, sin(t*3.1+i)*0.0*talk)
	for lip in ["lLipCorner","rLipCorner","LipUpperMiddle","LipLowerMiddle"]:
		_rot(lip, Vector3.RIGHT, sin(t*3.1)*0.0*talk)
	# fingers curl wave, thumbs, toes flex -- all her bones
	var fi := 0
	for side in ["l","r"]:
		for f in ["Index","Mid","Ring","Pinky"]:
			for seg in [1,2,3]:
				_rot(side+f+str(seg), Vector3.RIGHT, (0.25+0.25*sin(t*1.4+fi*0.7))*0.55)
			fi += 1
		for seg in [1,2,3]: _rot(side+"Thumb"+str(seg), Vector3.FORWARD, 0.12*sin(t*1.4+seg))
		_rot(side+"Toe", Vector3.RIGHT, 0.18*sin(t*1.1))
		_rot(side+"BigToe", Vector3.RIGHT, 0.22*sin(t*1.1+0.4))
		for toe in ["SmallToe1","SmallToe2","SmallToe3","SmallToe4"]:
			_rot(side+toe, Vector3.RIGHT, 0.20*sin(t*1.1+0.8))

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
		_alive(st)
		if indent_track.size() > 0:
			var amt: float = float(indent_track[clampi(fr, 0, indent_track.size() - 1)])
			for mi in body_meshes:
				for si in mi.mesh.get_blend_shape_count():
					var nm: String = mi.mesh.get_blend_shape_name(si)
					# localised dent at band + bulge above/below
					if nm == "body_waist_sides": mi.set_blend_shape_value(si, amt * 0.85)
					elif nm == "body_waist_depth": mi.set_blend_shape_value(si, amt * 0.70)
					elif nm == "body_belly_curve": mi.set_blend_shape_value(si, amt * 0.45)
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
	var tl: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/xxxsl-cloth-realism/cloth_v8_timeline.json"))
	hand_track = tl.hand
	indent_track = tl.indent
	var hm := StandardMaterial3D.new(); hm.albedo_color = Color(0.72, 0.50, 0.38)
	# ground exactly as pose dump (holder_y from dump)
	var pm: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("/home/hatch/workspace/xxxsl-cloth-realism/bone_poses_v7.json"))
	holder.position.y = float(pm.holder_y)
	for t in 20: await physics_frame
	var foot_y := 10.0
	for bn in ["lFoot", "rFoot", "lToe", "rToe"]:
		var bi := skel.find_bone(bn)
		if bi >= 0:
			foot_y = minf(foot_y, (skel.global_transform * skel.get_bone_global_pose(bi)).origin.y)
	print("VERIFY foot_y=", snappedf(foot_y, 0.001))
	recording = true
	label.text = "v9 alive Face: eyes blink jaw tongue lips smile"
	cam.look_at_from_position(Vector3(0.16, 1.70, -0.62), Vector3(0, 1.66, 0), Vector3.UP)
	await _frames(170, 0.0, 3.95); await _shot("v9-face-closeup")
	label.text = "v9 alive Hands: fingers curl"
	cam.look_at_from_position(Vector3(1.35, 1.05, -1.85), Vector3(0, 0.92, 0), Vector3.UP)
	await _frames(140, 0.0, 3.95); await _shot("v9-hands-closeup")
	label.text = "v9 alive Feet: toes flex"
	cam.look_at_from_position(Vector3(0.65, 0.45, -1.65), Vector3(0, 0.10, 0), Vector3.UP)
	await _frames(120, 0.0, 3.95); await _shot("v9-feet-closeup")
	label.text = "v9 alive Idle breathing hair cloth attached"
	cam.look_at_from_position(Vector3(0.55, 1.15, -2.5), Vector3(0, 1.02, 0), Vector3.UP)
	await _frames(140, 0.0, 3.95); await _shot("v9-idle-front")
	label.text = "v9 alive Walk hair cloth physics"
	cam.look_at_from_position(Vector3(1.15, 1.05, -2.9), Vector3(0, 0.95, 0), Vector3.UP)
	await _frames(160, 4.0, 7.95); await _shot("v9-walk")
	label.text = "v9 alive Head walk side hair seated"
	cam.look_at_from_position(Vector3(1.05, 1.70, -0.25), Vector3(0, 1.64, 0), Vector3.UP)
	await _frames(140, 4.0, 7.95); await _shot("v9-head-walk-side")
	label.text = "v9 alive Pants down off legs"
	cam.look_at_from_position(Vector3(0.8, 1.0, -2.9), Vector3(0, 0.88, 0), Vector3.UP)
	await _frames(150, 11.0, 13.85); await _shot("v9-pants-down-thighs")
	label.text = "v9 alive Redressed walk"
	cam.look_at_from_position(Vector3(-1.1, 1.1, -3.0), Vector3(0, 0.95, 0), Vector3.UP)
	await _frames(140, 28.0, 31.95); await _shot("v9-walk-redressed")
	recording = false
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
