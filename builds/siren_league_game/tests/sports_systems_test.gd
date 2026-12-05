extends SceneTree
## Headless logic test for the sports systems (no rendering, no models):
## season/standings math, medic Wear & Tear + clearance, coach calls and
## substitutions, announcer line formatting (caption-only, no Piper
## needed), cutscene preset integrity, and the mascot costume layer
## (staged piece damage, reveal path reachable, KO path never gated).
##
## Run: godot --headless --path . --script res://tests/sports_systems_test.gd
## Exit code 0 = all checks passed.

var _failures: Array = []


func _check(cond: bool, label: String) -> void:
	if cond:
		print("  PASS  ", label)
	else:
		_failures.append(label)
		print("  FAIL  ", label)


func _init() -> void:
	print("== sports systems test ==")
	_test_season()
	_test_medic()
	_test_coach()
	_test_announcer_lines()
	_test_costume()
	if _failures.is_empty():
		print("ALL CHECKS PASSED")
		quit(0)
	else:
		print("FAILURES: ", _failures)
		quit(1)


func _test_season() -> void:
	print("-- season --")
	var sys := LeagueSystems.new()
	_check(sys.sport_ids().size() >= 10, "systems json loads with all sports")
	var cfg: Dictionary = sys.sport("soccer")
	_check(int(sys.scoring("soccer").get("goal", 0)) == 1, "soccer goal = 1")
	var season := sys.make_season("soccer", ["alphas", "hounds", "mythics", "witches"])
	var rounds: Array = season.make_round_robin(1)
	_check(rounds.size() == 3, "4 teams -> 3 rounds (got %d)" % rounds.size())
	season.record_result({"home": "alphas", "away": "hounds", "home_score": 2, "away_score": 0})
	season.record_result({"home": "mythics", "away": "witches", "home_score": 1, "away_score": 1})
	var table: Array = season.standings()
	_check(table[0]["team"] == "alphas" and table[0]["pts"] == 3, "soccer win = 3 pts, alphas top")
	_check(table[1]["pts"] == 1 and table[2]["pts"] == 1, "draw = 1 pt each")
	var bracket: Array = season.seed_bracket(4)
	_check(bracket.size() == 2, "4-team bracket -> 2 semifinals")
	season.record_bout("laura", "mira", true, 500.0)
	season.record_bout("laura", "jin", false)
	_check(season.title_ladder()[0] == "laura", "title ladder: most wins first")


func _test_medic() -> void:
	print("-- medic --")
	var medic := LeagueMedic.new()
	medic.register_girl("brick", 80)
	_check(medic.clearance("brick")["status"] == "CLEARED", "fresh girl clears")
	for i in range(6):
		medic.exert("brick", "slam")
	_check(medic.pool_fraction("brick") < 0.40, "six slams drain the pool under 40%")
	_check(medic.performance_scale("brick") < 1.0, "worn girl is scaled down")
	medic.damage_part("brick", "legs", 80.0)
	medic.rest_between_matches("brick")
	_check(medic.clearance("brick")["status"] == "OUT", "legs at 32% after rest -> medic OUT")
	medic.new_day("brick")
	_check(medic.clearance("brick")["status"] == "CLEARED", "new day fully restores (no permanent injuries in v1)")


func _test_coach() -> void:
	print("-- coach --")
	var coach := LeagueCoach.new({"aggression": 0.9})
	seed(12345)
	var agg: int = 0
	for i in range(200):
		if coach.call_play({"down_by": 10, "late": true}) == "aggressive":
			agg += 1
	_check(agg > 100, "aggressive coach chasing a late game pushes (%d/200)" % agg)
	var swaps: Array = coach.decide_substitutions([
		{"id": "tired", "on_field": true, "pool": 0.2, "medic_status": "LIMITED"},
		{"id": "fresh", "on_field": false, "pool": 0.95, "medic_status": "CLEARED"},
	])
	_check(swaps.size() == 1 and swaps[0]["out"] == "tired" and swaps[0]["in"] == "fresh",
		"coach subs the spent girl for the fresh one")
	_check(coach.timeouts_left("football", "per_half") == 3, "football: 3 timeouts a half")
	_check(coach.use_timeout("football", "per_half") and coach.timeouts_left("football", "per_half") == 2,
		"timeout spends")
	coach.new_period("football")
	_check(coach.timeouts_left("football", "per_half") == 3, "new half resets timeouts")


