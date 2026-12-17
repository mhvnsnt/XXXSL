extends SceneTree
## Eirie physics test (2026-12-15): knee-high socks, NO bottoms, top ON,
## pull top down + release snap, breast/body physics from angles.
## Pectoral spring: damped oscillator (2.6Hz, zeta 0.16) driven by chest
## acceleration + pull impulse, applied as bone pose override rotation.
## Spawn path only (attach_all + remap_gear), grounding gate sampled.
const OUT := "/home/hatch/workspace/xxxsl-top-cloth-pull/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-top-cloth-pull/frames"
const Morphs := preload("res://league/authored_morphs.gd")
const Ground := preload("res://grounding_law.gd")
const SpawnWiringLib := preload("res://league/systems/spawn_wiring.gd")
const ClothPull := preload("res://league/systems/cloth_pull.gd")
var cloth = null
var recording := false
var frame_no := 0
var tick := 0
var gate := {"idle_viol": 0, "walk_viol": 0, "frames": 0}
var girl := {}
var top_mi: MeshInstance3D
var top_base := Vector3.ZERO
var pull := 0.0  # 0..1 top pulled down
var pec := {"l": Vector2.ZERO, "r": Vector2.ZERO}  # x=angle, y=vel
var prev_chest := Vector3.ZERO
var prev_vel := Vector3.ZERO
var pec_max := 0.0

func _record() -> void:
	if not recording: return
	if tick % 2 == 0:
		root.get_texture().get_image().save_jpg(FRAMES + "/f%04d.jpg" % frame_no, 0.87)
		frame_no += 1

func _shot(n: String) -> void:
	await process_frame; await process_frame
	print("SHOT ", n, " err=", root.get_texture().get_image().save_png(OUT + "/" + n + ".png"))

func _find(node: Node, type: String, out: Array) -> void:
	if node.is_class(type): out.append(node)
	for c in node.get_children(): _find(c, type, out)

func _hair_scissor(node: Node) -> void:
	if node is MeshInstance3D:
		var mi := node as MeshInstance3D
		for si in mi.get_surface_override_material_count():
			var m := mi.get_active_material(si)
			if m is StandardMaterial3D and ("hair" in m.resource_name.to_lower() or "lash" in m.resource_name.to_lower()):
				var d := (m as StandardMaterial3D).duplicate() as StandardMaterial3D
				d.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
				d.alpha_scissor_threshold = 0.08
				mi.set_surface_override_material(si, d)
	for c in node.get_children(): _hair_scissor(c)

func _load_glb(path: String) -> Node3D:
	var doc := GLTFDocument.new(); var state := GLTFState.new()
	print("GLB ", path, " err=", doc.append_from_file(path, state))
	return doc.generate_scene(state) as Node3D

func _apply_glb_weights(root_node: Node, path: String) -> void:
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null: return
	var buf := f.get_buffer(f.get_length())
	var ln := buf.decode_u32(12)
	var parsed: Variant = JSON.parse_string(buf.slice(20, 20 + ln).get_string_from_utf8())
	if not (parsed is Dictionary): return
	var meshes: Array = []; _find(root_node, "MeshInstance3D", meshes)
	for m in parsed.get("meshes", []):
		var weights: Array = m.get("weights", [])
		var names: Array = m.get("extras", {}).get("targetNames", [])
		for mi in meshes:
			for i in mini(weights.size(), names.size()):
				for j in mi.mesh.get_blend_shape_count():
					if String(mi.mesh.get_blend_shape_name(j)) == String(names[i]):
						mi.set_blend_shape_value(j, float(weights[i]))

func _sock(skel: Skeleton3D, bone: String) -> void:
	var att := BoneAttachment3D.new()
	att.bone_name = bone
	skel.add_child(att)
	var mi := MeshInstance3D.new()
	var cyl := CylinderMesh.new()
	cyl.top_radius = 0.055; cyl.bottom_radius = 0.092; cyl.height = 0.44
	cyl.radial_segments = 24
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(0.93, 0.93, 0.95); mat.roughness = 0.85
	cyl.material = mat
	mi.mesh = cyl
	mi.position = Vector3(0, 0.20, 0)
	att.add_child(mi)
	# stripe band at top
	var band := MeshInstance3D.new()
	var bc := CylinderMesh.new()
	bc.top_radius = 0.094; bc.bottom_radius = 0.092; bc.height = 0.035
	bc.radial_segments = 24
	var bm := StandardMaterial3D.new(); bm.albedo_color = Color(0.75, 0.1, 0.25)
	bc.material = bm; band.mesh = bc; band.position = Vector3(0, 0.015, 0)
	att.add_child(band)
	print("SOCK ", bone, " idx=", skel.find_bone(bone))

