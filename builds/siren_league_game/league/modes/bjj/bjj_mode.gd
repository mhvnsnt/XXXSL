class_name BjjMode
extends Node3D
## BJJ match controller for XXXSL (staging: bjj-mode/mode/, lands beside
## league/ in siren_league_game). Thin glue over existing parts, no scratch
## systems:
##  - positions / transitions / submissions / contest rule: the existing
##    league/grapple_graph.json (14 positions, 70 transitions, 21 subs).
##    This file adds NO positions or moves of its own.
##  - rules shape: combat-disciplines/MODES-MAP.md section 4 (mat, tap or
##    points, one clock 5-10 min by belt, IBJJF-style points after 3 s
##    stabilization, advantages, penalties).
##  - stats: LeagueStats core names (Mass/Power/Speed/Agility/Grapple/
##    Stamina). Stamina pool sized Stamina*10 like LeagueMedic; an injected
##    LeagueMedic (duck-typed) is mirrored via exert(..., "grapple").
##  - limb states: ANATOMY-INJURY-SYSTEM-2026-12-11.md section 3 parts and
##    fresh -> hurt -> torn -> broken_dislocated states. Hook interface:
##    an injected anatomy object with apply_submission_torque() /
##    apply_contact_impulse() receives the same events; without one, the
##    local damage numbers here are the record.
##  - physics: HOOK ONLY. transition_impulse / contact_impulse /
##    submission_torque payloads are emitted for the active-ragdoll /
##    spring-bone layer. No ragdoll is simulated or claimed here.
##  - clips: GrappleMap lookup from bjj_mode.json clip_lookup (generated
##    from combat-gaps-fix/worker-b/mapping-result.json). pose_backed means
##    a mapped GrappleMap example exists; godot_clip_owed stays true until
##    the animation lane lands a retargeted clip. Nothing here plays a clip.
##
## Role model: the graph is written attacker/defender. In a two-fighter
## match the state carries top_id / bottom_id ("" when neutral) plus
## initiative_id for neutral nodes. A transition's actor is resolved from
## the current roles: default actor = top (or initiative when neutral);
## actor == "defender" in the graph = the other fighter (the bottom/guard
## player in ground nodes). Sweeps flip top/bottom; escapes keep the
## escaper on bottom when they land in a guard/half/turtle node.

signal match_started(a_id: String, b_id: String)
signal position_changed(from_pos: String, to_pos: String, actor_id: String)
signal points_awarded(fighter_id: String, points: int, kind: String)
signal advantage_awarded(fighter_id: String, reason: String)
signal penalty_given(fighter_id: String, penalties: int)
signal submission_locked(attacker_id: String, defender_id: String, hold: String)
signal submission_escaped(defender_id: String, hold: String)
signal limb_state_changed(fighter_id: String, part: String, state: String)
signal transition_impulse(payload: Dictionary)
signal contact_impulse(payload: Dictionary)
signal submission_torque(payload: Dictionary)
signal camera_preset_changed(preset_name: String, preset: Dictionary)
signal match_finished(result: Dictionary)

enum Phase { IDLE, LIVE, SUBMISSION_LOCKED, FINISHED }

const NEUTRAL_POSITIONS: Array = ["standing", "clinch", "scramble", "leg_entanglement"]
# guard_top and guard_bottom are the same physical guard written from the
# two perspectives (top passes/sweeps-against in one, bottom submissions in
# the other). In a two-fighter match both option sets are live at once, so
# transition lookup unions the two nodes whenever either is current.
const GUARD_ALIAS: Array = ["guard_top", "guard_bottom"]

var _cfg: Dictionary = {}
var _graph: Dictionary = {}
var _positions: Dictionary = {} # id -> position dict
var _rng := RandomNumberGenerator.new()
var _hooks: Dictionary = {} # hook name -> Callable
var _medic: Variant = null # duck-typed LeagueMedic, optional mirror
var _anatomy: Variant = null # duck-typed anatomy system, optional

var phase: int = Phase.IDLE
var position_id: String = "standing"
var top_id: String = ""
var bottom_id: String = ""
var initiative_id: String = ""
var belt: String = "white"
var gi: bool = true
var clock_seconds: float = 0.0
var elapsed_seconds: float = 0.0
var result: Dictionary = {}
var log: Array = []

