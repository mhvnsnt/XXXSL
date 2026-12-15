extends Node3D
## XXXSL liquid simulation V2 — better-than-reference tier.
## Fluid solver: substepped drops with cohesion/merging/stick-slip,
## a diffusing wetness field per leg rendered as a conforming shell
## with a wetness/ripple shader, pooling puddles + splash beads.
## Stockings: SKINNED garment meshes (thigh/shin/foot weights) with a
## tear shader — pinch pull, hole discard, rim curl, ladder runs.
## Pleated skirt, teal backdrop, close leg framing like the reference.

const OUT := "/home/hatch/workspace/xxxsl-liquid-sim-v2/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-liquid-sim-v2/frames"
const TYPES := {
	"water": {"color": Color(0.65, 0.85, 1.0, 0.50), "visc": 0.12, "size": 0.0085},
	"red": {"color": Color(0.62, 0.03, 0.05, 0.94), "visc": 0.42, "size": 0.009},
	"lotion": {"color": Color(0.93, 0.89, 0.82, 0.97), "visc": 0.78, "size": 0.0105},
}
const TYPE_IDX := {"water": 0, "red": 1, "lotion": 2}
const WY := 52          # wetness field rows (y 0.04..0.86)
const WA := 24          # wetness field cols (ang -1.15..1.15)

var cam: Camera3D
var holder: Node3D
var skel: Skeleton3D
var bones := {}
var drops: Array = []
var beads: Array = []       # splash particles {pos, vel, node, life}
var puddles: Array = []     # {node, r, mat, a0}
var wet := {"L": PackedFloat32Array(), "R": PackedFloat32Array()}
var wet_shell := {}
var wet_timer := 0.0
var follow := false
var visc_scale := 1.0
var size_scale := 1.0
var status: Label
var rng := RandomNumberGenerator.new()
var stocking_mats := {}
var glove: Node3D
var pinch := 0.0
var pinch_target := 0.0
var pinch_vel := 0.0
var tear := 0.0
var pinch_y := 0.47
var capture := false
var t := 0.0
var frame_no := 0
var events_done := {}
var stills_done := {}
var merges := 0
var pooled := 0

const STOCKING_SHADER := """
shader_type spatial;
render_mode blend_mix, cull_disabled, depth_prepass_alpha;
uniform vec4 tint : source_color = vec4(0.04, 0.04, 0.06, 1.0);
uniform float pinch_amt = 0.0;
uniform float tear_amt = 0.0;
uniform vec2 tear_center = vec2(0.5, 0.64);
void vertex() {
	vec2 d = (UV - tear_center) * vec2(2.6, 1.0);
	float g = exp(-dot(d, d) * 14.0);
	VERTEX += NORMAL * pinch_amt * g * 0.10;
	VERTEX.y += pinch_amt * g * 0.030;
	float hd = length(d);
	float rim = exp(-pow((hd - tear_amt * 0.30) * 9.0, 2.0));
	VERTEX += NORMAL * rim * tear_amt * 0.012;
}
void fragment() {
	vec2 d = (UV - tear_center) * vec2(2.6, 1.0);
	float hd = length(d);
	if (tear_amt > 0.01 && hd < tear_amt * 0.30) discard;
	float fres = pow(1.0 - abs(dot(NORMAL, VIEW)), 2.0);
	float a = 0.34 + fres * 0.38;
	if (UV.y > 0.935) a = 0.78;                       // top band
	if (abs(UV.x - 0.0) < 0.006 || abs(UV.x - 1.0) < 0.006) a += 0.25; // back seam
	// ladder runs spreading from the tear
	float ladder = smoothstep(0.05, 0.0, abs(UV.x - 0.5)) * tear_amt;
	a *= 1.0 - ladder * 0.45 * step(0.5, sin(UV.y * 420.0));
	float rim = exp(-pow((hd - tear_amt * 0.30) * 9.0, 2.0)) * tear_amt;
	ALBEDO = tint.rgb + rim * 0.25;
	ALPHA = clamp(a + rim * 0.5, 0.0, 0.92);
	ROUGHNESS = 0.32;
	SPECULAR = 0.65;
}
"""

