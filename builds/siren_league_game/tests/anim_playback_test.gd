extends Node
## Animation playback proof (headless). Run:
##   godot --headless --path . res://tests/anim_playback_test.tscn
## For each subject: instance the GLB, find its AnimationPlayer +
## Skeleton3D, play a clip, and prove the skeleton's pose at t=0.45 s
## differs measurably from t=0 (bones actually move - the clip PLAYS,
## it does not just load). Subjects:
##   1. CMU batch-2 walk clip (models/anims/cmu/, retargeted onto the
##      Quaternius standard female base by the CMU pipeline).
##   2. CMU batch-2 punch clip, same base.
##   3. Lucia (Sk1p) - the in-game body: one of her baked UAL clips.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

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

## Pose fingerprint: sum of all bone global positions + a rotation
## sample. Two different fingerprints = the pose changed.
func _fingerprint(skel: Skeleton3D) -> Array:
	var sum := Vector3.ZERO
	for i in skel.get_bone_count():
		sum += skel.get_bone_global_pose(i).origin
	return [sum, skel.get_bone_global_pose(mini(5, skel.get_bone_count() - 1)).basis]

func _probe(label: String, path: String, skip_names: Array = []) -> void:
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
		if not skip_names.has(String(a)) and not String(a).begins_with("RESET"):
			clip = String(a)
			break
	check(label + ": has a playable clip", clip != "", str(ap.get_animation_list()))
	if clip == "":
		inst.queue_free()
		return
	ap.play(clip)
	ap.seek(0.0, true)
	var f0 := _fingerprint(skel)
	ap.seek(0.45, true)
	var f1 := _fingerprint(skel)
	var moved: float = (f0[0] as Vector3).distance_to(f1[0] as Vector3)
	var rot_delta: float = ((f0[1] as Basis) * Vector3.FORWARD).distance_to((f1[1] as Basis) * Vector3.FORWARD)
	check(label + ": clip '%s' moves the skeleton" % clip, moved > 0.01 or rot_delta > 0.01,
		"pos_delta=%.4f rot_delta=%.4f len=%.2fs" % [moved, rot_delta, ap.get_animation(clip).length])
	inst.queue_free()

func _ready() -> void:
	_probe("CMU walk", "res://models/anims/cmu/cmu_02_02_walk.glb")
	_probe("CMU punch", "res://models/anims/cmu/cmu_02_05_punch.glb")
	_probe("UAL on Lucia (in-game body)", "res://models/lucia_sk1p.glb", ["A_TPose"])
	print("ANIM PLAYBACK TEST DONE failures=", failures)
	get_tree().quit(failures)
