extends SceneTree
const AuthoredMorphsLib := preload("res://league/authored_morphs.gd")
## In-game D0 capture runner (boss order 2026-12-08): every proven-bare girl's
## BODY GLB loaded as-is (body GLBs carry body+hair only; clothing lives in the
## separate attires GLBs, so as-loaded == D0 default attire state), framed by
## her own AABB, captured front-on.
## Run: xvfb-run godot --display-driver x11 --rendering-driver opengl3 \
##   --resolution 800x1200 --path . -s res://shoot_d0.gd

var MODELS := [
	{"slug": "mei", "path": "res://models/mei.glb"},
	{"slug": "frieren", "path": "res://models/frieren.glb"},
	{"slug": "midna", "path": "res://models/midna.glb"},
	{"slug": "laura", "path": "res://models/laura_matsuda.glb"},
	{"slug": "marisa", "path": "res://models/marisa.glb"},
	{"slug": "menat", "path": "res://models/menat.glb"},
	{"slug": "katarin", "path": "res://models/katarin.glb"},
	{"slug": "valentina", "path": "res://models/valentina.glb"},
	{"slug": "mandy", "path": "res://models/mandy.glb"},
	{"slug": "lucia-hobossy", "path": "res://models/lucia_hobossy.glb"},
	{"slug": "lucia-sk1p", "path": "res://models/lucia_sk1p.glb"},
	{"slug": "vicki", "path": "res://models/vicki.glb"},
	{"slug": "vicki-std", "path": "res://models/vicki_std.glb"},
	{"slug": "shadowheart", "path": "res://models/shadowheart.glb"},
	{"slug": "eirie", "path": "res://models/eirie.glb"},
	{"slug": "arzu", "path": "res://models/arzu.glb"},
	{"slug": "gymbo-bodybuilder", "path": "res://models/gymbo-bodybuilder.glb"},
	{"slug": "gymbo-fantasy", "path": "res://models/gymbo-fantasy.glb"},
	{"slug": "mukta", "path": "res://models/mukta.glb"},
	{"slug": "meena", "path": "res://models/meena.glb"},
	{"slug": "anemi", "path": "res://models/anemi.glb"},
	{"slug": "nanami", "path": "res://models/nanami.glb"},
	{"slug": "dani-vega", "path": "res://models/dani_vega.glb"},
]
const OUT_DIR := "/home/hatch/workspace/xxxsl-review/signings2"

func _init() -> void:
	# Optional single-girl mode: godot ... -s res://shoot_d0.gd -- <slug>
	var args := OS.get_cmdline_user_args()
	if args.size() > 0:
		var only := args[0]
		var filtered: Array = []
		for e in MODELS:
			if e["slug"] == only:
				filtered.append(e)
		MODELS = filtered
	_run()

func _run() -> void:
	var world := Node3D.new()
	world.name = "D0Stage"
	root.add_child(world)

	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.12, 0.13, 0.16)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.75, 0.78, 0.85)
	e.ambient_light_energy = 0.9
	env.environment = e
	world.add_child(env)

	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -30, 0)
	sun.light_energy = 1.6
	world.add_child(sun)
	var fill := DirectionalLight3D.new()
	fill.rotation_degrees = Vector3(-20, 140, 0)
	fill.light_energy = 0.5
	world.add_child(fill)

	var floor_mesh := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(30, 30)
	floor_mesh.mesh = plane
	var fmat := StandardMaterial3D.new()
	fmat.albedo_color = Color(0.25, 0.26, 0.3)
	floor_mesh.material_override = fmat
	world.add_child(floor_mesh)

	var cam := Camera3D.new()
	cam.fov = 40.0
	world.add_child(cam)
	cam.current = true

	for entry in MODELS:
		var slug: String = entry["slug"]
		var ps: PackedScene = load(entry["path"])
		if ps == null:
			printerr("D0 FAIL load ", entry["path"])
			continue
		var inst: Node3D = ps.instantiate()
		world.add_child(inst)
		var morphs_set := AuthoredMorphsLib.apply(inst, slug)
		print("D0 MORPHS ", slug, " authored values set=", morphs_set)
		await process_frame
		await process_frame
		await process_frame

		# Collect visible meshes + combined AABB.
		var meshes: Array[MeshInstance3D] = []
		_collect_meshes(inst, meshes)
		var box := AABB()
		var first := true
		var names: Array[String] = []
		for mi in meshes:
			names.append(mi.name)
			var b: AABB = mi.global_transform * mi.get_aabb()
			if first:
				box = b
				first = false
			else:
				box = box.merge(b)
		if first:
			printerr("D0 FAIL no meshes ", slug)
			inst.queue_free()
			await process_frame
			continue
		if box.size.y < 0.1:
			# Skinned-geometry AABB degenerate (e.g. Marisa): fall back to a
			# human-scale frame at the origin so the capture shows whatever
			# the skeleton actually renders.
			print("D0 FALLBACK framing ", slug, " raw box=", box)
			box = AABB(Vector3(-1.25, 0.0, -0.3), Vector3(2.5, 1.85, 0.6))

		floor_mesh.position.y = box.position.y - 0.01
		var center := box.get_center()
		var aspect := 800.0 / 1200.0
		var half_fov_rad := deg_to_rad(cam.fov * 0.5)
		var dist_y := (box.size.y * 0.5) / tan(half_fov_rad)
		var dist_x := (box.size.x * 0.5) / (tan(half_fov_rad) * aspect)
		var dist: float = max(dist_y, dist_x) * 1.18 + box.size.z
		cam.position = Vector3(center.x, center.y, center.z + dist)
		cam.look_at(Vector3(center.x, center.y, center.z), Vector3.UP)

		await process_frame
		await process_frame
		var img := root.get_texture().get_image()
		var out := OUT_DIR + "/ingame-d0-" + slug + ".png"
		var err := img.save_png(out)
		print("D0 SHOT ", slug, " err=", err, " h=", snappedf(box.size.y, 0.01),
			" meshes=", names)
		inst.queue_free()
		await process_frame

	print("D0 DONE")
	quit()

func _collect_meshes(n: Node, out: Array[MeshInstance3D]) -> void:
	if n is MeshInstance3D and n.visible:
		out.append(n)
	for c in n.get_children():
		_collect_meshes(c, out)