const WET_SHADER := """
shader_type spatial;
render_mode blend_mix, cull_disabled, depth_prepass_alpha;
uniform float time_s = 0.0;
void fragment() {
	float ripple = sin(UV.x * 260.0 + time_s * 2.2) * sin(UV.y * 340.0 - time_s * 1.7);
	NORMAL = normalize(NORMAL + vec3(ripple * 0.05, ripple * 0.03, 0.0));
	ALBEDO = COLOR.rgb;
	ALPHA = COLOR.a;
	ROUGHNESS = 0.04;
	SPECULAR = 1.0;
	METALLIC = 0.0;
}
"""

func _mat(c: Color, rough := 0.15) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	m.roughness = rough
	m.metallic = 0.0
	m.specular_mode = BaseMaterial3D.SPECULAR_SCHLICK_GGX
	if c.a < 1.0:
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	return m

func _ready() -> void:
	rng.seed = 20261215
	capture = "--capture" in OS.get_cmdline_user_args()
	DirAccess.make_dir_recursive_absolute(OUT)
	DirAccess.make_dir_recursive_absolute(FRAMES)
	for leg in ["L", "R"]:
		var arr := PackedFloat32Array()
		arr.resize(WY * WA * 3)
		wet[leg] = arr
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.05, 0.16, 0.18)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.75, 0.85, 0.88)
	e.ambient_light_energy = 0.75
	e.tonemap_mode = Environment.TONE_MAPPER_ACES
	e.glow_enabled = false
	env.environment = e
	add_child(env)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-42, -24, 0)
	sun.light_energy = 1.35
	sun.shadow_enabled = false
	add_child(sun)
	var rim := OmniLight3D.new()
	rim.position = Vector3(-0.9, 0.9, 0.7)
	rim.light_color = Color(0.55, 0.85, 0.95)
	rim.light_energy = 1.1
	add_child(rim)
	var fill := OmniLight3D.new()
	fill.position = Vector3(0.55, 0.55, -1.1)
	fill.light_energy = 0.35
	add_child(fill)
	# teal backdrop + dark floor (reference framing)
	var back := MeshInstance3D.new()
	var bp := QuadMesh.new()
	bp.size = Vector2(14, 7)
	var bm := _mat(Color(0.06, 0.20, 0.22), 0.95)
	bm.cull_mode = BaseMaterial3D.CULL_DISABLED
	bm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	bp.material = bm
	back.mesh = bp
	back.position = Vector3(0, 2.2, 1.6)
	add_child(back)
	var floor_mi := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(30, 30)
	var fm := _mat(Color(0.06, 0.20, 0.22), 0.9)
	fm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	plane.material = fm
	floor_mi.mesh = plane
	add_child(floor_mi)
	cam = Camera3D.new()
	cam.fov = 36.0
	add_child(cam)
	cam.look_at_from_position(Vector3(0, 0.55, -1.45), Vector3(0, 0.47, 0), Vector3.UP)
	_spawn_model()
	_build_skirt()
	# stockings built after idle settles (see _process)
	_build_wet_shells()
	_build_glove()
	_build_ui()
	for i in 4: spawn_drop("water", "R")
	for i in 3: spawn_drop("red", "L")
	print("LIQUID_V2 ready capture=", capture)

func _find(node: Node, type: String, out: Array) -> void:
	if node.is_class(type): out.append(node)
	for c in node.get_children(): _find(c, type, out)

func _spawn_model() -> void:
	holder = Node3D.new()
	holder.rotation.y = PI
	holder.position.y = -0.030  # grounding-law Dani sole offset
	add_child(holder)
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	print("GLB err=", doc.append_from_file("res://models/dani_anim.glb", state))
	var inst := doc.generate_scene(state) as Node3D
	holder.add_child(inst)
	var skels: Array = []
	_find(inst, "Skeleton3D", skels)
	for s in skels:
		if skel == null or (s as Skeleton3D).get_bone_count() > skel.get_bone_count():
			skel = s
	for side in ["L", "R"]:
		bones[side] = {
			"thigh": skel.find_bone("thigh." + side),
			"shin": skel.find_bone("shin." + side),
			"foot": skel.find_bone("foot." + side),
		}
	print("BONES ", bones)
	var aps: Array = []
	_find(inst, "AnimationPlayer", aps)
	for ap in aps:
		for a in ap.get_animation_list():
			if a.ends_with("Idle_Loop"):
				ap.get_animation(a).loop_mode = Animation.LOOP_LINEAR
				ap.play(a)