var _fighters: Dictionary = {} # id -> fighter dict
var _order: Array = [] # [a_id, b_id]
var _pending_points: Array = [] # {fighter, points, kind, position, due_in}
var _locked: Dictionary = {} # {attacker, defender, hold, from_position, window_left, target_part}
var _camera_preset_name: String = ""


# ---------------------------------------------------------------- setup

## Load config + graph from files. Paths may be res:// (landed layout:
## res://league/modes/bjj/bjj_mode.json + res://league/grapple_graph.json)
## or absolute filesystem paths (staging / headless checks).
func load_from_files(config_path: String, graph_path: String, seed_value: int = 1) -> bool:
	var cfg: Variant = _read_json(config_path)
	var graph: Variant = _read_json(graph_path)
	if not (cfg is Dictionary) or not (graph is Dictionary):
		push_error("BjjMode: could not load config/graph JSON")
		return false
	setup(cfg, graph, seed_value)
	return true


func setup(config: Dictionary, graph: Dictionary, seed_value: int = 1) -> void:
	_cfg = config
	_graph = graph
	_positions.clear()
	for p in _graph.get("positions", []):
		_positions[String(p.get("id", ""))] = p
	_rng.seed = seed_value


func _read_json(path: String) -> Variant:
	if not FileAccess.file_exists(path):
		return null
	return JSON.parse_string(FileAccess.get_file_as_string(path))


## Optional mirrors/hooks. medic: LeagueMedic-shaped (register_girl/exert).
## anatomy: apply_submission_torque(fighter, part, amount) and/or
## apply_contact_impulse(fighter, part, magnitude).
func set_medic(medic: Variant) -> void:
	_medic = medic


func set_anatomy(anatomy: Variant) -> void:
	_anatomy = anatomy


## Physics/camera hook consumers: names in bjj_mode.json physics_hooks.
func register_hook(hook_name: String, callable: Callable) -> void:
	_hooks[hook_name] = callable


func _fire_hook(hook_name: String, payload: Dictionary) -> void:
	if _hooks.has(hook_name):
		(_hooks[hook_name] as Callable).call(payload)


# ---------------------------------------------------------------- match

## a/b: {id, name, stats:{Mass,Power,Speed,Agility,Grapple,Stamina}}
## opts: {belt, gi, duration_seconds} - duration overrides belt clock.
func start_match(a: Dictionary, b: Dictionary, opts: Dictionary = {}) -> void:
	belt = String(opts.get("belt", _cfg.get("default_belt", "white")))
	gi = bool(opts.get("gi", true))
	var clocks: Dictionary = _cfg.get("belt_clock_seconds", {})
	clock_seconds = float(opts.get("duration_seconds",
			clocks.get(belt, 300.0)))
	elapsed_seconds = 0.0
	_fighters.clear()
	_order = [String(a.get("id", "a")), String(b.get("id", "b"))]
	for f in [a, b]:
		var fid := String(f.get("id", ""))
		var stats: Dictionary = f.get("stats", {})
		var pool_max := float(maxi(1, int(stats.get("Stamina", 50)))) * 10.0
		var limbs: Dictionary = {}
		for part in _cfg.get("anatomy", {}).get("parts", []):
			limbs[String(part)] = {"damage": 0.0, "state": "fresh"}
		_fighters[fid] = {
			"id": fid, "name": String(f.get("name", fid)), "stats": stats,
			"points": 0, "advantages": 0, "penalties": 0,
			"pool": pool_max, "pool_max": pool_max, "limbs": limbs,
		}
		if _medic != null and _medic.has_method("register_girl"):
			_medic.register_girl(fid, int(stats.get("Stamina", 50)))
	position_id = "standing"
	top_id = ""
	bottom_id = ""
	initiative_id = _order[0]
	_pending_points.clear()
	_locked.clear()
	result.clear()
	log.clear()
	phase = Phase.LIVE
	_update_camera_preset()
	match_started.emit(_order[0], _order[1])


func fighter(fid: String) -> Dictionary:
	return (_fighters.get(fid, {}) as Dictionary).duplicate(true)


