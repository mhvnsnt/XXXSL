extends Node
## Screenshot runner for the Mascot Fight mini-game (needs a display —
## run under xvfb, NOT --headless). Loads the mascot-fight wrapper
## scene in AI-vs-AI demo mode, force-triggers team 0's mascot during
## the first live rep, saves screenshots/mascot_fight_action.png
## mid-brawl and screenshots/mascot_fight_resume.png on the first run
## frame after the fight ends (the frozen rep, resumed), then quits
## once the match finishes (or on timeout after both shots).
## Usage: godot --path . res://tests/mascot_fight_capture.tscn -- [--seed N]

var _scene: Node
var _frames := 0
var _triggered := false
var _shot_fight := false
var _shot_ko := false
var _shot_resume := false
var _fight_frames := 0
var _resume_frames := 0
var _after_frames := 0
var _seed := 42

func _ready() -> void:
	Engine.time_scale = 10.0
	var args := OS.get_cmdline_user_args()
	var i := 0
	while i < args.size():
		if args[i] == "--seed" and i + 1 < args.size():
			_seed = int(args[i + 1])
		i += 1
	var ps = load("res://league/mascot_fight/mascot_fight.tscn")
	if ps == null:
		push_error("mascot_fight_capture: scene failed to load")
		get_tree().quit(3)
		return
	_scene = ps.instantiate()
	add_child(_scene)
	_scene.start_demo(_seed)
	print("mascot_fight_capture: demo running, seed=", _seed)

func _save(name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/" + name + ".png"
	var err := img.save_png(path)
	print("mascot_fight_capture: saved ", path, " err=", err, " size=", img.get_size())

func _process(_delta: float) -> void:
	_frames += 1
	if _scene == null:
		return
	if not _triggered and _scene.rep_phase == "run" and _scene.tm != null \
			and _scene.tm.phase == "live":
		_triggered = _scene.trigger_mascot_fight(0)
		print("mascot_fight_capture: triggered=", _triggered)
	if _triggered and _scene.mascot_phase == "fight":
		_fight_frames += 1
		# Let the brawl develop (hits landed, bars down) before the
		# shot — but rendering under xvfb runs at few fps, so the
		# frame budget is small; the celebrate fallback below covers
		# a fight that ends before the budget does.
		if not _shot_fight and _fight_frames > 25:
			_save("mascot_fight_action")
			_shot_fight = true
	if _triggered and not _shot_ko and _scene.mascot_phase == "celebrate":
		_save("mascot_fight_ko")
		_shot_ko = true
		if not _shot_fight:
			_shot_fight = true # resume shot keys off either
	if _shot_fight and not _shot_resume and _scene.mascot_phase == "":
		_resume_frames += 1
		if _resume_frames > 20:
			_save("mascot_fight_resume")
			_shot_resume = true
	if _shot_resume:
		_after_frames += 1
		if _after_frames > 30:
			get_tree().quit(0)
	if _frames > 30000:
		push_error("mascot_fight_capture: timeout shots=%s/%s" % [_shot_fight, _shot_resume])
		get_tree().quit(5)
