extends "res://league/team_battle/team_battle.gd"
## TEAM ROUTE BATTLE + MASCOT FIGHT — the boss's mini-game
## (MASCOT_FIGHT_SYSTEM.md, project root).
##
## This script EXTENDS team_battle.gd without editing it: TeamMatch
## still owns rotation/scoring, LeagueContest still judges the girls.
## What lives here is the interruption the boss ordered:
##
##   * Either team holds ONE mascot trigger per match (NHL 25 Arcade's
##     Angry Mascot summon + Mutant Football League's one-shot Dirty
##     Trick). Fire it during any live rep — winning or losing.
##   * The rep FREEZES where it stands. Both mascots run in from the
##     sidelines and brawl across the field (MascotBrawl owns HP /
##     damage / KO, on the fighter module's combat fields) until one
##     is knocked out or the 45 s cap decides it on health.
##   * The winner celebrates, earns its team +3 crowd pop and
##     MOMENTUM (+12% girl speed for the next rep — never a match
##     point), the mascots leave, and the frozen rep RESUMES.
##
## Mascots are the back-end fighters registered in
## modules/fighter3d/data/mascot_roster.json.
##
## READY-MADE SOURCES (boss's standing rule — pull, don't hand-build):
##   * Menu, field, camera, score HUD: Team Route Battle's own
##     (this script extends it; nothing re-drawn).
##   * Fight HUD (health bars, names, timer, announcements): the
##     fighter module's own scenes/ui/hud.tscn + fight_hud.gd,
##     instantiated as-is — see the adapter note at the HUD section.
##   * Combat model: the fighter module's CharacterData fields.
##   * Mascot BODIES: hand-built primitives — the one real GAP. No
##     source on hand (repo, pulls, CC0 shelves) carries a pumpkin-
##     head horseman or a skeleton dog; the official mascot-set
##     models swap into the _build_*() slots when they land, and the
##     registry records that per mascot.
##
## Controls: T = your mascot (human side). Demo mode: the AI fires a
## trailing team's trigger, and force-fires at rep 5 if nobody has —
## the full loop runs unattended.

const MASCOT_ROSTER_PATH := "res://modules/fighter3d/data/mascot_roster.json"
const MASCOT_CROWD_POP := 3
const MOMENTUM_BONUS := 1.12

var mascot_phase := "" # "" | enter | fight | celebrate | exit
var mascot_charges: Array = [1, 1] # one trigger per team per match
var mascot_fights_played := 0
var last_mascot_result: Dictionary = {}

var _brawl: MascotBrawl
var _mascot_specs: Array = [] # registry entries for [team slot 0, team slot 1]
var _mascots: Array = [] # built bodies: [{root, swing, pieces}]
var _dropped_pieces: Array = [] # costume nodes knocked OFF, lying on the field
var _mascot_t := 0.0
var _trigger_team := -1
var _winner_team := -1
var _momentum_team := -1
var _momentum_rep := -1
var _girl_team: Dictionary = {} # girl name -> team idx (from lineups)
var _t_prev := false
var _ai_check_t := 0.0
var _swing_t: Array = [0.0, 0.0]
var _knockback: Array = [Vector3.ZERO, Vector3.ZERO]
var _fight_hud: CanvasLayer # the fighter module's own hud.tscn, driven directly
var _fh: Dictionary = {} # cached nodes inside the module HUD
var _fight_banner_done := false

# ---------------------------------------------------------------- setup

func _ready() -> void:
	super._ready()
	_load_mascot_specs()

func _start_match() -> void:
	super._start_match()
	mascot_charges = [1, 1]
	mascot_fights_played = 0
	last_mascot_result = {}
	_momentum_team = -1
	_momentum_rep = -1
	_girl_team.clear()
	for ti in tm.teams.size():
		for girl in tm.teams[ti].get("rotation", []):
			_girl_team[String(girl.get("name", ""))] = ti
	_update_trigger_button()

func _load_mascot_specs() -> void:
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(MASCOT_ROSTER_PATH))
	var by_id: Dictionary = {}
	if parsed is Dictionary:
		for m in parsed.get("mascots", []):
			by_id[String(m.get("id", ""))] = m
	# Slot order follows the fixture: the visiting slot fields the
	# Mythics' Pumpkin Head (the project's showcase mascot), the home
	# HellHounds field Bones. Assignment is data, not code: official
	# mascot models/teams swap in through this registry.
	_mascot_specs = [by_id.get("pumpkin_head", {}), by_id.get("bones", {})]