func other_id(fid: String) -> String:
	return _order[1] if fid == _order[0] else _order[0]


func state_snapshot() -> Dictionary:
	var snap := {
		"phase": ["idle", "live", "submission_locked", "finished"][phase],
		"position": position_id, "top": top_id, "bottom": bottom_id,
		"initiative": initiative_id, "belt": belt, "gi": gi,
		"clock_seconds": clock_seconds, "elapsed_seconds": elapsed_seconds,
		"camera_preset": _camera_preset_name,
		"pending_points": _pending_points.duplicate(true),
		"locked": _locked.duplicate(true),
		"result": result.duplicate(true),
		"fighters": {},
	}
	for fid in _order:
		snap["fighters"][fid] = fighter(fid)
	return snap


# ------------------------------------------------------- graph / legality

func positions() -> Array:
	return _graph.get("positions", [])


func transitions() -> Array:
	return _graph.get("transitions", [])


func _actor_id_for(t: Dictionary) -> String:
	var protagonist := top_id
	if protagonist == "":
		protagonist = initiative_id
	if String(t.get("actor", "attacker")) == "defender":
		return other_id(protagonist)
	return protagonist


func _is_legal(t: Dictionary) -> bool:
	if _cfg.get("illegal_transition_types", []).has(String(t.get("type", ""))):
		return false
	if String(t.get("name", "")).to_lower().contains("heel hook"):
		var legal_belts: Array = _cfg.get(
				"heel_hook_legal_belts_gi" if gi else "heel_hook_legal_belts_nogi", [])
		if not legal_belts.has(belt):
			return false
	return true


## Legal transitions from the current position, enriched with actor,
## contest probability, points preview and the GrappleMap clip lookup.
func legal_transitions() -> Array:
	var out: Array = []
	if phase != Phase.LIVE:
		return out
	for t in transitions():
		if not _from_nodes().has(String(t.get("from", ""))) or not _is_legal(t):
			continue
		var e: Dictionary = (t as Dictionary).duplicate(true)
		e["actor_id"] = _actor_id_for(t)
		e["probability"] = contest_probability(t)
		e["points_preview"] = _points_for(t)
		e["clip"] = clip_lookup_for(t)
		out.append(e)
	return out


func _from_nodes() -> Array:
	return GUARD_ALIAS if GUARD_ALIAS.has(position_id) else [position_id]


func find_transition(transition_name: String) -> Dictionary:
	for t in transitions():
		if _from_nodes().has(String(t.get("from", ""))) \
				and String(t.get("name", "")) == transition_name:
			return t
	return {}


## GrappleMap clip lookup for one graph transition (config clip_lookup).
func clip_lookup_for(t: Dictionary) -> Dictionary:
	var key := "%s->%s:%s" % [t.get("from", ""), t.get("to", ""), t.get("name", "")]
	var table: Dictionary = _cfg.get("clip_lookup", {}).get("transitions", {})
	if table.has(key):
		return (table[key] as Dictionary).duplicate(true)
	return {"from": t.get("from", ""), "to": t.get("to", ""),
			"name": t.get("name", ""), "grapplemap_example": "",
			"pose_backed": false, "clip_owed": true, "godot_clip_owed": true}


# ---------------------------------------------------------------- contest

func _stat(fid: String, stat_name: String) -> float:
	return float(_fighters[fid]["stats"].get(stat_name, 50.0))


func _stamina_fraction(fid: String) -> float:
	var f: Dictionary = _fighters[fid]
	return clampf(float(f["pool"]) / maxf(1.0, float(f["pool_max"])), 0.0, 1.0)


func _worst_limb_penalty(fid: String) -> float:
	var penalties: Dictionary = _cfg.get("anatomy", {}).get("state_contest_penalty", {})
	var worst := 0.0
	for part in _fighters[fid]["limbs"]:
		var st := String(_fighters[fid]["limbs"][part]["state"])
		worst = maxf(worst, float(penalties.get(st, 0.0)))
	return worst


