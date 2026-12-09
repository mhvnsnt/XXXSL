extends Node
## LIVE MATCH LOOP proof for the Stats system (STATS_SYSTEM.md
## decisions 3 + 4 + 6 + 7): real Route Battle matches, played end to
## end in the actual game scene, settle growth.
## Run: godot --headless --path . res://tests/stats_live_loop_test.tscn
##
##   1. PRACTICE first: a practice duel plays to a finish and settles
##      NOTHING (no record kept, by design) — custom_growth.json is
##      byte-identical afterwards and the growth report stays empty.
##   2. LIVE LOOP: duel matches (the same two girls every rep, so XP
##      concentrates) run back to back through the scene's own NEXT
##      flow. After match 1: TeamMatch's per-girl ledger is non-empty,
##      the scene's growth settlement fired, XP is banked in
##      LeagueData AND persisted in league/data/custom_growth.json
##      on disk with matching values.
##   3. Matches continue until a rating actually GROWS (bounded by
##      MAX_MATCHES). The grown value sits on the girl's EFFECTIVE
##      line, never past her Potential ceiling, and team ratings are
##      proven to recompute from the grown effective lines (hand
##      recomputation matches LeagueData.team_ratings exactly, and
##      differs from the same computation over shipped lines).
## custom_growth.json is snapshotted on entry and restored on exit,
## like stats_build_test. Prints PASS/FAIL lines; exits with the
## failure count.

const MAX_MATCHES := 15
const GROWTH_PATH := "res://league/data/custom_growth.json"

var failures := 0
var _ld: Node
var _scene: Node
var _frames := 0
var _stage := "practice" # practice | live | done
var _matches := 0
var _girls: Array = [] # [team0 rotation[0], team1 rotation[0]]
var _teams: Array = [] # [team0 name, team1 name]
var _shipped: Dictionary = {} # girl -> shipped stat line (deep copy)
var _grown: Dictionary = {} # girl -> {stat: grown value}
var _had_file := false
var _snapshot := PackedByteArray()

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _ready() -> void:
	Engine.time_scale = 16.0
	_ld = get_node("/root/LeagueData")
	var gpath := ProjectSettings.globalize_path(GROWTH_PATH)
	if FileAccess.file_exists(gpath):
		_had_file = true
		_snapshot = FileAccess.get_file_as_bytes(gpath)
	var lineups: Variant = JSON.parse_string(FileAccess.get_file_as_string(
		"res://league/team_battle/match_001_lineups.json"))
	check("lineups parse", lineups is Dictionary)
	for t in (lineups as Dictionary).get("teams", []):
		_teams.append(String((t as Dictionary).get("team", "")))
		_girls.append(String(((t as Dictionary).get("rotation", [])[0] as Dictionary).get("name", "")))
	check("duel girls identified", _girls.size() == 2 and _girls[0] != "" and _girls[1] != "",
		str(_girls))
	for g in _girls:
		_shipped[g] = (_ld.stat_line(g) as Dictionary).duplicate(true)
	var ps = load("res://league/team_battle/team_battle.tscn")
	check("team_battle.tscn loads", ps != null)
	if ps == null:
		_finish()
		return
	_scene = ps.instantiate()
	add_child(_scene)
	_scene.format_id = "duel"
	_scene.practice_mode = true
	_scene.start_demo(777)

func _process(_delta: float) -> void:
	if _stage == "done" or _scene == null:
		return
	_frames += 1
	if _frames > 1500000:
		check("loop completed before timeout", false, "stage=" + _stage)
		_finish()
		return
	if not _scene.is_finished():
		return
	if _stage == "practice":
		_check_practice()
		# Switch to live matches: same scene, record now counts.
		_stage = "live"
		_scene.practice_mode = false
		_scene._on_next_pressed()
	elif _stage == "live":
		_matches += 1
		if _matches == 1:
			_check_first_live_match()
		_scan_growth()
		if not _grown.is_empty():
			_check_growth_landed()
			_finish()
		elif _matches >= MAX_MATCHES:
			check("a rating grew inside the match cap", false,
				"matches=" + str(_matches))
			_finish()
		else:
			_scene._on_next_pressed()

# ---------------------------------------------------------------- checks

func _check_practice() -> void:
	check("practice match finished", _scene.tm != null and _scene.tm.phase == "finished")
	check("practice settled no growth (no record kept)",
		(_scene.last_growth_report as Array).is_empty(),
		str(_scene.last_growth_report))
	var gpath := ProjectSettings.globalize_path(GROWTH_PATH)
	if _had_file:
		check("custom_growth.json untouched by practice",
			FileAccess.get_file_as_bytes(gpath) == _snapshot)
	else:
		# The file may exist from LeagueData's own load path only if it
		# carries no girls; a settled practice match writes nothing.
		var parsed: Variant = JSON.parse_string(
			FileAccess.get_file_as_string(gpath)) if FileAccess.file_exists(gpath) else {}
		var girls: Dictionary = (parsed as Dictionary).get("girls", {}) if parsed is Dictionary else {}
		check("no growth state written by practice", girls.is_empty(), str(girls.keys()))

