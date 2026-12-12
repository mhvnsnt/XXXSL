extends SceneTree
## Headless check for BjjMode (staging). Run:
##   godot --headless --path . --script res://check_bjj_mode.gd
## Exit 0 = all checks passed. Reads the REAL grapple_graph.json from the
## landing clone (read-only) so counts here are the game's counts.

const BjjModeScript = preload("res://bjj_mode.gd")

class FakeMedic:
	var exerted: Array = []
	func register_girl(_id: String, _stamina: int) -> void:
		pass
	func exert(fid: String, action: String) -> void:
		exerted.append([fid, action])


var _checks := 0
var _failures: Array = []


func _check(cond: bool, label: String) -> void:
	_checks += 1
	if cond:
		print("  PASS  ", label)
	else:
		_failures.append(label)
		print("  FAIL  ", label)


func _approx(a: float, b: float, eps: float = 0.001) -> bool:
	return absf(a - b) <= eps


func _fighter(fid: String, grapple: int, mass: int, agility: int = 60,
		speed: int = 60, stamina: int = 80) -> Dictionary:
	return {"id": fid, "name": fid, "stats": {"Mass": mass, "Power": 60,
			"Speed": speed, "Agility": agility, "Grapple": grapple,
			"Stamina": stamina}}


func _new_mode(seed_value: int = 42) -> Variant:
	var mode: Variant = BjjModeScript.new()
	var here := ProjectSettings.globalize_path("res://")
	var graph_path := here.path_join(
			"../../landing-clone/builds/siren_league_game/league/grapple_graph.json").simplify_path()
	var ok: Variant = mode.load_from_files("res://bjj_mode.json", graph_path, seed_value)
	_check(ok, "config + grapple_graph.json load")
	return mode


func _init() -> void:
	print("== BJJ mode check ==")
	_test_graph_and_clips()
	_test_seeded_walk()
	_test_scoring_variants()
	_test_submission_escape_and_tap()
	_test_clock_advantages_penalties()
	_test_legality_and_rejection()
	_test_stamina_limb_camera_hooks()
	print("checks run: %d, failures: %d" % [_checks, _failures.size()])
	if _failures.is_empty():
		print("ALL CHECKS PASSED (%d)" % _checks)
		quit(0)
	else:
		print("FAILURES: ", _failures)
		quit(1)


func _test_graph_and_clips() -> void:
	print("-- graph + GrappleMap clip lookup --")
	var mode: Variant = _new_mode()
	_check(mode.positions().size() == 14, "14 positions (got %d)" % mode.positions().size())
	_check(mode.transitions().size() == 70, "70 transitions (got %d)" % mode.transitions().size())
	var subs := 0
	var pose_backed := 0
	var clip_owed := 0
	for t in mode.transitions():
		if String(t.get("type", "")) == "submission":
			subs += 1
		var clip: Variant = mode.clip_lookup_for(t)
		if bool(clip.get("pose_backed", false)):
			pose_backed += 1
		if bool(clip.get("clip_owed", false)):
			clip_owed += 1
	_check(subs == 21, "21 submissions (got %d)" % subs)
	_check(pose_backed == 49, "49/70 transitions GrappleMap pose-backed (got %d)" % pose_backed)
	_check(clip_owed == 21, "21 transitions clip_owed, no example (got %d)" % clip_owed)
	var armbar: Variant = mode.clip_lookup_for({"from": "mount", "to": "submission", "name": "Armbar"})
	_check(bool(armbar["pose_backed"]) and not bool(armbar["clip_owed"]),
			"mount Armbar pose-backed from GrappleMap")
	_check(bool(armbar["godot_clip_owed"]),
			"godot_clip_owed stays true until a retargeted clip lands (honest)")
	var americana: Variant = mode.clip_lookup_for(
			{"from": "mount", "to": "submission", "name": "Americana"})
	_check(bool(americana["clip_owed"]), "mount Americana clip_owed (0 GrappleMap hits)")


