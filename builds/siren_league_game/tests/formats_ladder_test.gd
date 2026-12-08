extends Node
## Formats + practice + ladder test (headless). Run:
##   godot --headless --path . res://tests/formats_ladder_test.tscn
##   1. TeamMatch small-sided formats: DUEL 1v1 / PAIRS 2v2 / TRIOS 3v3
##      slice the rotations to size, scale reps/target, and an AI-driven
##      match in each format runs to a final result.
##   2. The Route format is unchanged (8 reps, first to 5, full squads).
##   3. The battle scene boots in menu phase with the new menu wiring:
##      format buttons, PRACTICE and LADDER buttons present; the gate
##      opens the duel for practice; a ladder start enters a match.
##   4. Ladder bookkeeping: a recorded win climbs the rung and the
##      record persists to user://ladder.json.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _drive(tm: TeamMatch, ld: Node) -> Dictionary:
	# Same seeded press policy family as team_battle_test's AI drive:
	# resolve each rep with a deterministic mix of outcomes.
	var rng := RandomNumberGenerator.new()
	rng.seed = 4242
	var guard := 0
	while tm.phase != "finished" and guard < 200:
		guard += 1
		var pairing := tm.start_rep()
		if pairing.is_empty():
			break
		if tm.overtime:
			tm.report_jump_ball(tm.resolve_jump_ball())
		else:
			var roll := rng.randi_range(0, 3)
			tm.report_contact(["score", "broken", "slam", "dragdown"][roll],
				{"hit_force": 50, "crowd_value": 2})
	return tm.result()

func _ready() -> void:
	var ld = get_node("/root/LeagueData")
	var text := FileAccess.get_file_as_string("res://league/team_battle/match_001_lineups.json")
	var lineups: Dictionary = JSON.parse_string(text)
	var stats: Dictionary = ld.contact_stats()
	var team0: Dictionary = (lineups["teams"] as Array)[0]
	var team1: Dictionary = (lineups["teams"] as Array)[1]
	var full0: int = (team0["rotation"] as Array).size()
	var full1: int = (team1["rotation"] as Array).size()

	for fmt in ["duel", "pairs", "trios"]:
		var spec: Dictionary = TeamMatch.FORMATS[fmt]
		var tm := TeamMatch.new(lineups, stats, 777, fmt)
		check(fmt + ": rotation sliced to format size",
			(tm.teams[0]["rotation"] as Array).size() == int(spec["girls"])
			and (tm.teams[1]["rotation"] as Array).size() == int(spec["girls"]),
			"%d/%d" % [(tm.teams[0]["rotation"] as Array).size(), (tm.teams[1]["rotation"] as Array).size()])
		check(fmt + ": reps/target scaled", tm.max_reps == int(spec["reps"]) and tm.target_score == int(spec["target"]),
			"reps=%d target=%d" % [tm.max_reps, tm.target_score])
		var r := _drive(tm, ld)
		check(fmt + ": AI match reaches a final result", r["phase"] == "finished" or tm.phase == "finished",
			"scores=%s reps=%d" % [str(r["scores"]), int(r["reps_played"])])
		# The caller's lineup data must not be mutated by the slice.
		check(fmt + ": source lineups unmutated",
			(team0["rotation"] as Array).size() == full0
			and (team1["rotation"] as Array).size() == full1)

	var route := TeamMatch.new(lineups, stats, 777)
	check("route: defaults unchanged (8 reps / first to 5 / full squads)",
		route.max_reps == 8 and route.target_score == 5
		and (route.teams[0]["rotation"] as Array).size() == full0,
		"rotation=%d" % full0)

	# --- scene wiring -------------------------------------------------
	var ps = load("res://league/team_battle/team_battle.tscn")
	var scene = ps.instantiate()
	add_child(scene)
	await get_tree().process_frame
	await get_tree().process_frame
	var labels := PackedStringArray()
	for b in scene.find_children("*", "Button", true, false):
		labels.append((b as Button).text)
	check("menu has format buttons", labels.has("DUEL 1v1") and labels.has("PAIRS 2v2") and labels.has("TRIOS 3v3"),
		", ".join(labels))
	check("menu has PRACTICE buttons", labels.has("PRACTICE — Atlanta Alphas (Duel)"))
	check("menu has LADDER buttons", labels.has("LADDER — Atlanta Alphas"))
	check("ladder note shows the saved record", scene._ladder_text().contains("Ladder: rung"),
		scene._ladder_text())

	# Practice: a duel starts with no full-roster gate.
	scene._start_practice(0)
	await get_tree().process_frame
	check("practice starts a duel match", scene.tm != null and scene.tm.format_id == "duel"
		and scene.rep_phase != "menu", "phase=" + scene.rep_phase)
	scene.queue_free()

	# Ladder: fresh scene, wipe any saved record, start the ladder,
	# then simulate the final-panel bookkeeping for a win.
	var scene2 = ps.instantiate()
	add_child(scene2)
	await get_tree().process_frame
	scene2.ladder_record = {"rung": 1, "wins": 0, "losses": 0, "best_rung": 1}
	scene2._ladder_save()
	scene2._start_ladder(0)
	await get_tree().process_frame
	check("ladder starts a route match at rung 1", scene2.tm != null and scene2.ladder_active
		and scene2.ladder_rung == 1 and scene2.tm.format_id == "route",
		"phase=" + scene2.rep_phase)
	# Drive the ladder match to a finish with the AI policy, then run
	# the final panel's bookkeeping directly.
	var res := _drive(scene2.tm, ld)
	scene2._show_final()
	await get_tree().process_frame
	var saved: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("user://ladder.json"))
	check("ladder record persisted", not saved.is_empty()
		and int(saved.get("wins", 0)) + int(saved.get("losses", 0)) >= 1,
		str(saved))
	if int(res["winner"]) == 0:
		check("ladder win climbs the rung", int(saved.get("rung", 1)) == 2, str(saved))
	else:
		check("ladder loss holds the rung, records the loss",
			int(saved.get("rung", 1)) == 1 and int(saved.get("losses", 0)) == 1, str(saved))
	print("FORMATS LADDER TEST DONE failures=", failures)
	get_tree().quit(failures)