## The graph's resolution rule, by transition type (config contest.diff_by_type):
## takedowns/entries/sweeps Grapple vs Mass, passes/transitions/submissions
## Grapple vs Grapple, escapes Agility vs Mass, counters Speed+Agility.
func contest_probability(t: Dictionary) -> float:
	var actor := _actor_id_for(t)
	var other := other_id(actor)
	var contest: Dictionary = _cfg.get("contest", {})
	var diff_kind := String(contest.get("diff_by_type", {}).get(
			String(t.get("type", "")), "grapple_vs_mass"))
	var diff := 0.0
	match diff_kind:
		"grapple_vs_mass":
			diff = _stat(actor, "Grapple") - _stat(other, "Mass")
		"grapple_vs_grapple":
			diff = _stat(actor, "Grapple") - _stat(other, "Grapple")
		"agility_vs_mass":
			diff = _stat(actor, "Agility") - _stat(other, "Mass")
		"speed_agility_vs_speed_agility":
			diff = (_stat(actor, "Speed") + _stat(actor, "Agility")) \
					- (_stat(other, "Speed") + _stat(other, "Agility"))
	var p := float(t.get("base_rate", 0.5)) \
			+ float(contest.get("coefficient_per_stat_point", 0.008)) * diff
	var stam_mod := float(contest.get("stamina_modifier_max", 0.1))
	p += stam_mod * (_stamina_fraction(actor) - _stamina_fraction(other))
	p -= _worst_limb_penalty(actor)
	return clampf(p, float(contest.get("p_min", 0.02)),
			float(contest.get("p_max", 0.97)))


func _drain(fid: String, fraction: float) -> void:
	var f: Dictionary = _fighters[fid]
	f["pool"] = maxf(0.0, float(f["pool"]) - float(f["pool_max"]) * fraction)


func _drain_for_attempt(t: Dictionary, actor: String) -> void:
	var stam: Dictionary = _cfg.get("stamina", {})
	var ttype := String(t.get("type", ""))
	_drain(actor, float(stam.get("drain_actor", {}).get(ttype, 0.03)))
	_drain(other_id(actor), float(stam.get("drain_other", {}).get(ttype, 0.02)))
	if _medic != null and _medic.has_method("exert"):
		_medic.exert(actor, "grapple")
		_medic.exert(other_id(actor), "grapple")


# ---------------------------------------------------------------- scoring

## IBJJF-style points a successful transition earns (pending stabilization).
## Returns {kind, points} or {} for no score.
func _points_for(t: Dictionary) -> Dictionary:
	var pts: Dictionary = _cfg.get("points", {})
	var ttype := String(t.get("type", ""))
	var to := String(t.get("to", ""))
	if ttype == "takedown":
		return {"kind": "takedown", "points": int(pts.get("takedown", 2))}
	if ttype == "sweep":
		return {"kind": "sweep", "points": int(pts.get("sweep", 2))}
	if ttype == "pass" and _cfg.get("pass_points_destinations", []).has(to):
		return {"kind": "guard_pass", "points": int(pts.get("guard_pass", 3))}
	if to == "mount" and position_id != "mount":
		return {"kind": "mount", "points": int(pts.get("mount", 4))}
	if to == "back_control" and position_id != "back_control":
		return {"kind": "back_control", "points": int(pts.get("back_control", 4))}
	if to == "knee_on_belly" and position_id != "knee_on_belly":
		return {"kind": "knee_on_belly", "points": int(pts.get("knee_on_belly", 2))}
	return {}


func _award_advantage(fid: String, reason: String) -> void:
	_fighters[fid]["advantages"] = int(_fighters[fid]["advantages"]) + 1
	advantage_awarded.emit(fid, reason)
	log.append({"event": "advantage", "fighter": fid, "reason": reason,
			"at": elapsed_seconds})


## Pending points die into an advantage if the position changes first
## (near-score), per the 3 s stabilization rule.
func _flush_pending_as_advantages() -> void:
	for p in _pending_points:
		_award_advantage(String(p["fighter"]),
				"near %s, not stabilized" % p["kind"])
	_pending_points.clear()


func add_penalty(fid: String, reason: String = "stalling") -> void:
	if phase == Phase.FINISHED or not _fighters.has(fid):
		return
	_fighters[fid]["penalties"] = int(_fighters[fid]["penalties"]) + 1
	penalty_given.emit(fid, int(_fighters[fid]["penalties"]))
	log.append({"event": "penalty", "fighter": fid, "reason": reason,
			"at": elapsed_seconds})
	if int(_fighters[fid]["penalties"]) >= int(_cfg.get("penalties_to_dq", 4)):
		_finish(other_id(fid), "disqualification", reason)


