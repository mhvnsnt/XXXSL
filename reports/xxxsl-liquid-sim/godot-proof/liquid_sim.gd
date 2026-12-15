extends Node3D
## XXXSL liquid simulation: drops run down legs leaving wet trails,
## sheer stocking pinch / pull / tear / recoil, spawn + follow controls.
## Drops ride the real leg-bone surface (thigh/shin/foot), stick-slip
## by viscosity: water fast+thin, red medium, lotion slow+thick.

const OUT := "/home/hatch/workspace/xxxsl-liquid-sim/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-liquid-sim/frames"
const TYPES := {
	"water": {"color": Color(0.55, 0.80, 1.0, 0.55), "visc": 0.15, "size": 0.009, "trail": 0.0055},
	"red": {"color": Color(0.72, 0.05, 0.08, 0.92), "visc": 0.45, "size": 0.011, "trail": 0.0075},
	"lotion": {"color": Color(0.98, 0.94, 0.88, 0.96), "visc": 0.80, "size": 0.013, "trail": 0.011},
}

var cam: Camera3D
var skel: Skeleton3D
var bones := {}            # "L"/"R" -> {thigh, shin, foot} bone indices
var drops: Array = []      # {type, leg, y, ang, v, size, node, last_trail_y, stuck}
var trails: Array = []     # {node, age, life, mat}
var follow := false
var visc_scale := 1.0
var size_scale := 1.0
var status: Label
var rng := RandomNumberGenerator.new()

# stocking state
var stocking: MeshInstance3D
var pinch := 0.0           # 0..1 pull amount (spring-driven)
var pinch_target := 0.0
var pinch_vel := 0.0
var tear := 0.0            # 0..1 hole size, stays after tearing
var pinch_y := 0.46
var stocking_dirty := true

var capture := false
var t := 0.0
var frame_no := 0
var events_done := {}
var stills_done := {}

func _mat(c: Color, rough := 0.15, metallic := 0.0) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	m.roughness = rough
	m.metallic = metallic
	if c.a < 1.0:
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	return m

func _ready() -> void:
	rng.seed = 20261214
	capture = "--capture" in OS.get_cmdline_user_args()
	DirAccess.make_dir_recursive_absolute(OUT)
	DirAccess.make_dir_recursive_absolute(FRAMES)
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.09, 0.10, 0.13)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.85, 0.87, 0.92)
	e.ambient_light_energy = 0.85
	e.tonemap_mode = Environment.TONE_MAPPER_ACES
	env.environment = e
	add_child(env)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-48, -28, 0)
	sun.light_energy = 1.2
	sun.shadow_enabled = true
	add_child(sun)
	var fill := OmniLight3D.new()
	fill.position = Vector3(0.6, 0.8, -1.2)
	fill.light_energy = 0.7
	add_child(fill)
	var floor_mi := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(30, 30)
	plane.material = _mat(Color(0.22, 0.23, 0.27), 0.9)
	floor_mi.mesh = plane
	add_child(floor_mi)
	cam = Camera3D.new()
	cam.fov = 38.0
	add_child(cam)
	cam.look_at_from_position(Vector3(0, 0.62, -1.85), Vector3(0, 0.52, 0), Vector3.UP)
	_spawn_model()
	_build_shorts()
	_build_stocking()
	_build_ui()
	# opening drops so first frame already reads
	for i in 4: spawn_drop("water", "R")
	for i in 3: spawn_drop("red", "L")
	print("LIQUID_SIM ready capture=", capture)

func _find(node: Node, type: String, out: Array) -> void:
	if node.is_class(type): out.append(node)
	for c in node.get_children(): _find(c, type, out)

func _spawn_model() -> void:
	var holder := Node3D.new()
	holder.rotation.y = PI
	holder.position.y = -0.030  # grounding-law measured Dani sole offset
	add_child(holder)
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file("res://models/dani_anim.glb", state)
	print("GLB dani_anim err=", err)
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
				print("PLAY ", a)

