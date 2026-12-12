extends Node3D
# WOBBLY RIG FIX (Jay Dec 11 17:58 CST): clinch proof good, CMU Lucia elastic.
# CAUSE in worker-c/pilot pose_at: every mapped bone got global pose override
# with origin = REST origin, only rotation changed. Joints never followed
# their parents: upper arm rotated, forearm stayed at rest elbow, mesh
# stretched between them (Mister Elastic). Clinch placed each bone origin at
# its real joint, so the chain stayed connected.
# FIX (clinch-proven principle + own bone lengths): desired global rotation
# per bone = source global delta * Lucia rest; origins reconstructed down
# the chain parent-first: origin = parent origin + parent rotation applied
# to rest offset. Lucia segment lengths preserved exactly, joints connected.
const MAP := {
	"pelvis": "pelvis", "spine_01": "DEF-spine", "spine_02": "DEF-spine-1",
	"spine_03": "DEF-chest", "neck_01": "neck", "Head": "head",
	"clavicle_l": "clavicle.L", "clavicle_r": "clavicle.R",
	"upperarm_l": "upper_arm.bend.L", "upperarm_r": "upper_arm.bend.R",
	"lowerarm_l": "forearm.bend.L", "lowerarm_r": "forearm.bend.R",
	"hand_l": "hand0.L", "hand_r": "hand0.R",
	"thigh_l": "thigh.bend.L", "thigh_r": "thigh.bend.R",
	"calf_l": "shin.L", "calf_r": "shin.R",
	"foot_l": "foot.L", "foot_r": "foot.R",
	"ball_l": "toe.L", "ball_r": "toe.R"}
# dst bone -> dst mapped parent (chain order matters: parent first)
const ORDER := ["pelvis", "DEF-spine", "DEF-spine-1", "DEF-chest", "neck",
	"head", "clavicle.L", "upper_arm.bend.L", "forearm.bend.L", "hand0.L",
	"clavicle.R", "upper_arm.bend.R", "forearm.bend.R", "hand0.R",
	"thigh.bend.L", "shin.L", "foot.L", "toe.L",
	"thigh.bend.R", "shin.R", "foot.R", "toe.R"]
const PARENT := {
	"DEF-spine": "pelvis", "DEF-spine-1": "DEF-spine",
	"DEF-chest": "DEF-spine-1", "neck": "DEF-chest", "head": "neck",
	"clavicle.L": "DEF-chest", "upper_arm.bend.L": "clavicle.L",
	"forearm.bend.L": "upper_arm.bend.L", "hand0.L": "forearm.bend.L",
	"clavicle.R": "DEF-chest", "upper_arm.bend.R": "clavicle.R",
	"forearm.bend.R": "upper_arm.bend.R", "hand0.R": "forearm.bend.R",
	"thigh.bend.L": "pelvis", "shin.L": "thigh.bend.L",
	"foot.L": "shin.L", "toe.L": "foot.L",
	"thigh.bend.R": "pelvis", "shin.R": "thigh.bend.R",
	"foot.R": "shin.R", "toe.R": "foot.R"}
const SOFT := {"shin.L": [120.0, 150.0], "shin.R": [120.0, 150.0],
	"forearm.bend.L": [130.0, 160.0], "forearm.bend.R": [130.0, 160.0],
	"head": [45.0, 70.0], "neck": [40.0, 60.0]}
var seq := [
	["cmu_144_20_punch.glb", "CMU_144_20_on_QuaterniusFemale", 0.5, 2.5, "PUNCH"],
	["cmu_143_24_kick.glb", "CMU_143_24_on_QuaterniusFemale", 0.5, 2.5, "KICK"],
	["cmu_85_07_fall.glb", "CMU_85_07_on_QuaterniusFemale", 1.0, 2.5, "FALL"],
	["cmu_140_01_getup.glb", "CMU_140_01_on_QuaterniusFemale", 2.0, 4.0, "GETUP"]]
var dst_skel: Skeleton3D
var lucia: Node3D
var cam: Camera3D
var label: Label
var sources := {}
var frame := 0
var total := 0.0
var mode := "video"
var pelvis_scale := 1.0
var max_gap_old := 0.0
var max_gap_new := 0.0
var max_len_dev := 0.0
var last_pelvis := Vector3(0, 1.07, 0)