# ------------------------------------------------------------- transitions

## Attempt a named transition from the current position. forced_roll in
## [0,1) overrides the seeded RNG (deterministic tests / replays).
func attempt_transition(transition_name: String, forced_roll: float = -1.0) -> Dictionary:
	if phase != Phase.LIVE:
		return {"ok": false, "error": "match not live"}
	var t := find_transition(transition_name)
	if t.is_empty():
		return {"ok": false, "error": "no transition '%s' from '%s'"
				% [transition_name, position_id]}
	if not _is_legal(t):
		return {"ok": false, "error": "'%s' is illegal in BJJ (%s belt, %s)"
				% [transition_name, belt, "gi" if gi else "no-gi"]}
	var actor := _actor_id_for(t)
	var other := other_id(actor)
	var p := contest_probability(t)
	var roll := forced_roll if forced_roll >= 0.0 else _rng.randf()
	_drain_for_attempt(t, actor)
	var success := roll < p
	var out := {"ok": true, "transition": transition_name, "actor": actor,
			"from": position_id, "to": String(t.get("to", "")),
			"type": String(t.get("type", "")), "probability": p,
			"roll": roll, "success": success, "clip": clip_lookup_for(t)}
	_emit_impulse(t, actor, other, success)
	if success:
		_apply_success(t, actor, out)
	else:
		_apply_failure(t, actor, p, roll, out)
	log.append(out.duplicate(true))
	return out


func _apply_success(t: Dictionary, actor: String, out: Dictionary) -> void:
	var to := String(t.get("to", ""))
	if String(t.get("type", "")) == "submission" or to == "submission":
		_lock_submission(t, actor, out)
		return
	var scoring := _points_for(t)
	_flush_pending_as_advantages()
	_move_to(to, t, actor)
	if not scoring.is_empty():
		_pending_points.append({"fighter": actor,
				"points": int(scoring["points"]), "kind": scoring["kind"],
				"position": to,
				"due_in": float(_cfg.get("stabilization_seconds", 3.0))})
		out["pending_points"] = scoring
	elif String(t.get("type", "")) == "pass" and to == "half_guard":
		_award_advantage(actor, "near guard pass (to half guard)")
		out["advantage"] = true
	out["position"] = position_id
	out["top"] = top_id
	out["bottom"] = bottom_id


func _apply_failure(t: Dictionary, actor: String, p: float, roll: float,
		out: Dictionary) -> void:
	# Near-score advantage: the attempt came within the margin.
	if roll < p + float(_cfg.get("advantage_margin", 0.12)) \
			and String(t.get("type", "")) in ["pass", "submission", "takedown", "sweep"]:
		_award_advantage(actor, "near %s" % t.get("name", ""))
		out["advantage"] = true
	# A stuffed takedown with a graph counter_to lands the shooter in the
	# defender's guard (double-leg counter_to guard_bottom); other failures
	# hold the current position (scramble-back degrade is the wrestling
	# modes' flavour, BJJ keeps the position and the clock runs).
	var counter_to := String(t.get("counter_to", ""))
	if counter_to != "":
		_flush_pending_as_advantages()
		# Actor ends on top inside the other fighter's guard.
		_set_roles_for(counter_to, actor, other_id(actor), t)
		_change_position(counter_to, actor)
		out["countered_to"] = counter_to
	out["position"] = position_id


func _move_to(to: String, t: Dictionary, actor: String) -> void:
	var other := other_id(actor)
	var ttype := String(t.get("type", ""))
	if NEUTRAL_POSITIONS.has(to):
		top_id = ""
		bottom_id = ""
		initiative_id = actor
	elif ttype == "sweep":
		top_id = actor
		bottom_id = other
	elif to == "guard_bottom":
		# Guard pull / reguard / upa: actor is the guard (bottom) player,
		# unless a sweep put them on top (handled above).
		bottom_id = actor
		top_id = other
	elif to == "guard_top":
		top_id = actor
		bottom_id = other
	elif String(t.get("actor", "attacker")) == "defender" and ttype == "escape":
		# Escape into half guard / turtle: escaper stays bottom.
		bottom_id = actor
		top_id = other
	else:
		top_id = actor
		bottom_id = other
	initiative_id = top_id if top_id != "" else actor
	_change_position(to, actor)