func _bone_pos(side: String, part: String) -> Vector3:
	var idx: int = bones[side][part]
	return skel.global_transform * skel.get_bone_global_pose(idx).origin

## Leg centre + radius at height y, from real bone positions.
func leg_surface(side: String, y: float) -> Dictionary:
	var th := _bone_pos(side, "thigh")
	var sh := _bone_pos(side, "shin")
	var ft := _bone_pos(side, "foot")
	var cx: float
	var cz: float
	if y >= sh.y:
		var f := clampf((y - sh.y) / maxf(th.y - sh.y, 0.001), 0.0, 1.0)
		cx = lerpf(sh.x, th.x, f)
		cz = lerpf(sh.z, th.z, f)
	else:
		var f := clampf((y - ft.y) / maxf(sh.y - ft.y, 0.001), 0.0, 1.0)
		cx = lerpf(ft.x, sh.x, f)
		cz = lerpf(ft.z, sh.z, f)
	# radius profile: ankle .034, calf .062, knee .054, thigh .088
	var r: float
	if y < 0.18: r = lerpf(0.034, 0.058, clampf((y - 0.06) / 0.12, 0.0, 1.0))
	elif y < 0.42: r = lerpf(0.062, 0.054, (y - 0.18) / 0.24)
	elif y < 0.62: r = lerpf(0.054, 0.082, (y - 0.42) / 0.20)
	else: r = lerpf(0.082, 0.090, clampf((y - 0.62) / 0.25, 0.0, 1.0))
	var lat := (-1.0 if side == "L" else 1.0) * 0.035 * clampf((y - 0.10) / 0.55, 0.0, 1.0)
	return {"center": Vector3(cx + lat, y, cz), "radius": r}

func surface_point(side: String, y: float, ang: float, lift := 0.002) -> Vector3:
	var s := leg_surface(side, y)
	var c: Vector3 = s.center
	var r: float = s.radius + lift
	# elliptical leg section: narrower across, deeper front-to-back
	# ang 0 = front of leg (toward camera, -Z)
	return Vector3(c.x + sin(ang) * r * 0.84, y, c.z - cos(ang) * r * 1.16)

func _build_shorts() -> void:
	var mi := MeshInstance3D.new()
	var sph := SphereMesh.new()
	sph.radius = 0.20
	sph.height = 0.40
	sph.radial_segments = 32
	sph.rings = 20
	sph.material = _mat(Color(0.10, 0.10, 0.14), 0.75)
	mi.mesh = sph
	mi.position = Vector3(0, 0.93, 0.015)
	mi.scale = Vector3(1.02, 0.62, 0.80)
	add_child(mi)

# ---------------- stocking ----------------
func _build_stocking() -> void:
	stocking = MeshInstance3D.new()
	var m := StandardMaterial3D.new()
	m.albedo_color = Color(0.05, 0.05, 0.07, 0.40)
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.roughness = 0.35
	m.cull_mode = BaseMaterial3D.CULL_DISABLED
	stocking.material_override = m
	add_child(stocking)
	_rebuild_stocking()

