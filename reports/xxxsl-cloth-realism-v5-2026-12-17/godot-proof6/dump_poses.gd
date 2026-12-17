extends SceneTree
## Dump bone global poses (holder space) per sim frame for cloth v5.
## Garments attach to animated body: Python skins garment base layer with
## these poses (exact weights), cloth physics on top, rendered unskinned.
const FPS := 20.0
const DUR := 32.0
var holder: Node3D
var skel: Skeleton3D
var players: Array = []

func _find(node: Node, type: String, out: Array) -> void:
	if node.is_class(type): out.append(node)
	for c in node.get_children(): _find(c, type, out)

func _anim_at(t: float) -> String:
	if (t >= 4.0 and t < 8.0) or t >= 28.0: return "Walk_Loop"
	return "Idle_Loop"

func _run() -> void:
	var world := Node3D.new(); root.add_child(world)
	holder = Node3D.new(); holder.rotation.y = PI; world.add_child(holder)
	var doc := GLTFDocument.new(); var state := GLTFState.new()
	print("GLB err=", doc.append_from_file("res://models/eirie_live_baked.glb", state))
	var inst := doc.generate_scene(state) as Node3D
	holder.add_child(inst)
	var meshes: Array = []; _find(inst, "MeshInstance3D", meshes)
	for mi in meshes:
		var m := mi as MeshInstance3D
		if m.mesh == null: continue
		for si in m.mesh.get_blend_shape_count():
			var nm: String = m.mesh.get_blend_shape_name(si)
			if nm == "tpl_body_eirie" or nm == "tpl_face_nanami":
				m.set_blend_shape_value(si, 1.0)
	var skels: Array = []; _find(inst, "Skeleton3D", skels)
	skel = skels[0]
	_find(inst, "AnimationPlayer", players)
	var ap: AnimationPlayer = players[0]
	print("bones=", skel.get_bone_count(), "anims=", ap.get_animation_list().size())
	# ground like proof5: lowest foot bone on floor
	ap.play("Idle_Loop"); ap.seek(0.0, true)
	for t in 10: await physics_frame
	var foot_y := 10.0
	for bn in ["lFoot", "rFoot", "lToe", "rToe"]:
		var bi := skel.find_bone(bn)
		if bi >= 0:
			foot_y = minf(foot_y, (skel.global_transform * skel.get_bone_global_pose(bi)).origin.y)
	holder.position.y -= foot_y - 0.02
	for t in 10: await physics_frame
	print("holder_y=", holder.position.y)
	var names := []
	for i in skel.get_bone_count(): names.append(skel.get_bone_name(i))
	var f := FileAccess.open("/home/hatch/workspace/xxxsl-cloth-realism/bone_poses_v5.bin", FileAccess.WRITE)
	var frames := int(FPS * DUR)
	var clip_t := {"Idle_Loop": 0.0, "Walk_Loop": 0.0}
	var prev_anim := ""
	for fr in frames:
		var t := fr / FPS
		var anim := _anim_at(t)
		if anim != prev_anim:
			ap.play(anim); prev_anim = anim
		var a := ap.get_animation(anim)
		a.loop_mode = Animation.LOOP_LINEAR
		ap.seek(fmod(clip_t[anim], a.length), true)
		clip_t[anim] += 1.0 / FPS
		await process_frame
		var inv_holder := holder.global_transform.affine_inverse()
		var buf := PackedFloat32Array()
		buf.resize(skel.get_bone_count() * 16)
		for i in skel.get_bone_count():
			var m: Transform3D = inv_holder * skel.global_transform * skel.get_bone_global_pose(i)
			var b := m.basis; var o := m.origin
			var vals := [b.x.x, b.x.y, b.x.z, 0.0, b.y.x, b.y.y, b.y.z, 0.0,
				b.z.x, b.z.y, b.z.z, 0.0, o.x, o.y, o.z, 1.0]
			for k in 16: buf[i * 16 + k] = vals[k]
		f.store_buffer(buf.to_byte_array())
	f.close()
	var meta := {"fps": FPS, "dur": DUR, "bones": names, "holder_y": holder.position.y}
	var mf := FileAccess.open("/home/hatch/workspace/xxxsl-cloth-realism/bone_poses_v5.json", FileAccess.WRITE)
	mf.store_string(JSON.stringify(meta)); mf.close()
	print("DONE frames=", frames)
	quit()

func _initialize() -> void:
	_run()
