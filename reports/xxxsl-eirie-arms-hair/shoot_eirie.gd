extends SceneTree
## Eirie arms-clip + hair-float fix proof (2026-12-15).
## Root causes: (1) hair/eyelashes skinned to SEPARATE skeleton copies in
## eirie_live_baked.glb that no animation drives -> hair stays at rest
## while head bobs/turns in walk = floating hair, bald head.
## (2) no self-collision avoidance in this proof -> hands/forearms pass
## through wide tpl_body_eirie hips/thighs idle+walk.
## Fix: remap hair/eyelash binds by name onto main animated skeleton;
## attach SelfCollisionV2 SkeletonModifier3D (mesh-fitted colliders).
## BASELINE=1 disables both fixes for before/after measurement.
const OUT := "/home/hatch/workspace/xxxsl-eirie-arms-hair/captures"
const FRAMES := "/home/hatch/workspace/xxxsl-eirie-arms-hair/frames"
const Morphs := preload("res://league/authored_morphs.gd")
const Ground := preload("res://grounding_law.gd")
const SelfCol := preload("res://league/systems/self_collision_v2.gd")
var baseline := OS.get_environment("BASELINE") == "1"
var recording := false
var frame_no := 0
var gate := {"idle_viol": 0, "walk_viol": 0, "frames": 0}
var stats := {"raw_max": -9.0, "pen_max": -9.0, "raw_frames": 0, "pen_frames": 0,
	"hair_off_max": 0.0, "hair_off_idle": 0.0, "samples": 0,
	"head_min": Vector3(9,9,9), "head_max": Vector3(-9,-9,-9), "deg_max": 0.0}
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

func _glb_json(path: String) -> Dictionary:
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null: return {}
	var buf := f.get_buffer(f.get_length())
	if buf.size() < 20: return {}
	var ln := buf.decode_u32(12)
	var parsed: Variant = JSON.parse_string(buf.slice(20, 20 + ln).get_string_from_utf8())
	return parsed if parsed is Dictionary else {}

func _glb_joint_names(path: String) -> Dictionary:
	var out := {}
	var parsed := _glb_json(path)
	var nodes: Array = parsed.get("nodes", [])
	var skins: Array = parsed.get("skins", [])
	for n in nodes:
		if n.has("mesh") and n.has("skin"):
			var names: Array = []
			for j in skins[int(n["skin"])].get("joints", []):
				names.append(String(nodes[int(j)].get("name", "")))
			out[String(n.get("name", ""))] = names
	return out

func _apply_glb_weights(root_node: Node, path: String) -> void:
	var parsed := _glb_json(path)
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

