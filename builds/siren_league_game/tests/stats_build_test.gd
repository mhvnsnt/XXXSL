extends Node
## Headless checks for the stats build (STATS_SYSTEM.md backlog):
##   godot --headless --path . res://tests/stats_build_test.tscn
## Exit code = failure count.
##
## Covers: full-roster stat-line completeness; the 36 Match 1 lines
## preserved verbatim (against the vendored STAT_LINES.md extraction);
## Overall as the position-weighted rollup, hand-computed on Match 1
## girls; team-rating rollups against a hand-computed Match 1 value
## and the shipped snapshot; growth bounded by Potential ceilings
## (incl. the once-a-season +3 cap breaker and the medic's drill
## gate); the jump ball judged on the real Mitts / Catch-Hands stat;
## the shared core reaching match math; flavor display names.
## Growth end-to-end calls write league/data/custom_growth.json; the
## file's prior bytes are restored at the end (locker_capture pattern).

var _failures := 0
var _prior_growth := ""
var _prior_growth_existed := false

func check(cond: bool, what: String) -> void:
	if cond:
		print("PASS ", what)
	else:
		_failures += 1
		print("FAIL ", what)

func _load_json(path: String) -> Variant:
	var text := FileAccess.get_file_as_string(path)
	if text == "":
		return null
	return JSON.parse_string(text)

