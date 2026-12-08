extends SceneTree
## Showcase screenshot runner.
## Run: godot --display-driver x11 --rendering-driver opengl3 --path . -s res://shoot_showcase.gd
## Loads each GLB in MODELS one at a time at the origin, frames it, saves a PNG.
## The pilot entry also plays its Walk_Loop animation and captures a mid-stride frame.

const MODELS := [
	{"name": "lucia_sk1p", "path": "res://models/lucia_sk1p.glb", "anim": ""},
	{"name": "mandy", "path": "res://models/mandy.glb", "anim": ""},
	{"name": "vicki", "path": "res://models/vicki.glb", "anim": ""},
	{"name": "lucia_hobossy", "path": "res://models/lucia_hobossy.glb", "anim": ""},
	{"name": "valentina", "path": "res://models/valentina.glb", "anim": ""},
	{"name": "pilot_quaternius_walkloop", "path": "res://models/pilot_female_walkloop.glb", "anim": "Walk_Loop"},
]
const OUT_DIR := "res://showcase_shots"

func _init() -> void:
	_run()

func _run() -> void:
	var world := Node3D.new()
	world.name = "Showcase"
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
	cam.position = Vector3(0, 1.35, 3.4)
	world.add_child(cam)
	cam.look_at(Vector3(0, 0.95, 0), Vector3.UP)
	cam.current = true

	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(OUT_DIR))

	for entry in MODELS:
		var label: String = entry["name"]
		var ps: PackedScene = load(entry["path"])
		if ps == null:
			printerr("SHOWCASE FAIL load ", entry["path"])
			continue
		var inst: Node3D = ps.instantiate()
		world.add_child(inst)
		# Let import-time skinning/pose settle.
		await process_frame
		await process_frame
		var anim_name: String = entry["anim"]
		if anim_name != "":
			var ap := _find_animation_player(inst)
			var played := false
			if ap != null:
				if not ap.has_animation(anim_name):
					# Fall back to the first animation the file actually carries.
					var list := ap.get_animation_list()
					if list.size() > 0:
						anim_name = list[0]
				if ap.has_animation(anim_name):
					ap.play(anim_name)
					played = true
					# Advance to a mid-stride moment.
					await create_timer(0.45).timeout
			if not played:
				printerr("SHOWCASE WARN no anim ", anim_name, " on ", label)
		await process_frame
		await process_frame
		var img := root.get_texture().get_image()
		var out := OUT_DIR + "/" + label + ".png"
		var err := img.save_png(ProjectSettings.globalize_path(out))
		print("SHOWCASE SHOT ", label, " -> ", out, " err=", err, " size=", img.get_size())
		inst.queue_free()
		await process_frame

	print("SHOWCASE DONE")
	quit()

func _find_animation_player(n: Node) -> AnimationPlayer:
	if n is AnimationPlayer:
		return n
	for c in n.get_children():
		var r := _find_animation_player(c)
		if r != null:
			return r
	return null