func _rebuild_stocking() -> void:
	var rings := 34
	var segs := 28
	var y0 := 0.07
	var y1 := 0.68
	var verts := PackedVector3Array()
	var norms := PackedVector3Array()
	var idx := PackedInt32Array()
	var grid: Array = []
	for i in rings + 1:
		var y := lerpf(y0, y1, float(i) / rings)
		var row: Array = []
		for j in segs + 1:
			var ang := TAU * float(j) / segs - PI  # 0 at front after wrap
			var p := surface_point("L", y, ang, 0.0035)
			# top band sits slightly proud
			if y > 0.645:
				p = surface_point("L", y, ang, 0.006)
			# pinch pull: gaussian around (pinch_y, front), pulled out+up
			var d_ang := absf(wrapf(ang, -PI, PI))
			var g := exp(-pow((y - pinch_y) / 0.085, 2.0)) * exp(-pow(d_ang / 0.55, 2.0))
			if pinch > 0.001:
				p += Vector3(0, 0.035, -0.11) * pinch * g
			# tear rim: verts near hole edge curl outward
			if tear > 0.001:
				var hd := sqrt(pow((y - pinch_y) / 0.055, 2.0) + pow(d_ang / 0.42, 2.0))
				var rim := exp(-pow((hd - tear) / 0.18, 2.0))
				p += Vector3(sin(ang) * 0.010, 0.006, -0.016) * rim * tear
			row.append(verts.size())
			verts.append(p)
			norms.append(Vector3(sin(ang), 0, -cos(ang)))
		grid.append(row)
	for i in rings:
		for j in segs:
			var y := lerpf(y0, y1, (float(i) + 0.5) / rings)
			var ang := TAU * (float(j) + 0.5) / segs - PI
			var d_ang := absf(wrapf(ang, -PI, PI))
			# torn hole: skip triangles inside the tear ellipse
			if tear > 0.001:
				var hd := sqrt(pow((y - pinch_y) / 0.055, 2.0) + pow(d_ang / 0.42, 2.0))
				if hd < tear:
					continue
			var a: int = grid[i][j]
			var b: int = grid[i][j + 1]
			var c: int = grid[i + 1][j]
			var d: int = grid[i + 1][j + 1]
			idx.append_array([a, c, b, b, c, d])
	var arrays := []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = verts
	arrays[Mesh.ARRAY_NORMAL] = norms
	arrays[Mesh.ARRAY_INDEX] = idx
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	stocking.mesh = mesh

func pinch_tear() -> void:
	pinch_target = 1.0
	print("PINCH start")

func reset_stocking() -> void:
	tear = 0.0
	pinch_target = 0.0
	stocking_dirty = true

# ---------------- drops ----------------
func spawn_drop(type: String, leg := "") -> void:
	if leg == "":
		leg = "L" if rng.randf() < 0.5 else "R"
	var cfg: Dictionary = TYPES[type]
	var node := MeshInstance3D.new()
	var sph := SphereMesh.new()
	sph.radius = 1.0
	sph.height = 2.0
	sph.radial_segments = 20
	sph.rings = 14
	sph.material = _mat(cfg.color, 0.05)
	node.mesh = sph
	add_child(node)
	var size: float = cfg.size * size_scale * rng.randf_range(0.8, 1.35)
	var start_y := rng.randf_range(0.70, 0.80)
	drops.append({
		"type": type, "leg": leg, "y": start_y,
		"ang": rng.randf_range(-0.55, 0.55), "v": 0.0, "size": size,
		"node": node, "last_trail_y": start_y, "stuck": rng.randf_range(0.0, 0.5),
		"meander": rng.randf_range(-1.0, 1.0),
	})

func _leave_trail(d: Dictionary) -> void:
	var cfg: Dictionary = TYPES[d.type]
	var node := MeshInstance3D.new()
	var sph := SphereMesh.new()
	sph.radius = 1.0
	sph.height = 2.0
	sph.radial_segments = 14
	sph.rings = 8
	var col: Color = cfg.color
	col.a *= 0.62
	var m := _mat(col, 0.03)  # wet sheen
	sph.material = m
	node.mesh = sph
	var w: float = cfg.trail * size_scale
	node.scale = Vector3(w, w * 3.2, w * 0.28)
	node.position = surface_point(d.leg, d.y + w * 1.6, d.ang, 0.0012)
	node.rotation.y = -d.ang
	add_child(node)
	trails.append({"node": node, "age": 0.0, "life": 7.0, "mat": m, "a0": col.a})
	if trails.size() > 900:
		var old: Dictionary = trails.pop_front()
		(old.node as Node).queue_free()