# ---------------------------------------------------------------- trigger

## Fire a team's mascot trigger. Returns true if the fight started.
## Legal only during a live rep with the match running and no mascot
## fight already on — the same moment the boss described.
func trigger_mascot_fight(team_idx: int) -> bool:
	if tm == null or tm.phase != "live" or rep_phase != "run":
		return false
	if mascot_phase != "" or team_idx < 0 or team_idx > 1:
		return false
	if int(mascot_charges[team_idx]) <= 0:
		return false
	mascot_charges[team_idx] = int(mascot_charges[team_idx]) - 1
	_trigger_team = team_idx
	_winner_team = -1
	_fight_banner_done = false
	_brawl = MascotBrawl.new(_mascot_specs, _seed + 777 + mascot_fights_played * 131)
	_reset_mascot_bodies()
	_ensure_mascot_bodies()
	# Mascots start on their own sidelines, at the frozen action's z.
	var mid_z := 0.0
	if not _atk.is_empty():
		mid_z = ((_atk["root"] as Node3D).position.z
			+ (_def["root"] as Node3D).position.z) * 0.5
	_place_mascot(0, Vector3(-14.5, 0, mid_z - 3.0))
	_place_mascot(1, Vector3(14.5, 0, mid_z + 3.0))
	_knockback = [Vector3.ZERO, Vector3.ZERO]
	_swing_t = [0.0, 0.0]
	mascot_phase = "enter"
	_mascot_t = 0.0
	(_hud["press"] as Button).visible = false
	_set_bars_visible(true)
	_refresh_mascot_bars()
	if _fight_hud != null:
		_fight_hud.call("announce", "MASCOT FIGHT!",
			"%s vs %s" % [String(_mascot_specs[0].get("display_name", "?")),
				String(_mascot_specs[1].get("display_name", "?"))], true)
	var spec: Dictionary = _mascot_specs[team_idx]
	_banner("MASCOT FIGHT! %s sends in %s!" % [
		tm.team_display(team_idx), String(spec.get("display_name", "its mascot"))])
	print("[MascotFight] triggered by ", tm.team_display(team_idx),
		" during rep ", tm.rep)
	_update_trigger_button()
	return true

func _check_triggers(delta: float) -> void:
	# Human: T fires the human team's mascot.
	var t_now := Input.is_key_pressed(KEY_T)
	if t_now and not _t_prev and human_team >= 0:
		trigger_mascot_fight(human_team)
	_t_prev = t_now
	# Demo AI: a trailing team spends its trick; if nobody has by
	# rep 5, team 0 spends it — the loop always shows itself.
	if human_team == -1 and rep_phase == "run" and tm != null and tm.phase == "live":
		_ai_check_t -= delta
		if _ai_check_t <= 0.0:
			_ai_check_t = 0.75
			var s: Array = tm.scores
			for ti in 2:
				if int(mascot_charges[ti]) > 0 and int(s[1 - ti]) - int(s[ti]) >= 2:
					trigger_mascot_fight(ti)
					return
			if tm.rep >= 5 and mascot_fights_played == 0:
				trigger_mascot_fight(0)

# ---------------------------------------------------------------- process

func _process(delta: float) -> void:
	if mascot_phase != "":
		_mascot_process(delta)
		return
	if tm != null and rep_phase == "run":
		_check_triggers(delta)
		if mascot_phase != "":
			_mascot_process(delta)
			return
	super._process(delta)
	_update_trigger_button()