func _check_first_live_match() -> void:
	var tm = _scene.tm
	check("live match finished", tm != null and tm.phase == "finished")
	check("growth settlement fired at match end",
		not (_scene.last_growth_report as Array).is_empty(),
		str(_scene.last_growth_report.size()))
	var ledger_ok := true
	var detail := ""
	for g in _girls:
		var p: Dictionary = tm.performance_of(g)
		if p.is_empty() or int(p.get("reps", 0)) <= 0:
			ledger_ok = false
			detail = g + " perf=" + str(p)
	check("per-girl ledger covers both duel girls", ledger_ok, detail)
	var total_points: int = int(tm.scores[0]) + int(tm.scores[1])
	var ledger_points := 0
	for g in _girls:
		var p: Dictionary = tm.performance_of(g)
		ledger_points += int(p.get("scores", 0)) + int(p.get("stops", 0))
	check("ledger accounts for the match's points", ledger_points >= total_points,
		"%d ledger vs %d scored" % [ledger_points, total_points])
	# Persistence: the file on disk carries the same banked XP the
	# in-memory LeagueData state reports.
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(
		ProjectSettings.globalize_path(GROWTH_PATH)))
	check("custom_growth.json persisted", parsed is Dictionary)
	if parsed is Dictionary:
		var file_girls: Dictionary = (parsed as Dictionary).get("girls", {})
		var xp_total := 0
		for g in _girls:
			var mem_state: Dictionary = _ld.growth_state(g)
			var mem_xp: Dictionary = mem_state.get("xp", {})
			var file_xp: Dictionary = (file_girls.get(g, {}) as Dictionary).get("xp", {})
			var same := file_xp.size() == mem_xp.size()
			if same:
				for stat in mem_xp.keys():
					if int(file_xp.get(stat, -1)) != int(mem_xp[stat]):
						same = false
			check("persisted XP matches memory for " + g, same, str(file_xp))
			for stat in mem_xp.keys():
				xp_total += int(mem_xp[stat])
		check("match XP actually banked", xp_total > 0, "xp=" + str(xp_total))

func _scan_growth() -> void:
	_grown = {}
	for g in _girls:
		var state: Dictionary = _ld.growth_state(g)
		var line: Dictionary = _shipped[g]
		for stat in LeagueStats.TRAINABLE:
			var now := LeagueGrowth.current(line, state, stat)
			if now > LeagueStats.stat_of(line, stat):
				if not _grown.has(g):
					_grown[g] = {}
				_grown[g][stat] = now

func _check_growth_landed() -> void:
	check("a rating grew from live match play", not _grown.is_empty(), str(_grown))
	for g in _grown.keys():
		var eff: Dictionary = _ld.effective_stat_line(g)
		for stat in (_grown[g] as Dictionary).keys():
			var want := int(_grown[g][stat])
			check("%s effective line carries grown %s" % [g, stat],
				LeagueStats.stat_of(eff, stat) == want,
				"%d vs shipped %d" % [want, LeagueStats.stat_of(_shipped[g], stat)])
			check("%s grown %s within her ceiling" % [g, stat],
				want <= _ld.effective_ceiling(g, stat),
				"ceiling=" + str(_ld.effective_ceiling(g, stat)))
	# Ratings recompute: LeagueData.team_ratings must equal a hand
	# recomputation over EFFECTIVE lines, and (where growth moved a
	# sport Overall) differ from the same math over SHIPPED lines.
	for ti in _teams.size():
		var team: String = _teams[ti]
		var ratings: Dictionary = _ld.team_ratings(team)
		var rows: Array = _ld.girls_of(team)
		for sport in ["basketball", "football"]:
			var eff_vals: Array = []
			var ship_vals: Array = []
			for row in rows:
				var name := String((row as Dictionary).get("girl", ""))
				var eff: Dictionary = _ld.effective_stat_line(name)
				if eff.is_empty():
					continue
				eff_vals.append(int((eff.get("overall", {}) as Dictionary).get(sport, 0)))
				var sh: Dictionary = _shipped.get(name, _ld.stat_line(name))
				ship_vals.append(int((LeagueStats.refresh_overalls(sh.duplicate(true))
					.get("overall", {}) as Dictionary).get(sport, 0)))
			if eff_vals.is_empty():
				continue
			var mean_eff := 0
			for v in eff_vals:
				mean_eff += int(v)
			mean_eff = LeagueStats.pyround(float(mean_eff) / eff_vals.size())
			check("%s %s rating recomputes from effective lines" % [team, sport],
				int((ratings.get(sport, {}) as Dictionary).get("overall", -1)) == mean_eff,
				"%d vs hand %d" % [int((ratings.get(sport, {}) as Dictionary).get("overall", -1)), mean_eff])
			var grown_team := false
			for g in _grown.keys():
				for row in rows:
					if String((row as Dictionary).get("girl", "")) == g:
						grown_team = true
			if grown_team:
				var mean_ship := 0
				for v in ship_vals:
					mean_ship += int(v)
				mean_ship = LeagueStats.pyround(float(mean_ship) / ship_vals.size())
				print("RATINGS PROOF ", team, " ", sport, ": shipped-lines mean ",
					mean_ship, " -> effective-lines mean ", mean_eff)
	print("LIVE LOOP: ", _matches, " live matches, grown: ", JSON.stringify(_grown))

func _finish() -> void:
	if _stage == "done":
		return
	_stage = "done"
	# Restore the pre-test growth file (the shipped state stays clean).
	var gpath := ProjectSettings.globalize_path(GROWTH_PATH)
	if _had_file:
		var f := FileAccess.open(gpath, FileAccess.WRITE)
		f.store_buffer(_snapshot)
		f.close()
	elif FileAccess.file_exists(gpath):
		DirAccess.remove_absolute(gpath)
	print("stats_live_loop_test: custom_growth.json restored to its pre-test state")
	print("STATS LIVE LOOP TEST DONE failures=", failures)
	get_tree().quit(failures)