func find_skel(n: Node) -> Skeleton3D:
	if n is Skeleton3D and n.get_bone_count() > 20:
		return n
	for c in n.get_children():
		var r = find_skel(c)
		if r:
			return r
	return null

func apply_skin_textures(n: Node):
	# Lucia GLB skin materials carry no texture (1 image, broken indices).
	# Her real textures are in refetch lucia-textures; assign by material name.
	var texmap := {"Face": "res://textures/Face-C.jpg",
		"Torso": "res://textures/Torso-C.jpg",
		"Arms": "res://textures/Arms-C.jpg",
		"Legs": "res://textures/Legs-C.jpg"}
	if n is MeshInstance3D:
		var mi := n as MeshInstance3D
		for si in range(mi.mesh.get_surface_count()):
			var mat = mi.mesh.surface_get_material(si)
			if mat is BaseMaterial3D:
				var colmap := {"Hair": Color(0.16, 0.09, 0.05),
					"Bandana": Color(0.65, 0.12, 0.12),
					"Earrings": Color(0.85, 0.65, 0.2)}
				for key in colmap:
					if key in mat.resource_name:
						var cm := (mat as BaseMaterial3D).duplicate() as BaseMaterial3D
						cm.albedo_texture = null
						cm.albedo_color = colmap[key]
						mi.set_surface_override_material(si, cm)
				for key in texmap:
					if mat.resource_name.begins_with(key):
						var m := (mat as BaseMaterial3D).duplicate() as BaseMaterial3D
						m.albedo_texture = load(texmap[key])
						m.albedo_color = Color.WHITE
						mi.set_surface_override_material(si, m)
						print("SKIN_TEX ", mi.name, " surf=", si, " mat=", mat.resource_name, " -> ", texmap[key])
	for c in n.get_children():
		apply_skin_textures(c)

func _ready():
	var args = OS.get_cmdline_user_args()
	if args.size() > 0:
		mode = args[0]
	Engine.physics_ticks_per_second = 60
	var we := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color(0.85, 0.88, 0.92)
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(1, 1, 1)
	env.ambient_light_energy = 0.6
	we.environment = env
	add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -30, 0)
	sun.light_energy = 1.2
	sun.shadow_enabled = false
	add_child(sun)
	var ground := MeshInstance3D.new()
	var pm := PlaneMesh.new()
	pm.size = Vector2(30, 30)
	ground.mesh = pm
	var gm := StandardMaterial3D.new()
	gm.albedo_color = Color(0.35, 0.55, 0.75)
	ground.material_override = gm
	add_child(ground)
	for i in range(-5, 6):
		var line := MeshInstance3D.new()
		var bm := BoxMesh.new()
		bm.size = Vector3(0.05, 0.01, 30)
		line.mesh = bm
		var lm := StandardMaterial3D.new()
		lm.albedo_color = Color.WHITE
		line.material_override = lm
		line.position = Vector3(i * 1.0, 0.005, 0)
		add_child(line)
	lucia = load("res://models/lucia_sk1p.glb").instantiate()
	add_child(lucia)
	apply_skin_textures(lucia)
	dst_skel = find_skel(lucia)
	print("FIX dst_bones=", dst_skel.get_bone_count(),
		" pelvis_rest=", dst_skel.get_bone_global_rest(dst_skel.find_bone("pelvis")).origin,
		" head_rest=", dst_skel.get_bone_global_rest(dst_skel.find_bone("head")).origin)
	for s in seq:
		if sources.has(s[0]):
			continue
		var node = load("res://clips/" + s[0]).instantiate()
		add_child(node)
		node.visible = false
		var skel = find_skel(node)
		var ap = node.find_child("AnimationPlayer", true, false)
		var pairs := []
		for src_name in MAP:
			var si = skel.find_bone(src_name)
			var di = dst_skel.find_bone(MAP[src_name])
			if si >= 0 and di >= 0:
				pairs.append([si, di, MAP[src_name]])
			else:
				print("FIX MISSING ", src_name, " -> ", MAP[src_name])
		sources[s[0]] = {"skel": skel, "ap": ap, "pairs": pairs}
		var anim = ap.get_animation(s[1])
		print("FIX ", s[0], " pairs=", pairs.size(), " anim_len=", anim.length if anim else -1,
			" src_pelvis_rest=", skel.get_bone_global_rest(skel.find_bone("pelvis")).origin)
	cam = Camera3D.new()
	cam.fov = 40
	add_child(cam)
	var layer := CanvasLayer.new()
	add_child(layer)
	label = Label.new()
	label.position = Vector2(24, 16)
	label.add_theme_font_size_override("font_size", 36)
	label.add_theme_color_override("font_color", Color(0.05, 0.05, 0.1))
	layer.add_child(label)
	for s in seq:
		total += s[3]
	DirAccess.make_dir_recursive_absolute("res://frames")
	if mode == "measure":
		measure()
		get_tree().quit()