func _spawn(world: Node3D) -> Dictionary:
	var holder := Node3D.new(); holder.rotation.y = PI
	world.add_child(holder)
	var inst := _load_glb("res://models/eirie_live_baked.glb")
	holder.add_child(inst)
	Morphs.apply_for_path(inst, "res://models/eirie_live_baked.glb")
	_hair_scissor(inst)
	var wiring: Dictionary = SpawnWiringLib.attach_all(inst, "eirie", "res://models/eirie_live_baked.glb")
	var skel: Skeleton3D = SpawnWiringLib.body_skeleton(inst)
	# fitted flush set: keep ONLY brassiere (top on, no bottoms/tights/shoes)
	var gear := _load_glb("res://models/eirie_2k26_thea_fitted_glitch_sexy.glb")
	holder.add_child(gear)
	Morphs.apply_for_path(gear, "res://models/eirie_live_baked.glb")
	_apply_glb_weights(gear, "res://models/eirie_2k26_thea_fitted_glitch_sexy.glb")
	SpawnWiringLib.remap_gear(gear, skel, "res://models/eirie_2k26_thea_fitted_glitch_sexy.glb")
	var gmeshes: Array = []; _find(gear, "MeshInstance3D", gmeshes)
	for mi in gmeshes:
		var n := String(mi.name).to_lower()
		print("GEAR ", mi.name, " keep=", "brassiere" in n)
		if "brassiere" in n:
			top_mi = mi; mi.position += Vector3(0, -0.01, 0.045); top_base = mi.position  # loose sexy wearing default offset
		else:
			mi.visible = false
	cloth = ClothPull.new(); cloth.setup(top_mi)
	if wiring.get("contact_deform") != null:
		wiring["contact_deform"].register_meshes(gear, true)
		print("SDF gear registered, contact_deform=true")
	var socks := _load_glb("res://models/eirie_knee_high_socks_fitted.glb")
	holder.add_child(socks)
	SpawnWiringLib.remap_gear(socks, skel, "res://models/eirie_knee_high_socks_fitted.glb")
	var aps: Array = []; _find(inst, "AnimationPlayer", aps)
	return {"holder": holder, "players": aps, "skel": skel,
			"feet": Ground.find_bones(skel), "wiring": wiring}

func _play(clip: String) -> void:
	for ap in girl.players:
		for a in ap.get_animation_list():
			if a == clip or a.ends_with("/" + clip):
				ap.get_animation(a).loop_mode = Animation.LOOP_LINEAR
				ap.play(a); print("PLAY ", a)

func _physics_step() -> void:
	# pectoral damped oscillator driven by chest accel + pull state
	var skel: Skeleton3D = girl.skel
	var chest: Vector3 = skel.get_bone_global_pose(skel.find_bone("chestUpper")).origin
	var dt := 1.0 / 60.0
	var vel := (chest - prev_chest) / dt
	var acc := (vel - prev_vel) / dt
	prev_chest = chest; prev_vel = vel
	var w := TAU * 2.6
	for side in ["l", "r"]:
		var s: Vector2 = pec[side]
		var drive := clampf(-acc.y * 0.004, -0.35, 0.35) + pull * 0.55
		var a := -w * w * (s.x - drive) - 2.0 * 0.16 * w * s.y
		s.y += a * dt; s.x += s.y * dt
		pec[side] = s
		pec_max = maxf(pec_max, absf(s.x))
		var idx := skel.find_bone(side + "Pectoral")
		if idx >= 0:
			var rest := skel.get_bone_rest(idx)
			var q := Quaternion(Vector3.RIGHT, s.x * 0.28) * rest.basis.get_rotation_quaternion()
			skel.set_bone_pose_rotation(idx, q)
	if cloth != null:
		cloth.set_target(pull); cloth.step(1.0/60.0)