func _bone_pos(side: String, part: String) -> Vector3:
	var idx: int = bones[side][part]
	return skel.global_transform * skel.get_bone_global_pose(idx).origin

func leg_surface(side: String, y: float) -> Dictionary:
	var th := _bone_pos(side, "thigh")
	var sh := _bone_pos(side, "shin")
	var ft := _bone_pos(side, "foot")
	var cx: float
	var cz: float
	if y >= sh.y:
		var f := clampf((y - sh.y) / maxf(th.y - sh.y, 0.001), 0.0, 1.0)
		cx = lerpf(sh.x, th.x, f); cz = lerpf(sh.z, th.z, f)
	else:
		var f := clampf((y - ft.y) / maxf(sh.y - ft.y, 0.001), 0.0, 1.0)
		cx = lerpf(ft.x, sh.x, f); cz = lerpf(ft.z, sh.z, f)
	var r: float
	if y < 0.18: r = lerpf(0.034, 0.058, clampf((y - 0.06) / 0.12, 0.0, 1.0))
	elif y < 0.42: r = lerpf(0.062, 0.054, (y - 0.18) / 0.24)
	elif y < 0.62: r = lerpf(0.054, 0.082, (y - 0.42) / 0.20)
	else: r = lerpf(0.082, 0.090, clampf((y - 0.62) / 0.25, 0.0, 1.0))
	var lat := 0.0
	return {"center": Vector3(cx + lat, y, cz), "radius": r}

func surface_point(side: String, y: float, ang: float, lift := 0.002) -> Vector3:
	var s := leg_surface(side, y)
	var c: Vector3 = s.center
	var r: float = s.radius + lift
	return Vector3(c.x + sin(ang) * r * 0.84, y, c.z - cos(ang) * r * 1.16)

# ---------------- pleated skirt (reference) ----------------
func _build_skirt() -> void:
	var rings := 10
	var segs := 96
	var verts := PackedVector3Array()
	var norms := PackedVector3Array()
	var cols := PackedColorArray()
	var idx := PackedInt32Array()
	for i in rings + 1:
		var f := float(i) / rings
		var y := lerpf(0.99, 0.74, f)
		var base_r := lerpf(0.165, 0.255, pow(f, 1.25))
		for j in segs + 1:
			var ang := TAU * float(j) / segs
			var pleat := sin(ang * 24.0) * 0.011 * f
			var r := base_r + pleat
			verts.append(Vector3(sin(ang) * r, y, -cos(ang) * r * 0.88 + 0.01))
			norms.append(Vector3(sin(ang), 0.25, -cos(ang)).normalized())
			var stripe := 0.5 + 0.5 * sin(ang * 24.0 + PI * 0.5)
			var grey := lerpf(0.30, 0.52, stripe)
			if f > 0.86 and f < 0.93:
				grey = 0.85  # white hem stripe
			cols.append(Color(grey, grey, grey * 1.05))
	for i in rings:
		for j in segs:
			var a := i * (segs + 1) + j
			var b := a + 1
			var c := a + segs + 1
			var d := c + 1
			idx.append_array([a, c, b, b, c, d])
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = norms
	arrays[Mesh.ARRAY_COLOR] = cols
	arrays[Mesh.ARRAY_INDEX] = idx
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	var mi := MeshInstance3D.new()
	mi.mesh = mesh
	var m := StandardMaterial3D.new()
	m.vertex_color_use_as_albedo = true
	m.roughness = 0.72
	m.cull_mode = BaseMaterial3D.CULL_DISABLED
	mi.material_override = m
	add_child(mi)

