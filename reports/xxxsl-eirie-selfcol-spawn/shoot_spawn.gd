extends SceneTree
## Eirie arms phasing hips (rest+walk) fix proof via SPAWN path only
## (2026-12-15). User: fishnet fixed but arms still phase through hips
## at rest and walking; self-collision must work at spawn.
## Root cause: fishnet-lane proof never attached SelfCollisionV2, and
## SpawnWiring.attach_all had no multi-skeleton remap. Both now live
## in league/systems/spawn_wiring.gd; this proof spawns ONLY through
## attach_all() + SpawnWiring.remap_gear() for the fitted set.
## Self-collision margin is +0.006 (arms held visibly clear); the old
## -0.018 flesh-contact margin still read as phasing.
## BASELINE=1 skips attach_all (gear remap only) for before/after.
## AUDIT=1 loads Dani/Lilith/Eirie and attach_all()s each (all-girls
## multi-skeleton check), prints wiring, quits.
const OUT := "/home/hatch/workspace/xxxsl-eirie-selfcol-spawn/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-eirie-selfcol-spawn/frames"
const Morphs := preload("res://league/authored_morphs.gd")
const Ground := preload("res://grounding_law.gd")
const SpawnWiringLib := preload("res://league/systems/spawn_wiring.gd")
var baseline := OS.get_environment("BASELINE") == "1"
var audit := OS.get_environment("AUDIT") == "1"
var recording := false
var frame_no := 0
var gate := {"idle_viol": 0, "walk_viol": 0, "frames": 0}
var stats := {"raw_max": -9.0, "pen_max": -9.0, "raw_frames": 0,
	"pen_frames": 0, "samples": 0, "deg_max": 0.0}
var girl := {}

func _record() -> void:
	if not recording: return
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
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_file(path, state)
	print("GLB ", path, " err=", err)
	return doc.generate_scene(state) as Node3D

func _apply_glb_weights(root_node: Node, path: String) -> void:
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null: return
	var buf := f.get_buffer(f.get_length())
	var ln := buf.decode_u32(12)
	var parsed: Variant = JSON.parse_string(buf.slice(20, 20 + ln).get_string_from_utf8())
	if not (parsed is Dictionary): return
	var meshes: Array = []
	_find(root_node, "MeshInstance3D", meshes)
	for m in parsed.get("meshes", []):
		var weights: Array = m.get("weights", [])
		var names: Array = m.get("extras", {}).get("targetNames", [])
		for mi in meshes:
			for i in mini(weights.size(), names.size()):
				for j in mi.mesh.get_blend_shape_count():
					if String(mi.mesh.get_blend_shape_name(j)) == String(names[i]):
						mi.set_blend_shape_value(j, float(weights[i]))

func _spawn(world: Node3D) -> Dictionary:
	var holder := Node3D.new(); holder.rotation.y = PI
	world.add_child(holder)
	var inst := _load_glb("res://models/eirie_live_baked.glb")
	holder.add_child(inst)
	Morphs.apply_for_path(inst, "res://models/eirie_live_baked.glb")
	_hair_scissor(inst)
	var meshes: Array = []; _find(inst, "MeshInstance3D", meshes)
	for mi in meshes:
		if (mi as Node).name.to_lower() == "creatorpilot_body":
			(mi as MeshInstance3D).visible = false
	# SPAWN PATH: one call wires remap + physics + self-collision.
	var wiring := {}
	if not baseline:
		wiring = SpawnWiringLib.attach_all(inst, "eirie",
				"res://models/eirie_live_baked.glb")
	var skel: Skeleton3D = SpawnWiringLib.body_skeleton(inst)
	print("SKELETONS ", SpawnWiringLib.skeletons_of(inst).size(),
			" main_bones=", skel.get_bone_count())
	# Fitted glitch-sexy set (top exactly as user approved, fishnet
	# fixed) + body-hide, remapped through the same spawn helper.
	for extra in ["eirie_2k26_thea_fitted_glitch_sexy",
			"eirie_body_hide_glitch_sexy"]:
		var gear := _load_glb("res://models/" + extra + ".glb")
		holder.add_child(gear)
		Morphs.apply_for_path(gear, "res://models/eirie_live_baked.glb")
		_apply_glb_weights(gear, "res://models/" + extra + ".glb")
		_hair_scissor(gear)
		SpawnWiringLib.remap_gear(gear, skel, "res://models/" + extra + ".glb")
		var gmeshes: Array = []; _find(gear, "MeshInstance3D", gmeshes)
		for mi in gmeshes:
			for i in mi.mesh.get_blend_shape_count():
				if String(mi.mesh.get_blend_shape_name(i)) in ["tpl_body_eirie", "tpl_face_nanami"]:
					mi.set_blend_shape_value(i, 1.0)
	var aps: Array = []; _find(inst, "AnimationPlayer", aps)
	return {"holder": holder, "players": aps, "skel": skel,
		"feet": Ground.find_bones(skel),
		"modifier": wiring.get("self_collision"), "wiring": wiring}

