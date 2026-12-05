class_name LeagueMedic
extends RefCounted
## The medic system: Wear & Tear state and between-match clearance.
##
## Implements STATS_SYSTEM.md Part 3, decision 7 EXACTLY as decided — this
## class holds the state and the prices; it does not re-decide anything:
##  - fatigue pool sized by the girl's Stamina stat
##  - slams drain the most, hit-sticks next, sprints steady (per-move-class
##    prices, STATS_SYSTEM.md Part 6 note)
##  - under 40% pool, Speed/Agility/Power scale down to -15% at empty
##  - between reps/quarters a chunk returns; between matches a bigger one;
##    across a match DAY wear stacks; a new day refills fully
##  - per-part durability (head / body / legs) wears separately and a worn
##    part slows her (the injury speed-modifier pattern from the 2K study)
##  - NO permanent injuries in v1 — the medic's OUT call lasts one match
##
## The medic check is the gate a mode calls between matches: CLEARED (play
## as normal), LIMITED (plays, scaling applies), OUT (sits this one out).

const PARTS: Array = ["head", "body", "legs"]

# Pool drain per action class, as a fraction of the girl's max pool.
# Prices follow the decided ordering: slams > hit-sticks > grapples > sprints.
const DRAIN: Dictionary = {
	"slam": 0.16,
	"hit_stick": 0.11,
	"grapple": 0.08,
	"throw": 0.08,
	"sprint": 0.05,
	"play": 0.03,
}
const REST_BETWEEN_REPS: float = 0.18   # of max pool, back between reps/quarters
const REST_BETWEEN_MATCHES: float = 0.45 # of max pool, back between matches
const PART_REST_BETWEEN_MATCHES: float = 12.0  # durability points per part
const OUT_PART_FLOOR: float = 25.0      # a part under this = medic says OUT
const LIMITED_PART_FLOOR: float = 50.0  # a part under this = LIMITED
const OUT_POOL_FLOOR: float = 0.15
const LIMITED_POOL_FLOOR: float = 0.40  # matches the decided 40% scaling line

var _girls: Dictionary = {} # id -> {stamina, pool, pool_max, parts{head,body,legs}, day}


func register_girl(girl_id: String, stamina_stat: int) -> void:
	var pool_max: float = float(maxi(1, stamina_stat)) * 10.0
	_girls[girl_id] = {
		"stamina": stamina_stat,
		"pool": pool_max,
		"pool_max": pool_max,
		"parts": {"head": 100.0, "body": 100.0, "legs": 100.0},
		"day": 1,
	}


func has_girl(girl_id: String) -> bool:
	return _girls.has(girl_id)


func pool_fraction(girl_id: String) -> float:
	if not _girls.has(girl_id):
		return 1.0
	var g: Dictionary = _girls[girl_id]
	return clampf(g["pool"] / g["pool_max"], 0.0, 1.0)


## The decided scaling: full speed at/above 40% pool; down to -15% at empty.
## A worn part drags further, per part, at half the pool rate.
func performance_scale(girl_id: String) -> float:
	if not _girls.has(girl_id):
		return 1.0
	var scale: float = 1.0
	var frac: float = pool_fraction(girl_id)
	if frac < LIMITED_POOL_FLOOR:
		scale -= 0.15 * (1.0 - frac / LIMITED_POOL_FLOOR)
	var g: Dictionary = _girls[girl_id]
	var worst_part: float = 100.0
	for p in PARTS:
		worst_part = minf(worst_part, float(g["parts"][p]))
	if worst_part < LIMITED_PART_FLOOR:
		scale -= 0.075 * (1.0 - worst_part / LIMITED_PART_FLOOR)
	return clampf(scale, 0.70, 1.0)


func exert(girl_id: String, action_class: String, times: int = 1) -> void:
	if not _girls.has(girl_id) or not DRAIN.has(action_class):
		return
	var g: Dictionary = _girls[girl_id]
	g["pool"] = maxf(0.0, g["pool"] - g["pool_max"] * DRAIN[action_class] * times)


func damage_part(girl_id: String, part: String, amount: float) -> void:
	if not _girls.has(girl_id) or not PARTS.has(part):
		return
	var g: Dictionary = _girls[girl_id]
	g["parts"][part] = clampf(float(g["parts"][part]) - amount, 0.0, 100.0)


func rest_between_reps(girl_id: String) -> void:
	if not _girls.has(girl_id):
		return
	var g: Dictionary = _girls[girl_id]
	g["pool"] = minf(g["pool_max"], g["pool"] + g["pool_max"] * REST_BETWEEN_REPS)


func rest_between_matches(girl_id: String) -> void:
	if not _girls.has(girl_id):
		return
	var g: Dictionary = _girls[girl_id]
	g["pool"] = minf(g["pool_max"], g["pool"] + g["pool_max"] * REST_BETWEEN_MATCHES)
	for p in PARTS:
		g["parts"][p] = minf(100.0, float(g["parts"][p]) + PART_REST_BETWEEN_MATCHES)


## A new day wipes the slate (decided: wear carries across a day, not days).
func new_day(girl_id: String) -> void:
	if not _girls.has(girl_id):
		return
	var g: Dictionary = _girls[girl_id]
	g["pool"] = g["pool_max"]
	for p in PARTS:
		g["parts"][p] = 100.0
	g["day"] += 1


## THE MEDIC CHECK. Call after rest_between_matches(). OUT lasts one match.
func clearance(girl_id: String) -> Dictionary:
	if not _girls.has(girl_id):
		return {"status": "CLEARED", "reason": "not registered — treated as fresh"}
	var g: Dictionary = _girls[girl_id]
	var worst_part: String = ""
	var worst_val: float = 100.0
	for p in PARTS:
		if float(g["parts"][p]) < worst_val:
			worst_val = float(g["parts"][p])
			worst_part = p
	if worst_val < OUT_PART_FLOOR:
		return {"status": "OUT", "reason": "%s at %d%% — medic holds her out one match" % [worst_part, int(worst_val)]}
	if pool_fraction(girl_id) < OUT_POOL_FLOOR:
		return {"status": "OUT", "reason": "exhausted — medic holds her out one match"}
	if worst_val < LIMITED_PART_FLOOR:
		return {"status": "LIMITED", "reason": "%s worn (%d%%) — cleared with reduced output" % [worst_part, int(worst_val)]}
	if pool_fraction(girl_id) < LIMITED_POOL_FLOOR:
		return {"status": "LIMITED", "reason": "fatigue pool under 40% — cleared with reduced output"}
	return {"status": "CLEARED", "reason": "full go"}


func state(girl_id: String) -> Dictionary:
	if not _girls.has(girl_id):
		return {}
	return (_girls[girl_id] as Dictionary).duplicate(true)