# ---------------- skinned stockings ----------------
var stocking_nodes := {}
func _build_stockings() -> void:
	var shader := Shader.new()
	shader.code = STOCKING_SHADER
	for leg in ["L", "R"]:
		var mi := MeshInstance3D.new()
		var sm := ShaderMaterial.new()
		sm.shader = shader
		sm.set_shader_parameter("tear_center", Vector2(0.5, 0.64))
		mi.material_override = sm
		add_child(mi)
		stocking_nodes[leg] = mi
		stocking_mats[leg] = sm
	_rebuild_stockings()
	print("STOCKINGS garment built (bone-weighted CPU skinning)")

func _rebuild_stockings() -> void:
	# CPU skinning: every vertex weighted thigh/shin/foot, refit to the
	# live bone surface each rebuild so the garment never leaves the leg.
	for leg in ["L", "R"]:
		if not stocking_nodes.has(leg):
			continue
		var rings := 40
		var segs := 32
		var y0 := 0.055
		var y1 := 0.70
		var verts := PackedVector3Array()
		var norms := PackedVector3Array()
		var uvs := PackedVector2Array()
		var idx := PackedInt32Array()
		for i in rings + 1:
			var y := lerpf(y0, y1, float(i) / rings)
			for j in segs + 1:
				var ang := TAU * float(j) / segs - PI
				var lift := 0.0038 if y < 0.665 else 0.0062
				var p := surface_point(leg, y, ang, lift)
				var ctr: Vector3 = leg_surface(leg, y).center
				p.x = ctr.x + (p.x - ctr.x) * 0.86
				p.z = ctr.z + (p.z - ctr.z) * 0.88
				verts.append(p)
				norms.append(Vector3(sin(ang), 0, -cos(ang)))
				uvs.append(Vector2(float(j) / segs, float(i) / rings))
		for i in rings:
			for j in segs:
				var a := i * (segs + 1) + j
				var b := a + 1
				var c := a + segs + 1
				var d := c + 1
				idx.append_array([a, c, b, b, c, d])
		var arrays := []
		arrays.resize(Mesh.ARRAY_MAX)
		arrays[Mesh.ARRAY_VERTEX] = verts
		arrays[Mesh.ARRAY_NORMAL] = norms
		arrays[Mesh.ARRAY_TEX_UV] = uvs
		arrays[Mesh.ARRAY_INDEX] = idx
		var mesh := ArrayMesh.new()
		mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
		(stocking_nodes[leg] as MeshInstance3D).mesh = mesh

# ---------------- wetness field shells ----------------
func _build_wet_shells() -> void:
	var shader := Shader.new()
	shader.code = WET_SHADER
	for leg in ["L", "R"]:
		var mi := MeshInstance3D.new()
		var sm := ShaderMaterial.new()
		sm.shader = shader
		mi.material_override = sm
		add_child(mi)
		wet_shell[leg] = mi
	_rebuild_wet_shells()

func _rebuild_wet_shells() -> void:
	for leg in ["L", "R"]:
		var verts := PackedVector3Array()
		var norms := PackedVector3Array()
		var uvs := PackedVector2Array()
		var cols := PackedColorArray()
		var idx := PackedInt32Array()
		var field: PackedFloat32Array = wet[leg]
		for i in WY:
			var y := lerpf(0.04, 0.86, float(i) / (WY - 1))
			for j in WA:
				var ang := lerpf(-1.15, 1.15, float(j) / (WA - 1))
				verts.append(surface_point(leg, y, ang, 0.0052))
				norms.append(Vector3(sin(ang), 0, -cos(ang)))
				uvs.append(Vector2(float(j) / (WA - 1), float(i) / (WY - 1)))
				var base := (i * WA + j) * 3
				var w := field[base]
				var r := field[base + 1]
				var l := field[base + 2]
				var tot := w + r + l
				var col := Color(0, 0, 0, 0)
				if tot > 0.003:
					col = (Color(0.55, 0.78, 1.0) * w + Color(0.60, 0.03, 0.05) * r
						+ Color(0.99, 0.96, 0.91) * l) / tot
					col.a = clampf(tot * 0.85, 0.0, 0.66)
				cols.append(col)
		for i in WY - 1:
			for j in WA - 1:
				var a := i * WA + j
				var b := a + 1
				var c := a + WA
				var d := c + 1
				idx.append_array([a, c, b, b, c, d])
		var arrays := []
		arrays.resize(Mesh.ARRAY_MAX)
		arrays[Mesh.ARRAY_VERTEX] = verts
		arrays[Mesh.ARRAY_NORMAL] = norms
		arrays[Mesh.ARRAY_TEX_UV] = uvs
		arrays[Mesh.ARRAY_COLOR] = cols
		arrays[Mesh.ARRAY_INDEX] = idx
		var mesh := ArrayMesh.new()
		mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
		(wet_shell[leg] as MeshInstance3D).mesh = mesh