func _test_seeded_walk() -> void:
	print("-- deterministic seeded walk: standing->takedown->guard->pass->side->mount->armbar tap --")
	var mode: Variant = _new_mode(42)
	mode.start_match(_fighter("a", 95, 70), _fighter("b", 40, 45),
			{"belt": "black"})
	_check(mode.position_id == "standing", "walk starts standing")
	_check(_approx(mode.clock_seconds, 600.0), "black belt clock 600 s")
	var r1: Variant = mode.attempt_transition("Double-leg takedown")
	_check(bool(r1.get("success", false)) and mode.position_id == "guard_top",
			"takedown lands in guard_top (p=%.3f roll=%.3f)" % [r1.get("probability", -1), r1.get("roll", -1)])
	_check(mode.top_id == "a" and mode.bottom_id == "b", "a on top, b in guard bottom")
	mode.tick(3.0)
	_check(int(mode.fighter("a")["points"]) == 2, "takedown 2 pts after 3 s stabilization")
	var r2: Variant = mode.attempt_transition("Torreando pass")
	_check(bool(r2.get("success", false)) and mode.position_id == "side_control",
			"guard pass lands side_control (p=%.3f roll=%.3f)" % [r2.get("probability", -1), r2.get("roll", -1)])
	mode.tick(3.0)
	_check(int(mode.fighter("a")["points"]) == 5, "guard pass +3 = 5 pts")
	var r3: Variant = mode.attempt_transition("Mount transition")
	_check(bool(r3.get("success", false)) and mode.position_id == "mount",
			"mount transition lands mount (p=%.3f roll=%.3f)" % [r3.get("probability", -1), r3.get("roll", -1)])
	mode.tick(3.0)
	_check(int(mode.fighter("a")["points"]) == 9, "mount +4 = 9 pts")
	var r4: Variant = mode.attempt_transition("Armbar")
	_check(bool(r4.get("success", false)) and bool(r4.get("submission_locked", false)),
			"armbar locks, escape window opens (p=%.3f roll=%.3f)" % [r4.get("probability", -1), r4.get("roll", -1)])
	_check(mode.phase == BjjModeScript.Phase.SUBMISSION_LOCKED, "phase submission_locked")
	mode.tick(3.1) # window expires -> tap/stoppage
	_check(mode.phase == BjjModeScript.Phase.FINISHED, "window expiry finishes match")
	_check(String(mode.result.get("winner", "")) == "a"
			and String(mode.result.get("method", "")) == "submission"
			and String(mode.result.get("detail", "")) == "Armbar",
			"a wins by armbar submission")
	_check(int(mode.result["score"]["a"]["points"]) == 9
			and int(mode.result["score"]["b"]["points"]) == 0,
			"final score 9-0 asserted")


func _test_scoring_variants() -> void:
	print("-- sweep / knee-on-belly / back control / pending-lost advantage --")
	var mode: Variant = _new_mode()
	mode.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70), {"belt": "white"})
	_check(_approx(mode.clock_seconds, 300.0), "white belt clock 300 s")
	mode.attempt_transition("Double-leg takedown", 0.0)
	mode.tick(3.0)
	# b sweeps from guard bottom: actor is defender, roles flip, sweep = 2.
	var sweep: Variant = mode.attempt_transition("Scissor sweep (defender)", 0.0)
	_check(bool(sweep.get("success", false)) and String(sweep.get("actor", "")) == "b",
			"sweep actor is bottom fighter b")
	_check(mode.top_id == "b" and mode.bottom_id == "a", "sweep flips top/bottom")
	mode.tick(3.0)
	_check(int(mode.fighter("b")["points"]) == 2, "sweep 2 pts for b")
	# b passes a's guard to side, knee ride, chair sit to back.
	mode.attempt_transition("Torreando pass", 0.0)
	mode.tick(3.0)
	_check(int(mode.fighter("b")["points"]) == 5, "b pass +3 = 5")
	mode.attempt_transition("Knee ride", 0.0)
	mode.tick(3.0)
	_check(mode.position_id == "knee_on_belly"
			and int(mode.fighter("b")["points"]) == 7, "knee-on-belly +2 = 7")
	mode.attempt_transition("Chair sit to back", 0.0)
	mode.tick(3.0)
	_check(mode.position_id == "back_control"
			and int(mode.fighter("b")["points"]) == 11, "back control +4 = 11")
	# Pending points lost to an advantage when position changes early.
	var mode2: Variant = _new_mode()
	mode2.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70), {})
	mode2.attempt_transition("Double-leg takedown", 0.0)
	mode2.tick(1.0) # not stabilized yet
	mode2.attempt_transition("Torreando pass", 0.0)
	_check(int(mode2.fighter("a")["points"]) == 0
			and int(mode2.fighter("a")["advantages"]) == 1,
			"unstabilized takedown -> advantage, no points")
	mode2.tick(3.0)
	_check(int(mode2.fighter("a")["points"]) == 3, "stabilized pass then scores 3")


