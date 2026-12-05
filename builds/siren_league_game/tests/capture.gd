extends Node
## Screenshot capture runner (needs a real display - run under xvfb, NOT --headless).
## Usage: godot --path . res://tests/capture.tscn -- --scene <res://...> --out <name> [--setup fight]
## Loads the target scene as a child, waits, saves the viewport to screenshots/<name>.png, quits.

var _frames := 0
var _out := "capture"
var _setup := ""

func _ready() -> void:
	var args := OS.get_cmdline_user_args()
	var scene_path := ""
	var i := 0
	while i < args.size():
		if args[i] == "--scene" and i + 1 < args.size():
			scene_path = args[i + 1]
		elif args[i] == "--out" and i + 1 < args.size():
			_out = args[i + 1]
		elif args[i] == "--setup" and i + 1 < args.size():
			_setup = args[i + 1]
		i += 1
	if scene_path == "":
		push_error("capture: no --scene given")
		get_tree().quit(2)
		return
	if _setup == "fight":
		_setup_fight()
	elif _setup == "fight_stock":
		_setup_fight_stock()
	var ps = load(scene_path)
	if ps == null:
		push_error("capture: failed to load " + scene_path)
		get_tree().quit(3)
		return
	add_child(ps.instantiate())
	print("capture: running ", scene_path)

func _setup_fight() -> void:
	# Preset GameState so fight.tscn can start: Laura (P1) vs a stock CPU pick.
	var gs = get_node("/root/GameState")
	for c in gs.roster:
		if c.id == &"laura":
			gs.player_character = c
	gs.mode = 0 # best guess; fight manager reads mode-specific fields defensively

func _setup_fight_stock() -> void:
	# Stock fighter whose rig matches the shared UAL clips (no retarget gap):
	# proves the fight scene itself runs clean.
	var gs = get_node("/root/GameState")
	for c in gs.roster:
		if c.id == &"jin":
			gs.player_character = c
	gs.mode = 0

func _process(_delta: float) -> void:
	_frames += 1
	if _frames == 150: # ~2.5 s in: intros playing, models posed
		var img := get_viewport().get_texture().get_image()
		var path := "res://screenshots/" + _out + ".png"
		var err := img.save_png(path)
		print("capture: saved ", path, " err=", err, " size=", img.get_size())
		get_tree().quit(0 if err == OK else 4)