func _play(clip: String) -> void:
	for ap in girl.players:
		var full := ""
		for a in ap.get_animation_list():
			if a == clip or a.ends_with("/" + clip): full = a
		if full == "":
			print("NOCLIP ", clip); continue
		ap.get_animation(full).loop_mode = Animation.LOOP_LINEAR
		ap.play(full); print("PLAY ", full)

func _sample(phase: String) -> void:
	stats.samples += 1
	if girl.modifier != null:
		var ds: Dictionary = girl.modifier.debug_stats
		stats.deg_max = maxf(stats.deg_max, maxf(ds.l_deg, ds.r_deg))
		var raw := maxf(ds.l_pen_raw, ds.r_pen_raw)
		var pen := maxf(ds.l_pen, ds.r_pen)
		stats.raw_max = maxf(stats.raw_max, raw)
		stats.pen_max = maxf(stats.pen_max, pen)
		if raw > 0.0: stats.raw_frames += 1
		if pen > 0.002: stats.pen_frames += 1
	var s := Ground.sole_y("eirie", girl.skel, girl.feet)
	gate.frames += 1
	if phase == "idle":
		if s.stance < -0.02 or s.stance > 0.03: gate.idle_viol += 1
	else:
		if s.stance > 0.04: gate.walk_viol += 1

func _audit(world: Node3D) -> void:
	for entry in [["dani", "res://models/dani_anim.glb"],
			["lilith", "res://models/lilith_anim.glb"],
			["eirie", "res://models/eirie_live_baked.glb"]]:
		var inst := _load_glb(entry[1])
		world.add_child(inst)
		var skels := SpawnWiringLib.skeletons_of(inst)
		var w := SpawnWiringLib.attach_all(inst, entry[0], entry[1])
		print("AUDIT ", entry[0], " skeletons=", skels.size(),
				" remapped=", w.remapped, " chains=", w.chains,
				" self_collision=", w.self_collision != null,
				" identity=", w.identity != null)
		inst.queue_free()
		await process_frame
	print("AUDIT DONE")
	quit()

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
	if audit:
		await _audit(world)
		return
	var cam := Camera3D.new(); cam.fov = 40.0; world.add_child(cam)
	girl = _spawn(world)
	_play("Idle_Loop")
	for t in 40: await physics_frame
	var before := Ground.ground("eirie", girl.holder, girl.skel, girl.feet)
	print("GROUND sole_before=", snappedf(before.stance, 0.001),
			" holder_y=", snappedf(girl.holder.position.y, 0.001))
	await physics_frame; await physics_frame
	var v := Ground.verify("eirie", girl.skel, girl.feet)
	print("VERIFY sole_L=", snappedf(v.L, 0.001), " sole_R=", snappedf(v.R, 0.001),
			" stance=", snappedf(v.stance, 0.001), " pass=", v.pass)
	var tag := "baseline" if baseline else "spawnfixed"
	cam.look_at_from_position(Vector3(0, 1.05, -3.4), Vector3(0, 0.92, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-idle-front")
	cam.look_at_from_position(Vector3(0.75, 1.0, -1.5), Vector3(0, 0.95, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-idle-arms-close-r")
	cam.look_at_from_position(Vector3(-0.75, 1.0, -1.5), Vector3(0, 0.95, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-idle-arms-close-l")
	cam.look_at_from_position(Vector3(-2.6, 1.05, 0), Vector3(0, 0.92, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-idle-side")
	cam.look_at_from_position(Vector3(0.55, 1.2, -3.2), Vector3(0, 0.95, 0), Vector3.UP)
	await process_frame
	recording = not baseline
	for t in 90: await physics_frame; _sample("idle"); _record()
	_play("Walk_Loop")
	for t in 300:
		await physics_frame; _sample("walk"); _record()
		if t == 150:
			cam.look_at_from_position(Vector3(0.75, 1.0, -1.5), Vector3(0, 0.95, 0), Vector3.UP)
			await _shot("eirie-" + tag + "-walk-arms-close-r")
			cam.look_at_from_position(Vector3(-0.75, 1.0, -1.5), Vector3(0, 0.95, 0), Vector3.UP)
			await _shot("eirie-" + tag + "-walk-arms-close-l")
			cam.look_at_from_position(Vector3(0.55, 1.2, -3.2), Vector3(0, 0.95, 0), Vector3.UP)
	_play("Idle_Loop")
	for t in 60: await physics_frame; _sample("idle"); _record()
	recording = false
	cam.look_at_from_position(Vector3(0, 1.05, -3.4), Vector3(0, 0.92, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-settle-front")
	print("STATS tag=", tag, " samples=", stats.samples,
		" arm_pen_raw_max=", snappedf(stats.raw_max, 0.001),
		" arm_pen_residual_max=", snappedf(stats.pen_max, 0.001),
		" raw_pen_frames=", stats.raw_frames,
		" residual_pen_frames=", stats.pen_frames,
		" arm_corr_deg_max=", snappedf(stats.deg_max, 0.1))
	print("GATE frames=", gate.frames, " idle_viol=", gate.idle_viol,
			" walk_viol=", gate.walk_viol)
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
