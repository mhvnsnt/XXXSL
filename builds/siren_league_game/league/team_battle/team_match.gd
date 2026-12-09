class_name TeamMatch
extends RefCounted
## Team Route Battle state machine — the team-mode sibling of the FiveM
## league_routebattle server (which stays the 1v1 scorekeeper there).
## Pure logic: no nodes. The scene (team_battle.gd) plays the reps; this
## class owns rotation, scoring and the result.
##
## Rules (SLF, per SLF_MECHANICS_FULL.md + matches/match_001):
##   * 8 reps; the attacking team swaps every 2 reps (Alphas attack
##     reps 1-2, HellHounds 3-4, Alphas 5-6, HellHounds 7-8).
##   * Each team rotates its own girls: an independent pointer per team
##     per role, walking the Match 1 football squad (starters, then
##     bench). Rep 1 is the headline pairing: Rosa Delgado attacking
##     into Karlach.
##   * Scoring is SLF's documented rule (0.1.3 — every rep produces a
##     point): a score or a broken tackle scores for the ATTACKING
##     team; a slam or drag-down stop scores for the DEFENDING team.
##     (The FiveM 1v1 machine still scores stops for nobody — that
##     discrepancy is an open decision there, NOT folded into this
##     mode; here first-to-5 must be reachable, and with 8 reps and
##     a point per rep it is.)
##   * First to 5 wins at any moment. Most points after 8 reps wins.
##     A tie goes to overtime: sudden-death JUMP BALLS (SLF 0.1.5) —
##     the first jump ball either girl wins takes the match; a jump
##     ball nobody secures is "dead", and after 5 dead jump balls the
##     match is a DRAW.

const MAX_REPS := 8
const SWAP_EVERY := 2
const TARGET_SCORE := 5

## Match formats (MATCH_TYPES_AND_MODES.md): the Route is the full
## format above; the small-sided formats slice each team's rotation to
## the first N girls and scale reps/target to the squad size. DUEL is
## the 1v1 (alternating attacks, first to 2 of 3 reps), PAIRS the 2v2,
## TRIOS the 3v3. Format ids are the CLI / menu vocabulary.
const FORMATS := {
	"duel": {"label": "DUEL 1v1", "girls": 1, "reps": 3, "target": 2, "swap": 1},
	"pairs": {"label": "PAIRS 2v2", "girls": 2, "reps": 4, "target": 3, "swap": 2},
	"trios": {"label": "TRIOS 3v3", "girls": 3, "reps": 6, "target": 4, "swap": 2},
	"route": {"label": "ROUTE BATTLE", "girls": 0, "reps": MAX_REPS, "target": TARGET_SCORE, "swap": SWAP_EVERY},
}

var format_id := "route"
var format_label := "ROUTE BATTLE"
var max_reps := MAX_REPS
var target_score := TARGET_SCORE
var swap_every := SWAP_EVERY
const OVERTIME_JUMP_BALLS := 5

# Safety net for a girl with no stat line (every named roster girl
# has one since the full-lines build): league-average across the full
# 8-stat core, same policy as league_contact's server.
const LEAGUE_AVERAGE := {
	"Mass": 55, "Power": 60, "Speed": 70, "Agility": 70, "Catch": 60,
	"Tackle": 60, "Grapple": 60, "Stamina": 70, "BreakTackle": 60,
}

var teams: Array = [] # [{team, display_name, captain, rotation: [{name, height_scale, football_position}]}]
var _stats: Dictionary = {}
var _rng := RandomNumberGenerator.new()

var phase := "idle" # idle | live | finished
var rep := 0 # regulation rep in play (1..MAX_REPS)
var scores: Array = [0, 0]
var crowd: Array = [0, 0] # accumulated crowd pop per team
var attacking_team := 0
var overtime := false
var ot_rep := 0 # jump balls already played in overtime
var winner := -1 # team index, -1 = none yet / draw
var draw := false
var win_reason := ""
var log_lines: Array = []

var _atk_ptr: Array = [0, 0] # per-team rotation pointer for attacking reps
var _def_ptr: Array = [0, 0] # per-team rotation pointer for defending reps
var _pairing: Dictionary = {} # the rep in play (set by start_rep)

## Per-girl performance ledger (name -> {reps, scores, breaks, stops,
## catches, crowd}). This is the feed LeagueGrowth prices match XP from
## (LeagueData.record_match_growth): scores/breaks are the attacker's
## plays, stops the defender's, catches her jump-ball wins, crowd the
## pop her own plays drew. Team scores/crowd above stay the match's
## bookkeeping; this ledger is per girl and add-only.
var perf: Dictionary = {}

func _perf_for(girl_name: String) -> Dictionary:
	var p: Dictionary = perf.get(girl_name, {})
	if p.is_empty():
		p = {"reps": 0, "scores": 0, "breaks": 0, "stops": 0,
			"catches": 0, "crowd": 0}
		perf[girl_name] = p
	return p

