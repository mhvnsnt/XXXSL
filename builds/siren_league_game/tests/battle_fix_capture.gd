extends SceneTree
## BATTLE-FIX proof capture (run under Xvfb, NOT --headless):
##   xvfb-run godot --display-driver x11 --rendering-driver opengl3 \
##     --path . -s res://tests/battle_fix_capture.gd
## Stages Lucia's baked-animation GLB alone on a ground plane, seeks
## her imported AnimationPlayer to exact clip times (deterministic
## poses), prints foot/hip heights per sample (ground-contact proof)
## and saves screenshots to res://screenshots/battle_fix/.

var _driver: Node

func _init() -> void:
	call_deferred("_boot")

func _boot() -> void:
	_driver = BattleFixStage.new()
	_driver.name = "BattleFixStage"
	root.add_child(_driver)


class BattleFixStage:
	extends Node3D

	var _ap: AnimationPlayer
	var _skel: Skeleton3D
	var _model: Node3D
	var _cam: Camera3D
	var _out := "res://screenshots/battle_fix"
	var _model_path := "res://models/lucia_sk1p.glb"
	var _rest_only := false

	func _ready() -> void:
		get_window().size = Vector2i(1280, 720)
		var args := OS.get_cmdline_user_args()
		var i := 0
		while i < args.size():
			if args[i] == "--model" and i + 1 < args.size():
				_model_path = args[i + 1]
			elif args[i] == "--outdir" and i + 1 < args.size():
				_out = "res://screenshots/" + args[i + 1]
			elif args[i] == "--rest":
				_rest_only = true
			i += 1
		DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(_out))
		_build_stage()
		_run.call_deferred()

	func _build_stage() -> void:
		var we := WorldEnvironment.new()
		var env := Environment.new()
		env.background_mode = Environment.BG_COLOR
		env.background_color = Color(0.10, 0.10, 0.11)
		env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
		env.ambient_light_color = Color(0.75, 0.75, 0.78)
		env.ambient_light_energy = 0.85
		env.tonemap_mode = Environment.TONE_MAPPER_FILMIC
		we.environment = env
		add_child(we)
		var sun := DirectionalLight3D.new()
		sun.rotation_degrees = Vector3(-38, -28, 0)
		sun.light_energy = 1.6
		sun.shadow_enabled = true
		add_child(sun)
		var fill := DirectionalLight3D.new()
		fill.rotation_degrees = Vector3(-12, 140, 0)
		fill.light_energy = 0.45
		add_child(fill)
		var ground := MeshInstance3D.new()
		var plane := PlaneMesh.new()
		plane.size = Vector2(30, 30)
		var gm := StandardMaterial3D.new()
		gm.albedo_color = Color(0.32, 0.34, 0.32)
		gm.roughness = 0.95
		plane.material = gm
		ground.mesh = plane
		add_child(ground)
		_cam = Camera3D.new()
		_cam.fov = 40.0
		add_child(_cam)
		var ps := load(_model_path) as PackedScene
		_model = ps.instantiate() as Node3D
		add_child(_model)
		_ap = _find_ap(_model)
		_skel = _find_skel(_model)
		print("[BattleFix] animations in GLB: ", _ap.get_animation_list())

	func _find_ap(n: Node) -> AnimationPlayer:
		if n is AnimationPlayer:
			return n
		for c in n.get_children():
			var f := _find_ap(c)
			if f != null:
				return f
		return null

	func _find_skel(n: Node) -> Skeleton3D:
		var best: Skeleton3D = null
		if n is Skeleton3D:
			best = n
		for c in n.get_children():
			var f := _find_skel(c)
			if f != null and (best == null or f.get_bone_count() > best.get_bone_count()):
				best = f
		return best

	func _frame(full_body: bool) -> void:
		if full_body:
			_cam.position = Vector3(0.0, 1.02, 3.35)
			_cam.look_at(Vector3(0, 0.92, 0), Vector3.UP)
		else:
			_cam.position = Vector3(0.12, 1.47, 1.05)
			_cam.look_at(Vector3(0, 1.40, 0), Vector3.UP)

	func _bone_y(name: String) -> float:
		var idx := _skel.find_bone(name)
		if idx == -1:
			return -999.0
		var gp := _skel.get_bone_global_pose(idx)
		return (_skel.global_transform * gp).origin.y

	func _sample_heights(tag: String) -> void:
		var feet := []
		for b in ["foot.L", "foot.R", "toe.L", "toe.R", "tarsal.L", "tarsal.R"]:
			var y := _bone_y(b)
			if y > -100.0:
				feet.append("%s=%.3f" % [b, y])
		print("[BattleFix] ", tag, " hip_y=", snappedf(_bone_y("hip"), 0.001),
			" feet: ", " ".join(feet))

	func _shot(name: String) -> void:
		var img := get_viewport().get_texture().get_image()
		var err := img.save_png(_out + "/" + name + ".png")
		print("[BattleFix] saved ", name, " err=", err, " size=", img.get_size())

	func _pose(clip: String, frac: float, shot: String, full_body: bool) -> void:
		_frame(full_body)
		var len := _ap.get_animation(clip).length
		_ap.play(clip)
		_ap.seek(len * frac, true)
		_ap.pause()
		# let skeleton + renderer settle on the seeked pose
		await get_tree().process_frame
		await get_tree().process_frame
		await get_tree().process_frame
		_sample_heights("%s@%.2f" % [clip, frac])
		_shot(shot)

	func _run() -> void:
		await get_tree().process_frame
		await get_tree().process_frame
		if _rest_only:
			# pure bind pose: never touch the AnimationPlayer
			_frame(true)
			await get_tree().process_frame
			await get_tree().process_frame
			_shot("rest_full")
			_frame(false)
			await get_tree().process_frame
			await get_tree().process_frame
			_shot("rest_close")
			print("[BattleFix] REST SHOTS DONE")
			get_tree().quit(0)
			return
		# parity framing (rest = Idle frame 0)
		await _pose("Idle", 0.0, "parity_full", true)
		await _pose("Idle", 0.0, "parity_close", false)
		# walk cycle: contact / passing / contact
		await _pose("Walk", 0.05, "walk_1", true)
		await _pose("Walk", 0.30, "walk_2", true)
		await _pose("Walk", 0.55, "walk_3", true)
		await _pose("Walk", 0.80, "walk_4", true)
		# jog cycle: four phases
		await _pose("Jog_Fwd", 0.08, "jog_1", true)
		await _pose("Jog_Fwd", 0.33, "jog_2", true)
		await _pose("Jog_Fwd", 0.58, "jog_3", true)
		await _pose("Jog_Fwd", 0.83, "jog_4", true)
		# run + hit + fall
		await _pose("Run", 0.40, "run_1", true)
		await _pose("Hit_Chest", 0.45, "hit_1", true)
		await _pose("Fall", 0.30, "fall_1", true)
		await _pose("Fall", 0.62, "fall_2", true)
		await _pose("Fall", 0.95, "fall_3", true)
		print("[BattleFix] ALL SHOTS DONE")
		get_tree().quit(0)