func _mascot_process(delta: float) -> void:
	_mascot_t += delta
	var roots: Array = [(_mascots[0]["root"] as Node3D), (_mascots[1]["root"] as Node3D)]
	match mascot_phase:
		"enter":
			# Both mascots charge to midfield, near the frozen rep.
			var mid := Vector3(0, 0, roots[0].position.z * 0.5 + roots[1].position.z * 0.5)
			var done := true
			for i in 2:
				var target := mid + Vector3(-1.2 if i == 0 else 1.2, 0, 0)
				if _run_mascot_toward(i, target, delta, 6.5):
					done = false
			if done or _mascot_t >= 2.5:
				mascot_phase = "fight"
				_mascot_t = 0.0
				_banner("FIGHT!")
		"fight":
			var dist: float = (roots[0] as Node3D).position.distance_to((roots[1] as Node3D).position)
			# Roam: each mascot hunts the other, drifting around the
			# field instead of standing planted (boss's call).
			for i in 2:
				var foe: Vector3 = (roots[1 - i] as Node3D).position
				var orbit := Vector3(sin(_mascot_t * 0.9 + float(i) * 2.4),
					0, cos(_mascot_t * 0.7 + float(i) * 1.7)) * 1.1
				_run_mascot_toward(i, foe + orbit, delta,
					float(_mascot_specs[i].get("brawl", {}).get("move_speed", 4.4)))
				_face_mascot(i, foe)
			dist = (roots[0] as Node3D).position.distance_to((roots[1] as Node3D).position)
			var events := _brawl.tick(delta, dist)
			for ev in events:
				_play_fight_event(ev)
			_refresh_mascot_bars()
			if _brawl.over:
				_finish_fight()
		"celebrate":
			# Winner hops and spins; the loser stays flat.
			var w := _winner_team
			var wr := roots[w] as Node3D
			wr.position.y = absf(sin(_mascot_t * 9.0)) * 0.35
			(_mascots[w]["root"] as Node3D).rotation.y += delta * 2.4
			if _mascot_t >= 2.2:
				mascot_phase = "exit"
				_mascot_t = 0.0
				_banner("")
		"exit":
			var gone := true
			for i in 2:
				var home := Vector3(-16.5 if i == 0 else 16.5, 0, roots[i].position.z)
				if _run_mascot_toward(i, home, delta, 7.0, true):
					gone = false
			if gone or _mascot_t >= 2.0:
				_end_mascot_fight()
	# Camera follows the brawl.
	var midp: Vector3 = (roots[0].position + roots[1].position) * 0.5
	var target := Vector3(midp.x * 0.4, 5.2, clampf(midp.z + 10.0, 12.0, 21.0))
	_camera.position = _camera.position.lerp(target, 0.05)
	_camera.look_at(Vector3(midp.x * 0.5, 0.9, midp.z - 1.0), Vector3.UP)

func _finish_fight() -> void:
	var res := _brawl.result()
	_winner_team = int(res["winner"]) # mascot slot == team slot in this fixture
	mascot_fights_played += 1
	last_mascot_result = res
	# Rewards (adopted system): crowd pop + next-rep momentum. Never
	# a match point — the score stays the girls' game.
	tm.crowd[_winner_team] = int(tm.crowd[_winner_team]) + MASCOT_CROWD_POP
	_momentum_team = _winner_team
	_momentum_rep = tm.rep + 1
	var line := "Mascot fight: %s beats %s (%s) — %s +%d crowd, momentum next rep" % [
		String(_mascot_specs[_winner_team].get("display_name", "?")),
		String(_mascot_specs[1 - _winner_team].get("display_name", "?")),
		String(res["win_by"]), tm.team_display(_winner_team), MASCOT_CROWD_POP]
	tm.log_lines.append(line)
	print("[MascotFight] ", line, " | HP ", res["hp"])
	_banner("%s WINS THE MASCOT FIGHT!" % String(
		_mascot_specs[_winner_team].get("display_name", "?")).to_upper())
	if _fight_hud != null:
		var headline := "DECISION"
		match String(res["win_by"]):
			"ko":
				headline = "K.O.!"
			"reveal":
				headline = "REVEAL FINISH!"
		_fight_hud.call("announce", headline,
			"%s takes it" % String(
				_mascot_specs[_winner_team].get("display_name", "?")), true)
	# The loser goes flat; the winner's celebration phase starts.
	var loser_root := _mascots[1 - _winner_team]["root"] as Node3D
	loser_root.rotation.x = -PI * 0.5
	loser_root.position.y = 0.25
	mascot_phase = "celebrate"
	_mascot_t = 0.0
	_refresh_hud()