## The ledger for one girl ({} when she never took a rep).
func performance_of(girl_name: String) -> Dictionary:
	var p: Dictionary = perf.get(girl_name, {})
	return p.duplicate() if not p.is_empty() else {}

func _init(lineups: Dictionary, stats: Dictionary, rng_seed: int = 0, fmt: String = "route") -> void:
	format_id = fmt if FORMATS.has(fmt) else "route"
	var spec: Dictionary = FORMATS[format_id]
	format_label = String(spec["label"])
	max_reps = int(spec["reps"])
	target_score = int(spec["target"])
	swap_every = int(spec["swap"])
	teams = []
	for t_v in (lineups.get("teams", []) as Array):
		var t: Dictionary = (t_v as Dictionary).duplicate(true)
		var n := int(spec["girls"])
		if n > 0:
			t["rotation"] = (t.get("rotation", []) as Array).slice(0, n)
		teams.append(t)
	_stats = stats
	_rng.seed = rng_seed if rng_seed != 0 else 20261203

func girl_stats(girl_name: String) -> Dictionary:
	var s: Dictionary = _stats.get(girl_name, {})
	if s.is_empty():
		return LEAGUE_AVERAGE.duplicate()
	return s

func team_display(team_idx: int) -> String:
	return String(teams[team_idx].get("display_name", "?"))

func _next_girl(team_idx: int, role: String) -> Dictionary:
	var rotation: Array = teams[team_idx].get("rotation", [])
	if rotation.is_empty():
		return {"name": "?", "height_scale": 1.0}
	var ptr: int
	if role == "attack":
		ptr = _atk_ptr[team_idx]
		_atk_ptr[team_idx] = ptr + 1
	else:
		ptr = _def_ptr[team_idx]
		_def_ptr[team_idx] = ptr + 1
	return rotation[ptr % rotation.size()]

## Draw the pairing for the next rep (or jump ball) and advance the
## rotation pointers. Returns the pairing dict:
## {overtime, rep|ot_rep, attacker_team, defender_team,
##  attacker (girl row), defender (girl row)}
func start_rep() -> Dictionary:
	if phase == "idle":
		phase = "live"
		rep = 0
		attacking_team = 0
	if phase != "live":
		return _pairing
	if not overtime:
		rep += 1
		attacking_team = ((rep - 1) / swap_every) % 2
	var atk := _next_girl(attacking_team, "attack")
	var def := _next_girl(1 - attacking_team, "defense")
	if not overtime:
		# A regulation rep on the field counts for both girls in it.
		var pa := _perf_for(String(atk.get("name", "?")))
		pa["reps"] = int(pa["reps"]) + 1
		var pd := _perf_for(String(def.get("name", "?")))
		pd["reps"] = int(pd["reps"]) + 1
	_pairing = {
		"overtime": overtime,
		"rep": rep,
		"ot_rep": ot_rep + 1 if overtime else 0,
		"attacker_team": attacking_team,
		"defender_team": 1 - attacking_team,
		"attacker": atk,
		"defender": def,
	}
	return _pairing

func current_pairing() -> Dictionary:
	return _pairing

## Report a resolved contact outcome for the rep in play.
## outcome: "slam" | "dragdown" | "broken" (from LeagueContest) or
## "score" (the runner reached the end zone untouched).
## detail: the LeagueContest detail dict ({} for "score").
func report_contact(outcome: String, detail: Dictionary = {}) -> void:
	if phase != "live" or _pairing.is_empty():
		return
	if overtime:
		# A jump ball is not a contact rep; see report_jump_ball.
		return
	var atk_team: int = _pairing["attacker_team"]
	var def_team: int = _pairing["defender_team"]
	var atk_name := String(_pairing["attacker"].get("name", "?"))
	var def_name := String(_pairing["defender"].get("name", "?"))
	var scorer := -1
	var line := ""
	var pa := _perf_for(atk_name)
	var pd := _perf_for(def_name)
	match outcome:
		"slam", "dragdown":
			scorer = def_team
			scores[def_team] += 1
			crowd[def_team] += int(detail.get("crowd_value", 1))
			pd["stops"] = int(pd["stops"]) + 1
			pd["crowd"] = int(pd["crowd"]) + int(detail.get("crowd_value", 1))
			line = "Rep %d: %s stops %s — %s (hit force %d)" % [
				rep, def_name, atk_name, outcome.to_upper(),
				int(detail.get("hit_force", 0))]
		"broken":
			scorer = atk_team
			scores[atk_team] += 1
			crowd[atk_team] += int(detail.get("crowd_value", 2))
			pa["breaks"] = int(pa["breaks"]) + 1
			pa["scores"] = int(pa["scores"]) + 1
			pa["crowd"] = int(pa["crowd"]) + int(detail.get("crowd_value", 2))
			line = "Rep %d: %s breaks %s's tackle and scores (break force %d)" % [
				rep, atk_name, def_name, int(detail.get("hit_force", 0))]
		"score":
			scorer = atk_team
			scores[atk_team] += 1
			crowd[atk_team] += 2
			pa["scores"] = int(pa["scores"]) + 1
			pa["crowd"] = int(pa["crowd"]) + 2
			line = "Rep %d: %s beats %s clean and scores" % [rep, atk_name, def_name]
		_:
			return
	log_lines.append(line)
	print("[TeamMatch] ", line, " | ", scores[0], "-", scores[1])
	if scorer >= 0 and scores[scorer] >= target_score:
		_finish(scorer, "First to %d" % target_score)
		return
	if rep >= max_reps:
		if scores[0] != scores[1]:
			_finish(0 if scores[0] > scores[1] else 1,
				"Most points after %d reps" % max_reps)
		else:
			overtime = true
			ot_rep = 0
			attacking_team = 0 # team 0 receives the first jump ball
			log_lines.append("Tied %d-%d after %d reps — OVERTIME: sudden-death jump balls" % [
				scores[0], scores[1], max_reps])
			print("[TeamMatch] ", log_lines[-1])

