extends Node
## Player-path playthrough driver (companion to menu_playthrough.gd).
## Drives the game the way a player does: boot to the hub, click TEAM
## ROUTE BATTLE, click a SERIES side, steer + press through two full
## matches with real input actions, use NEXT MATCH on the final panel,
## then BACK TO HUB. Screenshots land in res://screenshots/:
##   pt_hub.png pt_team_pick.png pt_lucia.png pt_mid_match.png
##   pt_final.png pt_series_match2.png pt_final2.png pt_back_hub.png
## Prints PASS/FAIL lines and a PLAYTHROUGH RESULT line; exit code is
## the failure count.

var failures := 0
var _state := "wait_hub"
var _frames := 0
var _wait := 0
var _click_pending: Button = null
var _click_tried_mouse := false
var _presses := 0
var _lk_held := false
var _cooldown := 0
var _last_rep := -1
var _presses_this_rep := 0
var _final_wait := 0
var _shot: Dictionary = {}
var _series_after_m1 := -1

func check(label: String, ok: bool, detail: String = "") -> void:
	print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail != "" else ""))
	if not ok:
		failures += 1

func _ready() -> void:
	Engine.time_scale = 3.0
	print("playthrough: driver ready")

func _save(name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + name + ".png"
	var err := img.save_png(path)
	print("playthrough: saved ", path, " err=", err, " size=", img.get_size())
	_shot[name] = true

func _find_button(root_node: Node, prefix: String) -> Button:
	if root_node == null:
		return null
	for b in root_node.find_children("*", "Button", true, false):
		if (b as Button).text.begins_with(prefix):
			return b as Button
	return null

## Click like a player: a real mouse press+release pushed through the
## viewport at the button's center. If the expected transition has not
## happened after a grace period, _process falls back to emitting the
## pressed signal (the same handler a click reaches) and logs it.
func _click(btn: Button) -> void:
	_click_pending = btn
	_click_tried_mouse = true
	var rect := btn.get_global_rect()
	var center := rect.position + rect.size * 0.5
	var press := InputEventMouseButton.new()
	press.button_index = MOUSE_BUTTON_LEFT
	press.pressed = true
	press.position = center
	get_viewport().push_input(press)
	var release := InputEventMouseButton.new()
	release.button_index = MOUSE_BUTTON_LEFT
	release.pressed = false
	release.position = center
	get_viewport().push_input(release)
	_wait = 0
	print("playthrough: mouse-clicked '", btn.text, "' at ", center)

func _click_fallback_if_stuck(next_state: String) -> bool:
	_wait += 1
	if _click_pending != null and not is_instance_valid(_click_pending):
		_click_pending = null
	if _click_pending != null and _wait > 90:
		print("playthrough: mouse click did not transition; emitting pressed on '",
			_click_pending.text, "'")
		_click_pending.pressed.emit()
		_click_pending = null
		_state = next_state
		_wait = 0
		return true
	return false

func _scene() -> Node:
	return get_tree().current_scene

func _release_all() -> void:
	for a in ["p1_up", "p1_down", "p1_left", "p1_right", "p1_lk"]:
		Input.action_release(a)
	_lk_held = false

## The player_drive_test steering brain: steer the human's girl at the
## other girl, press inside range, 3-press budget per rep.
func _drive(tb: Node) -> void:
	var rep_phase: String = String(tb.get("rep_phase"))
	var tm = tb.get("tm")
	if rep_phase != "run" or tm == null:
		_release_all()
		return
	var pairing: Dictionary = tb.get("_pairing")
	var human_atk: bool = int(pairing.get("attacker_team", -1)) == 0
	var human_def: bool = int(pairing.get("defender_team", -1)) == 0
	if not (human_atk or human_def):
		_release_all()
		return
	var atk_d: Dictionary = tb.get("_atk")
	var def_d: Dictionary = tb.get("_def")
	var me_root: Node3D = (atk_d["root"] if human_atk else def_d["root"]) as Node3D
	var other_root: Node3D = (def_d["root"] if human_atk else atk_d["root"]) as Node3D
	var rep_now: int = int(tm.rep)
	if rep_now != _last_rep:
		_last_rep = rep_now
		_presses_this_rep = 0
		_cooldown = 0
	var gap := Vector2(other_root.position.x - me_root.position.x,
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

func _process(_delta: float) -> void:
	_frames += 1
	if _frames > 150000:
		push_error("playthrough: frame budget exhausted in state " + _state)
		get_tree().quit(9)
		return
	var sc := _scene()
	match _state:
		"wait_hub":
			if sc != null and sc.name == "Hub":
				var label: Label = sc.get_node_or_null("UI/Panel/VBox/RosterLabel")
				if label != null and label.text.begins_with("Roster loaded:"):
					check("hub boots with live roster label", true, label.text)
					_save("pt_hub")
					var btn := _find_button(sc, "TEAM ROUTE BATTLE")
					check("hub TEAM ROUTE BATTLE button found", btn != null)
					if btn != null:
						_click(btn)
						_state = "wait_tb"
		"wait_tb":
			if sc != null and sc.name == "TeamBattle" \
					and String(sc.get("rep_phase")) == "menu":
				_click_pending = null
				check("hub door opened Team Route Battle menu", true)
				_save("pt_team_pick")
				var gate: Dictionary = sc.get("_gate")
				check("roster gate open for full format + series",
					bool(gate.get("full_ok", false)) and bool(gate.get("small_ok", false)),
					JSON.stringify(gate.get("counts", [])))
				var btn := _find_button(sc, "SERIES — Atlanta Alphas")
				check("series button found", btn != null and not btn.disabled)
				if btn != null:
					_click(btn)
					_state = "wait_match"
			elif sc != null and sc.name == "Hub":
				_click_fallback_if_stuck("wait_tb")
		"wait_match":
			if sc != null and sc.name == "TeamBattle" \
					and String(sc.get("rep_phase")) != "menu":
				_click_pending = null
				check("series match 1 started from the menu", true,
					String(sc.get("rep_phase")))
				_state = "drive1"
			elif sc != null and sc.name == "TeamBattle":
				_click_fallback_if_stuck("wait_match")
		"drive1", "drive2":
			if sc == null or sc.name != "TeamBattle":
				return
			_drive(sc)
			var rep_phase: String = String(sc.get("rep_phase"))
			var tm = sc.get("tm")
			if tm != null:
				if not _shot.has("pt_lucia") and int(tm.rep) == 1 and rep_phase == "run":
					var atk: Dictionary = sc.get("_atk")
					check("rep 1 attacker body is a real model (Lucia GLB)",
						atk.get("model") != null)
					var lucia_ap = atk.get("anim")
					check("Lucia baked GLB animation library wired",
						lucia_ap != null and is_instance_valid(lucia_ap)
						and (lucia_ap as AnimationPlayer).has_animation("Jog_Fwd")
						and (lucia_ap as AnimationPlayer).has_animation("Fall"))
					_save("pt_lucia")
				if not _shot.has("pt_mid_match") and int(tm.rep) >= 3 and rep_phase == "run":
					_save("pt_mid_match")
				if _state == "drive2" and not _shot.has("pt_series_match2") \
						and int(tm.rep) == 1 and rep_phase == "run":
					_save("pt_series_match2")
			if sc.call("is_finished"):
				_release_all()
				_final_wait += 1
				if _final_wait >= 40:
					_final_wait = 0
					if _state == "drive1":
						var wins: Array = sc.get("series_wins")
						_series_after_m1 = int(wins[0]) + int(wins[1])
						check("series point banked after match 1",
							_series_after_m1 == 1, str(wins))
						_save("pt_final")
						var nb := _find_button(sc, "NEXT MATCH")
						if nb == null:
							nb = _find_button(sc, "NEW SERIES")
						check("final panel advance button present", nb != null,
							(nb.text if nb != null else "none"))
						if nb != null:
							_click(nb)
							_state = "wait_match2"
					else:
						_save("pt_final2")
						var wins2: Array = sc.get("series_wins")
						check("series bookkeeping after match 2",
							int(wins2[0]) + int(wins2[1]) >= 1, str(wins2))
						var back := _find_button(sc, "BACK TO HUB")
						check("BACK TO HUB present", back != null)
						if back != null:
							_click(back)
							_state = "wait_hub2"
		"wait_match2":
			if sc != null and sc.name == "TeamBattle" \
					and String(sc.get("rep_phase")) != "finished" \
					and String(sc.get("rep_phase")) != "menu":
				_click_pending = null
				check("NEXT MATCH started series match 2", true,
					String(sc.get("rep_phase")))
				_last_rep = -1
				_state = "drive2"
			elif sc != null and sc.name == "TeamBattle" \
					and String(sc.get("rep_phase")) == "finished":
				_click_fallback_if_stuck("wait_match2")
		"wait_hub2":
			if sc != null and sc.name == "Hub":
				_click_pending = null
				check("BACK TO HUB returned to the hub", true)
				_save("pt_back_hub")
				print("PLAYTHROUGH RESULT: presses_injected=", _presses,
					" series_after_m1=", _series_after_m1,
					" shots=", _shot.keys(), " failures=", failures)
				get_tree().quit(failures)
			elif sc != null and sc.name == "TeamBattle":
				_click_fallback_if_stuck("wait_hub2")