func _end_mascot_fight() -> void:
	for m in _mascots:
		(m["root"] as Node3D).visible = false
	for n in _dropped_pieces:
		(n as Node3D).visible = false
	_set_bars_visible(false)
	_banner("")
	mascot_phase = ""
	_mascot_t = 0.0
	print("[MascotFight] mascots off — rep ", tm.rep, " resumes")
	_update_press_button()
	_update_trigger_button()

func _play_fight_event(ev: Dictionary) -> void:
	match String(ev.get("type", "")):
		"hit":
			var a := int(ev["attacker"])
			_swing_t[a] = 0.28
			var t := int(ev["target"])
			var dir: Vector3 = ((_mascots[t]["root"] as Node3D).position
				- (_mascots[a]["root"] as Node3D).position)
			dir.y = 0
			_knockback[t] = dir.normalized() * 3.4 if dir.length() > 0.05 else Vector3.ZERO
			(_mascots[t]["root"] as Node3D).position.y = 0.12
		"piece_loose":
			# Knocked loose: the piece wobbles on its mount.
			for n in _piece_nodes(ev):
				(n as Node3D).rotation.z += 0.18
			_costume_line(ev, "is knocked loose!")
		"piece_hanging":
			# Hanging by a thread: the piece droops on what's left of it.
			for n in _piece_nodes(ev):
				(n as Node3D).rotation.x += 0.55
				(n as Node3D).position.y -= 0.08
			_costume_line(ev, "hangs by a thread!")
		"piece_off":
			# OFF: the piece leaves the costume and drops on the field.
			for n in _piece_nodes(ev):
				_drop_piece(n as Node3D)
			_costume_line(ev, "comes OFF!")
		"revealed":
			# Head + body are off: the performer stands revealed. Her
			# model is the registry's performer slot (boss's pick);
			# until it lands, the stripped costume frame carries the
			# moment and the banner calls it.
			_banner("THE COSTUME IS STRIPPED — THE PERFORMER IS REVEALED!")
			print("[MascotFight] performer revealed on ",
				String(_mascot_specs[int(ev.get("target", 0))].get("display_name", "?")))
		"ko", "decision", "reveal_finish":
			pass # _finish_fight narrates it

## The built nodes for one costume event's piece (registry piece id on
## the event's target mascot). [] when the body carries no such piece.
func _piece_nodes(ev: Dictionary) -> Array:
	var t := int(ev.get("target", -1))
	if t < 0 or t >= _mascots.size():
		return []
	var pieces: Dictionary = _mascots[t].get("pieces", {})
	return pieces.get(String(ev.get("piece", "")), [])

func _costume_line(ev: Dictionary, tail: String) -> void:
	var t := int(ev.get("target", 0))
	var line := "%s's %s %s" % [
		String(_mascot_specs[t].get("display_name", "The mascot")),
		String(ev.get("name", "costume piece")), tail]
	print("[MascotFight] ", line)
	if tm != null:
		tm.log_lines.append("Mascot fight: " + line)

## A knocked-off piece leaves the costume and lands on the field,
## where it stays until the fight ends (cleanup in _end_mascot_fight;
## bodies are rebuilt fresh for the next fight).
func _drop_piece(n: Node3D) -> void:
	if n == null or n.get_parent() == null:
		return
	var gt := n.global_transform
	n.get_parent().remove_child(n)
	add_child(n)
	n.global_transform = gt
	n.position.y = 0.12
	n.rotation = Vector3(randf_range(-0.6, 0.6), randf_range(0.0, PI),
		randf_range(-0.6, 0.6))
	_dropped_pieces.append(n)

# ---------------------------------------------------------------- momentum

## The mascot winner's edge, applied where Team Battle prices speed:
## its team's girls run faster for the one rep after the fight.
func _speed_of(girl_name: String) -> float:
	var base := super._speed_of(girl_name)
	if _momentum_team >= 0 and tm != null and tm.rep == _momentum_rep \
			and int(_girl_team.get(girl_name, -1)) == _momentum_team:
		return base * MOMENTUM_BONUS
	return base

# ---------------------------------------------------------------- mascot bodies

func _place_mascot(i: int, pos: Vector3) -> void:
	var root := _mascots[i]["root"] as Node3D
	root.visible = true
	root.rotation = Vector3.ZERO
	root.position = pos
	_face_mascot(i, Vector3(0, 0, pos.z))