func _ready() -> void:
	var gpath := ProjectSettings.globalize_path("res://league/data/custom_growth.json")
	if FileAccess.file_exists(gpath):
		_prior_growth_existed = true
		_prior_growth = FileAccess.get_file_as_string(gpath)
	var ld = get_node("/root/LeagueData")

	# ---- 1. completeness: every named girl, no GAP girl ---------------
	var named := 0
	var gaps := 0
	for row_v in ld.roster:
		var row: Dictionary = row_v
		var girl := String(row.get("girl", ""))
		var line: Dictionary = ld.stat_line(girl)
		if String(row.get("status", "")) == "GAP":
			gaps += 1
			check(line.is_empty(), "GAP row has no stat line: " + girl)
			continue
		named += 1
		if line.is_empty():
			check(false, "named girl has a stat line: " + girl)
			continue
		var core: Dictionary = line.get("core", {})
		var pot: Dictionary = line.get("potential", {})
		var ok := true
		for s in LeagueStats.CORE_STATS:
			ok = ok and core.has(s) and int(core[s]) >= 0 and int(core[s]) <= 100
		for s in LeagueStats.BASKETBALL_STATS:
			ok = ok and (line.get("basketball", {}) as Dictionary).has(s)
		for s in LeagueStats.FOOTBALL_STATS:
			ok = ok and (line.get("football", {}) as Dictionary).has(s)
		for s in LeagueStats.CORE_STATS + LeagueStats.BASKETBALL_STATS + LeagueStats.FOOTBALL_STATS:
			ok = ok and pot.has(s) and int(pot[s]) >= LeagueStats.stat_of(line, String(s))
		ok = ok and (line.get("overall", {}) as Dictionary).has("basketball")
		ok = ok and (line.get("overall", {}) as Dictionary).has("football")
		check(ok, "complete line (8+4+4, ceilings >= current, overalls): " + girl)
	# Potential headroom bands (generator rule): physical core +3..+10
	# (build-edit window only), trainable +6..+20 (growth headroom).
	var bands_ok := true
	for girl in ld.stat_lines.keys():
		var line: Dictionary = ld.stat_lines[girl]
		var pot: Dictionary = line.get("potential", {})
		for s in LeagueStats.PHYSICAL_CORE:
			var cur := LeagueStats.stat_of(line, String(s))
			var h := int(pot.get(s, 0)) - cur
			# +3..+10, compressed only by the 99 hard cap.
			bands_ok = bands_ok and h <= 10 and (h >= 3 or cur + 3 >= 99)
		for s in LeagueStats.TRAINABLE:
			var cur := LeagueStats.stat_of(line, String(s))
			var h := int(pot.get(s, 0)) - cur
			# +6..+20, compressed only by the 99 hard cap.
			bands_ok = bands_ok and h <= 20 and (h >= 6 or cur + 6 >= 99)
	check(bands_ok, "Potential headroom bands hold for every girl")
	# Counts track the live roster (117 named / 40 GAP as of the
	# 2026-12-08 signings; was 103/43 before them). The invariant under
	# test is coverage: every named girl has a line, no GAP row does.
	check(named == 117, "117 named girls covered (got %d)" % named)
	check(gaps == 40, "40 GAP rows carry no lines (got %d)" % gaps)
	check(ld.contact_stats().size() == 117, "contact_stats covers all 117")

	# ---- 2. the 36 Match 1 lines, preserved verbatim ------------------
	var m1: Dictionary = _load_json("res://league/stats/match_001_lines.json")
	check(m1.size() == 36, "vendored Match 1 extraction holds 36 girls")
	for girl in m1.keys():
		var want: Dictionary = m1[girl]
		var line: Dictionary = ld.stat_line(String(girl))
		var same := true
		for k in want.keys():
			same = same and LeagueStats.stat_of(line, String(k)) == int(want[k])
		check(same, "Match 1 line preserved verbatim: " + String(girl))
		var contact: Dictionary = ld.stats.get(girl, {})
		var subset := true
		for k in ["Mass", "Power", "Speed", "Agility", "Tackle", "Grapple", "BreakTackle"]:
			subset = subset and int(contact.get(k, -1)) == int(want[k])
		check(subset, "stats.json contact subset still matches: " + String(girl))
	# The three STATS_SYSTEM.md worked examples, hardcoded from the spec.
	var rosa_line: Dictionary = ld.stat_line("Rosa Delgado")
	var rosa_want := {"Mass": 55, "Power": 58, "Speed": 78, "Agility": 80, "Catch": 82,
		"Tackle": 60, "Grapple": 56, "Stamina": 85}
	var rosa_ok := true
	for k in rosa_want.keys():
		rosa_ok = rosa_ok and LeagueStats.stat_of(rosa_line, String(k)) == int(rosa_want[k])
	check(rosa_ok, "worked example: Rosa Delgado core")
	var brick: Dictionary = ld.stat_line("Brenda \"Brick\" Mason").get("core", {})
	check(int(brick.get("Power", 0)) == 95 and int(brick.get("Tackle", 0)) == 96,
		"worked example: Brick Power 95 / Tackle 96")
	var karlach: Dictionary = ld.stat_line("Karlach").get("core", {})
	check(int(karlach.get("Mass", 0)) == 88 and int(karlach.get("Grapple", 0)) == 88,
		"worked example: Karlach Mass 88 / Grapple 88")

	# ---- 3. Overall: position-weighted, hand-computed ------------------
	# Rosa (PG): .02*55+.02*58+.12*78+.14*80+.08*82+.02*60+.02*56+.08*85
	#   +.12*80+.22*88+.12*74+.04*55 = 78.54 -> 79.
	check(LeagueStats.overall(ld.stat_line("Rosa Delgado"), "basketball", "PG") == 79,
		"hand-computed Overall: Rosa basketball = 79")
	# Karlach (QB): .04*88+.06*92+.08*70+.10*65+.06*80+.02*90+.02*88+.08*88
	#   +.26*92+.10*60+.02*80+.16*85 = 81.66 -> 82.
	check(LeagueStats.overall(ld.stat_line("Karlach"), "football", "QB") == 82,
		"hand-computed Overall: Karlach football = 82")
	# Brick (C): .14*82+.13*95+.04*62+.04*55+.08*60+.03*96+.03*94+.04*80
	#   +.06*55+.03*50+.16*90+.22*92 = 81.65 -> 82.
	check(LeagueStats.overall(ld.stat_line("Brenda \"Brick\" Mason"), "basketball", "C") == 82,
		"hand-computed Overall: Brick basketball = 82")
	var stored_ok := true
	for girl in ld.stat_lines.keys():
		var line: Dictionary = ld.stat_lines[girl]
		var pos: Dictionary = line.get("positions", {})
		var ov: Dictionary = line.get("overall", {})
		stored_ok = stored_ok \
			and int(ov.get("basketball", -1)) == LeagueStats.overall(line, "basketball", String(pos.get("basketball", "Flex"))) \
			and int(ov.get("football", -1)) == LeagueStats.overall(line, "football", String(pos.get("football", "Flex")))
	check(stored_ok, "every stored Overall equals the GDScript recomputation")

	# ---- 4. team-rating rollups ---------------------------------------
	# Hand-computed: Atlanta basketball starters are Rosa 79, Summer 73,
	# Coral 68, Ruby 71, Brick 82 -> 373 / 5 = 74.6 -> 75.
	var atl: Dictionary = ld.team_ratings("Atlanta Alphas")
	check(int((atl.get("basketball", {}) as Dictionary).get("starters", 0)) == 75,
		"hand-computed rollup: Atlanta basketball starters = 75")
	var snap: Dictionary = (_load_json("res://league/data/team_ratings.json") as Dictionary).get("teams", {})
	var snap_ok := true
	for team in snap.keys():
		var live: Dictionary = ld.team_ratings(String(team))
		for sport in ["basketball", "football"]:
			for key in ["starters", "bench", "overall", "n_starters", "n_bench"]:
				snap_ok = snap_ok and int(((live.get(sport, {}) as Dictionary).get(key, -1))) \
					== int(((snap[team].get(sport, {}) as Dictionary).get(key, -2)))
	check(snap_ok, "live rollups match the shipped team_ratings.json snapshot")

	# ---- 5. growth: bounded by ceilings, cap breaker, medic gate ------
	var cammy: Dictionary = ld.stat_line("Cammy")
	check(not cammy.is_empty(), "Cammy has a line (her package core was empty)")
	var state := LeagueGrowth.blank_state()
	for s in LeagueStats.TRAINABLE:
		LeagueGrowth.apply_xp(state, cammy, String(s), 100000)
		check(LeagueGrowth.current(cammy, state, String(s)) == LeagueGrowth.ceiling(cammy, state, String(s)),
			"growth flood stops AT the ceiling: " + String(s))
	for s in LeagueStats.PHYSICAL_CORE:
		check(LeagueGrowth.apply_xp(state, cammy, String(s), 100000) == 0,
			"physical core refuses XP (decision 4): " + String(s))
	# Cap breaker: at the ceiling with a standout match -> +3, once.
	var shot_cap := LeagueGrowth.ceiling(cammy, state, "Shot")
	var broken := LeagueGrowth.maybe_cap_break(state, cammy, {"crowd": 15})
	check(broken != "" and LeagueGrowth.ceiling(cammy, state, broken) \
		== LeagueGrowth.ceiling(cammy, LeagueGrowth.blank_state(), broken) + 3,
		"cap breaker raises one ceiling by +3 (got: " + broken + ")")
	check(LeagueGrowth.maybe_cap_break(state, cammy, {"crowd": 15}) == "",
		"cap breaker fires at most once per season")
	check(shot_cap >= LeagueStats.stat_of(cammy, "Shot"), "ceiling sanity")
	# Medic gate: a wrecked girl cannot drill.
	var med := LeagueMedic.new()
	med.register_girl("Test Girl", 50)
	for i in 9:
		med.exert("Test Girl", "slam")
	check(String(med.clearance("Test Girl").get("status", "")) == "OUT",
		"medic calls her OUT after repeated slams")
	var refused := LeagueGrowth.run_drill(LeagueGrowth.blank_state(), cammy,
		LeagueGrowth.drill_by_id("shooting_ladder"), med, "Test Girl")
	check(not bool(refused.get("ok", true)) and String(refused.get("reason", "")).begins_with("medic OUT"),
		"drill refused while medic OUT")
	var fresh := LeagueMedic.new()
	fresh.register_girl("Cammy", 85)
	var done := LeagueGrowth.run_drill(LeagueGrowth.blank_state(), cammy,
		LeagueGrowth.drill_by_id("conditioning"), fresh, "Cammy")
	check(bool(done.get("ok", false)) and int((done.get("xp", {}) as Dictionary).get("Stamina", 0)) == 30,
		"conditioning drill pays 30 Stamina XP when cleared")
	# End to end through LeagueData (writes custom_growth.json; restored below).
	var before := LeagueStats.stat_of(ld.effective_stat_line("Cammy"), "Shot")
	var res: Dictionary = ld.record_match_growth("Cammy", {"scores": 8, "reps": 8})
	var after := LeagueStats.stat_of(ld.effective_stat_line("Cammy"), "Shot")
	check(after == before + int((res.get("grew", {}) as Dictionary).get("Shot", 0)) and after > before,
		"LeagueData match growth lands on the effective line (Shot %d -> %d)" % [before, after])
	var drill_res: Dictionary = ld.run_drill("Cammy", "shooting_ladder")
	check(bool(drill_res.get("ok", false)), "LeagueData drill runs end to end")

	# ---- 6. the shared core in match math ------------------------------
	var contact: Dictionary = ld.girl_stats("Rosa Delgado")
	check(int(contact.get("Catch", 0)) == 82 and int(contact.get("Stamina", 0)) == 85,
		"girl_stats returns the full 8-stat core (Catch + Stamina present)")
	# Jump ball on real Mitts / Catch-Hands: Menat (Catch 45, Agility 95)
	# = 45 + 48 = 93 beats Brick (Catch 60, Agility 55) = 60 + 28 = 88 -
	# the old Agility+Power proxy had Brick ahead 155 to 140.
	check(TeamMatch.jump_ball_points({"Catch": 45, "Agility": 95}) == 93, "jump ball points: Menat 93")
	check(TeamMatch.jump_ball_points({"Catch": 60, "Agility": 55}) == 88, "jump ball points: Brick 88")
	check(TeamMatch.jump_ball_points(ld.girl_stats("Menat")) > TeamMatch.jump_ball_points(ld.girl_stats("Brenda \"Brick\" Mason")),
		"jump ball ordering follows Catch, not the old proxy")

	# ---- 7. names + translation layer ----------------------------------
	check(LeagueStats.display_name("Mass") == "THICCness / Mass", "flavor name: THICCness / Mass")
	check(LeagueStats.display_name("Grapple") == "Catch / Grapple", "flavor name: Catch / Grapple")
	check(LeagueStats.display_name("BreakTackle") == "Bulldoze / Break-tackle", "flavor name: Bulldoze / Break-tackle")
	# Fighting bridge: 850 + 65 * 2.5 = 1012.5 -> 1012 (half-even).
	check(int(LeagueStats.derive_fighting({"Mass": 65}).get("health_pool", 0)) == 1012,
		"fighting bridge health pool: 1012 at Mass 65")

	_restore_growth(gpath)
	print("STATS BUILD TEST: ", "ALL PASS" if _failures == 0 else "%d FAILURES" % _failures)
	get_tree().quit(_failures)

func _restore_growth(gpath: String) -> void:
	if _prior_growth_existed:
		var f := FileAccess.open(gpath, FileAccess.WRITE)
		f.store_string(_prior_growth)
		f.close()
	elif FileAccess.file_exists(gpath):
		DirAccess.remove_absolute(gpath)
	print("stats_build_test: custom_growth.json restored to its pre-test state")