func _set_roles_for(to: String, top: String, bottom: String, _t: Dictionary) -> void:
	if NEUTRAL_POSITIONS.has(to):
		top_id = ""
		bottom_id = ""
	else:
		top_id = top
		bottom_id = bottom
	initiative_id = top if top != "" else bottom


func _change_position(to: String, actor: String) -> void:
	var from := position_id
	position_id = to
	_update_camera_preset()
	position_changed.emit(from, to, actor)


## Out of bounds: restart in the middle in the same position (MODES-MAP).
func reset_to_center() -> void:
	log.append({"event": "reset_to_center", "position": position_id,
			"at": elapsed_seconds})
	_update_camera_preset(true)


# -------------------------------------------------------------- submission

func _target_part(hold: String) -> String:
	var table: Dictionary = _cfg.get("anatomy", {}).get(
			"submission_target_part_by_keyword", {})
	var lower := hold.to_lower()
	for keyword in table:
		if lower.contains(String(keyword)):
			return String(table[keyword])
	return "spine_neck"


func _lock_submission(t: Dictionary, actor: String, out: Dictionary) -> void:
	var defender := other_id(actor)
	var hold := String(t.get("name", "submission"))
	_locked = {"attacker": actor, "defender": defender, "hold": hold,
			"from_position": position_id,
			"window_left": float(_cfg.get("submission", {}).get(
					"escape_window_seconds", 3.0)),
			"target_part": _target_part(hold)}
	phase = Phase.SUBMISSION_LOCKED
	_update_camera_preset()
	submission_locked.emit(actor, defender, hold)
	out["submission_locked"] = true
	out["escape_window_seconds"] = _locked["window_left"]
	out["target_part"] = _locked["target_part"]


## Defender's escape attempt inside the window. One attempt per call;
## the window clock in tick() is the real limit.
func attempt_submission_escape(forced_roll: float = -1.0) -> Dictionary:
	if phase != Phase.SUBMISSION_LOCKED:
		return {"ok": false, "error": "no submission locked"}
	var defender := String(_locked["defender"])
	var attacker := String(_locked["attacker"])
	var sub: Dictionary = _cfg.get("submission", {})
	var p := float(sub.get("escape_base_rate", 0.35)) \
			+ float(_cfg.get("contest", {}).get(
					"coefficient_per_stat_point", 0.008)) \
				* (_stat(defender, "Agility") - _stat(attacker, "Grapple"))
	p += float(_cfg.get("contest", {}).get("stamina_modifier_max", 0.1)) \
			* (_stamina_fraction(defender) - _stamina_fraction(attacker))
	p -= _worst_limb_penalty(defender)
	p = clampf(p, 0.02, 0.97)
	var roll := forced_roll if forced_roll >= 0.0 else _rng.randf()
	_drain(defender, 0.05)
	_drain(attacker, 0.03)
	var out := {"ok": true, "defender": defender, "hold": _locked["hold"],
			"probability": p, "roll": roll, "escaped": roll < p}
	if roll < p:
		var hold := String(_locked["hold"])
		_locked.clear()
		phase = Phase.LIVE
		_flush_pending_as_advantages()
		var to := String(sub.get("escape_to_position", "scramble"))
		_set_roles_for(to, defender, attacker, {})
		initiative_id = defender
		_change_position(to, defender)
		submission_escaped.emit(defender, hold)
		out["position"] = position_id
	log.append(out.duplicate(true))
	return out


## Tap (or verbal/cry-out): ends the match now, beats any score.
func tap(fid: String) -> Dictionary:
	if phase == Phase.FINISHED or not _fighters.has(fid):
		return {"ok": false, "error": "cannot tap now"}
	var hold := String(_locked.get("hold", "tap"))
	_finish(other_id(fid), "submission", hold)
	return {"ok": true, "winner": other_id(fid), "method": "submission",
			"hold": hold}