func _ensure_mascot_bodies() -> void:
	if not _mascots.is_empty():
		return
	_mascots = [_build_pumpkin_head(), _build_bones()]
	for m in _mascots:
		add_child(m["root"])
		(m["root"] as Node3D).visible = false

## Every fight starts in whole costumes: last fight's drooped/dropped
## pieces and flattened loser are discarded and the primitive bodies
## are rebuilt fresh (they are cheap; the official models, when they
## land, reset through their own rest pose the same way).
func _reset_mascot_bodies() -> void:
	for m in _mascots:
		var r := m.get("root", null) as Node3D
		if r != null:
			r.queue_free()
	_mascots = []
	for n in _dropped_pieces:
		(n as Node3D).queue_free()
	_dropped_pieces = []

func _mat(color: Color, emission := 0.0) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_color = color
	m.roughness = 0.85
	if emission > 0.0:
		m.emission_enabled = true
		m.emission = color
		m.emission_energy_multiplier = emission
	return m

func _part(parent: Node3D, mesh: Mesh, mat: Material, pos: Vector3,
		rot := Vector3.ZERO, scl := Vector3.ONE) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	mi.mesh = mesh
	if mat != null:
		mi.material_override = mat
	mi.position = pos
	mi.rotation = rot
	mi.scale = scl
	parent.add_child(mi)
	return mi

func _mascot_label(root: Node3D, text: String, y: float) -> void:
	var label := Label3D.new()
	label.text = text
	label.pixel_size = 0.008
	label.font_size = 52
	label.modulate = Color(1, 1, 1)
	label.outline_size = 10
	label.outline_modulate = Color(0, 0, 0, 0.85)
	label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	label.position.y = y
	root.add_child(label)

## The Mythics' main mascot: a headless figure in a horseman's coat,
## carrying its big pumpkin head under one arm. The pumpkin + arm are
## the swing group.
func _build_pumpkin_head() -> Dictionary:
	var root := Node3D.new()
	var coat := _mat(Color(0.09, 0.11, 0.09))
	var cloth := _mat(Color(0.13, 0.10, 0.16))
	var torso := BoxMesh.new()
	torso.size = Vector3(0.62, 0.95, 0.36)
	var torso_n := _part(root, torso, coat, Vector3(0, 1.08, 0))
	var skirt := CylinderMesh.new()
	skirt.top_radius = 0.30
	skirt.bottom_radius = 0.48
	skirt.height = 0.55
	var skirt_n := _part(root, skirt, coat, Vector3(0, 0.48, 0))
	for side in [-1.0, 1.0]:
		var leg := CylinderMesh.new()
		leg.top_radius = 0.09
		leg.bottom_radius = 0.08
		leg.height = 0.5
		_part(root, leg, cloth, Vector3(0.15 * side, 0.25, 0))
		var boot := BoxMesh.new()
		boot.size = Vector3(0.16, 0.1, 0.3)
		_part(root, boot, _mat(Color(0.05, 0.04, 0.04)), Vector3(0.15 * side, 0.05, 0.05))
	# Collar where the head should be — and no head on it.
	var collar := TorusMesh.new()
	collar.inner_radius = 0.13
	collar.outer_radius = 0.22
	_part(root, collar, _mat(Color(0.35, 0.08, 0.06)), Vector3(0, 1.60, 0),
		Vector3(PI * 0.5, 0, 0))
	var stub := CylinderMesh.new()
	stub.top_radius = 0.09
	stub.bottom_radius = 0.11
	stub.height = 0.14
	_part(root, stub, cloth, Vector3(0, 1.58, 0))
	# Left arm hangs; right arm + pumpkin form the swing group.
	var arm_l := CylinderMesh.new()
	arm_l.top_radius = 0.07
	arm_l.bottom_radius = 0.06
	arm_l.height = 0.72
	var arm_l_n := _part(root, arm_l, coat, Vector3(-0.42, 1.12, 0), Vector3(0, 0, 0.25))
	var swing := Node3D.new()
	swing.position = Vector3(0.38, 1.48, 0)
	root.add_child(swing)
	var arm_r := CylinderMesh.new()
	arm_r.top_radius = 0.07
	arm_r.bottom_radius = 0.06
	arm_r.height = 0.62
	var arm_r_n := _part(swing, arm_r, coat, Vector3(0.10, -0.26, 0), Vector3(0, 0, -0.35))
	var pumpkin := SphereMesh.new()
	pumpkin.radius = 0.36
	pumpkin.height = 0.62
	var pk := _part(swing, pumpkin, _mat(Color(0.95, 0.45, 0.08), 0.25),
		Vector3(0.22, -0.52, 0.02))
	# Carved face: two eyes + a grin, dark against the glow.
	var face_mat := _mat(Color(0.08, 0.03, 0.0))
	for side in [-1.0, 1.0]:
		var eye := BoxMesh.new()
		eye.size = Vector3(0.09, 0.07, 0.03)
		_part(pk, eye, face_mat, Vector3(0.13 * side, 0.06, 0.33))
	var grin := BoxMesh.new()
	grin.size = Vector3(0.3, 0.06, 0.03)
	_part(pk, grin, face_mat, Vector3(0, -0.12, 0.32))
	var stem := CylinderMesh.new()
	stem.top_radius = 0.035
	stem.bottom_radius = 0.05
	stem.height = 0.16
	_part(pk, stem, _mat(Color(0.16, 0.25, 0.08)), Vector3(0, 0.36, 0), Vector3(0.3, 0, 0.2))
	_mascot_label(root, "PUMPKIN HEAD", 2.15)
	# Costume piece map (registry ids in mascot_roster.json): the scene
	# plays MascotCostumeDamage's staged events back on these nodes.
	return {"root": root, "swing": swing, "pieces": {
		"pumpkin": [pk], "coat": [torso_n, skirt_n],
		"gloves": [arm_l_n, arm_r_n]}}

