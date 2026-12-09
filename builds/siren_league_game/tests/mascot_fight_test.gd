extends Node
## Headless test for the Mascot Fight mini-game
## (league/mascot_fight/, MASCOT_FIGHT_SYSTEM.md).
## Run: godot --headless --path . res://tests/mascot_fight_test.tscn
##
##   1. MascotBrawl pure logic: a seeded brawl ends (KO or decision)
##      with a winner, sane HP bookkeeping, and the out-of-range rule.
##   2. The registry parses and carries the two mascots with the
##      back-end "mascot" role at the equal 1000 HP class.
##   3. FULL LOOP in the wrapper scene (AI-vs-AI demo): start match →
##      force a trigger during a live rep → fight produces a winner →
##      rewards land (crowd pop, no score change) → match RESUMES and
##      plays to a final result.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0
var _scene: Node
var _frames := 0
var _triggered := false
var _saw_fight := false
var _saw_resume := false
var _scores_at_trigger: Array = []
var _crowd_before := 0
var _finished := false

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _ready() -> void:
	Engine.time_scale = 8.0
	# --- 1. Registry + brawl logic ---------------------------------------
	var specs: Array = _load_specs()
	check("registry carries two mascots", specs.size() == 2, str(specs.size()))
	if specs.size() == 2:
		check("both registered role=mascot",
			String(specs[0].get("role", "")) == "mascot"
			and String(specs[1].get("role", "")) == "mascot")
		check("equal 1000 HP class (Mascot Mashup principle)",
			int(specs[0].get("max_health", 0)) == 1000
			and int(specs[1].get("max_health", 0)) == 1000)
	var brawl := MascotBrawl.new(specs, 1234)
	var guard := 0
	var saw_costume_event := false
	while not brawl.over and guard < 60 * 60:
		guard += 1
		for ev in brawl.tick(1.0 / 60.0, 1.0): # planted in range: pure exchange
			if String((ev as Dictionary).get("type", "")).begins_with("piece_"):
				saw_costume_event = true
	check("brawl emits costume-damage events", saw_costume_event)
	var br := brawl.result()
	check("brawl result carries both costume states",
		(br.get("costumes", []) as Array).size() == 2)
	check("seeded brawl ends", brawl.over, "by=" + String(br["win_by"]))
	check("brawl has a winner", int(br["winner"]) >= 0, String(br["winner_id"]))
	check("winner decided inside the cap", float(br["elapsed"]) <= MascotBrawl.TIME_CAP + 0.1,
		str(br["elapsed"]))
	if String(br["win_by"]) == "ko":
		check("KO leaves the loser at 0 HP", int(br["hp"][1 - int(br["winner"])]) == 0,
			str(br["hp"]))
	check("HP bookkeeping sane", int(br["hp"][0]) >= 0 and int(br["hp"][1]) >= 0
		and int(br["hp"][int(br["winner"])]) > 0, str(br["hp"]))
	var out_of_range := MascotBrawl.new(specs, 99)
	for k in 120:
		out_of_range.tick(1.0 / 60.0, 9.0) # never in range: nobody swings
	check("out of range nobody takes damage",
		int(out_of_range.result()["hp"][0]) == 1000
		and int(out_of_range.result()["hp"][1]) == 1000)

	# --- 2. Wrapper scene loads ------------------------------------------
	var ps = load("res://league/mascot_fight/mascot_fight.tscn")
	check("mascot_fight.tscn loads", ps != null)
	if ps == null:
		_finish()
		return
	_scene = ps.instantiate()
	add_child(_scene)
	_scene.start_demo(42)
	check("demo match started", _scene.tm != null and _scene.tm.phase == "live")

func _load_specs() -> Array:
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(
		"res://modules/fighter3d/data/mascot_roster.json"))
	if parsed is Dictionary:
		return parsed.get("mascots", [])
	return []

func _process(_delta: float) -> void:
	if _scene == null or _finished:
		return
	_frames += 1
	# Fire team 0's trigger the moment a rep is live and running.
	if not _triggered and _scene.rep_phase == "run" and _scene.tm != null \
			and _scene.tm.phase == "live":
		_scores_at_trigger = _scene.tm.scores.duplicate()
		_crowd_before = int(_scene.tm.crowd[0]) + int(_scene.tm.crowd[1])
		_triggered = _scene.trigger_mascot_fight(0)
		check("trigger fires during a live rep", _triggered)
		check("trigger consumed the charge", int(_scene.mascot_charges[0]) == 0)
		check("second trigger refused while one is spent/fighting",
			not _scene.trigger_mascot_fight(0))
	if _triggered and _scene.mascot_phase != "":
		_saw_fight = true
	if _saw_fight and _scene.mascot_phase == "" and not _saw_resume:
		_saw_resume = true
		var res: Dictionary = _scene.last_mascot_result
		check("fight produced a result", not res.is_empty(), str(res.get("winner_id", "")))
		check("fight had a winner", int(res.get("winner", -1)) >= 0,
			String(res.get("win_by", "")))
		check("a mascot fight was played", _scene.mascot_fights_played == 1)
		# Scene playback of costume events: the brawl's staged costume
		# events must move the actual costume pieces on the field.
		var pieces0: Dictionary = _scene._mascots[0].get("pieces", {})
		check("pumpkin body carries its costume piece map",
			pieces0.has("pumpkin") and pieces0.has("coat") and pieces0.has("gloves"),
			str(pieces0.keys()))
		if pieces0.has("pumpkin") and pieces0.has("coat"):
			var pk = pieces0["pumpkin"][0]
			_scene._play_fight_event({"type": "piece_off", "target": 0,
				"piece": "pumpkin", "name": "the pumpkin head"})
			check("piece_off drops the piece on the field",
				pk.get_parent() == _scene and _scene._dropped_pieces.has(pk))
			var coat = pieces0["coat"][0]
			var rot_before: float = coat.rotation.x
			_scene._play_fight_event({"type": "piece_hanging", "target": 0,
				"piece": "coat", "name": "the horseman coat"})
			check("piece_hanging droops the piece", coat.rotation.x > rot_before)
		var crowd_after: int = int(_scene.tm.crowd[0]) + int(_scene.tm.crowd[1])
		check("winner earned crowd pop (+3 total)",
			crowd_after - _crowd_before >= 3,
			"%d -> %d" % [_crowd_before, crowd_after])
		check("mascot fight never touches the score",
			_scene.tm.scores == _scores_at_trigger,
			str(_scene.tm.scores))
		check("match still live after resume", _scene.tm.phase == "live")
	if _scene != null and _scene.is_finished():
		check("match resumed and completed", _saw_resume)
		var r: Dictionary = _scene.tm.result()
		print("MASCOT LOOP FINAL: ", JSON.stringify(r))
		print("MASCOT RESULT: ", JSON.stringify(_scene.last_mascot_result))
		_finish()
	if _frames > 60000:
		check("loop completed before timeout", false, "frames=" + str(_frames))
		_finish()

func _finish() -> void:
	if _finished:
		return
	_finished = true
	print("MASCOT FIGHT TEST DONE failures=", failures)
	get_tree().quit(failures)