func _test_submission_escape_and_tap() -> void:
	print("-- submission escape window / tap beats score --")
	var mode: Variant = _new_mode()
	mode.start_match(_fighter("a", 90, 70, 60), _fighter("b", 50, 60, 95), {})
	mode.attempt_transition("Double-leg takedown", 0.0)
	mode.tick(3.0)
	mode.attempt_transition("Torreando pass", 0.0)
	mode.tick(3.0)
	mode.attempt_transition("Mount transition", 0.0)
	mode.tick(3.0)
	mode.attempt_transition("Armbar", 0.0)
	var esc: Variant = mode.attempt_submission_escape(0.0)
	_check(bool(esc.get("escaped", false)) and mode.position_id == "scramble",
			"defender escapes armbar inside window -> scramble")
	_check(mode.phase == BjjModeScript.Phase.LIVE, "match live again after escape")
	# Tap ends it immediately even when the tapper leads on points.
	var mode2: Variant = _new_mode()
	mode2.start_match(_fighter("a", 90, 70), _fighter("b", 50, 60), {})
	mode2.attempt_transition("Double-leg takedown", 0.0)
	mode2.tick(3.0)
	mode2.tap("a")
	_check(String(mode2.result.get("winner", "")) == "b"
			and String(mode2.result.get("method", "")) == "submission",
			"tap beats a 2-0 lead")


func _test_clock_advantages_penalties() -> void:
	print("-- clock / tiebreaks / penalties --")
	var mode: Variant = _new_mode()
	mode.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70),
			{"duration_seconds": 10.0})
	mode.attempt_transition("Double-leg takedown", 0.0)
	mode.tick(10.0)
	_check(String(mode.result.get("winner", "")) == "a"
			and String(mode.result.get("method", "")) == "points",
			"clock expiry: a wins on points")
	# Tied points -> advantages decide (near pass advantage for a).
	var mode2: Variant = _new_mode()
	mode2.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70),
			{"duration_seconds": 5.0})
	mode2.attempt_transition("Tie up", 0.0)
	mode2.attempt_transition("Body-lock takedown", 0.99) # stuffed, near? p~0.68, no
	mode2.tick(5.0)
	_check(String(mode2.result.get("method", "")) == "referee_decision",
			"0-0 no advantages -> referee decision, not faked")
	var mode3: Variant = _new_mode()
	mode3.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70),
			{"duration_seconds": 30.0})
	for i in 4:
		mode3.add_penalty("b", "stalling")
	_check(String(mode3.result.get("winner", "")) == "a"
			and String(mode3.result.get("method", "")) == "disqualification",
			"4th penalty = DQ")


func _test_legality_and_rejection() -> void:
	print("-- BJJ legality / rejection --")
	var mode: Variant = _new_mode()
	mode.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70),
			{"belt": "white", "gi": true})
	mode.attempt_transition("Tie up", 0.0)
	var slam: Variant = mode.attempt_transition("Lift Slam", 0.0)
	_check(not bool(slam.get("ok", true)), "slam illegal in BJJ, rejected")
	var names: Array = []
	for t in mode.legal_transitions():
		names.append(String(t["name"]))
	_check(not names.has("Lift Slam") and not names.has("Suplex"),
			"legal list from clinch excludes slams")
	var bad: Variant = mode.attempt_transition("Armbar", 0.0)
	_check(not bool(bad.get("ok", true)), "armbar from clinch rejected (not in graph there)")
	# Heel hook: illegal white-belt gi, legal black-belt gi.
	var mode2: Variant = _new_mode()
	mode2.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70),
			{"belt": "white", "gi": true})
	mode2.attempt_transition("Leg entry", 0.0)
	_check(not bool(mode2.attempt_transition("Heel hook", 0.0).get("ok", true)),
			"heel hook illegal at white belt gi")
	var mode3: Variant = _new_mode()
	mode3.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70),
			{"belt": "black", "gi": true})
	mode3.attempt_transition("Leg entry", 0.0)
	_check(bool(mode3.attempt_transition("Heel hook", 0.0).get("ok", false)),
			"heel hook legal at black belt gi")