## The HellHounds' mascot: Bones, the skeleton dog off the main logo —
## horned skull, ribcage, bone legs and tail, hellfire eyes. The head
## group is the swing group.
func _build_bones() -> Dictionary:
	var root := Node3D.new()
	var bone := _mat(Color(0.92, 0.89, 0.80))
	var dark := _mat(Color(0.05, 0.05, 0.05))
	var spine := CapsuleMesh.new()
	spine.radius = 0.16
	spine.height = 1.05
	var spine_n := _part(root, spine, bone, Vector3(0, 0.80, -0.05), Vector3(PI * 0.5, 0, 0))
	# Ribcage: three hoops around the spine.
	var ribs: Array = []
	for k in 3:
		var rib := TorusMesh.new()
		rib.inner_radius = 0.20
		rib.outer_radius = 0.27
		ribs.append(_part(root, rib, bone, Vector3(0, 0.80, 0.18 - 0.2 * float(k))))
	# Legs + paws.
	for sx in [-1.0, 1.0]:
		for sz in [-1.0, 1.0]:
			var leg := CylinderMesh.new()
			leg.top_radius = 0.05
			leg.bottom_radius = 0.045
			leg.height = 0.62
			_part(root, leg, bone, Vector3(0.20 * sx, 0.33, 0.28 * sz))
			var paw := BoxMesh.new()
			paw.size = Vector3(0.13, 0.07, 0.2)
			_part(root, paw, bone, Vector3(0.20 * sx, 0.035, 0.28 * sz + 0.03))
	# Tail: three bone segments curling up at the back.
	var tail_segs: Array = []
	var tail_base := Vector3(0, 0.88, -0.55)
	for k in 3:
		var seg := CylinderMesh.new()
		seg.top_radius = 0.04
		seg.bottom_radius = 0.045
		seg.height = 0.22
		tail_segs.append(_part(root, seg, bone, tail_base + Vector3(0, 0.09 * float(k), -0.1 * float(k)),
			Vector3(-0.7 - 0.25 * float(k), 0, 0)))
	# Head group (the swing): neck, skull, snout, horns, fire eyes.
	var head := Node3D.new()
	head.position = Vector3(0, 0.92, 0.52)
	root.add_child(head)
	var neck := CylinderMesh.new()
	neck.top_radius = 0.09
	neck.bottom_radius = 0.11
	neck.height = 0.3
	_part(head, neck, bone, Vector3(0, 0.02, 0.02), Vector3(1.1, 0, 0))
	var skull := SphereMesh.new()
	skull.radius = 0.24
	skull.height = 0.46
	_part(head, skull, bone, Vector3(0, 0.16, 0.16), Vector3.ZERO, Vector3(0.9, 0.95, 1.1))
	var snout := BoxMesh.new()
	snout.size = Vector3(0.2, 0.14, 0.3)
	_part(head, snout, bone, Vector3(0, 0.08, 0.38))
	var jaw := BoxMesh.new()
	jaw.size = Vector3(0.17, 0.05, 0.26)
	_part(head, jaw, bone, Vector3(0, -0.03, 0.36))
	for side in [-1.0, 1.0]:
		var horn := CylinderMesh.new()
		horn.top_radius = 0.0
		horn.bottom_radius = 0.06
		horn.height = 0.34
		_part(head, horn, bone, Vector3(0.17 * side, 0.38, 0.08),
			Vector3(0, 0, -0.5 * side))
		var socket := SphereMesh.new()
		socket.radius = 0.055
		socket.height = 0.11
		_part(head, socket, dark, Vector3(0.10 * side, 0.18, 0.36))
		var fire := SphereMesh.new()
		fire.radius = 0.028
		fire.height = 0.056
		_part(head, fire, _mat(Color(1.0, 0.35, 0.05), 2.2), Vector3(0.10 * side, 0.18, 0.40))
	_mascot_label(root, "BONES", 1.65)
	# Costume piece map (registry ids in mascot_roster.json).
	return {"root": root, "swing": head, "pieces": {
		"skull": [head], "ribcage": [spine_n] + ribs, "tail": tail_segs}}

