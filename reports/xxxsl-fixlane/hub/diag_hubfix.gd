extends SceneTree
## Lightweight arm-fix visual proof: 2 baked girls, same +49.5deg
## collar-local-X correction hub_world.gd applies. (Full hub proof
## needs ~3.5GB; VM shared with Blender lane.)
const OUT := "/home/hatch/workspace/xxxsl-fixlane/hub/captures"
var cam: Camera3D
func fix(ap: AnimationPlayer) -> void:
	for lib_name in ap.get_animation_library_list():
		var lib := ap.get_animation_library(lib_name)
		for anim_name in lib.get_animation_list():
			var anim := lib.get_animation(anim_name)
			for t in anim.get_track_count():
				if anim.track_get_type(t) != Animation.TYPE_ROTATION_3D: continue
				var p := String(anim.track_get_path(t))
				if not (p.ends_with(":lShldrBend") or p.ends_with(":rShldrBend")): continue
				var corr := Quaternion(Vector3.RIGHT, deg_to_rad(49.5))
				for k in anim.track_get_key_count(t):
					anim.track_set_key_value(t, k, corr * (anim.track_get_key_value(t, k) as Quaternion))
func find_ap(n: Node) -> AnimationPlayer:
	var stack: Array = [n]
	while stack.size() > 0:
		var cur: Node = stack.pop_back()
		if cur is AnimationPlayer: return cur
		for c in cur.get_children(): stack.append(c)
	return null
func shot(name: String) -> void:
	await process_frame; await process_frame
	var img := root.get_texture().get_image()
	print("SHOT ", name, " err=", img.save_png(OUT + "/" + name + ".png"))
func _init() -> void:
	DirAccess.make_dir_recursive_absolute(OUT)
	var world := Node3D.new(); root.add_child(world)
	var env := WorldEnvironment.new(); var e := Environment.new()
	e.background_mode = Environment.BG_COLOR; e.background_color = Color(0.35,0.5,0.7)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.8,0.85,0.9); e.ambient_light_energy = 0.9
	env.environment = e; world.add_child(env)
	var sun := DirectionalLight3D.new(); sun.rotation_degrees = Vector3(-50,-30,0)
	sun.light_energy = 1.4; world.add_child(sun)
	var floor_mi := MeshInstance3D.new(); var plane := PlaneMesh.new()
	plane.size = Vector2(30,30)
	var fm := StandardMaterial3D.new()
	fm.albedo_texture = load("res://assets/env_pbr/paving_Diffuse.jpg")
	fm.uv1_scale = Vector3(8,8,8); plane.material = fm
	floor_mi.mesh = plane; world.add_child(floor_mi)
	cam = Camera3D.new(); cam.position = Vector3(0,1.3,4.6); cam.fov = 42.0
	world.add_child(cam); cam.look_at(Vector3(0,0.95,0), Vector3.UP)
	var girls: Array = []
	for spec in [["res://models/eirie_baked.glb", -0.75], ["res://models/arzu_baked.glb", 0.75]]:
		var inst := (load(spec[0]) as PackedScene).instantiate() as Node3D
		inst.position = Vector3(spec[1], 0, 0)
		world.add_child(inst)
		var ap := find_ap(inst); fix(ap); girls.append(ap)
	for clip in ["Idle", "Walk", "Idle_Talking"]:
		for ap in girls:
			ap.get_animation(clip).loop_mode = Animation.LOOP_LINEAR
			ap.play(clip); ap.advance(0.9)
		await create_timer(0.5).timeout
		await shot("armfix_" + clip.to_lower())
	print("ARMFIX PROOF DONE")
	quit()