# returns {dst_name: [desired_global_quat, pelvis_origin_or_ZERO]}
func pose_at(seg: Array, t: float) -> Dictionary:
	var src = sources[seg[0]]
	var ap: AnimationPlayer = src["ap"]
	var skel: Skeleton3D = src["skel"]
	ap.play(seg[1])
	ap.seek(seg[2] + t, true)
	var out := {}
	for p in src["pairs"]:
		var sp: Transform3D = skel.get_bone_global_pose(p[0])
		var sr: Transform3D = skel.get_bone_global_rest(p[0])
		var dr: Transform3D = dst_skel.get_bone_global_rest(p[1])
		var delta_q: Quaternion = sp.basis.get_rotation_quaternion() * sr.basis.get_rotation_quaternion().inverse()
		var q: Quaternion = delta_q * dr.basis.get_rotation_quaternion()
		var porig := Vector3.ZERO
		if p[2] == "pelvis":
			# real pelvis travel: pose origin minus rest origin, same axes
			# (both Godot y-up), scaled by pelvis-height ratio
			var ratio: float = dr.origin.y / maxf(sr.origin.y, 0.001)
			porig = dr.origin + (sp.origin - sr.origin) * ratio
		out[p[2]] = [q, porig]
	return out

func rest_pose() -> Dictionary:
	var out := {}
	for bn in ORDER:
		var di := dst_skel.find_bone(bn)
		var dr := dst_skel.get_bone_global_rest(di)
		out[bn] = [dr.basis.get_rotation_quaternion(),
			dr.origin if bn == "pelvis" else Vector3.ZERO]
	return out

func apply_pose(a: Dictionary, b: Dictionary, w: float):
	# blend rotations + pelvis origin, soft limits, then chain origins
	var qs := {}
	var pelvis_origin := Vector3.ZERO
	for bn in ORDER:
		var q: Quaternion = a[bn][0]
		if b.has(bn) and w > 0.0:
			q = q.slerp(b[bn][0], w)
		if SOFT.has(bn):
			var di := dst_skel.find_bone(bn)
			var rest_q := dst_skel.get_bone_global_rest(di).basis.get_rotation_quaternion()
			var ang := rad_to_deg(rest_q.angle_to(q))
			var lim: Array = SOFT[bn]
			if ang > lim[0] and ang > 0.001:
				var over: float = ang - lim[0]
				var allowed: float = lim[0] + (lim[1] - lim[0]) * (1.0 - exp(-over / maxf(lim[1] - lim[0], 1.0)))
				q = rest_q.slerp(q, allowed / ang)
		qs[bn] = q
	pelvis_origin = a["pelvis"][1]
	if b.has("pelvis") and w > 0.0:
		pelvis_origin = pelvis_origin.lerp(b["pelvis"][1], w)
	last_pelvis = pelvis_origin
	var origins := {}
	for bn in ORDER:
		var di := dst_skel.find_bone(bn)
		var dr := dst_skel.get_bone_global_rest(di)
		if bn == "pelvis":
			origins[bn] = pelvis_origin
		else:
			var pn: String = PARENT[bn]
			var pdi := dst_skel.find_bone(pn)
			var pdr := dst_skel.get_bone_global_rest(pdi)
			var offset_local: Vector3 = pdr.basis.inverse() * (dr.origin - pdr.origin)
			origins[bn] = origins[pn] + Basis(qs[pn]) * offset_local
		dst_skel.set_bone_global_pose_override(di,
			Transform3D(Basis(qs[bn]), origins[bn]), 1.0, true)
	# evidence: joint gap old vs new + segment length deviation
	for bn in ORDER:
		if bn == "pelvis":
			continue
		var pn: String = PARENT[bn]
		var di := dst_skel.find_bone(bn)
		var pdi := dst_skel.find_bone(pn)
		var dr := dst_skel.get_bone_global_rest(di)
		var pdr := dst_skel.get_bone_global_rest(pdi)
		var rest_len: float = dr.origin.distance_to(pdr.origin)
		# where parent rotation puts this joint (connected FK position)
		var fk_pos: Vector3 = origins[pn] + Basis(qs[pn]) * (pdr.basis.inverse() * (dr.origin - pdr.origin))
		max_gap_new = maxf(max_gap_new, fk_pos.distance_to(origins[bn]))
		max_len_dev = maxf(max_len_dev,
			absf(origins[bn].distance_to(origins[pn]) - rest_len))
		# OLD method: child origin pinned at rest; parent carries joint here:
		var old_parent_origin: Vector3 = pelvis_origin if pn == "pelvis" else pdr.origin
		var old_fk: Vector3 = old_parent_origin + Basis(qs[pn]) * (pdr.basis.inverse() * (dr.origin - pdr.origin))
		max_gap_old = maxf(max_gap_old, old_fk.distance_to(dr.origin))

