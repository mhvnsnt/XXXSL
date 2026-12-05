extends Node
## fighter3d visual-tour capture runner (needs a real display - run under xvfb, NOT --headless).
## Usage:
##   godot --path . res://modules/fighter3d/tools/tour_capture.tscn -- --shot <preset> [--out <name>] [--frames N]
##   godot --path . res://modules/fighter3d/tools/tour_capture.tscn -- --shot burst [--burst_dir <abs path>]
## Single shots save to res://screenshots/<out>.png. Burst mode runs a DEMO fight and
## saves a numbered frame every BURST_EVERY frames between BURST_FROM and BURST_TO so a
## super/cutin moment can be picked out afterwards.
## Presets: select, menu, arcade_vs, training, fight_ring, fight_beach, fight_temple, fight_train, burst

const F3 := "res://modules/fighter3d/"
const BURST_EVERY := 45
const BURST_FROM := 600
const BURST_TO := 6000

var _frames := 0
var _shot := ""
var _out := ""
var _at := 150
var _burst_dir := ""

func _ready() -> void:
	var args := OS.get_cmdline_user_args()
	var i := 0
	while i < args.size():
		if args[i] == "--shot" and i + 1 < args.size():
			_shot = args[i + 1]
		elif args[i] == "--out" and i + 1 < args.size():
			_out = args[i + 1]
		elif args[i] == "--frames" and i + 1 < args.size():
			_at = int(args[i + 1])
		elif args[i] == "--burst_dir" and i + 1 < args.size():
			_burst_dir = args[i + 1]
		i += 1
	if _out == "":
		_out = "fighter3d_" + _shot
	var scene_path := _configure()
	if scene_path == "":
		push_error("tour_capture: unknown shot preset '" + _shot + "'")
		get_tree().quit(2)
		return
	var ps = load(scene_path)
	if ps == null:
		push_error("tour_capture: failed to load " + scene_path)
		get_tree().quit(3)
		return
	add_child(ps.instantiate())
	print("tour_capture: running ", _shot, " -> ", scene_path)

func _char(gs: Node, id: StringName) -> Resource:
	for c in gs.roster:
		if c.id == id:
			return c
	return null

func _fight(gs: Node, p1: StringName, p2: StringName, stage: String, mode: int) -> String:
	gs.player_character = _char(gs, p1)
	gs.p2_character = _char(gs, p2)
	gs.stage_path = stage
	gs.mode = mode
	gs.match_seed = 7
	return F3 + "scenes/fight.tscn"

func _configure() -> String:
	var gs = get_node("/root/GameState")
	match _shot:
		"select":
			return F3 + "scenes/character_select.tscn"
		"menu":
			return F3 + "scenes/main_menu.tscn"
		"arcade_vs":
			gs.mode = gs.Mode.ARCADE
			gs.start_arcade(_char(gs, &"jin"))
			return F3 + "scenes/vs_screen.tscn"
		"training":
			if _at == 150:
				_at = 300
			return _fight(gs, &"jin", &"brutus", gs.DEFAULT_STAGE, gs.Mode.TRAINING)
		"fight_ring":
			return _fight(gs, &"brutus", &"valka", gs.DEFAULT_STAGE, gs.Mode.DEMO)
		"fight_beach":
			return _fight(gs, &"mira", &"rhea", gs.BEACH_STAGE, gs.Mode.DEMO)
		"fight_temple":
			return _fight(gs, &"aelia", &"lian", gs.TEMPLE_STAGE, gs.Mode.DEMO)
		"fight_train":
			return _fight(gs, &"jin", &"kenji", gs.TRAIN_STAGE, gs.Mode.DEMO)
		"burst":
			_fight(gs, &"mira", &"kenji", gs.MARKET_STAGE, gs.Mode.DEMO)
			return F3 + "scenes/fight.tscn"
	return ""

func _save(path: String) -> int:
	var img := get_viewport().get_texture().get_image()
	var err := img.save_png(path)
	print("tour_capture: saved ", path, " err=", err, " size=", img.get_size(), " frame=", _frames)
	return err

func _process(_delta: float) -> void:
	_frames += 1
	if _shot == "burst":
		if _frames >= BURST_FROM and _frames <= BURST_TO and _frames % BURST_EVERY == 0:
			_save(_burst_dir + "/f%04d.png" % _frames)
		if _frames > BURST_TO:
			get_tree().quit(0)
		return
	if _frames == _at:
		var err := _save("res://screenshots/" + _out + ".png")
		get_tree().quit(0 if err == OK else 4)