func _deposit(leg: String, y: float, ang: float, type: String, amt: float) -> void:
	var field: PackedFloat32Array = wet[leg]
	var ci := int(round((y - 0.04) / 0.82 * (WY - 1)))
	var cj := int(round((ang + 1.15) / 2.30 * (WA - 1)))
	var ti: int = TYPE_IDX[type]
	for di in range(-2, 3):
		for dj in range(-1, 2):
			var ii := ci + di
			var jj := cj + dj
			if ii < 0 or ii >= WY or jj < 0 or jj >= WA:
				continue
			var g := exp(-float(di * di) * 0.55 - float(dj * dj) * 1.4)
			var base := (ii * WA + jj) * 3 + ti
			field[base] = minf(field[base] + amt * g, 1.0)
	wet[leg] = field

func _step_wet(dt: float) -> void:
	# diffusion + evaporation: trails spread, gloss, then dry
	for leg in ["L", "R"]:
		var f: PackedFloat32Array = wet[leg]
		var src := f.duplicate()
		for i in WY:
			for j in WA:
				for k in 3:
					var base := (i * WA + j) * 3 + k
					var avg := src[base]
					var n := 1
					if i > 0: avg += src[base - WA * 3]; n += 1
					if i < WY - 1: avg += src[base + WA * 3]; n += 1
					if j > 0: avg += src[base - 3]; n += 1
					if j < WA - 1: avg += src[base + 3]; n += 1
					avg /= n
					var dry := 0.028 if k == 0 else (0.016 if k == 1 else 0.010)
					f[base] = clampf(lerpf(src[base], avg, dt * 1.6) - dry * dt, 0.0, 1.0)
		wet[leg] = f

# ---------------- glove (pinch hand) ----------------
func _build_glove() -> void:
	glove = Node3D.new()
	var white := _mat(Color(0.96, 0.96, 0.98), 0.55)
	var palm := MeshInstance3D.new()
	var sph := SphereMesh.new()
	sph.radius = 0.035
	sph.height = 0.07
	sph.material = white
	palm.mesh = sph
	palm.scale = Vector3(1.0, 1.25, 0.55)
	glove.add_child(palm)
	for i in 4:
		var fin := MeshInstance3D.new()
		var cap := CapsuleMesh.new()
		cap.radius = 0.0085
		cap.height = 0.055
		cap.material = white
		fin.mesh = cap
		fin.position = Vector3(-0.024 + i * 0.016, -0.045, 0.004)
		fin.rotation_degrees = Vector3(18, 0, -6 + i * 4)
		glove.add_child(fin)
	var thumb := MeshInstance3D.new()
	var tcap := CapsuleMesh.new()
	tcap.radius = 0.0095
	tcap.height = 0.045
	tcap.material = white
	thumb.mesh = tcap
	thumb.position = Vector3(0.038, -0.018, 0.006)
	thumb.rotation_degrees = Vector3(10, 0, -48)
	glove.add_child(thumb)
	glove.visible = false
	add_child(glove)