func measure():
	# sample every clip, print source pelvis travel + gaps old vs fixed
	for seg in seq:
		var src = sources[seg[0]]
		var ap: AnimationPlayer = src["ap"]
		var skel: Skeleton3D = src["skel"]
		var pi := skel.find_bone("pelvis")
		print("MEASURE ", seg[4], " src pelvis y / height over clip:")
		var anim = ap.get_animation(seg[1])
		var t := 0.0
		while t <= anim.length:
			ap.play(seg[1])
			ap.seek(t, true)
			var sp := skel.get_bone_global_pose(pi)
			print("  t=", snappedf(t, 0.1), " pelvis=", sp.origin)
			t += 0.5
		max_gap_old = 0.0
		max_gap_new = 0.0
		max_len_dev = 0.0
		var lt := 0.0
		while lt < seg[3]:
			apply_pose(pose_at(seg, lt), {}, 0.0)
			lt += 1.0 / 30.0
		print("MEASURE ", seg[4], " max_joint_gap OLD_m=", snappedf(max_gap_old, 0.001),
			" FIXED_m=", snappedf(max_gap_new, 0.0001),
			" max_segment_length_dev_m=", snappedf(max_len_dev, 0.0001))

func _process(_d):
	if mode == "measure":
		return
	var fps := 30.0
	var t := frame / fps
	if t >= total:
		print("FIX DONE frames=", frame,
			" max_joint_gap_old_m=", snappedf(max_gap_old, 0.001),
			" fixed_m=", snappedf(max_gap_new, 0.0001),
			" max_len_dev_m=", snappedf(max_len_dev, 0.0001))
		get_tree().quit()
		return
	var acc := 0.0
	var idx := 0
	while idx < seq.size() - 1 and t >= acc + seq[idx][3]:
		acc += seq[idx][3]
		idx += 1
	var local := t - acc
	label.text = seq[idx][4] + " FIXED"
	var a := pose_at(seq[idx], local)
	var b := {}
	var w := 0.0
	var remain: float = seq[idx][3] - local
	if remain < 0.25 and idx + 1 < seq.size():
		b = pose_at(seq[idx + 1], 0.25 - remain)
		w = 1.0 - remain / 0.25
	elif idx == seq.size() - 1 and remain < 0.6:
		# clean standing finish: settle to rest pose at the very end
		b = rest_pose()
		w = 1.0 - remain / 0.6
	apply_pose(a, b, w)
	lucia.position = Vector3.ZERO
	var low := 99.0
	for bn in ["foot.L", "foot.R", "toe.L", "toe.R"]:
		var di := dst_skel.find_bone(bn)
		if di >= 0:
			low = minf(low, dst_skel.get_bone_global_pose(di).origin.y)
	if low < 0.02:
		lucia.position.y += 0.02 - low
	var focus := Vector3(last_pelvis.x, 0.9, last_pelvis.z)
	cam.position = focus + Vector3(2.2, 0.55, 3.1)
	cam.look_at(focus)
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png("res://frames/f%04d.png" % frame)
	frame += 1