func _run_mascot_toward(i: int, target: Vector3, delta: float, speed: float,
		ignore_y := false) -> bool:
	var root := _mascots[i]["root"] as Node3D
	var to := target - root.position
	to.y = 0
	var dist := to.length()
	# Knockback + swing animation ride along with locomotion.
	if _knockback[i].length() > 0.1:
		root.position += _knockback[i] * delta
		_knockback[i] = _knockback[i].move_toward(Vector3.ZERO, 14.0 * delta)
	if _swing_t[i] > 0.0:
		_swing_t[i] -= delta
		var sw := _mascots[i]["swing"] as Node3D
		sw.rotation.x = -1.5 * sin((0.28 - _swing_t[i]) / 0.28 * PI)
	else:
		(_mascots[i]["swing"] as Node3D).rotation.x = 0.0
	if dist < 0.35:
		return false
	var step: Vector3 = to.normalized() * minf(speed * delta, dist)
	root.position += step
	root.position.x = clampf(root.position.x, -15.5, 15.5)
	root.position.z = clampf(root.position.z, -19.0, 17.0)
	if not ignore_y and mascot_phase != "celebrate":
		root.position.y = absf(sin(Time.get_ticks_msec() * 0.012 + float(i) * 2.0)) * 0.05
	_face_mascot(i, root.position + to)
	return true

func _face_mascot(i: int, at: Vector3) -> void:
	var root := _mascots[i]["root"] as Node3D
	var to := at - root.position
	to.y = 0
	if to.length() > 0.1:
		root.rotation.y = lerp_angle(root.rotation.y, atan2(to.x, to.z), 0.3)

# ---------------------------------------------------------------- mascot HUD
#
# READY-MADE RULE (boss, standing): no hand-built HUD. The health
# bars, name plates, timer and announcements are the FIGHTER MODULE'S
# OWN fight HUD — modules/fighter3d/scenes/ui/hud.tscn +
# scripts/ui/fight_hud.gd (3d-fighter, MIT) — instantiated as-is with
# its own layout and art. Its public API binds to Fighter objects,
# which mascots are not, so the adapter below drives the scene's own
# named nodes (P1Health/P2Health bars + trails, name labels, timer)
# and calls its public announce()/note()/set_timer_text() — the only
# glue in this file, and the documented gap: if the module grows a
# generic combatant binding, this adapter goes away.

const FIGHT_HUD_SCENE := "res://modules/fighter3d/scenes/ui/hud.tscn"