## Remap a mesh's skin binds by bone NAME onto the main skeleton.
func _remap_to_main(mi: MeshInstance3D, skel: Skeleton3D, jnames: Array, label: String) -> void:
	mi.skeleton = mi.get_path_to(skel)
	if mi.skin == null: return
	var miss := 0
	for bi in mini(mi.skin.get_bind_count(), jnames.size()):
		var idx := skel.find_bone(String(jnames[bi]))
		if idx >= 0:
			mi.skin.set_bind_bone(bi, idx)
			mi.skin.set_bind_name(bi, String(jnames[bi]))
			mi.skin.set_bind_pose(bi, skel.get_bone_global_rest(idx).affine_inverse())
		else: miss += 1
	print("BINDREMAP ", label, " mesh=", mi.name, " binds=", mi.skin.get_bind_count(), " miss=", miss)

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
	var skels: Array = []; _find(inst, "Skeleton3D", skels)
	var skel: Skeleton3D = null
	for s in skels:
		if skel == null or (s as Skeleton3D).get_bone_count() > skel.get_bone_count(): skel = s
	print("SKELETONS ", skels.size(), " main_bones=", skel.get_bone_count())
	# FIX 1: hair + eyelashes live on unanimated skeleton copies; bind
	# them onto the main animated skeleton so they ride the head.
	var joint_map := _glb_joint_names("res://models/eirie_live_baked.glb")
	var hair_mi: MeshInstance3D = null
	for mi in meshes:
		var n := String(mi.name)
		if "Hair" in n: hair_mi = mi
		if not baseline and ("Hair" in n or "Eyelashes" in n):
			_remap_to_main(mi, skel, joint_map.get(n, []), "eirie-own")
	for extra in ["eirie_2k26_thea_fitted", "eirie_body_hide"]:
		var gear := _load_glb("res://models/" + extra + ".glb")
		holder.add_child(gear)
		Morphs.apply_for_path(gear, "res://models/eirie_live_baked.glb")
		_apply_glb_weights(gear, "res://models/" + extra + ".glb")
		_hair_scissor(gear)
		var jm := _glb_joint_names("res://models/" + extra + ".glb")
		var gmeshes: Array = []; _find(gear, "MeshInstance3D", gmeshes)
		for mi in gmeshes:
			var jnames: Array = jm.get(String(mi.name), [])
			if jnames.is_empty() and jm.size() > 0: jnames = jm.values()[0]
			# keep authored bind poses for gear (v2-proven), only retarget
			mi.skeleton = mi.get_path_to(skel)
			if mi.skin != null:
				var miss := 0
				for bi in mini(mi.skin.get_bind_count(), jnames.size()):
					var idx := skel.find_bone(String(jnames[bi]))
					if idx >= 0:
						mi.skin.set_bind_bone(bi, idx)
						mi.skin.set_bind_name(bi, String(jnames[bi]))
					else: miss += 1
				print("BINDREMAP gear ", extra, " mesh=", mi.name, " miss=", miss)
			for i in mi.mesh.get_blend_shape_count():
				if String(mi.mesh.get_blend_shape_name(i)) in ["tpl_body_eirie", "tpl_face_nanami"]:
					mi.set_blend_shape_value(i, 1.0)
	# FIX 2: self-collision arm avoidance (mesh-fitted colliders).
	var modifier: SkeletonModifier3D = SelfCol.new()
	modifier.name = "SelfCollisionV2"
	modifier.enabled_avoidance = not baseline
	modifier.margin = -0.018  # allow flesh contact, not hover
	modifier.max_leg_deg = 4.0
	skel.add_child(modifier)
	print("SELFCOL attached avoidance=", not baseline)
	var aps: Array = []; _find(inst, "AnimationPlayer", aps)
	return {"holder": holder, "players": aps, "skel": skel,
		"feet": Ground.find_bones(skel), "hair": hair_mi, "modifier": modifier,
		"head_idx": skel.find_bone("head")}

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
	# hair AABB centre vs head bone, in holder space (holder rotated PI)
	var hair: MeshInstance3D = girl.hair
	var skel: Skeleton3D = girl.skel
	if hair != null:
		var aabb := hair.global_transform * hair.get_aabb()
		var head_w := skel.global_transform * skel.get_bone_global_pose(girl.head_idx).origin
		# expected: hair centre ~0.06 above head joint; offset = drift from that
		var off := (aabb.get_center() - head_w - Vector3(0, 0.06, 0)).length()
		if phase == "walk":
			stats.hair_off_max = maxf(stats.hair_off_max, off)
		else:
			stats.hair_off_idle = maxf(stats.hair_off_idle, off)
	var hw := skel.global_transform * skel.get_bone_global_pose(girl.head_idx).origin
	stats.head_min = stats.head_min.min(hw); stats.head_max = stats.head_max.max(hw)
	if girl.modifier != null:
		stats.deg_max = maxf(stats.deg_max, maxf(girl.modifier.debug_stats.l_deg, girl.modifier.debug_stats.r_deg))
		var ds: Dictionary = girl.modifier.debug_stats
		var raw := maxf(ds.l_pen_raw, ds.r_pen_raw)
		var pen := maxf(ds.l_pen, ds.r_pen)
		stats.raw_max = maxf(stats.raw_max, raw)
		stats.pen_max = maxf(stats.pen_max, pen)
		if raw > 0.0: stats.raw_frames += 1
		if pen > 0.002: stats.pen_frames += 1
	var s := Ground.sole_y("eirie", skel, girl.feet)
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
	for t in 40: await physics_frame
	var before := Ground.ground("eirie", girl.holder, girl.skel, girl.feet)
	print("GROUND sole_before=", snappedf(before.stance, 0.001), " holder_y=", snappedf(girl.holder.position.y, 0.001))
	await physics_frame; await physics_frame
	var v := Ground.verify("eirie", girl.skel, girl.feet)
	print("VERIFY sole_L=", snappedf(v.L, 0.001), " sole_R=", snappedf(v.R, 0.001), " stance=", snappedf(v.stance, 0.001), " pass=", v.pass)
	var tag := "baseline" if baseline else "fixed"
	cam.look_at_from_position(Vector3(0, 1.05, -3.4), Vector3(0, 0.92, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-idle-front")
	cam.look_at_from_position(Vector3(0.75, 1.0, -1.5), Vector3(0, 0.95, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-idle-arms-close")
	cam.look_at_from_position(Vector3(0, 1.62, -0.85), Vector3(0, 1.58, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-idle-face")
	cam.look_at_from_position(Vector3(-2.6, 1.05, 0), Vector3(0, 0.92, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-idle-side")
	# walk in place (root motion baked out in clips), record + sample
	cam.look_at_from_position(Vector3(0.55, 1.2, -3.2), Vector3(0, 0.95, 0), Vector3.UP)
	await process_frame
	recording = not baseline
	for t in 90: await physics_frame; _sample("idle"); _record()
	_play("Walk_Loop")
	for t in 300:
		await physics_frame; _sample("walk"); _record()
		if t == 150:
			cam.look_at_from_position(Vector3(0.75, 1.0, -1.5), Vector3(0, 0.95, 0), Vector3.UP)
			await _shot("eirie-" + tag + "-walk-arms-close")
			cam.look_at_from_position(Vector3(0, 1.62, -0.85), Vector3(0, 1.58, 0), Vector3.UP)
			await _shot("eirie-" + tag + "-walk-face")
			cam.look_at_from_position(Vector3(0.55, 1.2, -3.2), Vector3(0, 0.95, 0), Vector3.UP)
	_play("Idle_Loop")
	for t in 60: await physics_frame; _sample("idle"); _record()
	recording = false
	cam.look_at_from_position(Vector3(0, 1.05, -3.4), Vector3(0, 0.92, 0), Vector3.UP)
	await _shot("eirie-" + tag + "-settle-front")
	print("STATS tag=", tag, " samples=", stats.samples,
		" hair_off_idle_max=", snappedf(stats.hair_off_idle, 0.001),
		" hair_off_walk_max=", snappedf(stats.hair_off_max, 0.001),
		" arm_pen_raw_max=", snappedf(stats.raw_max, 0.001),
		" arm_pen_residual_max=", snappedf(stats.pen_max, 0.001),
		" raw_pen_frames=", stats.raw_frames, " residual_pen_frames=", stats.pen_frames,
		" head_range=", stats.head_max - stats.head_min, " arm_corr_deg_max=", snappedf(stats.deg_max, 0.1))
	print("GATE frames=", gate.frames, " idle_viol=", gate.idle_viol, " walk_viol=", gate.walk_viol)
	print("DONE frames=", frame_no)
	quit()

func _initialize() -> void:
	_run()