func _step_drops(dt: float) -> void:
	var dead: Array = []
	for d in drops:
		var cfg: Dictionary = TYPES[d.type]
		var visc: float = clampf(cfg.visc * visc_scale, 0.02, 0.97)
		if d.stuck > 0.0:
			d.stuck -= dt
		else:
			# gravity vs viscous drag; bigger drops run faster
			var g: float = 1.35 * (1.0 - visc) * (float(d.size) / 0.013)
			d.v += (g - d.v * (1.2 + visc * 7.0)) * dt
			# stick-slip: viscous drops hesitate, then release
			if visc > 0.5 and d.v < 0.012 and rng.randf() < dt * 0.9:
				d.stuck = rng.randf_range(0.15, 0.7)
				d.v = 0.0
		d.y -= d.v * dt
		d.ang += sin(t * 1.7 + d.meander * 9.0) * 0.05 * dt * d.meander
		d.ang = clampf(d.ang, -0.95, 0.95)
		if d.v > 0.004:
			var steps := int((d.last_trail_y - d.y) / 0.008)
			for s_i in mini(steps, 6):
				var keep_y: float = d.y
				d.y = d.last_trail_y - 0.008 * float(s_i + 1)
				_leave_trail(d)
				d.y = keep_y
			if steps > 0:
				d.last_trail_y -= 0.008 * float(mini(steps, 6))
		var node := d.node as MeshInstance3D
		# teardrop: stretched by speed, flattened against skin
		var stretch := 1.0 + clampf(d.v * 6.0, 0.0, 1.1)
		node.scale = Vector3(d.size, d.size * 1.35 * stretch, d.size * 0.62)
		node.position = surface_point(d.leg, d.y, d.ang, d.size * 0.30)
		node.rotation.y = -d.ang
		if d.y < 0.045:
			dead.append(d)
	for d in dead:
		(d.node as Node).queue_free()
		drops.erase(d)
	# merging: same-type drops that meet combine and speed up
	for i in drops.size():
		for j in range(i + 1, drops.size()):
			var a: Dictionary = drops[i]
			var b: Dictionary = drops[j]
			if a.type == b.type and a.leg == b.leg and absf(a.y - b.y) < 0.02 and absf(a.ang - b.ang) < 0.22:
				a.size = minf(sqrt(a.size * a.size + b.size * b.size), 0.021)
				a.v = maxf(a.v, b.v) + 0.02
				b.y = -1.0
				(b.node as Node).queue_free()
				drops.erase(b)
				break

func _step_trails(dt: float) -> void:
	var dead: Array = []
	for tr in trails:
		tr.age += dt
		var f := clampf(1.0 - tr.age / tr.life, 0.0, 1.0)
		var m := tr.mat as StandardMaterial3D
		var c := m.albedo_color
		c.a = tr.a0 * f
		m.albedo_color = c
		if f <= 0.0:
			dead.append(tr)
	for tr in dead:
		(tr.node as Node).queue_free()
		trails.erase(tr)

