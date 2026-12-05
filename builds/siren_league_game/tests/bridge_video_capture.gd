extends Node
## Laura vs Karlach bout VIDEO runner (needs a display - run under xvfb).
## Same manual-tick method as the screenshot runner, but captures EVERY
## rendered frame: 2 physics ticks per frame = 30 fps video of a 60 Hz fight.
## Frames land in ~/workspace/bridge_frames_v2/ as PNGs; assemble with ffmpeg.
## Stops at the first KO / round end, or after MAX_FRAMES.

var _fight = null
var _ticks := 0
var _frame := 0
var _fight_ticks := 0
var _ready_to_run := false
const TICKS_PER_FRAME := 2
const MAX_FRAMES := 750 # 25 seconds of fight
const OUT_DIR := "/home/hatch/workspace/bridge_frames_v2"

func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(OUT_DIR)
	var gs = get_node("/root/GameState")
	var laura: CharacterData = null
	var karlach: CharacterData = null
	for c in gs.roster:
		if c.id == &"laura":
			laura = c
		elif c.id == &"karlach":
			karlach = c
	if laura == null or karlach == null:
		push_error("bridge_video: laura or karlach missing from roster")
		get_tree().quit(2)
		return
	gs.mode = gs.Mode.VS_CPU
	gs.player_character = laura
	gs.p2_character = karlach
	gs.stage_path = gs.DEFAULT_STAGE
	gs.match_seed = 12345
	var ps = load("res://modules/fighter3d/scenes/fight.tscn")
	if ps == null:
		push_error("bridge_video: failed to load fight.tscn")
		get_tree().quit(3)
		return
	_fight = ps.instantiate()
	add_child(_fight)
	while _fight.fighters.size() < 2:
		await get_tree().process_frame
	_fight.set_physics_process(false)
	var p1: Fighter = _fight.fighters[0]
	var p2: Fighter = _fight.fighters[1]
	var ai1 := AIController.new(AIController.Difficulty.HARD, 4242)
	ai1.attach(p1)
	var ai2 := AIController.new(AIController.Difficulty.HARD, 9001)
	ai2.attach(p2)
	p1.controller = ai1
	p2.controller = ai2
	_fight.start_match()
	_ready_to_run = true
	print("bridge_video: running")

func _process(_delta: float) -> void:
	if not _ready_to_run or _fight == null:
		return
	for i in TICKS_PER_FRAME:
		_fight._physics_process(1.0 / 60.0)
		_ticks += 1
		if _fight.phase == _fight.Phase.FIGHT:
			_fight_ticks += 1
	if _fight.phase != _fight.Phase.FIGHT and _fight_ticks < 120:
		return # still in intro
	var img := get_viewport().get_texture().get_image()
	_frame += 1
	var err := img.save_png("%s/frame_%05d.png" % [OUT_DIR, _frame])
	if _frame % 150 == 0:
		var p1: Fighter = _fight.fighters[0]
		var p2: Fighter = _fight.fighters[1]
		print("bridge_video: frame=", _frame, " err=", err, " laura_hp=", p1.health,
			" karlach_hp=", p2.health, " states=", p1.state, "/", p2.state)
	var done := _frame >= MAX_FRAMES
	if _fight.phase != _fight.Phase.FIGHT and _fight_ticks >= 120:
		done = true # round/match ended
	if done:
		print("bridge_video: DONE frames=", _frame, " fight_ticks=", _fight_ticks)
		get_tree().quit(0)