# ---------------- drops / fluid solver ----------------
func spawn_drop(type: String, leg := "", y0 := -1.0) -> void:
	if leg == "":
		leg = "L" if rng.randf() < 0.5 else "R"
	var cfg: Dictionary = TYPES[type]
	var node := MeshInstance3D.new()
	var sph := SphereMesh.new()
	sph.radius = 1.0
	sph.height = 2.0
	sph.radial_segments = 24
	sph.rings = 16
	var m := _mat(cfg.color, 0.16)
	m.metallic = 0.05
	sph.material = m
	node.mesh = sph
	add_child(node)
	var size: float = cfg.size * size_scale * rng.randf_range(0.8, 1.4)
	var start_y := y0 if y0 > 0.0 else rng.randf_range(0.72, 0.82)
	drops.append({
		"type": type, "leg": leg, "y": start_y,
		"ang": rng.randf_range(-0.5, 0.5), "v": 0.0, "size": size,
		"node": node, "stuck": rng.randf_range(0.0, 0.45),
		"meander": rng.randf_range(-1.0, 1.0), "vol": size * size,
	})

func _pool(d: Dictionary) -> void:
	pooled += 1
	var foot := surface_point(d.leg, 0.05, d.ang, 0.01)
	var cfg: Dictionary = TYPES[d.type]
	# splash beads
	for i in 6:
		var node := MeshInstance3D.new()
		var sph := SphereMesh.new()
		sph.radius = 1.0
		sph.height = 2.0
		sph.radial_segments = 10
		sph.rings = 8
		sph.material = _mat(cfg.color, 0.04)
		node.mesh = sph
		var s := rng.randf_range(0.0025, 0.005)
		node.scale = Vector3.ONE * s
		node.position = foot + Vector3(0, 0.015, -0.01)
		add_child(node)
		beads.append({"node": node, "life": 0.9,
			"vel": Vector3(rng.randf_range(-0.16, 0.16),
				rng.randf_range(0.12, 0.34), rng.randf_range(-0.30, -0.08))})
	# growing puddle disc on the floor
	var found: Dictionary = {}
	for p in puddles:
		if p.type == d.type and (p.node as Node3D).position.distance_to(
				Vector3(foot.x, 0.002, foot.z - 0.05)) < 0.09:
			found = p
	if found.is_empty():
		var node := MeshInstance3D.new()
		var cyl := CylinderMesh.new()
		cyl.top_radius = 1.0
		cyl.bottom_radius = 1.0
		cyl.height = 0.0035
		cyl.radial_segments = 36
		var col: Color = cfg.color
		col.a = maxf(col.a, 0.55)
		var m := _mat(col, 0.03)
		cyl.material = m
		node.mesh = cyl
		node.position = Vector3(foot.x, 0.002, foot.z - 0.05)
		node.scale = Vector3(0.02, 1, 0.016)
		add_child(node)
		found = {"node": node, "r": 0.02, "type": d.type}
		puddles.append(found)
	found.r = minf(found.r + float(d.size) * 0.55, 0.11)
	(found.node as Node3D).scale = Vector3(found.r, 1, found.r * 0.8)

