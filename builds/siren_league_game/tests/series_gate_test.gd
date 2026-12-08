extends Node
## Series + roster-gate + rematch test for Team Route Battle (headless).
## Run: godot --headless --path . res://tests/series_gate_test.tscn
##   1. The roster gate is computed live from LeagueData: Atlanta
##      Alphas 18 girls / HellHounds 17 in roster.json -> full format
##      (11+) and series (5+) OPEN, season (18/18) LOCKED on the
##      HellHounds' one missing girl — MATCH_TYPES_AND_MODES §9.
##   2. Series flow: a finished match banks exactly one series point,
##      the final panel offers NEXT MATCH (or NEW SERIES once the
##      series is decided), and pressing it starts the next match with
##      the series score kept.
##   3. Single play: the final panel offers REMATCH, and pressing it
##      starts a fresh match on the same side.

var failures := 0

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _find_button(root: Node, prefix: String) -> Button:
	for b in root.find_children("*", "Button", true, false):
		if (b as Button).text.begins_with(prefix):
			return b as Button
	return null

## Drive the scene's own TeamMatch to a finish the same way the AI
## demo does — every rep a clean score for the attacking team.
func _finish_match(tb: Node) -> void:
	var tm = tb.get("tm")
	var guard := 0
	while tm.phase != "finished" and guard < 40:
		guard += 1
		var pairing: Dictionary = tm.start_rep()
		if pairing["overtime"]:
			tm.report_jump_ball(tm.resolve_jump_ball())
		else:
			tm.report_contact("score")

func _boot_scene() -> Node:
	var ps = load("res://league/team_battle/team_battle.tscn")
	var tb = ps.instantiate()
	add_child(tb)
	return tb

func _ready() -> void:
	# --- 1. Roster gate, live from LeagueData -------------------------
	var tb = _boot_scene()
	var gate: Dictionary = tb.get("_gate")
	var counts: Array = gate.get("counts", [])
	check("gate counts read from roster.json",
		counts.size() == 2 and int(counts[0]) == 18 and int(counts[1]) == 17,
		str(counts))
	check("full format gate OPEN (11+ per team)", bool(gate.get("full_ok", false)))
	check("series gate OPEN (5+ per team)", bool(gate.get("small_ok", false)))
	check("season gate LOCKED (HellHounds 17/18)", not bool(gate.get("season_ok", true)))
	var series_btn := _find_button(tb, "SERIES — Atlanta Alphas")
	check("series button present and enabled by the gate",
		series_btn != null and not series_btn.disabled)

	# --- 2. Series flow ------------------------------------------------
	tb.call("_start_series", 0)
	check("series match 1 starts", String(tb.get("rep_phase")) != "menu",
		String(tb.get("rep_phase")))
	_finish_match(tb)
	tb.call("_show_final")
	var wins: Array = tb.get("series_wins")
	check("one series point banked after match 1",
		int(wins[0]) + int(wins[1]) == 1, str(wins))
	var next_btn := _find_button(tb, "NEXT MATCH")
	if next_btn == null:
		next_btn = _find_button(tb, "NEW SERIES")
	check("final panel offers NEXT MATCH / NEW SERIES", next_btn != null,
		(next_btn.text if next_btn != null else "none"))
	if next_btn != null:
		var was_over: bool = tb.get("series_over")
		next_btn.pressed.emit()
		check("advance starts the next match",
			String(tb.get("rep_phase")) != "finished",
			String(tb.get("rep_phase")))
		wins = tb.get("series_wins")
		if was_over:
			check("NEW SERIES reset the series score",
				int(wins[0]) + int(wins[1]) == 0, str(wins))
		else:
			check("series score kept into match 2",
				int(wins[0]) + int(wins[1]) == 1, str(wins))
		# Finish match 2 as well: the series must still resolve sanely.
		_finish_match(tb)
		tb.call("_show_final")
		wins = tb.get("series_wins")
		check("series bookkeeping sane after match 2",
			int(wins[0]) >= 0 and int(wins[1]) >= 0
			and int(wins[0]) + int(wins[1]) <= 2, str(wins))
	tb.queue_free()

	# --- 3. Single-play rematch ----------------------------------------
	var tb2 = _boot_scene()
	tb2.set("human_team", 1)
	tb2.call("_start_match")
	_finish_match(tb2)
	tb2.call("_show_final")
	var rematch_btn := _find_button(tb2, "REMATCH")
	check("single play offers REMATCH", rematch_btn != null)
	if rematch_btn != null:
		rematch_btn.pressed.emit()
		check("REMATCH starts a fresh match on the same side",
			String(tb2.get("rep_phase")) != "finished"
			and int(tb2.get("human_team")) == 1,
			String(tb2.get("rep_phase")))
	tb2.queue_free()

	print("SERIES GATE TEST DONE failures=", failures)
	get_tree().quit(failures)