func _test_stamina_limb_camera_hooks() -> void:
	print("-- stamina / limb torque / camera / hooks / contest rule --")
	var mode: Variant = _new_mode()
	mode.start_match(_fighter("a", 80, 70, 60, 60, 80),
			_fighter("b", 60, 50, 60, 60, 80), {})
	# Contest rule: double-leg p = 0.55 + 0.008*(Grapple80-Mass50) = 0.79
	# (equal stamina, fresh limbs).
	var t: Variant = mode.find_transition("Double-leg takedown")
	_check(_approx(mode.contest_probability(t), 0.79),
			"Grapple-vs-Mass p = 0.79 (got %.3f)" % mode.contest_probability(t))
	var pool_before := float(mode.fighter("a")["pool"])
	mode.attempt_transition("Double-leg takedown", 0.0)
	var pool_after := float(mode.fighter("a")["pool"])
	_check(_approx(pool_before - pool_after, 800.0 * 0.06),
			"takedown drains actor 6%% of pool (%.1f)" % (pool_before - pool_after))
	# Camera presets follow position groups.
	_check(String(mode.camera_preset()["name"]) == "guard",
			"guard_top -> guard camera preset")
	mode.attempt_transition("Torreando pass", 0.0)
	_check(String(mode.camera_preset()["name"]) == "side",
			"side_control -> side camera preset")
	mode.attempt_transition("Mount transition", 0.0)
	_check(String(mode.camera_preset()["name"]) == "mount",
			"mount -> mount camera preset")
	mode.attempt_transition("Gift-wrap back take", 0.0)
	_check(String(mode.camera_preset()["name"]) == "back",
			"back_control -> back camera preset")
	# Limb torque: locked RNC fills spine_neck damage, state worsens.
	var mode2: Variant = _new_mode()
	var impulses: Array = []
	mode2.register_hook("transition_impulse",
			func(payload: Dictionary) -> void: impulses.append(payload))
	mode2.start_match(_fighter("a", 90, 70), _fighter("b", 50, 60), {})
	mode2.attempt_transition("Snap down", 0.0)
	mode2.attempt_transition("Seatbelt + hooks", 0.0)
	mode2.tick(3.0)
	mode2.attempt_transition("Rear naked choke", 0.0)
	_check(String(mode2.camera_preset()["name"]) == "submission",
			"locked choke -> submission camera preset")
	mode2.tick(2.0) # 2 s torque at 14/s = 28 damage -> hurt (>=25)
	var neck: Dictionary = mode2.fighter("b")["limbs"]["spine_neck"]
	_check(_approx(float(neck["damage"]), 28.0)
			and String(neck["state"]) == "hurt",
			"choke torque: spine_neck 28 damage, state hurt")
	_check(impulses.size() == 3 and bool(impulses[0].get("hook_only", false)),
			"physics impulse hook fired per transition, marked hook_only")
	# Measured contact impulse enters limb damage (no dice injuries).
	mode2.apply_contact_impulse("b", "knee_r", 60.0)
	var knee: Dictionary = mode2.fighter("b")["limbs"]["knee_r"]
	_check(String(knee["state"]) == "torn", "60 contact damage -> knee torn")
	# Guard alias: bottom submissions are live while position is guard_top
	# (guard_top/guard_bottom are one physical guard, two perspectives).
	var mode4: Variant = _new_mode()
	var medic := FakeMedic.new()
	mode4.set_medic(medic)
	mode4.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70), {})
	mode4.attempt_transition("Double-leg takedown", 0.0)
	var guard_names: Array = []
	for gt in mode4.legal_transitions():
		guard_names.append(String(gt["name"]))
	_check(guard_names.has("Triangle choke") and guard_names.has("Torreando pass"),
			"guard: bottom triangle + top pass both legal")
	_check(medic.exerted.size() == 2,
			"LeagueMedic mirror exert() called for both fighters")
	# Every position maps to a camera preset.
	var mode3: Variant = _new_mode()
	mode3.start_match(_fighter("a", 80, 70), _fighter("b", 80, 70), {})
	var all_presets := true
	for p in mode3.positions():
		mode3.position_id = String(p["id"])
		if String(mode3.camera_preset().get("name", "")) == "":
			all_presets = false
	_check(all_presets, "all 14 positions have a camera preset")