func _apply_torque(dt: float) -> void:
	if _locked.is_empty():
		return
	var defender := String(_locked["defender"])
	var part := String(_locked["target_part"])
	var amount := float(_cfg.get("submission", {}).get(
			"torque_damage_per_sec", 14.0)) * dt
	var payload := {"fighter": defender, "part": part, "amount": amount,
			"hold": _locked["hold"], "attacker": _locked["attacker"]}
	submission_torque.emit(payload)
	_fire_hook("submission_torque", payload)
	if _anatomy != null and _anatomy.has_method("apply_submission_torque"):
		_anatomy.apply_submission_torque(defender, part, amount)
	_add_limb_damage(defender, part, amount)


func _add_limb_damage(fid: String, part: String, amount: float) -> void:
	var limb: Dictionary = _fighters[fid]["limbs"].get(part, {})
	if limb.is_empty():
		return
	limb["damage"] = clampf(float(limb["damage"]) + amount, 0.0, 100.0)
	var thresholds: Dictionary = _cfg.get("anatomy", {}).get("state_thresholds", {})
	var state := "fresh"
	if float(limb["damage"]) >= float(thresholds.get("broken_dislocated", 85.0)):
		state = "broken_dislocated"
	elif float(limb["damage"]) >= float(thresholds.get("torn", 55.0)):
		state = "torn"
	elif float(limb["damage"]) >= float(thresholds.get("hurt", 25.0)):
		state = "hurt"
	if state != String(limb["state"]):
		limb["state"] = state
		limb_state_changed.emit(fid, part, state)
		_fire_hook("limb_state_changed",
				{"fighter": fid, "part": part, "state": state})


## External measured events (contact impulse / joint overextension from the
## physics layer) enter limb damage through here - no dice-roll injuries.
func apply_contact_impulse(fid: String, part: String, magnitude: float) -> void:
	if not _fighters.has(fid):
		return
	var payload := {"fighter": fid, "part": part, "magnitude": magnitude}
	contact_impulse.emit(payload)
	_fire_hook("contact_impulse", payload)
	if _anatomy != null and _anatomy.has_method("apply_contact_impulse"):
		_anatomy.apply_contact_impulse(fid, part, magnitude)
	_add_limb_damage(fid, part, magnitude)


# ------------------------------------------------------------------- clock

## Advance match time: clock, stabilization, submission window + torque,
## locked/neutral stamina. Deterministic given the same call sequence.
func tick(dt: float) -> void:
	if phase != Phase.LIVE and phase != Phase.SUBMISSION_LOCKED:
		return
	dt = maxf(0.0, dt)
	elapsed_seconds += dt
	clock_seconds = maxf(0.0, clock_seconds - dt)
	# Stabilization: pending points land after the hold.
	var still_pending: Array = []
	for p in _pending_points:
		p["due_in"] = float(p["due_in"]) - dt
		if float(p["due_in"]) <= 0.0:
			var fid := String(p["fighter"])
			_fighters[fid]["points"] = int(_fighters[fid]["points"]) \
					+ int(p["points"])
			points_awarded.emit(fid, int(p["points"]), String(p["kind"]))
			log.append({"event": "points", "fighter": fid,
					"points": int(p["points"]), "kind": p["kind"],
					"at": elapsed_seconds})
		else:
			still_pending.append(p)
	_pending_points = still_pending
	if phase == Phase.SUBMISSION_LOCKED:
		var stam: Dictionary = _cfg.get("stamina", {})
		_drain(String(_locked["attacker"]),
				float(stam.get("submission_locked_drain_per_sec_actor", 0.008)) * dt)
		_drain(String(_locked["defender"]),
				float(stam.get("submission_locked_drain_per_sec_defender", 0.015)) * dt)
		_apply_torque(dt)
		_locked["window_left"] = float(_locked["window_left"]) - dt
		if float(_locked["window_left"]) <= 0.0:
			# Window gone: tap / referee stoppage. Submission beats score
			# and beats the clock if both run out in the same tick.
			_finish(String(_locked["attacker"]), "submission",
					String(_locked["hold"]))
			return
	elif NEUTRAL_POSITIONS.has(position_id):
		var rec := float(_cfg.get("stamina", {}).get(
				"recovery_per_sec_neutral", 0.0)) * dt
		for fid in _order:
			var f: Dictionary = _fighters[fid]
			f["pool"] = minf(float(f["pool_max"]),
					float(f["pool"]) + float(f["pool_max"]) * rec)
	if clock_seconds <= 0.0:
		_finish_on_points()


