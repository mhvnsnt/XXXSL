extends SceneTree
## AC Freebie Breast Animation G8 — FIXED driver proof (Dec 17 fix lane A).
##
## What was wrong: old proof set Skeleton3D bone pose rotation to a bare
## Quaternion(Vector3.RIGHT, deg). In Godot 4 set_bone_pose_rotation() is the
## bone's absolute local rotation (pose starts at rest; it does NOT compose
## with rest), so this threw away the pectoral rest orientation entirely —
## even at 0 deg the breasts were yanked ~30 cm up/back into the chest.
##
## Correct driver (proven against Genesis8Female.dsf bone orientation):
##   DAZ pectoral local frame:  X=(0.933,0,-+0.360) Y=up-ish Z=forward(end dir)
##   GLB pectoral local frame:  X=-DAZ X,  Y=DAZ Z,  Z=DAZ Y
##   => DAZ rotation/x (+deg about DAZ local X) == rotation about GLB local
##      -X by +deg == rotation about GLB local +X by -deg, composed on rest:
##   pose_rotation = rest_rotation * Quaternion(Vector3.RIGHT, deg_to_rad(-deg))
##   DAZ rotation/x positive = breasts DROP; negative = LIFT.
##   Same sign both sides (source l/r curves near-identical; both DAZ local
##   X axes point the same world way, +X-ish, so no mirroring).
##
## Run (from siren_league_game, script copied in or absolute -s path):
## xvfb-run ~/workspace/tools/godot/Godot_v4.7.2-stable_linux.x86_64 \
##   --display-driver x11 --rendering-driver opengl3 --resolution 700x1050 \
##   --path . -s res://shoot_ac_breast_fixed.gd
const OUT := "/home/hatch/workspace/genesis-fix-dec17/ac"
const GLB := "/home/hatch/workspace/genesis-wiring-dec17/out/creator_pilot_eirie_genesis_packs_compact.glb"
# 31-pt TCB spline from AC_Freebie_Breast_Animation_01.dsf (dial 0..1, deg).
# TCB all zero = Catmull-Rom. [dial, l_deg, r_deg]
const CURVE := [
	[0.0, 0.0, 0.0], [0.03333333, 1.479608, 1.47869], [0.06666667, 4.65783, 4.654942],
	[0.1, 7.643764, 7.639024], [0.1333333, 8.546507, 8.541207], [0.1666667, 5.393654, 5.39031],
	[0.2, -0.7612403, -0.7607683], [0.2333333, -6.727392, -6.72322],
	[0.2666667, -9.311516, -9.305742], [0.3, -7.250632, -7.246136],
	[0.3333333, -2.681568, -2.679905], [0.3666667, 2.080623, 2.079333],
	[0.4, 4.720886, 4.717958], [0.4333333, 4.417633, 4.414893],
	[0.4666667, 2.769796, 2.768079], [0.5, 0.3651159, 0.3648896],
	[0.5333333, -2.222291, -2.220913], [0.5666667, -4.418306, -4.415566],
	[0.6, -5.648815, -5.645312], [0.6333333, -5.572707, -5.569252],
	[0.6666667, -4.546893, -4.544073], [0.7, -2.98172, -2.979871],
	[0.7333333, -1.286302, -1.285505], [0.7666667, 0.1302492, 0.1301684],
	[0.8, 1.145903, 1.145192], [0.8333333, 2.024859, 2.023604],
	[0.8666667, 2.525329, 2.523763], [0.9, 2.350754, 2.349296],
	[0.9333333, 1.468391, 1.46748], [0.9666667, 0.4730007, 0.4727074],
	[1.0, 0.0, 0.0],
]
var world: Node3D
var cam: Camera3D
var skels: Array = []
var rest_q: Dictionary = {}  # "skel_id:bone" -> Quaternion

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
	var fill := DirectionalLight3D.new()
	fill.rotation_degrees = Vector3(-20, 140, 0); fill.light_energy = 0.45
	world.add_child(fill)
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

func _tint_hair_red(model: Node) -> int:
	var count := 0
	var stack: Array = [model]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is MeshInstance3D:
			var mi := n as MeshInstance3D
			var is_hair := String(mi.name).to_lower().contains("hair")
			if mi.mesh:
				for s in mi.mesh.get_surface_count():
					var mat := mi.get_surface_override_material(s)
					if mat == null: mat = mi.mesh.surface_get_material(s)
					if mat and (is_hair or String(mat.resource_name).to_lower().contains("hair")):
						var dup := mat.duplicate() as BaseMaterial3D
						if dup:
							dup.albedo_color = Color(0.85, 0.10, 0.04, 1.0)
							mi.set_surface_override_material(s, dup); count += 1
		for c in n.get_children(): stack.append(c)
	return count

