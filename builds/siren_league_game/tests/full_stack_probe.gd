extends Node
## FULL-STACK NUMERIC PROBE — headless companion to full_stack_capture.gd.
## Runs the same Laura (locker re-tune + saved look) vs Esau bout with NO
## rendering (dummy driver), driving the fight manager's tick from
## _process exactly like the video capture (2 ticks per frame), and
## samples every frame: sole heights (overall + while down), pelvis
## height while down, Esau tail-chain segment-length deviation + end-bone
## travel. Writes ~/workspace/fullstack_qa/bout_probe.json.
## Run: godot --headless --path . res://tests/full_stack_probe.tscn

const SLUG := "laura_matsuda"
const CHAIN_GIRL := "esau"
const CHAIN_ROOT := "DEF_Tail.001"
const QA_PATH := "/home/hatch/workspace/fullstack_qa/bout_probe.json"
const DOWN_STATES := [14, 15, 16, 18]
const TICKS_PER_FRAME := 2
const MAX_FRAMES := 1800 # 60 s of fight at 30 fps — a full bout, capped

var _fight = null
var _p1: Fighter
var _p2: Fighter
var _frame := 0
var _fight_ticks := 0
var _ready_to_run := false
var _failures: Array = []
var _qa := {}
var _pelvis_idx := {}
var _chain_idx: Array = []
var _chain_ref: Array = []
var _chain_end_path := 0.0
var _chain_end_last := Vector3.INF
var _prior: Dictionary = {}
var _ld: Node

func _check(cond: bool, what: String) -> void:
	if cond:
		print("probe PASS: ", what)
	else:
		_failures.append(what)
		print("probe FAIL: ", what)

func _find_pelvis(f: Fighter) -> int:
	if f.model == null or f.model.skeleton == null:
		return -1
	var profile := RetargetBridge.load_profile(String(f.data.id))
	var bones: Dictionary = profile.get("bones", {})
	for bone_name in bones:
		var e: Variant = bones[bone_name]
		if typeof(e) == TYPE_DICTIONARY and e.get("role", "") == "pelvis":
			var idx := f.model.skeleton.find_bone(bone_name)
			if idx < 0 and String(bone_name).contains(":"):
				idx = f.model.skeleton.find_bone(String(bone_name).replace(":", "_"))
			return idx
	return -1

func _resolve_chain(sk: Skeleton3D) -> Array:
	var profile := RetargetBridge.load_profile(CHAIN_GIRL)
	var bones: Dictionary = profile.get("bones", {})
	var chain: Array = []
	var idx := sk.find_bone(CHAIN_ROOT)
	while idx >= 0 and chain.size() < 4:
		chain.append(idx)
		var next := -1
		for child in sk.get_bone_children(idx):
			var cname := sk.get_bone_name(child)
			var e: Variant = bones.get(cname, {})
			if typeof(e) == TYPE_DICTIONARY and e.get("class", "") in ["tail", "hair", "cloth"]:
				next = child
				break
		idx = next
	return chain

func _sample(f: Fighter) -> void:
	if f.model == null or f.model.skeleton == null:
		return
	var key := String(f.data.id)
	var q: Dictionary = _qa[key]
	var sk := f.model.skeleton
	sk.force_update_all_bone_transforms()
	var scale_y := sk.global_transform.basis.y.length()
	var body: Node3D = f.model.get("_body")
	var lift := body.position.y if body else 0.0
	var contacts: Dictionary = f.model.get("_contacts")
	var lowest := 999.0
	for bone: int in contacts:
		var v := sk.get_bone_global_pose(bone).origin.y - float(contacts[bone])
		lowest = minf(lowest, v * scale_y + lift)
	var pidx: int = _pelvis_idx.get(key, -1)
	var pelvis_y := 999.0
	if pidx >= 0:
		pelvis_y = (sk.global_transform * sk.get_bone_global_pose(pidx).origin).y
	q["states"][int(f.state)] = true
	if lowest < 900.0:
		q["min_sole"] = minf(float(q["min_sole"]), lowest)
	if int(f.state) in DOWN_STATES:
		q["down_frames"] = int(q["down_frames"]) + 1
		if lowest < 900.0:
			q["min_sole_down"] = minf(float(q["min_sole_down"]), lowest)
		if pelvis_y < 900.0:
			q["pelvis_min_down"] = minf(float(q["pelvis_min_down"]), pelvis_y)
	if key == CHAIN_GIRL and _chain_idx.size() == 4:
		var pts: Array = []
		for i in _chain_idx:
			pts.append((sk.global_transform * sk.get_bone_global_pose(i).origin))
		if _chain_ref.is_empty():
			for i in 3:
				_chain_ref.append(pts[i].distance_to(pts[i + 1]))
			_qa["chain_ref_lengths"] = _chain_ref.duplicate()
			_qa["chain_max_dev_pct"] = 0.0
		else:
			for i in 3:
				var d: float = pts[i].distance_to(pts[i + 1])
				var ref := float(_chain_ref[i])
				if ref > 0.0001:
					var dev := absf(d - ref) / ref * 100.0
					_qa["chain_max_dev_pct"] = maxf(float(_qa["chain_max_dev_pct"]), dev)
		if _chain_end_last != Vector3.INF:
			_chain_end_path += _chain_end_last.distance_to(pts[3])
		_chain_end_last = pts[3]
		_qa["chain_end_path_m"] = _chain_end_path

