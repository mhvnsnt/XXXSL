extends Node
## SECONDARY-PHYSICS PROOF runner (needs a display - run under xvfb).
## Karlach (tail chain + pectoral soft bones) vs Esau (hair + boob chains
## + butt bones) on Hard AI, same manual-tick method as the bridge video
## runner. Every rendered frame is saved as a PNG for ffmpeg assembly,
## and the world positions of the secondary-motion bones are sampled
## into a CSV for the numeric defect pass (travel range, step size,
## floor penetration, NaNs).

var _fight = null
var _frame := 0
var _fight_ticks := 0
var _ready_to_run := false
var _trackers: Array = [] # {label, skel: Skeleton3D, bone: int}
var _csv: Array[String] = []
const TICKS_PER_FRAME := 2
const MAX_FRAMES := 450 # 15 seconds of fight at 30 fps
const OUT_DIR := "/home/hatch/workspace/secondary_frames"
const TRACK := {
	"karlach": ["TailRoot", "Tail07", "pectoral.L", "pectoral.R"],
	"esau": ["DEF_Butt.L", "DEF_Butt.R", "DEF_Boob.L.001", "DEF_Boob.R.001"],
}

func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(OUT_DIR)
	var gs = get_node("/root/GameState")
	var karlach: CharacterData = null
	var esau: CharacterData = null
	for c in gs.roster:
		if c.id == &"karlach":
			karlach = c
		elif c.id == &"esau":
			esau = c
	if karlach == null or esau == null:
		push_error("secondary_capture: karlach or esau missing from roster")
		get_tree().quit(2)
		return
	gs.mode = gs.Mode.VS_CPU
	gs.player_character = karlach
	gs.p2_character = esau
	gs.stage_path = gs.DEFAULT_STAGE
	gs.match_seed = 777
	var ps = load("res://modules/fighter3d/scenes/fight.tscn")
	if ps == null:
		push_error("secondary_capture: failed to load fight.tscn")
		get_tree().quit(3)
		return
	_fight = ps.instantiate()
	add_child(_fight)
	while _fight.fighters.size() < 2:
		await get_tree().process_frame
	_fight.set_physics_process(false)
	var p1: Fighter = _fight.fighters[0]
	var p2: Fighter = _fight.fighters[1]
	var ai1 := AIController.new(AIController.Difficulty.HARD, 31337)
	ai1.attach(p1)
	var ai2 := AIController.new(AIController.Difficulty.HARD, 2718)
	ai2.attach(p2)
	p1.controller = ai1
	p2.controller = ai2
	_fight.start_match()
	# Let the models build, then report the secondary-physics wiring and
	# find the bones to track (searching every skeleton of each model,
	# so split armatures are covered and logged).
	await get_tree().process_frame
	await get_tree().process_frame
	_report_model("karlach", p1.model)
	_report_model("esau", p2.model)
	for who in TRACK:
		var model: FighterModel = p1.model if who == "karlach" else p2.model
		for bone_name in TRACK[who]:
			_add_tracker(who, model, bone_name)
	# Esau's hair: track the deepest DEF-Hair bone found in any of her
	# skeletons (main or follower) - the split-armature case.
	_add_hair_tracker("esau", p2.model)
	var header := "frame"
	for t in _trackers:
		header += ",%s_x,%s_y,%s_z" % [t["label"], t["label"], t["label"]]
	_csv.append(header)
	_ready_to_run = true
	print("secondary_capture: running, trackers=", _trackers.size())

func _report_model(who: String, model: FighterModel) -> void:
	var sec = model.get("_secondary")
	var nat = model.get("_natural")
	var mods: Array[String] = []
	for child in model.skeleton.get_children():
		if child is SkeletonModifier3D:
			mods.append(child.name)
	print("secondary_capture: ", who, " secondary_ok=", sec != null and sec.ok,
		" soft_bones=", sec.soft_bones.size() if sec else -1,
		" follower_chains=", sec.follower_chains if sec else -1,
		" natural_springs=", nat.springs if nat else null,
		" modifiers=", mods)

func _find_bone(model: FighterModel, bone_name: String) -> Dictionary:
	for node in model.find_children("*", "Skeleton3D", true, false):
		var sk := node as Skeleton3D
		var idx := sk.find_bone(bone_name)
		if idx >= 0:
			return {"skel": sk, "bone": idx}
	return {}

func _add_tracker(who: String, model: FighterModel, bone_name: String) -> void:
	var found := _find_bone(model, bone_name)
	if found.is_empty():
		print("secondary_capture: TRACK MISS ", who, " ", bone_name)
		return
	_trackers.append({"label": who + ":" + bone_name, "skel": found["skel"], "bone": found["bone"]})
	print("secondary_capture: tracking ", who, " ", bone_name,
		" in skeleton '", (found["skel"] as Skeleton3D).name, "'")

func _add_hair_tracker(who: String, model: FighterModel) -> void:
	var best := {}
	var best_num := -1
	for node in model.find_children("*", "Skeleton3D", true, false):
		var sk := node as Skeleton3D
		for i in sk.get_bone_count():
			var n := sk.get_bone_name(i)
			if n.begins_with("DEF-Hair"):
				var num := -1
				var parts := n.split(".")
				if parts.size() > 1 and parts[-1].is_valid_int():
					num = int(parts[-1])
				if num > best_num:
					best_num = num
					best = {"skel": sk, "bone": i, "name": n}
	if best.is_empty():
		print("secondary_capture: no DEF-Hair bone found for ", who)
		return
	_trackers.append({"label": who + ":" + best["name"], "skel": best["skel"], "bone": best["bone"]})
	print("secondary_capture: tracking ", who, " hair ", best["name"],
		" in skeleton '", (best["skel"] as Skeleton3D).name, "'")

func _process(_delta: float) -> void:
	if not _ready_to_run or _fight == null:
		return
	for i in TICKS_PER_FRAME:
		_fight._physics_process(1.0 / 60.0)
		if _fight.phase == _fight.Phase.FIGHT:
			_fight_ticks += 1
	if _fight.phase != _fight.Phase.FIGHT and _fight_ticks < 120:
		return # still in intro
	# Sample AFTER the fight tick; bone global poses settle in the
	# skeleton update that follows, so read them next process frame -
	# one frame of lag, irrelevant for range/step statistics.
	var row := str(_frame)
	for t in _trackers:
		var sk: Skeleton3D = t["skel"]
		var wp: Vector3 = sk.global_transform * sk.get_bone_global_pose(t["bone"]).origin
		row += ",%.4f,%.4f,%.4f" % [wp.x, wp.y, wp.z]
	_csv.append(row)
	var img := get_viewport().get_texture().get_image()
	_frame += 1
	img.save_png("%s/frame_%05d.png" % [OUT_DIR, _frame])
	if _frame % 150 == 0:
		var p1: Fighter = _fight.fighters[0]
		var p2: Fighter = _fight.fighters[1]
		print("secondary_capture: frame=", _frame, " hp=", p1.health, "/", p2.health,
			" states=", p1.state, "/", p2.state)
	var done := _frame >= MAX_FRAMES
	if _fight.phase != _fight.Phase.FIGHT and _fight_ticks >= 120:
		done = true
	if done:
		var f := FileAccess.open(OUT_DIR + "/samples.csv", FileAccess.WRITE)
		for line in _csv:
			f.store_line(line)
		f.close()
		print("secondary_capture: DONE frames=", _frame, " fight_ticks=", _fight_ticks)
		get_tree().quit(0)