## Catmull-Rom (= TCB t=c=b=0) over the 31 equally-spaced dial points.
func _curve_deg(dial: float, col: int) -> float:
	var n := CURVE.size()
	var x := clampf(dial, 0.0, 1.0) * float(n - 1)
	var i := mini(int(floor(x)), n - 2)
	var t := x - float(i)
	var p0: float = CURVE[maxi(i - 1, 0)][col]
	var p1: float = CURVE[i][col]
	var p2: float = CURVE[i + 1][col]
	var p3: float = CURVE[mini(i + 2, n - 1)][col]
	return 0.5 * ((2.0 * p1) + (-p0 + p2) * t + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t * t
		+ (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t * t * t)

## THE FIXED DRIVER — reusable snippet.
## deg = DAZ rotation/x degrees from the AC curve (positive = drop).
func apply_ac_breast(deg_l: float, deg_r: float) -> void:
	for sk in skels:
		var skeleton := sk as Skeleton3D
		for pair in [["lPectoral", deg_l], ["rPectoral", deg_r]]:
			var bi: int = skeleton.find_bone(pair[0])
			if bi < 0: continue
			var key: String = str(skeleton.get_instance_id()) + ":" + pair[0]
			if not rest_q.has(key):
				rest_q[key] = skeleton.get_bone_rest(bi).basis.get_rotation_quaternion()
			var delta := Quaternion(Vector3.RIGHT, deg_to_rad(-float(pair[1])))
			skeleton.set_bone_pose_rotation(bi, rest_q[key] * delta)

func _shot(path: String, side: bool) -> void:
	if side:
		cam.position = Vector3(1.05, 1.38, 0.05); cam.look_at(Vector3(0, 1.34, 0.05))
	else:
		cam.position = Vector3(0, 1.38, 1.05); cam.look_at(Vector3(0, 1.34, 0.05))
	await process_frame; await process_frame
	var img := root.get_texture().get_image()
	img.save_png(path)
	print("SHOT ", path)

func _run() -> void:
	_stage()
	var g8 := _load(GLB)
	if g8 == null:
		quit(1); return
	var nd := _set_dials(g8, {"tpl_body_eirie": 1.0, "tpl_face_nanami": 1.0})
	print("dials set ", nd)
	print("hair surfaces tinted red ", _tint_hair_red(g8))
	var stack: Array = [g8]
	while not stack.is_empty():
		var node: Node = stack.pop_back()
		if node is Skeleton3D: skels.append(node)
		for c in node.get_children(): stack.append(c)
	print("skeletons ", skels.size())
	await process_frame; await process_frame
	for sk in skels:
		var skeleton := sk as Skeleton3D
		for bn in ["lPectoral", "rPectoral"]:
			var bi: int = skeleton.find_bone(bn)
			if bi >= 0:
				var rq := skeleton.get_bone_rest(bi).basis.get_rotation_quaternion()
				var gp := skeleton.get_bone_global_pose(bi).origin
				print("BONE ", skeleton.name, "/", bn, " rest_q(xyzw)=", rq,
					" global_origin=", gp)
	DirAccess.make_dir_recursive_absolute(OUT + "/frames")
	# Optional user arg: start frame index to resume video rendering
	# (stills skipped when resuming). e.g. -- 62
	var start_fi := 0
	var uargs := OS.get_cmdline_user_args()
	if uargs.size() > 0:
		start_fi = int(uargs[0])
	if start_fi == 0:
		# --- peak stills: rest / peak+ (+8.55 drop) / peak- (-9.31 lift), front+side
		for spec in [["rest", 0.0, 0.0], ["peak_plus_drop", 8.546507, 8.541207],
				["peak_minus_lift", -9.311516, -9.305742]]:
			apply_ac_breast(spec[1], spec[2])
			await _shot(OUT + "/still_" + spec[0] + "_front.png", false)
			await _shot(OUT + "/still_" + spec[0] + "_side.png", true)
	# --- video frames: ONE cycle front (f_0000..0083), ONE cycle side
	# (f_0084..0167); 24 fps, 84 frames = 3.5 s/cycle. Encode loops each
	# segment twice (front x2, side x2) — see DIAGNOSIS.md ffmpeg line.
	var fi := 0
	for side in [false, true]:
		for f in 84:
			if fi >= start_fi:
				var dial := float(f) / 84.0
				apply_ac_breast(_curve_deg(dial, 1), _curve_deg(dial, 2))
				await _shot(OUT + "/frames/f_%04d.png" % fi, side)
			fi += 1
	print("PROOF DONE frames=", fi)
	quit()
