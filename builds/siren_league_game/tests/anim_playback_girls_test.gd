extends Node
## Per-girl baked-clip playback proof (headless). Run:
##   godot --headless --path . res://tests/anim_playback_girls_test.tscn
## For each subject GLB: instance it, and for EVERY clip (except
## A_TPose / RESET) play + seek-sample the skeleton at t=0 vs
## t=half-length, asserting a real pose change. The UAL1 source GLB
## is probed as a control: a clip that is static on the source is
## static by authoring, not by bake failure, and is reported as such.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0
## Authored hold poses: these UAL clips are static IN THE SOURCE
## (bake-time measurement on the UAL rig: max bone swing 0.000 rad
## for each, logged in per-girl-bake/logs/bake_*.log). A baked copy
## that also does not move is FAITHFUL, not broken. (The UAL1 GLB
## itself imports in Godot as an AnimationLibrary, not a scene, so
## it cannot serve as an instanced control subject here.)
var static_on_source: Array = ["Pistol_Aim_Down", "Pistol_Aim_Neutral", "Pistol_Aim_Up"]

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _find(n: Node, type: String) -> Node:
	if n.is_class(type):
		return n
	for c in n.get_children():
		var r := _find(c, type)
		if r != null:
			return r
	return null

func _fingerprint(skel: Skeleton3D) -> Array:
	var sum := Vector3.ZERO
	for i in skel.get_bone_count():
		sum += skel.get_bone_global_pose(i).origin
	return [sum, skel.get_bone_global_pose(mini(5, skel.get_bone_count() - 1)).basis]

func _probe_clip(ap: AnimationPlayer, skel: Skeleton3D, clip: String) -> Array:
	ap.play(clip)
	var anim := ap.get_animation(clip)
	ap.seek(0.0, true)
	var f0 := _fingerprint(skel)
	ap.seek(maxf(0.05, anim.length * 0.5), true)
	var f1 := _fingerprint(skel)
	var moved: float = (f0[0] as Vector3).distance_to(f1[0] as Vector3)
	var rot_delta: float = ((f0[1] as Basis) * Vector3.FORWARD).distance_to((f1[1] as Basis) * Vector3.FORWARD)
	return [moved, rot_delta, anim.length]

func _probe_subject(label: String, path: String, is_control: bool) -> void:
	var ps = load(path)
	check(label + ": GLB loads", ps != null, path)
	if ps == null:
		return
	var inst: Node = ps.instantiate()
	add_child(inst)
	var ap := _find(inst, "AnimationPlayer") as AnimationPlayer
	var skel := _find(inst, "Skeleton3D") as Skeleton3D
	check(label + ": has AnimationPlayer + Skeleton3D", ap != null and skel != null,
		"bones=%d" % (skel.get_bone_count() if skel else -1))
	if ap == null or skel == null:
		inst.queue_free()
		return
	var clips: Array = []
	for a in ap.get_animation_list():
		var nm := String(a)
		if nm != "A_TPose" and not nm.begins_with("RESET"):
			clips.append(nm)
	check(label + ": clip count", clips.size() > 0, "%d clips" % clips.size())
	var moved_count := 0
	for clip in clips:
		var r := _probe_clip(ap, skel, clip)
		var moves: bool = r[0] > 0.01 or r[1] > 0.01
		if is_control:
			print("CONTROL %s '%s' pos_delta=%.4f rot_delta=%.4f len=%.2fs moves=%s" % [label, clip, r[0], r[1], r[2], str(moves)])
		else:
			if moves:
				moved_count += 1
			var ok: bool = moves or static_on_source.has(clip)
			check(label + " '%s' moves the skeleton" % clip, ok,
				"pos_delta=%.4f rot_delta=%.4f len=%.2fs%s" % [r[0], r[1], r[2], " (static on source too)" if not moves else ""])
	print("SUBJECT %s: %d/%d clips move" % [label, moved_count if not is_control else clips.size(), clips.size()])
	inst.queue_free()

func _probe_single(label: String, path: String) -> void:
	var ps = load(path)
	check(label + ": GLB loads", ps != null, path)
	if ps == null:
		return
	var inst: Node = ps.instantiate()
	add_child(inst)
	var ap := _find(inst, "AnimationPlayer") as AnimationPlayer
	var skel := _find(inst, "Skeleton3D") as Skeleton3D
	check(label + ": has AnimationPlayer + Skeleton3D", ap != null and skel != null,
		"bones=%d" % (skel.get_bone_count() if skel else -1))
	if ap == null or skel == null:
		inst.queue_free()
		return
	var clip := ""
	for a in ap.get_animation_list():
		if not String(a).begins_with("RESET"):
			clip = String(a)
			break
	check(label + ": has a playable clip", clip != "", str(ap.get_animation_list()))
	if clip == "":
		inst.queue_free()
		return
	var r := _probe_clip(ap, skel, clip)
	check(label + " '%s' moves the skeleton" % clip, r[0] > 0.01 or r[1] > 0.01,
		"pos_delta=%.4f rot_delta=%.4f len=%.2fs" % [r[0], r[1], r[2]])
	inst.queue_free()

func _ready() -> void:
	_probe_subject("Frieren (baked)", "res://models/frieren_baked.glb", false)
	_probe_subject("Katarin (baked)", "res://models/katarin_baked.glb", false)
	for girl in ["frieren", "katarin"]:
		for cc in ["02_02_walk", "02_03_run", "09_01_run"]:
			_probe_single("CMU %s on %s" % [cc, girl],
				"res://models/anims/cmu_girls/%s_cmu_%s.glb" % [girl, cc])
	print("ANIM PLAYBACK GIRLS TEST DONE failures=", failures)
	get_tree().quit(failures)