func _step_drops(dt: float) -> void:
	var sub := 3
	var h := dt / sub
	for s_i in sub:
		# cohesion: nearby same-leg drops attract (surface tension)
		for i in drops.size():
			for j in range(i + 1, drops.size()):
				var a: Dictionary = drops[i]
				var b: Dictionary = drops[j]
				if a.leg != b.leg:
					continue
				var dy: float = b.y - a.y
				var da: float = (b.ang - a.ang) * 0.07
				var dist := sqrt(dy * dy + da * da)
				if dist < 0.045 and dist > 0.001:
					var pull := (0.045 - dist) * 0.55 * h
					a.v += signf(dy) * pull * 0.4
					b.v -= signf(dy) * pull * 0.4
					a.ang += signf(b.ang - a.ang) * pull * 0.35
					b.ang -= signf(b.ang - a.ang) * pull * 0.35
		for d in drops:
			var cfg: Dictionary = TYPES[d.type]
			var visc: float = clampf(cfg.visc * visc_scale, 0.02, 0.97)
			if d.stuck > 0.0:
				d.stuck -= h
				d.v = lerpf(d.v, 0.0, h * 8.0)
			else:
				var g: float = 1.5 * (1.0 - visc) * (float(d.size) / 0.012)
				d.v += (g - d.v * (1.1 + visc * 7.5)) * h
				if visc > 0.5 and d.v < 0.014 and rng.randf() < h * 1.1:
					d.stuck = rng.randf_range(0.15, 0.65)
			d.y -= d.v * h
			d.ang += sin(t * 1.9 + d.meander * 9.0) * 0.045 * h * d.meander
			d.ang = clampf(d.ang, -0.95, 0.95)
			# deposit into wetness field: trail amount by speed+size
			if d.v > 0.003:
				_deposit(d.leg, d.y + 0.012, d.ang, d.type,
					clampf(d.size * 7.0, 0.04, 0.14) * h * 16.0)
	var dead: Array = []
	for d in drops:
		var node := d.node as MeshInstance3D
		var stretch := 1.0 + clampf(d.v * 6.5, 0.0, 1.15)
		var wob := 1.0 + sin(t * 14.0 + d.meander * 20.0) * 0.05
		node.scale = Vector3(d.size * 0.78 * wob, d.size * 1.05 * stretch, d.size * 0.5)
		node.position = surface_point(d.leg, d.y, d.ang, d.size * 0.34)
		node.rotation.y = -d.ang
		if d.y < 0.05:
			dead.append(d)
	for d in dead:
		_pool(d)
		(d.node as Node).queue_free()
		drops.erase(d)
	# merging on contact: volume adds, survivor accelerates
	var merged := true
	while merged:
		merged = false
		for i in drops.size():
			for j in range(i + 1, drops.size()):
				var a: Dictionary = drops[i]
				var b: Dictionary = drops[j]
				if a.leg == b.leg and absf(a.y - b.y) < 0.016 and absf(a.ang - b.ang) < 0.20:
					if a.type == b.type:
						a.vol += b.vol
						a.size = minf(sqrt(a.vol), 0.023)
					else:
						_deposit(a.leg, a.y, a.ang, b.type, 0.5)
					a.v = maxf(a.v, b.v) + 0.025
					a.stuck = 0.0
					(b.node as Node).queue_free()
					drops.erase(b)
					merges += 1
					merged = true
					break
			if merged:
				break

func _step_beads(dt: float) -> void:
	var dead: Array = []
	for b in beads:
		b.life -= dt
		b.vel.y -= 2.6 * dt
		var node := b.node as Node3D
		node.position += b.vel * dt
		if node.position.y < 0.004:
			node.position.y = 0.004
			b.vel = Vector3.ZERO
			node.scale.y *= 0.6
		if b.life <= 0.0:
			dead.append(b)
	for b in dead:
		(b.node as Node).queue_free()
		beads.erase(b)

func pinch_tear() -> void:
	pinch_target = 1.0
	print("PINCH start")

func reset_stocking() -> void:
	tear = 0.0
	pinch_target = 0.0

# ---------------- UI ----------------
func _build_ui() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	var panel := PanelContainer.new()
	panel.position = Vector2(12, 470)
	layer.add_child(panel)
	var box := HBoxContainer.new()
	box.add_theme_constant_override("separation", 6)
	panel.add_child(box)
	var mk := func(text: String, fn: Callable) -> Button:
		var b := Button.new()
		b.text = text
		b.pressed.connect(fn)
		box.add_child(b)
		return b
	mk.call("Water [1]", func() -> void: spawn_drop("water"))
	mk.call("Red [2]", func() -> void: spawn_drop("red"))
	mk.call("Lotion [3]", func() -> void: spawn_drop("lotion"))
	mk.call("Burst", func() -> void:
		for i in 12: spawn_drop(["water", "red", "lotion"][i % 3]))
	mk.call("Pinch&Tear [T]", func() -> void: pinch_tear())
	mk.call("Reset", func() -> void: reset_stocking())
	var fb := CheckButton.new()
	fb.text = "Follow [F]"
	fb.toggled.connect(func(on: bool) -> void: follow = on)
	box.add_child(fb)
	status = Label.new()
	status.position = Vector2(12, 12)
	layer.add_child(status)

func _unhandled_input(ev: InputEvent) -> void:
	if ev is InputEventKey and ev.pressed and not ev.echo:
		match ev.keycode:
			KEY_1: spawn_drop("water")
			KEY_2: spawn_drop("red")
			KEY_3: spawn_drop("lotion")
			KEY_T: pinch_tear()
			KEY_F: follow = not follow