func _finish_on_points() -> void:
	var a: Dictionary = _fighters[_order[0]]
	var b: Dictionary = _fighters[_order[1]]
	# Points -> advantages -> fewer penalties -> referee decision (draw
	# here; a human/AI referee pick is a scene-level call, not faked).
	if int(a["points"]) != int(b["points"]):
		_finish(_order[0] if int(a["points"]) > int(b["points"]) else _order[1],
				"points", "")
	elif int(a["advantages"]) != int(b["advantages"]):
		_finish(_order[0] if int(a["advantages"]) > int(b["advantages"])
				else _order[1], "advantages", "")
	elif int(a["penalties"]) != int(b["penalties"]):
		_finish(_order[0] if int(a["penalties"]) < int(b["penalties"])
				else _order[1], "penalties", "")
	else:
		_finish("", "referee_decision", "tied on points/advantages/penalties")


func _finish(winner: String, method: String, detail: String) -> void:
	phase = Phase.FINISHED
	result = {"winner": winner, "method": method, "detail": detail,
			"elapsed_seconds": elapsed_seconds,
			"score": {_order[0]: _score_of(_order[0]),
					_order[1]: _score_of(_order[1])}}
	log.append({"event": "finish", "result": result.duplicate(true)})
	match_finished.emit(result.duplicate(true))


func _score_of(fid: String) -> Dictionary:
	var f: Dictionary = _fighters[fid]
	return {"points": int(f["points"]), "advantages": int(f["advantages"]),
			"penalties": int(f["penalties"])}


# ------------------------------------------------------- physics / camera

func _emit_impulse(t: Dictionary, actor: String, other: String,
		success: bool) -> void:
	var mag := float(_cfg.get("physics_hooks", {}).get(
			"impulse_magnitude_by_type", {}).get(String(t.get("type", "")), 0.5))
	var payload := {"transition": String(t.get("name", "")),
			"type": String(t.get("type", "")), "actor": actor,
			"other": other, "from": position_id, "to": String(t.get("to", "")),
			"success": success, "impulse_magnitude": mag,
			"actor_mass": _stat(actor, "Mass"), "other_mass": _stat(other, "Mass"),
			"hook_only": true}
	transition_impulse.emit(payload)
	_fire_hook("transition_impulse", payload)


## Camera director: framing preset for the current position (submission
## lock overrides to the close preset). Data only; apply_camera moves a
## real Camera3D when the scene hands one over.
func camera_preset() -> Dictionary:
	var cam: Dictionary = _cfg.get("camera", {})
	var name := String(cam.get("preset_by_position", {}).get(
			"submission" if phase == Phase.SUBMISSION_LOCKED else position_id,
			"standing"))
	var preset: Dictionary = (cam.get("presets", {}).get(name, {}) as Dictionary).duplicate(true)
	preset["name"] = name
	preset["position"] = position_id
	return preset


func _update_camera_preset(force: bool = false) -> void:
	var preset := camera_preset()
	if force or String(preset.get("name", "")) != _camera_preset_name:
		_camera_preset_name = String(preset.get("name", ""))
		camera_preset_changed.emit(_camera_preset_name, preset)
		_fire_hook("camera_preset_changed", preset)


## Move an injected Camera3D to the current preset around a focus point
## (the pair's centre on the mat). Instant set; smooth blending over
## preset.blend_seconds is the scene's tween, not faked here.
func apply_camera(camera: Camera3D, focus: Vector3) -> void:
	var preset := camera_preset()
	var off: Array = preset.get("offset", [0.0, 2.2, 6.5])
	camera.global_position = focus + Vector3(
			float(off[0]), float(off[1]), float(off[2]))
	camera.fov = float(preset.get("fov", 50.0))
	camera.look_at(focus + Vector3(0.0, float(preset.get("look_height", 0.5)), 0.0),
			Vector3.UP)
