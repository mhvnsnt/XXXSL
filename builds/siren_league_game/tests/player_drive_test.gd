extends Node
## Player-driven proof harness for Team Route Battle (needs a display -
## run under xvfb, NOT --headless). Loads the team battle scene with a
## HUMAN on one side (CLI: --mode alphas|hellhounds, default alphas) and
## drives that side with simulated input every frame: steer toward the
## other girl (p1_up + strafe) and press p1_lk (SPACE/J equivalent) on a
## cadence, exactly the inputs a player uses. Saves
## screenshots/player_drive_rep.png mid-match and
## screenshots/player_drive_final.png on the final screen, prints the
## PLAYER-DRIVEN RESULT line, then quits.
## Usage: godot --path . res://tests/player_drive_test.tscn -- --mode alphas

var _scene: Node
var _frames := 0
var _presses := 0
var _shot_mid := false
var _shot_final := false
var _final_wait := 0
var _lk_held := false
var _human_team := 0
var _last_rep := -1
var _presses_this_rep := 0
var _cooldown := 0

func _ready() -> void:
	Engine.time_scale = 2.0
	var args := OS.get_cmdline_user_args()
	for a in args:
		if a == "hellhounds":
			_human_team = 1
	var ps = load("res://league/team_battle/team_battle.tscn")
	if ps == null:
		push_error("player_drive_test: team battle scene failed to load")
		get_tree().quit(3)
		return
	_scene = ps.instantiate()
	add_child(_scene)
	print("player_drive_test: human plays team ", _human_team)

func _save(name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + name + ".png"
	var err := img.save_png(path)
	print("player_drive_test: saved ", path, " err=", err, " size=", img.get_size())

func _release_all() -> void:
	for a in ["p1_up", "p1_down", "p1_left", "p1_right", "p1_lk"]:
		Input.action_release(a)
	_lk_held = false

func _process(_delta: float) -> void:
	_frames += 1
	if _scene == null:
		return
	var rep_phase: String = String(_scene.get("rep_phase"))
	var tm = _scene.get("tm")
	if rep_phase == "run" and tm != null:
		var pairing: Dictionary = _scene.get("_pairing")
		var human_atk: bool = int(pairing.get("attacker_team", -1)) == _human_team
		var human_def: bool = int(pairing.get("defender_team", -1)) == _human_team
		if human_atk or human_def:
			var atk_d: Dictionary = _scene.get("_atk")
			var def_d: Dictionary = _scene.get("_def")
			var me_root: Node3D = (atk_d["root"] if human_atk else def_d["root"]) as Node3D
			var other_root: Node3D = (def_d["root"] if human_atk else atk_d["root"]) as Node3D
			var rep_now: int = int(tm.rep)
			if rep_now != _last_rep:
				_last_rep = rep_now
				_presses_this_rep = 0
				_cooldown = 0
			# Steer straight at the other girl: map the 2D gap onto the
			# p1_* actions (p1_up = -Z downfield, p1_down = +Z upfield).
			# The old harness always held p1_up, which sends a DEFENDER
			# (standing downfield of the runner) AWAY from her — every
			# press then whiffed on angle (>120 deg).
			var gap: Vector2 = Vector2(other_root.position.x - me_root.position.x,
				other_root.position.z - me_root.position.z)
			if gap.x > 0.5:
				Input.action_press("p1_right")
				Input.action_release("p1_left")
			elif gap.x < -0.5:
				Input.action_press("p1_left")
				Input.action_release("p1_right")
			else:
				Input.action_release("p1_left")
				Input.action_release("p1_right")
			if gap.y > 0.5:
				Input.action_press("p1_down")
				Input.action_release("p1_up")
			elif gap.y < -0.5:
				Input.action_press("p1_up")
				Input.action_release("p1_down")
			else:
				Input.action_release("p1_up")
				Input.action_release("p1_down")
			# Range-based press: the defender tackles (or the runner
			# jukes) the moment the gap closes, up to the 3-press
			# budget per rep. A cadence press at low FPS almost never
			# lands inside the window, so press on distance instead.
			var dist: float = me_root.position.distance_to(other_root.position)
			var press_range := 2.5 if human_def else 3.0
			if _cooldown > 0:
				_cooldown -= 1
			if _lk_held:
				Input.action_release("p1_lk")
				_lk_held = false
			elif dist <= press_range and _presses_this_rep < 3 and _cooldown <= 0:
				Input.action_press("p1_lk")
				_presses += 1
				_presses_this_rep += 1
				_cooldown = 20
				_lk_held = true
				print("player_drive_test: PRESS rep=", rep_now,
					" role=", "DEF" if human_def else "ATK",
					" dist=", snappedf(dist, 0.1))
		if not _shot_mid and int(tm.rep) >= 2:
			_save("player_drive_rep")
			_shot_mid = true
	else:
		_release_all()
	if _scene.call("is_finished"):
		_final_wait += 1
		if not _shot_final and _final_wait >= 30:
			_save("player_drive_final")
			_shot_final = true
			print("PLAYER-DRIVEN RESULT: human_team=", _human_team,
				" presses_injected=", _presses,
				" final=", JSON.stringify(tm.result()))
			get_tree().quit(0)
	if _frames > 30000:
		push_error("player_drive_test: timeout")
		get_tree().quit(5)