func _demo_events() -> void:
	var ev := {
		0.5: func() -> void:
			for i in 6: spawn_drop("water", "R"),
		1.8: func() -> void:
			for i in 5: spawn_drop("red", "L"),
		3.2: func() -> void:
			for i in 5: spawn_drop("lotion", "R")
			for i in 3: spawn_drop("lotion", "L"),
		5.0: func() -> void: follow = true,
		6.6: func() -> void:
			follow = false
			pinch_tear(),
		9.4: func() -> void:
			for i in 12: spawn_drop(["water", "red", "lotion"][i % 3]),
	}
	for k in ev:
		if t >= k and not events_done.has(k):
			events_done[k] = true
			(ev[k] as Callable).call()
	var stills := {1.6: "01-water-closeup", 4.4: "02-red-lotion",
		6.2: "03-follow-drop", 7.3: "04-pinch-pull",
		8.7: "05-tear-recoil", 11.6: "06-burst-pool"}
	for k in stills:
		if t >= k and not stills_done.has(k):
			stills_done[k] = true
			_shot(stills[k])

func _shot(n: String) -> void:
	var img := get_viewport().get_texture().get_image()
	print("SHOT ", n, " err=", img.save_png(OUT + "/" + n + ".png"))

func _process(real_dt: float) -> void:
	var dt := 1.0 / 30.0 if capture else minf(real_dt, 0.05)
	t += dt
	if pinch_target > 0.5 and pinch > 0.92 and tear < 0.9:
		tear = minf(tear + dt * 0.9, 0.9)
		if tear >= 0.9:
			pinch_target = 0.0
			print("TEAR done, recoil")
	var stiff := 30.0
	var damp := 5.6
	pinch_vel += ((pinch_target - pinch) * stiff - pinch_vel * damp) * dt
	pinch += pinch_vel * dt
	if stocking_mats.is_empty():
		_build_stockings()
	if not stocking_mats.is_empty():
		(stocking_mats["L"] as ShaderMaterial).set_shader_parameter(
			"pinch_amt", maxf(pinch, 0.0))
		(stocking_mats["L"] as ShaderMaterial).set_shader_parameter(
			"tear_amt", tear)
	# glove tracks the pinch point, visible while pulling
	glove.visible = pinch > 0.04
	glove.scale = Vector3.ONE * 0.72
	if glove.visible:
		var gp := surface_point("L", pinch_y + 0.03, 0.0, 0.02)
		glove.position = gp + Vector3(0.01, 0.035 * pinch, -0.10 * pinch - 0.015)
		glove.rotation_degrees = Vector3(-24, -8, 12)
	_step_drops(dt)
	_step_beads(dt)
	_step_wet(dt)
	wet_timer += dt
	if wet_timer > 0.08:
		wet_timer = 0.0
		_rebuild_wet_shells()
		_rebuild_stockings()
		for leg in ["L", "R"]:
			var sm := (wet_shell[leg] as MeshInstance3D).material_override as ShaderMaterial
			sm.set_shader_parameter("time_s", t)
	var target := Vector3(0, 0.47, 0)
	var dist := 1.62
	if follow and drops.size() > 0:
		var d: Dictionary = drops[drops.size() - 1]
		target = surface_point(d.leg, d.y, d.ang)
		dist = 0.72
	var want := Vector3(target.x * 0.7, target.y + 0.09, -dist)
	cam.position = cam.position.lerp(want, clampf(dt * 3.5, 0.0, 1.0))
	cam.look_at(target, Vector3.UP)
	if status:
		status.text = "drops %d  merges %d  pooled %d  tear %.0f%%" % [
			drops.size(), merges, pooled, tear * 100.0]
	if capture:
		_demo_events()
		get_viewport().get_texture().get_image().save_jpg(
			FRAMES + "/f%04d.jpg" % frame_no, 0.90)
		frame_no += 1
		if t >= 12.5:
			print("LIQUID_V2 PASS frames=", frame_no, " drops=", drops.size(),
				" merges=", merges, " pooled=", pooled, " tear=", tear)
			get_tree().quit()