func _sample(phase: String) -> void:
	var s := Ground.sole_y("eirie", girl.skel, girl.feet)
	gate.frames += 1
	if phase == "idle":
		if s.stance < -0.02 or s.stance > 0.03: gate.idle_viol += 1
	else:
		if s.stance > 0.04: gate.walk_viol += 1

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
	var cam := Camera3D.new(); cam.fov = 40.0; world.add_child(cam)
	girl = _spawn(world)
	_play("Idle_Loop")
	for t in 40: await physics_frame; _physics_step()
	var before := Ground.ground("eirie", girl.holder, girl.skel, girl.feet)
	print("GROUND sole_before=", snappedf(before.stance, 0.001))
	for t in 20: await physics_frame; _physics_step()
	Ground.ground("eirie", girl.holder, girl.skel, girl.feet)
	await physics_frame; await physics_frame
	var v := Ground.verify("eirie", girl.skel, girl.feet)
	print("VERIFY stance=", snappedf(v.stance, 0.001), " pass=", v.pass)
	for side in ["l", "r"]:
		var sh: Vector3 = girl.skel.get_bone_global_pose(girl.skel.find_bone(side + "Shin")).origin
		var ft: Vector3 = girl.skel.get_bone_global_pose(girl.skel.find_bone(side + "Foot")).origin
		print("LEG ", side, " shin=", sh, " foot=", ft)
	cam.look_at_from_position(Vector3(0, 1.05, -3.4), Vector3(0, 0.92, 0), Vector3.UP)
	await _shot("cloth-idle-front")
	cam.look_at_from_position(Vector3(0.30, 1.42, -1.25), Vector3(0, 1.34, 0), Vector3.UP)
	await _shot("cloth-torso-front-close")
	cam.look_at_from_position(Vector3(-1.25, 1.42, -0.30), Vector3(0, 1.34, 0), Vector3.UP)
	await _shot("cloth-torso-side-close")
	cam.look_at_from_position(Vector3(0.35, 1.50, 1.25), Vector3(0, 1.38, 0), Vector3.UP)
	await _shot("cloth-neck-strap-back-close")
	cam.look_at_from_position(Vector3(-2.6, 1.05, 0), Vector3(0, 0.92, 0), Vector3.UP)
	await _shot("cloth-idle-side")
	cam.look_at_from_position(Vector3(0.9, 1.25, -2.4), Vector3(0, 1.0, 0), Vector3.UP)
	recording = true
	# idle orbit front -> three-quarter (90f)
	for t in 30:
		tick += 1; await physics_frame; _physics_step(); _sample("idle"); _record()
		var f := float(t) / 30.0
		var ang := lerpf(0.35, -0.5, f)
		cam.look_at_from_position(Vector3(sin(ang) * 3.0, 1.15, -cos(ang) * 3.0), Vector3(0, 0.95, 0), Vector3.UP)
	await _shot("cloth-three-quarter")
	# pull top down (60f), hold (45f)
	cam.look_at_from_position(Vector3(0.42, 1.42, -1.55), Vector3(0, 1.32, 0), Vector3.UP)
	for t in 50:
		tick += 1; pull = smoothstep(0.0, 1.0, float(t) / 50.0)
		await physics_frame; _physics_step(); _sample("idle"); _record()
	await _shot("cloth-top-pulled")
	cam.look_at_from_position(Vector3(-1.25, 1.42, -0.30), Vector3(0, 1.30, 0), Vector3.UP)
	await _shot("cloth-top-pulled-side")
	cam.look_at_from_position(Vector3(0.35, 1.50, 1.25), Vector3(0, 1.38, 0), Vector3.UP)
	await _shot("cloth-strap-stretched-back")
	cam.look_at_from_position(Vector3(0.42, 1.42, -1.55), Vector3(0, 1.32, 0), Vector3.UP)
	for t in 30:
		tick += 1; await physics_frame; _physics_step(); _sample("idle"); _record()
	# release snap (90f) jiggle settle
	for t in 60:
		tick += 1; pull = 0.0
		await physics_frame; _physics_step(); _sample("idle"); _record()
	await _shot("cloth-after-release")
	# over-pull to strap break (calculations: tension vs break force)
	cam.look_at_from_position(Vector3(0.42, 1.42, -1.55), Vector3(0, 1.32, 0), Vector3.UP)
	for t in 60:
		tick += 1; pull = lerpf(0.0, 1.75, smoothstep(0.0, 1.0, float(t) / 60.0))
		await physics_frame; _physics_step(); _sample("idle"); _record()
	await _shot("cloth-strap-break")
	print("CLOTH_METRICS ", cloth.metrics, " broken=", cloth.broken)
	for t in 45:
		tick += 1; pull = 0.0
		await physics_frame; _physics_step(); _sample("idle"); _record()
	await _shot("cloth-after-break")
	# walk (150f) body physics + socks
	_play("Walk_Loop")
	cam.look_at_from_position(Vector3(0.8, 1.1, -3.1), Vector3(0, 0.92, 0), Vector3.UP)
	for t in 60:
		tick += 1; await physics_frame; _physics_step(); _sample("walk"); _record()
	await _shot("cloth-walk")
	_play("Idle_Loop")
	cam.look_at_from_position(Vector3(0, 1.05, -3.4), Vector3(0, 0.92, 0), Vector3.UP)
	for t in 30:
		tick += 1; await physics_frame; _physics_step(); _sample("idle"); _record()
	recording = false
	await _shot("cloth-settle-front")
	print("PEC max_rad=", snappedf(pec_max, 0.001))
	print("GATE frames=", gate.frames, " idle_viol=", gate.idle_viol, " walk_viol=", gate.walk_viol)
	print("CLOTH_METRICS_FINAL ", cloth.metrics, " broken=", cloth.broken)
	print("CLOTH anchor_move=", snappedf(cloth.anchor_move,0.0001), " strap_disp=", snappedf(cloth.max_strap_stretch,0.001))
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