# ---------------- UI / controls ----------------
func _build_ui() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	var panel := PanelContainer.new()
	panel.position = Vector2(14, 14)
	layer.add_child(panel)
	var box := VBoxContainer.new()
	box.add_theme_constant_override("separation", 6)
	panel.add_child(box)
	var title := Label.new()
	title.text = "LIQUID SIM — legs"
	box.add_child(title)
	var mk := func(text: String, fn: Callable) -> Button:
		var b := Button.new()
		b.text = text
		b.pressed.connect(fn)
		box.add_child(b)
		return b
	mk.call("Spawn Water  [1]", func() -> void: spawn_drop("water"))
	mk.call("Spawn Red  [2]", func() -> void: spawn_drop("red"))
	mk.call("Spawn Lotion  [3]", func() -> void: spawn_drop("lotion"))
	mk.call("Burst x12", func() -> void:
		for i in 12: spawn_drop(["water", "red", "lotion"][i % 3]))
	mk.call("Pinch & Tear Stocking  [T]", func() -> void: pinch_tear())
	mk.call("Reset Stocking", func() -> void: reset_stocking())
	var follow_btn := CheckButton.new()
	follow_btn.text = "Follow Drop  [F]"
	follow_btn.toggled.connect(func(on: bool) -> void: follow = on)
	box.add_child(follow_btn)
	var vl := Label.new()
	vl.text = "Viscosity"
	box.add_child(vl)
	var vs := HSlider.new()
	vs.min_value = 0.3
	vs.max_value = 2.0
	vs.value = 1.0
	vs.value_changed.connect(func(v: float) -> void: visc_scale = v)
	box.add_child(vs)
	var sl := Label.new()
	sl.text = "Drop Size"
	box.add_child(sl)
	var ss := HSlider.new()
	ss.min_value = 0.5
	ss.max_value = 2.2
	ss.value = 1.0
	ss.value_changed.connect(func(v: float) -> void: size_scale = v)
	box.add_child(ss)
	mk.call("Clear Trails", func() -> void:
		for tr in trails: (tr.node as Node).queue_free()
		trails.clear())
	status = Label.new()
	box.add_child(status)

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
		0.6: func() -> void:
			for i in 5: spawn_drop("water", "R"),
		2.0: func() -> void:
			for i in 4: spawn_drop("red", "L"),
		3.4: func() -> void:
			for i in 4: spawn_drop("lotion", "R"),
		5.0: func() -> void: follow = true,
		6.8: func() -> void:
			follow = false
			pinch_tear(),
		9.6: func() -> void:
			for i in 9: spawn_drop(["water", "red", "lotion"][i % 3]),
	}
	for k in ev:
		if t >= k and not events_done.has(k):
			events_done[k] = true
			(ev[k] as Callable).call()
	var stills := {1.8: "01-water-trails", 4.6: "02-red-lotion", 6.4: "03-follow-drop",
		7.35: "04-pinch-pull", 8.6: "05-tear-recoil", 11.4: "06-burst"}
	for k in stills:
		if t >= k and not stills_done.has(k):
			stills_done[k] = true
			_shot(stills[k])

func _shot(n: String) -> void:
	var img := get_viewport().get_texture().get_image()
	print("SHOT ", n, " err=", img.save_png(OUT + "/" + n + ".png"))

func _process(dt: float) -> void:
	t += dt
	# pinch spring: pull in, tear past threshold, release + recoil wobble
	if pinch_target > 0.5 and pinch > 0.92 and tear < 0.85:
		tear = minf(tear + dt * 0.85, 0.85)
		if tear >= 0.85:
			pinch_target = 0.0
			print("TEAR done, recoil")
	var stiff := 26.0
	var damp := 5.2
	pinch_vel += ((pinch_target - pinch) * stiff - pinch_vel * damp) * dt
	pinch += pinch_vel * dt
	if absf(pinch_vel) > 0.002 or stocking_dirty or tear > 0.0:
		_rebuild_stocking()
		stocking_dirty = false
	_step_drops(dt)
	_step_trails(dt)
	# camera: follow newest drop or settle on legs
	var target := Vector3(0, 0.52, 0)
	var dist := 1.85
	if follow and drops.size() > 0:
		var d: Dictionary = drops[drops.size() - 1]
		target = surface_point(d.leg, d.y, d.ang)
		dist = 0.85
	var want := Vector3(target.x * 0.7, target.y + 0.10, -dist)
	cam.position = cam.position.lerp(want, clampf(dt * 3.5, 0.0, 1.0))
	cam.look_at(target, Vector3.UP)
	if status:
		status.text = "drops %d  trails %d\ntear %.0f%%  follow %s" % [
			drops.size(), trails.size(), tear * 100.0, "ON" if follow else "off"]
	if capture:
		_demo_events()
		get_viewport().get_texture().get_image().save_jpg(
			FRAMES + "/f%04d.jpg" % frame_no, 0.88)
		frame_no += 1
		if t >= 12.0:
			print("LIQUID_SIM PASS frames=", frame_no, " drops=", drops.size(),
				" trails=", trails.size(), " tear=", tear)
			get_tree().quit()