func _test_announcer_lines() -> void:
	print("-- announcer lines --")
	var path: String = "res://league/systems/announcer_lines.json"
	_check(FileAccess.file_exists(path), "announcer lines file exists")
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
	_check(parsed is Dictionary, "announcer lines parse")
	if parsed is Dictionary:
		var sports: Dictionary = parsed.get("sports", {})
		for s in ["football", "basketball", "soccer", "swimming", "fighting", "boxing", "bjj", "wrestling", "mascot_fight"]:
			_check(sports.has(s), "line bank covers " + s)
		var generic: Dictionary = parsed.get("generic", {})
		for e in ["intro", "big_play", "result", "rank_up", "substitution", "medic_out"]:
			_check(generic.has(e), "generic bank has " + e)
	var cs: Variant = JSON.parse_string(FileAccess.get_file_as_string("res://league/systems/cutscenes.json"))
	_check(cs is Dictionary and (cs as Dictionary).get("sequences", {}).has("rank_up"),
		"cutscene presets parse, rank_up present")


func _test_costume() -> void:
	print("-- mascot costume layer --")
	var spec: Dictionary = {"pieces": [
		{"id": "helm", "name": "the helm", "kind": "head", "durability": 60},
		{"id": "suit", "name": "the suit", "kind": "body", "durability": 60},
		{"id": "cape", "name": "the cape", "kind": "accessory", "durability": 40}],
		"performer": {"status": "PLACEHOLDER — boss picks the performer", "model": ""}}
	var cd := MascotCostumeDamage.new(spec, 777)
	var saw_loose: bool = false
	var saw_off: bool = false
	var saw_reveal: bool = false
	for i in range(60):
		for ev in cd.apply_hit(50, i % 3 == 0):
			match String(ev.get("type", "")):
				"piece_loose", "piece_hanging":
					saw_loose = true
				"piece_off":
					saw_off = true
				"revealed":
					saw_reveal = true
		if cd.revealed:
			break
	_check(saw_loose, "pieces get knocked loose before they come off")
	_check(saw_off, "pieces come off under sustained hits")
	_check(saw_reveal and cd.revealed, "head + body off -> performer revealed")
	var fin: bool = false
	for i in range(20):
		for ev in cd.apply_hit(60):
			if String(ev.get("type", "")) == "reveal_finish":
				fin = true
	_check(fin and cd.finished_by_reveal, "revealed performer can be finished (reveal path)")
	_check(cd.costume_integrity() < 0.35, "integrity number falls as the costume goes")
	# KO path is never gated: a brawl with fresh costumes still ends by HP.
	var specs: Array = [
		{"id": "a", "display_name": "A", "max_health": 300, "costume": spec,
			"brawl": {"damage_min": 80, "damage_max": 90, "attack_interval": 0.5}},
		{"id": "b", "display_name": "B", "max_health": 300, "costume": spec,
			"brawl": {"damage_min": 80, "damage_max": 90, "attack_interval": 0.5}}]
	var brawl := MascotBrawl.new(specs, 42)
	var guard: int = 0
	while not brawl.over and guard < 4000:
		brawl.tick(0.1, 1.0)
		guard += 1
	_check(brawl.over and brawl.win_by in ["ko", "reveal", "decision"],
		"brawl always reaches a finish (win_by=%s)" % brawl.win_by)
	var res: Dictionary = brawl.result()
	_check(res.has("costumes") and res["costumes"].size() == 2,
		"brawl result carries both costume states")
