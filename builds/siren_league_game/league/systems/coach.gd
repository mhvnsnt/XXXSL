class_name LeagueCoach
extends RefCounted
## The coach FUNCTION — play-calling, substitutions, timeouts, morale.
##
## Systems only, per the boss's ruling: the sideline figure, when a mode
## shows one, is an existing roster model — no new models are fetched for
## staff. The decision patterns follow the sim pulls on hand
## (junior-hockey-sim's bench management, GameplayFootball's scenario/AI
## logic — structure donors, MIT/Unlicense families; this code is ours).
##
## A coach is a tendencies profile + the shared state (LeagueMedic for
## stamina/injury, LeagueSeason for score context). Modes call in; the
## coach never reaches into a scene.

# Timeouts available, per sport, as a simple decided table.
const TIMEOUTS: Dictionary = {
	"football": {"per_half": 3},
	"basketball": {"per_game": 6},
	"soccer": {"per_game": 0},
	"fighting": {"per_bout": 0},
	"wrestling": {"per_match": 0},
}

var aggression: float = 0.5        # 0 = plays safe, 1 = all-out
var sub_pool_at: float = 0.35       # pull a girl whose pool drops under this
var protect_worn_parts: bool = true # pull a girl the medic would call LIMITED
var morale: float = 0.0             # -1..1, drifts with results

var _timeouts_used: Dictionary = {}


func _init(tendencies: Dictionary = {}) -> void:
	aggression = clampf(float(tendencies.get("aggression", 0.5)), 0.0, 1.0)
	sub_pool_at = clampf(float(tendencies.get("sub_pool_at", 0.35)), 0.0, 1.0)
	protect_worn_parts = bool(tendencies.get("protect_worn_parts", true))


## Play-calling: a weighted pick that bends with the score and the clock.
## context: {sport, down_by (points behind, + = trailing), late (bool)}
## Returns one of "safe" / "standard" / "aggressive" — the mode maps the
## word to its own playbook.
func call_play(context: Dictionary) -> String:
	var w_safe: float = 1.0 - aggression
	var w_agg: float = aggression
	var w_std: float = 1.0
	var down_by: float = float(context.get("down_by", 0))
	var late: bool = bool(context.get("late", false))
	if down_by > 0.0:
		w_agg += 0.4 + (0.4 if late else 0.0)   # chasing the game: push
		w_safe *= 0.5
	elif down_by < 0.0 and late:
		w_safe += 0.5                            # protecting a late lead
		w_agg *= 0.6
	# morale nudges courage, never decides alone
	w_agg += morale * 0.2
	var total: float = w_safe + w_std + w_agg
	var roll: float = randf() * total
	if roll < w_agg:
		return "aggressive"
	if roll < w_agg + w_std:
		return "standard"
	return "safe"


## Substitutions. players: array of {id, on_field, pool (fraction),
## worst_part (0-100), medic_status}. Returns [{out, in, reason}] — the
## freshest cleared bench girl replaces the most spent field girl, one
## swap per pass so a mode can animate/announce each one.
func decide_substitutions(players: Array) -> Array:
	var swaps: Array = []
	var field: Array = []
	var bench: Array = []
	for p in players:
		if bool(p.get("on_field", false)):
			field.append(p)
		else:
			bench.append(p)
	bench.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		return float(a.get("pool", 0.0)) > float(b.get("pool", 0.0)))
	for p in field:
		var needs_out: bool = false
		var reason: String = ""
		if p.get("medic_status", "CLEARED") == "OUT":
			needs_out = true
			reason = "medic's call"
		elif float(p.get("pool", 1.0)) < sub_pool_at:
			needs_out = true
			reason = "gassed — pool under the coach's line"
		elif protect_worn_parts and p.get("medic_status", "CLEARED") == "LIMITED":
			needs_out = true
			reason = "protecting a worn part"
		if needs_out:
			for b in bench:
				if b.get("medic_status", "CLEARED") != "OUT":
					swaps.append({"out": p["id"], "in": b["id"], "reason": reason})
					bench.erase(b)
					break
	return swaps


func timeouts_left(sport: String, period_key: String = "per_game") -> int:
	var table: Dictionary = TIMEOUTS.get(sport, {})
	if not table.has(period_key):
		# football is tracked per half; everything else per game
		period_key = "per_half" if table.has("per_half") else "per_game"
	var allowed: int = int(table.get(period_key, 0))
	var key: String = sport + ":" + period_key
	return maxi(0, allowed - int(_timeouts_used.get(key, 0)))


func use_timeout(sport: String, period_key: String = "per_game") -> bool:
	if timeouts_left(sport, period_key) <= 0:
		return false
	var table: Dictionary = TIMEOUTS.get(sport, {})
	if not table.has(period_key):
		period_key = "per_half" if table.has("per_half") else "per_game"
	var key: String = sport + ":" + period_key
	_timeouts_used[key] = int(_timeouts_used.get(key, 0)) + 1
	return true


func new_period(sport: String) -> void:
	# football halves reset their timeout count
	_timeouts_used.erase(sport + ":per_half")


## Morale: results move it, it decays toward zero, and it only ever
## nudges (call_play reads it). Win +0.15, loss -0.12, title win +0.3.
func note_result(won: bool, title: bool = false) -> void:
	morale += 0.3 if title else (0.15 if won else -0.12)
	morale = clampf(morale, -1.0, 1.0)


func morale_drift() -> void:
	morale = move_toward(morale, 0.0, 0.02)