## A jump ball, judged off the shared core (STATS_SYSTEM.md Part 2):
## Mitts / Catch-Hands is the stat - reach and holding on through
## contact - with Shake / Agility as the get-there share. (This
## replaces the old Agility + Power proxy the 7-stat line forced.)
## Static and seedless so the headless test can check the pure math.
static func jump_ball_points(stats: Dictionary) -> int:
	return int(stats.get("Catch", 0)) + int(round(float(stats.get("Agility", 0)) * 0.5))

## Resolve a jump ball from the two girls' stat lines. A razor-thin
## margin is a dead ball — nobody secures it.
## Returns "catch" | "stop" | "dead".
func resolve_jump_ball() -> String:
	var atk := girl_stats(String(_pairing["attacker"].get("name", "")))
	var def := girl_stats(String(_pairing["defender"].get("name", "")))
	var atk_catch := jump_ball_points(atk) + _rng.randi_range(-12, 12)
	var def_catch := jump_ball_points(def) + _rng.randi_range(-12, 12)
	var margin := atk_catch - def_catch
	if margin > 8:
		return "catch"
	if margin < -8:
		return "stop"
	return "dead"

## Report a jump-ball result in overtime: "catch" (attacking team
## wins), "stop" (defending team wins), "dead" (replay it).
func report_jump_ball(result: String) -> void:
	if phase != "live" or not overtime or _pairing.is_empty():
		return
	var atk_team: int = _pairing["attacker_team"]
	var def_team: int = _pairing["defender_team"]
	var atk_name := String(_pairing["attacker"].get("name", "?"))
	var def_name := String(_pairing["defender"].get("name", "?"))
	match result:
		"catch":
			var pc := _perf_for(atk_name)
			pc["catches"] = int(pc["catches"]) + 1
			log_lines.append("Jump ball %d: %s comes down with it — match" % [
				ot_rep + 1, atk_name])
			_finish(atk_team, "Overtime — jump ball")
		"stop":
			var ps := _perf_for(def_name)
			ps["stops"] = int(ps["stops"]) + 1
			log_lines.append("Jump ball %d: %s wins it for the defense — match" % [
				ot_rep + 1, def_name])
			_finish(def_team, "Overtime — jump ball")
		"dead":
			ot_rep += 1
			log_lines.append("Jump ball %d of %d: no winner" % [
				ot_rep, OVERTIME_JUMP_BALLS])
			print("[TeamMatch] ", log_lines[-1])
			if ot_rep >= OVERTIME_JUMP_BALLS:
				phase = "finished"
				draw = true
				winner = -1
				win_reason = "No winner after %d jump balls" % OVERTIME_JUMP_BALLS
				log_lines.append("DRAW — " + win_reason)
				print("[TeamMatch] ", log_lines[-1])
			else:
				# The other team attacks the next jump ball.
				attacking_team = 1 - attacking_team

func _finish(winner_team: int, reason: String) -> void:
	phase = "finished"
	winner = winner_team
	win_reason = reason
	log_lines.append("FINAL: %s wins %d-%d (%s)" % [
		team_display(winner_team), scores[0], scores[1], reason])
	print("[TeamMatch] ", log_lines[-1])

## The final (or current) result as one dict.
func result() -> Dictionary:
	return {
		"phase": phase,
		"scores": scores.duplicate(),
		"crowd": crowd.duplicate(),
		"winner": winner,
		"winner_name": team_display(winner) if winner >= 0 else "",
		"draw": draw,
		"win_reason": win_reason,
		"reps_played": rep,
		"overtime": overtime,
		"ot_reps": ot_rep,
		"log": log_lines.duplicate(),
		"perf": perf.duplicate(true),
	}