func _ready() -> void:
	DirAccess.make_dir_recursive_absolute("/home/hatch/workspace/fullstack_qa")
	_ld = get_node("/root/LeagueData")
	get_node("/root/Settings").fight_intros = false
	_prior = (_ld.locker_profiles.get(SLUG, {}) as Dictionary).duplicate(true)
	var look := {"L.Top": false, "L.Pants": false, "L.Socks": false,
		"L.Bracelet": true, "LA..Shoes": true, "gear.helmet": true}
	_ld.locker_profiles[SLUG] = {"stat_overrides": {"Mass": 100, "Power": 85},
		"current": look, "outfits": []}
	var gs = get_node("/root/GameState")
	var laura: CharacterData = null
	var esau: CharacterData = null
	for c in gs.roster:
		if c.id == &"laura":
			laura = c
		elif c.id == &"esau":
			esau = c
	if laura == null or esau == null:
		push_error("probe: laura or esau missing from roster")
		get_tree().quit(2)
		return
	gs.mode = gs.Mode.VS_CPU
	gs.player_character = laura
	gs.p2_character = esau
	gs.stage_path = gs.DEFAULT_STAGE
	gs.match_seed = 12345
	_fight = load("res://modules/fighter3d/scenes/fight.tscn").instantiate()
	add_child(_fight)
	while _fight.fighters.size() < 2:
		await get_tree().process_frame
	_fight.set_physics_process(false)
	_p1 = _fight.fighters[0]
	_p2 = _fight.fighters[1]
	var ai1 := AIController.new(AIController.Difficulty.HARD, 4242)
	ai1.attach(_p1)
	var ai2 := AIController.new(AIController.Difficulty.HARD, 9001)
	ai2.attach(_p2)
	_p1.controller = ai1
	_p2.controller = ai2
	for f in [_p1, _p2]:
		var key := String(f.data.id)
		_qa[key] = {"min_sole": 999.0, "min_sole_down": 999.0,
			"pelvis_min_down": 999.0, "states": {}, "down_frames": 0}
		_pelvis_idx[key] = _find_pelvis(f)
	_chain_idx = _resolve_chain(_p2.model.skeleton)
	_check(_p1.data.max_health == 1100 and _p1.health == 1100,
		"laura enters at locker HP 1100 (got %d)" % _p1.health)
	_check(_chain_idx.size() == 4, "esau tail chain resolved (%d)" % _chain_idx.size())
	_fight.start_match()
	_ready_to_run = true
	print("probe: running")

func _process(_delta: float) -> void:
	if not _ready_to_run or _fight == null:
		return
	for i in TICKS_PER_FRAME:
		_fight._physics_process(1.0 / 60.0)
		if _fight.phase == _fight.Phase.FIGHT:
			_fight_ticks += 1
	if _fight.phase != _fight.Phase.FIGHT and _fight_ticks < 120:
		return
	_sample(_p1)
	_sample(_p2)
	_frame += 1
	var done := _frame >= MAX_FRAMES
	if _fight.phase != _fight.Phase.FIGHT and _fight_ticks >= 120:
		done = true
	if done:
		_qa["frames"] = _frame
		_qa["fight_ticks"] = _fight_ticks
		_qa["laura_hp_end"] = _p1.health
		_qa["esau_hp_end"] = _p2.health
		_qa["failures"] = _failures.duplicate()
		var f := FileAccess.open(QA_PATH, FileAccess.WRITE)
		f.store_string(JSON.stringify(_qa, "\t"))
		f.close()
		print("probe QA: ", JSON.stringify(_qa))
		if _prior.is_empty():
			_ld.locker_profiles.erase(SLUG)
		else:
			_ld.locker_profiles[SLUG] = _prior
		get_tree().quit(0 if _failures.is_empty() else 1)
