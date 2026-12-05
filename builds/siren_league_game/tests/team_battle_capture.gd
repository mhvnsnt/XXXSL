extends Node
## Screenshot runner for Team Route Battle (needs a display — run under
## xvfb, NOT --headless). Loads the team battle scene in AI-vs-AI demo
## mode, saves screenshots/team_battle_rep.png during a live rep and
## screenshots/team_battle_final.png on the final screen, then quits.
## Usage: godot --path . res://tests/team_battle_capture.tscn -- [--seed N]

var _scene: Node
var _frames := 0
var _shot_rep := false
var _shot_final := false
var _final_wait := 0

func _ready() -> void:
	Engine.time_scale = 6.0
	var seed_value := 20261203
	var args := OS.get_cmdline_user_args()
	var i := 0
	while i < args.size():
		if args[i] == "--seed" and i + 1 < args.size():
			seed_value = int(args[i + 1])
		i += 1
	var ps = load("res://league/team_battle/team_battle.tscn")
	if ps == null:
		push_error("team_battle_capture: scene failed to load")
		get_tree().quit(3)
		return
	_scene = ps.instantiate()
	add_child(_scene)
	_scene.start_demo(seed_value)
	print("team_battle_capture: demo running, seed=", seed_value)

func _save(name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + name + ".png"
	var err := img.save_png(path)
	print("team_battle_capture: saved ", path, " err=", err, " size=", img.get_size())

func _process(_delta: float) -> void:
	_frames += 1
	if _scene == null:
		return
	if not _shot_rep and _scene.rep_phase == "run" and _scene.tm != null \
			and _scene.tm.rep >= 2 and _frames > 45:
		# Wait until the two girls close in, so the shot frames the
		# actual contest (camera settled on the midpoint), not the
		# attacker's start spot. Fallback: any run frame after 4000.
		var close := false
		var atk = _scene.get("_atk")
		var def = _scene.get("_def")
		if typeof(atk) == TYPE_DICTIONARY and typeof(def) == TYPE_DICTIONARY \
				and atk.has("root") and def.has("root"):
			var d: float = ((atk["root"] as Node3D).global_position
				- (def["root"] as Node3D).global_position).length()
			close = d < 8.0
		if close or _frames > 4000:
			_save("team_battle_rep")
			_shot_rep = true
	if _scene.is_finished():
		_final_wait += 1
		if not _shot_final and _final_wait >= 40:
			_save("team_battle_final")
			_shot_final = true
			get_tree().quit(0)
	if _frames > 20000:
		push_error("team_battle_capture: timeout")
		get_tree().quit(5)
