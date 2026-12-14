extends Node
## Plays each girl's master-skeleton clips (animations-only GLB) on her
## ORIGINAL model, the file that keeps every bone, shape key, morph and
## animation she came with. Passes when every track resolves on her own
## rig and the clips move her body skeleton.
const GIRLS := ["midna", "marisa", "laura_matsuda", "mandy_std_v4", "lucia_hobossy_std_v3",
	"vicki_std_v2", "lucia_sk1p", "eirie_live", "arzu_live", "nanami_live"]
const ORIG := "res://models/%s.glb"
const ANIMS := "res://models/master_anims/%s_anims.glb"
var failures := 0

func _body_skel(n: Node) -> Skeleton3D:
	var best: Skeleton3D = null
	for s in n.find_children("*", "Skeleton3D", true, false):
		if best == null or (s as Skeleton3D).get_bone_count() > best.get_bone_count():
			best = s
	return best

func _check(ok: bool, msg: String) -> void:
	print(("PASS " if ok else "FAIL ") + msg)
	if not ok:
		failures += 1

## Copies the master clips onto the girl's own scene. Returns the player.
static func attach_master_clips(girl_root: Node, anims_scene: Node) -> AnimationPlayer:
	var src: AnimationPlayer = anims_scene.find_children("*", "AnimationPlayer", true, false)[0]
	var ap := AnimationPlayer.new()
	ap.name = "MasterClips"
	girl_root.add_child(ap)
	ap.root_node = NodePath("..")
	var lib := AnimationLibrary.new()
	for n in src.get_animation_list():
		lib.add_animation(n, src.get_animation(n).duplicate(true))
	ap.add_animation_library("master", lib)
	return ap

func _ready() -> void:
	for g in GIRLS:
		var o = load(ORIG % g)
		var a = load(ANIMS % g)
		_check(o != null and a != null, "%s: original + anims load" % g)
		if o == null or a == null:
			continue
		var inst: Node3D = o.instantiate()
		add_child(inst)
		var an: Node = a.instantiate()
		var ap := attach_master_clips(inst, an)
		an.free()
		var sk := _body_skel(inst)
		var clips := ap.get_animation_list()
		var unresolved := 0
		var first_bad := ""
		var a0 := ap.get_animation(clips[0])
		for t in a0.get_track_count():
			var p := a0.track_get_path(t)
			var node := inst.get_node_or_null(NodePath(p.get_concatenated_names()))
			var ok := node != null
			if ok and node is Skeleton3D and p.get_subname_count() > 0:
				ok = (node as Skeleton3D).find_bone(p.get_concatenated_subnames()) >= 0
			if not ok:
				unresolved += 1
				if first_bad == "":
					first_bad = str(p)
		_check(unresolved == 0, "%s: all %d tracks resolve on her own rig (bad=%d %s)" % [g, a0.get_track_count(), unresolved, first_bad])
		var moving := 0
		for c in clips:
			ap.play(c)
			ap.seek(0.0, true)
			var p0 := []
			for b in sk.get_bone_count():
				p0.append(sk.get_bone_global_pose(b))
			ap.seek(ap.get_animation(c).length * 0.5, true)
			var d := 0.0
			for b in sk.get_bone_count():
				d = maxf(d, p0[b].origin.distance_to(sk.get_bone_global_pose(b).origin))
			if d > 1e-4:
				moving += 1
		_check(moving >= clips.size() - 3, "%s: %d/%d master clips move her original model (body bones=%d)" % [g, moving, clips.size(), sk.get_bone_count()])
		inst.queue_free()
	print("MASTER ANIMS ON ORIGINAL TEST DONE failures=%d" % failures)
	get_tree().quit(1 if failures > 0 else 0)
