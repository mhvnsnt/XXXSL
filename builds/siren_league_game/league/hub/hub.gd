extends Node3D
## Siren League hub: a field, our own models standing on it, and doors into
## every wired module (fighter, boxing, ragdoll lab, golf physics).

const MODULE_SCENES := {
	"team_battle": "res://league/team_battle/team_battle.tscn",
	"fight": "res://modules/fighter3d/scenes/title.tscn",
	"boxing": "res://modules/haymaker/scenes/main.tscn",
	"ragdoll": "res://modules/ragdoll_demo/demo.tscn",
	"golf": "res://scenes/golf_stub.tscn",
	"island": "res://league/island/island.tscn",
	"locker": "res://league/locker/locker.tscn",
	"creation": "res://league/creation/player_creator.tscn",
}

const MODELS := [
	{"path": "res://models/laura_matsuda.glb", "pos": Vector3(-2.6, 0, 0.6), "face": 0.35},
	{"path": "res://models/malevola.glb", "pos": Vector3(2.6, 0, 0.6), "face": -0.35},
	{"path": "res://models/cammy.glb", "pos": Vector3(0, 0, 3.4), "face": 0.0},
]

## Idle clips from the fighter's vendored Quaternius UAL1 library, keyed by
## model path. Girls idle on the field instead of standing in bind pose.
## (Model-wave job: girls whose rigs lack the UAL core bones are named in the
## log with the reason — no silent statues.)
const UAL1_LIBRARY: AnimationLibrary = preload("res://modules/fighter3d/assets/animations/UAL1_Standard.glb")
const HUB_IDLES := {
	"res://models/laura_matsuda.glb": "Idle",
	"res://models/malevola.glb": "Idle_Talking",
	"res://models/cammy.glb": "Idle",
}

@onready var roster_label: Label = $UI/Panel/VBox/RosterLabel

func _ready() -> void:
	# Frame the field deterministically (the .tscn basis pitched the wrong way).
	var cam := $Camera3D as Camera3D
	cam.position = Vector3(0, 3.6, 10.5)
	cam.look_at(Vector3(0, 1.0, 0), Vector3.UP)
	var ld := get_node_or_null("/root/LeagueData")
	if ld:
		roster_label.text = "Roster loaded: %d girls - %d teams - %d stat lines" % [
			ld.roster.size(), ld.teams.size(), ld.stats.size()]
	for m in MODELS:
		_place_model(m)

func _place_model(m: Dictionary) -> void:
	if not ResourceLoader.exists(m["path"]):
		print("Hub: model not present yet: ", m["path"])
		return
	var ps := load(m["path"]) as PackedScene
	if ps == null:
		push_error("Hub: failed to load " + m["path"])
		return
	var inst := ps.instantiate()
	inst.position = m["pos"]
	inst.rotation.y = m["face"]
	add_child(inst)
	print("Hub: placed model ", m["path"])
	_wire_idle(inst, m["path"])

func _find_skeleton(n: Node) -> Skeleton3D:
	# Multi-skeleton exports (hair rigs, outfit rigs) carry extra
	# Skeleton3Ds — the body skeleton is the one with a pelvis bone,
	# else the largest. (Cammy's first skeleton is her 38-bone hair rig.)
	var best: Skeleton3D = null
	var stack: Array[Node] = [n]
	while not stack.is_empty():
		var cur: Node = stack.pop_back()
		if cur is Skeleton3D:
			var s := cur as Skeleton3D
			if s.find_bone("pelvis") != -1:
				return s
			if best == null or s.get_bone_count() > best.get_bone_count():
				best = s
		for c in cur.get_children():
			stack.append(c)
	return best

func _wire_idle(inst: Node, path: String) -> void:
	var clip: String = HUB_IDLES.get(path, "Idle")
	var skel := _find_skeleton(inst)
	if skel == null:
		print("Hub idle SKIPPED for ", path, ": no Skeleton3D in the model")
		return
	# The UAL clips drive UE-style core bones; the export wave renames each
	# girl's core bones to those names. A rig without them cannot take the
	# clips yet — name it, never leave a silent statue unexplained.
	var missing: Array[String] = []
	for b in ["pelvis", "spine_01", "Head", "upperarm_l", "thigh_l"]:
		if skel.find_bone(b) == -1:
			missing.append(b)
	if not missing.is_empty():
		print("Hub idle SKIPPED for ", path, ": rig lacks UAL core bones ", missing)
		return
	var lib := UAL1_LIBRARY.duplicate(true) as AnimationLibrary
	if not lib.has_animation(clip):
		print("Hub idle SKIPPED for ", path, ": clip ", clip, " not in UAL1 library")
		return
	lib.get_animation(clip).loop_mode = Animation.LOOP_LINEAR
	var ap := AnimationPlayer.new()
	ap.name = "HubIdlePlayer"
	add_child(ap)
	# Most UAL tracks are "Skeleton3D:bone" (rooted at the skeleton's
	# parent, the Armature node). The pelvis track alone carries an
	# "Armature/" prefix + absolute UAL-space positions; rooting at the
	# model instance makes THAT track resolve and slams the pelvis to
	# the UAL rig's coordinates, exploding the pose (verified
	# 2026-12-04). Rooting at the armature parent plays every limb/head
	# track and leaves the pelvis at rest — alive, not a statue.
	ap.root_node = ap.get_path_to(skel.get_parent())
	ap.add_animation_library("ual1", lib)
	ap.play("ual1/" + clip)
	# Desync the girls so the field doesn't breathe in lockstep.
	ap.advance(randf() * 2.0)
	print("Hub idle playing for ", path, ": ual1/", clip)

func _go(key: String) -> void:
	var target: String = MODULE_SCENES[key]
	print("Hub: entering ", target)
	get_tree().change_scene_to_file(target)

func _on_team_battle_pressed() -> void:
	_go("team_battle")

func _on_fight_pressed() -> void:
	_go("fight")

func _on_boxing_pressed() -> void:
	_go("boxing")

func _on_ragdoll_pressed() -> void:
	_go("ragdoll")

func _on_golf_pressed() -> void:
	_go("golf")

func _on_island_pressed() -> void:
	_go("island")

func _on_locker_pressed() -> void:
	_go("locker")

func _on_creation_pressed() -> void:
	_go("creation")
