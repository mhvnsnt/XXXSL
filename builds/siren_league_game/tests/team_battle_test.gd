extends Node
## Headless test for Team Route Battle (league/team_battle/).
## Run: godot --headless --path . res://tests/team_battle_test.tscn
##   1. LeagueContest checks — the same 9 cases the FiveM headless test
##      (builds/fivem_league_v1/tests/test_contact_contest.lua) runs
##      against the Lua original, margins included.
##   2. A full AI-vs-AI TeamMatch driven to a final result with a
##      seeded press policy (the demo mode's brain, minus the field).
##   3. The scene loads + instantiates.
## Prints PASS/FAIL lines and exits with the failure count.

var failures := 0

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _stats(ld: Node, girl_name: String) -> Dictionary:
	return ld.girl_stats(girl_name)

func _ready() -> void:
	var ld = get_node("/root/LeagueData")

	# --- 1. Contest math: the Lua test's 9 cases -------------------------
	# phys for "perfect": dist in the pocket (<=1.5), closing 5.0 (speed
	# bonus +3). "early reach": dist 2.8 (bonus 0), closing 2.3 (bonus -1).
	var perfect := {"dist": 1.2, "closing": 5.0, "angle": 10.0}
	var reach := {"dist": 2.8, "closing": 2.3, "angle": 10.0}
	var cases := [
		# [defender, runner, phys, outcome, tackle_margin, slam_margin]
		["Brenda \"Brick\" Mason", "Summer Brooks", perfect, "slam", 60, 77],
		["Summer Brooks", "Karlach", perfect, "broken", -29, null],
		["Karlach", "Karlach", perfect, "slam", 20, 15],
		["Karlach", "Karlach", reach, "dragdown", 4, -1],
		["Rosa Delgado", "Rosa Delgado", perfect, "slam", 13, 16],
		["Rosa Delgado", "Rosa Delgado", reach, "broken", -3, null],
		["Menat", "Menat", perfect, "slam", 3, 23],
		["Brenda \"Brick\" Mason", "Karlach", perfect, "slam", 26, 21],
	]
	for c in cases:
		var res := LeagueContest.resolve(_stats(ld, c[0]), _stats(ld, c[1]), c[2])
		var outcome: String = res[0]
		var detail: Dictionary = res[1]
		var label := "%s def vs %s" % [c[0], c[1]]
		check(label + " outcome", outcome == c[3], outcome)
		check(label + " tackle margin",
			int(detail.get("tackle_margin", -9999)) == c[4],
			str(detail.get("tackle_margin")))
		if c[5] != null:
			check(label + " slam margin",
				int(detail.get("slam_margin", -9999)) == c[5],
				str(detail.get("slam_margin")))
	# Case 9: she is already past the defender -> whiff, no hit force.
	var whiff := LeagueContest.resolve(_stats(ld, "Brenda \"Brick\" Mason"),
		_stats(ld, "Summer Brooks"), {"dist": 1.0, "closing": 6.0, "angle": 150.0})
	check("past-her press whiffs", whiff[0] == "whiff", whiff[0])
	check("whiff has no hit force", not (whiff[1] as Dictionary).has("hit_force"))

	# --- 2. Full AI-vs-AI team match -------------------------------------
	var lineups: Variant = JSON.parse_string(
		FileAccess.get_file_as_string("res://league/team_battle/match_001_lineups.json"))
	check("lineups parse", lineups is Dictionary)
	var tm := TeamMatch.new(lineups, ld.stats, 42)
	var rng := RandomNumberGenerator.new()
	rng.seed = 4242
	var atk_sequence: Array = []
	var guard := 0
	while tm.phase != "finished" and guard < 40:
		guard += 1
		var pairing := tm.start_rep()
		if pairing["overtime"]:
			tm.report_jump_ball(tm.resolve_jump_ball())
			continue
		atk_sequence.append(pairing["attacker_team"])
		if pairing["rep"] == 1:
			check("rep 1 headline pairing",
				String(pairing["attacker"].get("name")) == "Rosa Delgado"
				and String(pairing["defender"].get("name")) == "Karlach",
				"%s vs %s" % [pairing["attacker"].get("name"),
					pairing["defender"].get("name")])
		# AI press policy: most reps end in a judged press; one in ten
		# the runner goes in untouched.
		if rng.randf() < 0.1:
			tm.report_contact("score")
			continue
		var def_stats := tm.girl_stats(String(pairing["defender"].get("name")))
		var atk_stats := tm.girl_stats(String(pairing["attacker"].get("name")))
		var outcome := "whiff"
		var detail: Dictionary = {}
		var tries := 0
		while outcome == "whiff" and tries < 3:
			tries += 1
			var phys := {
				"dist": rng.randf_range(1.1, 2.9),
				"closing": rng.randf_range(1.5, 7.5),
				"angle": rng.randf_range(0.0, 70.0),
			}
			var res := LeagueContest.resolve(def_stats, atk_stats, phys)
			outcome = res[0]
			detail = res[1]
		if outcome == "whiff":
			outcome = "score" # three whiffs: she was never touched
		tm.report_contact(outcome, detail)
	check("match finished", tm.phase == "finished")
	# Attack sequence must be a prefix of the swap-every-2 cadence — a
	# first-to-5 finish legitimately ends the match before rep 8.
	var cadence := [0, 0, 1, 1, 0, 0, 1, 1]
	check("attack rotation swaps every 2 reps",
		atk_sequence == cadence.slice(0, atk_sequence.size()), str(atk_sequence))
	var r := tm.result()
	check("match length inside the first-to-5 window",
		r["reps_played"] >= 5 and r["reps_played"] <= 8, str(r["reps_played"]))
	var total: int = r["scores"][0] + r["scores"][1]
	if r["overtime"]:
		check("overtime result is win-by-jump-ball or draw",
			r["draw"] or String(r["win_reason"]).begins_with("Overtime"),
			String(r["win_reason"]))
	else:
		check("every regulation rep produced a point",
			total == r["reps_played"], str(total))
		check("winner leads", r["winner"] == (0 if r["scores"][0] > r["scores"][1] else 1))
	print("AI-VS-AI FINAL: ", JSON.stringify(r))

	# --- 3. Scene loads ----------------------------------------------------
	var ps = load("res://league/team_battle/team_battle.tscn")
	check("team_battle.tscn loads", ps != null)
	if ps != null:
		var inst = ps.instantiate()
		check("team_battle.tscn instantiates", inst != null)
		if inst != null:
			inst.free()

	print("TEAM BATTLE TEST DONE failures=", failures)
	get_tree().quit(failures)