func _ensure_fight_hud() -> void:
	if _fight_hud != null:
		return
	var ps := load(FIGHT_HUD_SCENE) as PackedScene
	if ps == null:
		push_error("mascot_fight: fighter module HUD failed to load")
		return
	_fight_hud = ps.instantiate() as CanvasLayer
	add_child(_fight_hud)
	_fh["p1_bar"] = _fight_hud.get_node("Margin/Top/P1/P1Bars/P1Health")
	_fh["p1_trail"] = _fight_hud.get_node("Margin/Top/P1/P1Bars/P1Trail")
	_fh["p2_bar"] = _fight_hud.get_node("Margin/Top/P2/P2Bars/P2Health")
	_fh["p2_trail"] = _fight_hud.get_node("Margin/Top/P2/P2Bars/P2Trail")
	_fh["p1_name"] = _fight_hud.get_node("Margin/Top/P1/P1Row/P1Name")
	_fh["p2_name"] = _fight_hud.get_node("Margin/Top/P2/P2Row/P2Name")
	# The module's super meters belong to its fighters; mascots have
	# no super meter, so any other ProgressBar in the scene stays off,
	# and so do the meters' SUPER captions.
	for node in _fight_hud.find_children("*", "ProgressBar", true, false):
		if node != _fh["p1_bar"] and node != _fh["p1_trail"] \
				and node != _fh["p2_bar"] and node != _fh["p2_trail"]:
			(node as ProgressBar).visible = false
	for node in _fight_hud.find_children("*", "Label", true, false):
		if (node as Label).text == "SUPER":
			(node as Label).visible = false
	# The module HUD was laid out for its own fight scene's top edge;
	# here Team Battle's score line already lives there, so the whole
	# module Margin drops below it instead of overlapping.
	(_fight_hud.get_node("Margin") as Control).offset_top = 56
	_set_hud_active(false)

func _set_hud_active(v: bool) -> void:
	if _fight_hud == null:
		return
	_fight_hud.visible = v
	_fight_hud.process_mode = Node.PROCESS_MODE_INHERIT if v \
		else Node.PROCESS_MODE_DISABLED

func _set_bars_visible(v: bool) -> void:
	_ensure_fight_hud()
	if _fight_hud == null:
		return
	_set_hud_active(v)
	if v:
		(_fh["p1_name"] as Label).text = String(
			_mascot_specs[0].get("display_name", "?")).to_upper()
		(_fh["p2_name"] as Label).text = String(
			_mascot_specs[1].get("display_name", "?")).to_upper()
		_refresh_mascot_bars()

func _refresh_mascot_bars() -> void:
	if _brawl == null or _fight_hud == null:
		return
	for i in 2:
		var f: Dictionary = _brawl.fighters[i]
		var bar := _fh["p1_bar" if i == 0 else "p2_bar"] as ProgressBar
		var trail := _fh["p1_trail" if i == 0 else "p2_trail"] as ProgressBar
		bar.max_value = int(f["max_hp"])
		bar.value = int(f["hp"])
		trail.max_value = int(f["max_hp"])
		if int(f["hp"]) >= int(trail.value) or trail.value == 0.0:
			trail.value = int(f["hp"])
	_fight_hud.call("set_timer_text", "%d" % maxi(0,
		int(ceil(MascotBrawl.TIME_CAP - _brawl.elapsed))))

## Availability of the human's trigger rides Team Battle's own score
## line (see _refresh_hud below) — no hand-built button or chrome.
func _update_trigger_button() -> void:
	pass # state is read live by _refresh_hud; nothing to rebuild

## Team Battle's score line, plus the mascot line: trigger state for
## the human side, or the running mascot score during a fight.
func _refresh_hud() -> void:
	super._refresh_hud()
	if _hud.is_empty() or tm == null:
		return
	var extra := ""
	if mascot_phase != "" and _brawl != null:
		extra = "MASCOT FIGHT — %s %d · %s %d" % [
			String(_mascot_specs[0].get("display_name", "?")),
			int(_brawl.fighters[0]["hp"]),
			String(_mascot_specs[1].get("display_name", "?")),
			int(_brawl.fighters[1]["hp"])]
	elif human_team >= 0 and tm.phase == "live" \
			and int(mascot_charges[human_team]) > 0:
		extra = "MASCOT READY — PRESS T"
	elif human_team >= 0 and tm.phase == "live":
		extra = "MASCOT SPENT"
	if extra != "":
		var score := _hud["score"] as Label
		score.text += "\n" + extra
