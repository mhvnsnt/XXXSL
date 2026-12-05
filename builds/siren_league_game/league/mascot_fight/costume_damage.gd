class_name MascotCostumeDamage
extends RefCounted
## Costume-destruction layer for the mascot brawl (boss's ruling,
## 2026-12-04): a mascot is a COSTUME with a girl underneath — a separate
## performer cast, never a league girl. The costume takes staged damage
## alongside the mascot's HP, tracked per piece the way LeagueMedic
## tracks Wear & Tear parts:
##
##   INTACT -> LOOSE (knocked loose) -> HANGING (by a thread) -> OFF
##
## Two win paths, both always live:
##   1. Straight KO — empty the HP pool (MascotBrawl's original rule).
##      Stripping is NEVER required to win.
##   2. Reveal finish — knock the head piece and the body piece OFF to
##      reveal the performer, then finish her: revealed performers take
##      extra finish pressure and the fight ends on the finish meter.
## At the time cap the decision still reads HP first (brawl rule); the
## costume state is reported either way.
##
## This class is pure logic, like MascotBrawl: the scene feeds it the
## same hits the brawl rolls and plays the events back (hide/detach the
## named piece mesh, swap to the performer model on "revealed").

# Durability is in brawl damage points (brawl hits run ~42-88, signature
# swings x1.5). A strip path is reachable inside the 45 s cap, never free.
const DEFAULT_DURABILITY: Dictionary = {"head": 120, "body": 260, "accessory": 80}
# Once revealed, this much extra damage taken finishes the performer.
const REVEAL_FINISH_AT: float = 200.0
const REVEAL_DAMAGE_MULT: float = 1.5
# Costume integrity % weights (the Wear & Tear-style HUD number).
const KIND_WEIGHT: Dictionary = {"head": 0.30, "body": 0.50, "accessory": 0.20}

var pieces: Array = [] # [{id, name, kind, hp, max_hp, stage}]
var revealed: bool = false
var finish_pressure: float = 0.0
var finished_by_reveal: bool = false
var performer: Dictionary = {} # {status, model, note} — the girl underneath

var _rng := RandomNumberGenerator.new()


## costume_spec: {"pieces": [{id, name, kind, durability?}...],
##                "performer": {status, model, note}}
## With no spec, a standard three-piece costume is assumed
## (head / body / one accessory) so every mascot slot works.
func _init(costume_spec: Dictionary = {}, rng_seed: int = 0) -> void:
	_rng.seed = rng_seed if rng_seed != 0 else 20261204
	performer = costume_spec.get("performer", {
		"status": "PLACEHOLDER — boss picks the performer",
		"model": "",
		"note": "Separate performer cast, not a league girl.",
	})
	var spec_pieces: Array = costume_spec.get("pieces", [])
	if spec_pieces.is_empty():
		spec_pieces = [
			{"id": "head", "name": "costume head", "kind": "head"},
			{"id": "body", "name": "costume body", "kind": "body"},
			{"id": "accessory_1", "name": "accessory", "kind": "accessory"},
		]
	for p in spec_pieces:
		var kind: String = String(p.get("kind", "accessory"))
		var dur: int = int(p.get("durability", DEFAULT_DURABILITY.get(kind, 80)))
		pieces.append({
			"id": String(p.get("id", kind)),
			"name": String(p.get("name", kind)),
			"kind": kind,
			"hp": dur,
			"max_hp": dur,
			"stage": "intact",
		})


## Feed one landed hit. heavy = the brawl's signature swing (those find
## the head, the way helmets come off). Returns event dicts:
##   {"type": "piece_loose"|"piece_hanging"|"piece_off", "piece": id, ...}
##   {"type": "revealed", "performer": {...}}
##   {"type": "reveal_finish"} — the caller ends the fight on this.
func apply_hit(damage: int, heavy: bool = false) -> Array:
	var events: Array = []
	if finished_by_reveal:
		return events
	if revealed:
		finish_pressure += float(damage) * REVEAL_DAMAGE_MULT
		if finish_pressure >= REVEAL_FINISH_AT:
			finished_by_reveal = true
			events.append({"type": "reveal_finish"})
		return events
	var piece: Dictionary = _pick_piece(heavy)
	if piece.is_empty():
		return events
	piece["hp"] = maxi(0, int(piece["hp"]) - damage)
	var frac: float = float(piece["hp"]) / float(maxi(1, int(piece["max_hp"])))
	var new_stage: String = "intact"
	if int(piece["hp"]) <= 0:
		new_stage = "off"
	elif frac <= 0.25:
		new_stage = "hanging"
	elif frac <= 0.55:
		new_stage = "loose"
	if new_stage != String(piece["stage"]):
		piece["stage"] = new_stage
		match new_stage:
			"loose":
				events.append({"type": "piece_loose", "piece": piece["id"], "name": piece["name"]})
			"hanging":
				events.append({"type": "piece_hanging", "piece": piece["id"], "name": piece["name"]})
			"off":
				events.append({"type": "piece_off", "piece": piece["id"], "name": piece["name"]})
				if _is_revealed_now():
					revealed = true
					events.append({"type": "revealed", "performer": performer})
	return events


func _pick_piece(heavy: bool) -> Dictionary:
	var standing: Array = pieces.filter(func(p: Dictionary) -> bool: return int(p["hp"]) > 0)
	if standing.is_empty():
		return {}
	if heavy:
		for p in standing:
			if String(p["kind"]) == "head":
				return p
	# Weighted pick: body takes the most hits, head next, accessories last.
	var roll: float = _rng.randf()
	var want: String = "body" if roll < 0.45 else ("head" if roll < 0.70 else "accessory")
	for p in standing:
		if String(p["kind"]) == want:
			return p
	return standing[_rng.randi_range(0, standing.size() - 1)]


func _is_revealed_now() -> bool:
	# Reveal needs every head piece AND every body piece off her.
	var head_seen: bool = false
	var head_all_off: bool = true
	var body_seen: bool = false
	var body_all_off: bool = true
	for p in pieces:
		match String(p["kind"]):
			"head":
				head_seen = true
				if int(p["hp"]) > 0:
					head_all_off = false
			"body":
				body_seen = true
				if int(p["hp"]) > 0:
					body_all_off = false
	if head_seen and not head_all_off:
		return false
	if body_seen and not body_all_off:
		return false
	return head_seen or body_seen


## The Wear & Tear-style headline number: 100 = costume perfect,
## 0 = everything off her.
func costume_integrity() -> float:
	var total: float = 0.0
	var weight_sum: float = 0.0
	for p in pieces:
		var w: float = float(KIND_WEIGHT.get(String(p["kind"]), 0.2))
		total += w * (float(p["hp"]) / float(maxi(1, int(p["max_hp"]))))
		weight_sum += w
	if weight_sum <= 0.0:
		return 0.0
	return clampf(total / weight_sum, 0.0, 1.0)


func piece_states() -> Array:
	var out: Array = []
	for p in pieces:
		out.append({"id": p["id"], "kind": p["kind"], "stage": p["stage"],
			"hp": p["hp"], "max_hp": p["max_hp"]})
	return out


func state() -> Dictionary:
	return {
		"integrity": costume_integrity(),
		"revealed": revealed,
		"finish_pressure": finish_pressure,
		"finished_by_reveal": finished_by_reveal,
		"performer": performer,
		"pieces": piece_states(),
	}
