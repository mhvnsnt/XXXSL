class_name LeagueSeason
extends RefCounted
## Season, standings, records and title-ladder engine for every XXXSL sport.
##
## Pattern donor: junior-hockey-sim (from_repos/junior-hockey-sim, MIT) — a
## Java franchise sim whose season -> standings -> playoffs structure this
## follows. No code is ported (different language); the structure is the
## donation, the GDScript is ours. Per-sport points/tiebreaks come from
## league/systems/sports_systems.json — stats themselves always derive from
## the ONE core in STATS_SYSTEM.md, never from a second ratings system here.

var sport_id: String = ""
var points_win: int = 2
var points_draw: int = 0
var tiebreak_order: Array = ["head_to_head", "point_diff", "points_for"]

var _teams: Array = []            # team ids, in registration order
var _rows: Dictionary = {}        # team_id -> standings row
var _results: Array = []          # every recorded result, in order
var _girl_records: Dictionary = {} # girl_id -> {stat_key: total}
var _girl_results: Dictionary = {} # girl_id -> {wins, losses, finishes, damage}


func setup(p_sport_id: String, team_ids: Array, sport_cfg: Dictionary) -> void:
	sport_id = p_sport_id
	_teams = team_ids.duplicate()
	var st: Dictionary = sport_cfg.get("standings", {})
	points_win = int(st.get("win", 2))
	points_draw = int(st.get("tie", st.get("draw", 0)))
	tiebreak_order = st.get("tiebreak", ["head_to_head", "point_diff", "points_for"])
	_rows.clear()
	_results.clear()
	for t in _teams:
		_rows[t] = _blank_row(t)


func _blank_row(team_id: String) -> Dictionary:
	return {"team": team_id, "played": 0, "wins": 0, "draws": 0, "losses": 0,
		"pf": 0, "pa": 0, "diff": 0, "pts": 0}


## Classic circle-method round robin. Returns rounds of [home, away] pairs.
## With byes:true an odd team count gets a "BYE" slot so nobody double-books.
func make_round_robin(rounds_repeat: int = 1) -> Array:
	var ids: Array = _teams.duplicate()
	if ids.size() % 2 == 1:
		ids.append("BYE")
	var n: int = ids.size()
	var all_rounds: Array = []
	for rep in range(maxi(1, rounds_repeat)):
		var ring: Array = ids.duplicate()
		for r in range(n - 1):
			var round_matches: Array = []
			for i in range(n / 2):
				var home: String = ring[i]
				var away: String = ring[n - 1 - i]
				if home != "BYE" and away != "BYE":
					if (r + rep) % 2 == 0:
						round_matches.append([home, away])
					else:
						round_matches.append([away, home])
			all_rounds.append(round_matches)
			ring.insert(1, ring.pop_back())
	return all_rounds


## result: {home, away, home_score, away_score}
## For fight sports a "score" is the ladder input instead — use record_bout().
func record_result(result: Dictionary) -> void:
	var home: String = result.get("home", "")
	var away: String = result.get("away", "")
	if not _rows.has(home) or not _rows.has(away):
		return
	var hs: int = int(result.get("home_score", 0))
	var as_: int = int(result.get("away_score", 0))
	_results.append(result.duplicate())
	var hr: Dictionary = _rows[home]
	var ar: Dictionary = _rows[away]
	hr["played"] += 1
	ar["played"] += 1
	hr["pf"] += hs
	hr["pa"] += as_
	ar["pf"] += as_
	ar["pa"] += hs
	if hs > as_:
		hr["wins"] += 1
		ar["losses"] += 1
		hr["pts"] += points_win
	elif as_ > hs:
		ar["wins"] += 1
		hr["losses"] += 1
		ar["pts"] += points_win
	else:
		hr["draws"] += 1
		ar["draws"] += 1
		hr["pts"] += points_draw
		ar["pts"] += points_draw
	hr["diff"] = hr["pf"] - hr["pa"]
	ar["diff"] = ar["pf"] - ar["pa"]


## Individual bout record for the fight-family ladders (fighting, boxing,
## wrestling, BJJ, mascot brawls). finish=true for KO/submission/pin.
func record_bout(winner: String, loser: String, finish: bool, damage: float = 0.0) -> void:
	for g in [winner, loser]:
		if not _girl_results.has(g):
			_girl_results[g] = {"wins": 0, "losses": 0, "finishes": 0, "damage": 0.0}
	_girl_results[winner]["wins"] += 1
	_girl_results[loser]["losses"] += 1
	if finish:
		_girl_results[winner]["finishes"] += 1
	_girl_results[winner]["damage"] += damage


## Accumulate any per-girl stat line (goals, rebounds, tackles, best times
## are kept by the calling mode — this is the shared records book).
func record_girl_stat(girl_id: String, key: String, amount: float) -> void:
	if not _girl_records.has(girl_id):
		_girl_records[girl_id] = {}
	_girl_records[girl_id][key] = float(_girl_records[girl_id].get(key, 0.0)) + amount


func girl_records(girl_id: String) -> Dictionary:
	return _girl_records.get(girl_id, {})


func standings() -> Array:
	var rows: Array = _rows.values()
	rows.sort_custom(_row_less)
	return rows


func _row_less(a: Dictionary, b: Dictionary) -> bool:
	if a["pts"] != b["pts"]:
		return a["pts"] > b["pts"]
	for key in tiebreak_order:
		match key:
			"point_diff", "goal_diff":
				if a["diff"] != b["diff"]:
					return a["diff"] > b["diff"]
			"points_for", "goals_for":
				if a["pf"] != b["pf"]:
					return a["pf"] > b["pf"]
			"head_to_head":
				var h: int = _head_to_head(a["team"], b["team"])
				if h != 0:
					return h > 0
	return a["team"] < b["team"]


func _head_to_head(a: String, b: String) -> int:
	var diff: int = 0
	for r in _results:
		if r.get("home") == a and r.get("away") == b:
			diff += int(r.get("home_score", 0)) - int(r.get("away_score", 0))
		elif r.get("home") == b and r.get("away") == a:
			diff += int(r.get("away_score", 0)) - int(r.get("home_score", 0))
	return diff


## Title ladder for the fight family: champion first, then contenders by
## wins, finishes, damage. Returns girl ids in ladder order.
func title_ladder() -> Array:
	var girls: Array = _girl_results.keys()
	girls.sort_custom(func(a: String, b: String) -> bool:
		var ra: Dictionary = _girl_results[a]
		var rb: Dictionary = _girl_results[b]
		if ra["wins"] != rb["wins"]:
			return ra["wins"] > rb["wins"]
		if ra["finishes"] != rb["finishes"]:
			return ra["finishes"] > rb["finishes"]
		if ra["damage"] != rb["damage"]:
			return ra["damage"] > rb["damage"]
		return ra["losses"] < rb["losses"])
	return girls


## Seed a single-elimination bracket from the current table.
## Returns rounds of [seed_a, seed_b] team-id pairs (1v8, 4v5, 2v7, 3v6...).
func seed_bracket(team_count: int = 4) -> Array:
	var table: Array = standings()
	var seeds: Array = []
	for i in range(mini(team_count, table.size())):
		seeds.append(table[i]["team"])
	var pairs: Array = []
	var lo: int = 0
	var hi: int = seeds.size() - 1
	while lo < hi:
		pairs.append([seeds[lo], seeds[hi]])
		lo += 1
		hi -= 1
	return pairs
