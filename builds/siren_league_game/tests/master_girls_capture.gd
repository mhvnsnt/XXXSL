extends Node3D
## Renders each girl (her original model playing the master-skeleton clips) in the game's own engine, mid-clip,
## and saves one PNG per girl per clip to res://screenshots/master_bake/.
## Run with a display (not --headless), e.g.:
##   xvfb-run godot --rendering-driver opengl3 --path . res://tests/master_girls_capture.tscn
const GIRLS := ["midna", "marisa", "laura_matsuda", "mandy_std_v4", "lucia_hobossy_std_v3",
	"vicki_std_v2", "lucia_sk1p", "eirie_live", "arzu_live", "nanami_live"]
const CLIPS := [["Idle_Loop", 0.0], ["Walk_Loop", 0.35], ["Punch_Cross", 0.4], ["Jog_Fwd_Loop", 0.25]]
const OUT := "res://screenshots/master_bake/"

func _find(n: Node, type: String) -> Node:
	if n.is_class(type):
		return n
	for c in n.get_children():
		var r := _find(c, type)
		if r != null:
			return r
	return null

func _aabb(n: Node) -> AABB:
	var box := AABB()
	var first := true
	for m in n.find_children("*", "VisualInstance3D", true, false):
		var vi := m as VisualInstance3D
		var b := vi.global_transform * vi.get_aabb()
		box = b if first else box.merge(b)
		first = false
	return box

func _body_skel(n: Node) -> Skeleton3D:
	var best: Skeleton3D = null
	for s in n.find_children("*", "Skeleton3D", true, false):
		if best == null or (s as Skeleton3D).get_bone_count() > best.get_bone_count():
			best = s
	return best

## Frame on the posed body skeleton (bone positions), not mesh bounds:
## mesh AABBs ignore the pose and some files carry stray helper meshes.
func _bone_box(sk: Skeleton3D) -> AABB:
	var box := AABB(sk.global_transform * sk.get_bone_global_pose(0).origin, Vector3.ZERO)
	for i in sk.get_bone_count():
		box = box.expand(sk.global_transform * sk.get_bone_global_pose(i).origin)
	return box

func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(OUT))
	var env := WorldEnvironment.new()
	env.environment = Environment.new()
	env.environment.background_mode = Environment.BG_COLOR
	env.environment.background_color = Color(0.18, 0.19, 0.22)
	env.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.environment.ambient_light_color = Color(0.55, 0.55, 0.6)
	add_child(env)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-40, 30, 0)
	add_child(sun)
	var floor := MeshInstance3D.new()
	var pm := PlaneMesh.new()
	pm.size = Vector2(8, 8)
	floor.mesh = pm
	add_child(floor)
	var cam := Camera3D.new()
	add_child(cam)
	cam.current = true
	for g in GIRLS:
		var ps = load("res://models/%s.glb" % g)
		var an_ps = load("res://models/master_anims/%s_anims.glb" % g)
		if ps == null:
			print("CAPTURE FAIL %s: GLB did not load" % g)
			continue
		var inst: Node3D = ps.instantiate()
		add_child(inst)
		# her ORIGINAL model + the master clips (animations-only file)
		var an: Node = an_ps.instantiate()
		var ap := preload("res://tests/master_anims_on_original_test.gd").attach_master_clips(inst, an)
		an.free()
		for c in CLIPS:
			var clip: String = c[0]
			if not ap.has_animation("master/" + clip) and ap.has_animation("master/" + clip.trim_suffix("_Loop")):
				clip = clip.trim_suffix("_Loop")
			var shot := clip
			clip = "master/" + clip
			if ap == null or not ap.has_animation(clip):
				print("CAPTURE SKIP %s %s" % [g, clip])
				continue
			ap.play(clip)
			ap.seek(ap.get_animation(clip).length * float(c[1]), true)
			await get_tree().process_frame
			var sk := _body_skel(inst)
			var box := _bone_box(sk) if sk != null else _aabb(inst)
			var h := maxf(box.size.y, 0.5)
			var mid := box.get_center()
			cam.position = mid + Vector3(h * 0.45, h * 0.1, h * 1.15)
			cam.look_at(mid, Vector3.UP)
			await RenderingServer.frame_post_draw
			await RenderingServer.frame_post_draw
			var img := get_viewport().get_texture().get_image()
			var path := OUT + "%s_%s.png" % [g, shot]
			img.save_png(ProjectSettings.globalize_path(path))
			print("CAPTURE OK %s %s height=%.2f" % [g, clip, box.size.y])
		inst.queue_free()
		await get_tree().process_frame
	print("MASTER GIRLS CAPTURE DONE")
	get_tree().quit()
