extends Node
## Laura vs Karlach screenshot runner v2 (needs a real display - run under xvfb).
## Manual-tick method (same loop as the proven headless bout): the fight manager's
## physics is driven by hand, 30 ticks per rendered frame, so screenshot timing does
## not depend on this machine's slow software rendering. AIControllers drive both
## girls (Hard). Saves a shot every 600 ticks once the FIGHT phase starts.

var _fight = null
var _ticks := 0
var _shot := 0
var _ready_to_run := false
const SHOT_EVERY := 600
const MAX_SHOTS := 6
const TICKS_PER_FRAME := 30

func _ready() -> void:
	var gs = get_node("/root/GameState")
	var laura: CharacterData = null
	var karlach: CharacterData = null
	for c in gs.roster:
		if c.id == &"laura":
			laura = c
		elif c.id == &"karlach":
			karlach = c
	if laura == null or karlach == null:
		push_error("lk_capture_b: laura or karlach missing from roster")
		get_tree().quit(2)
		return
	gs.mode = gs.Mode.VS_CPU
	gs.player_character = laura
	gs.p2_character = karlach
	gs.stage_path = gs.DEFAULT_STAGE
	gs.match_seed = 12345
	var ps = load("res://modules/fighter3d/scenes/fight.tscn")
	if ps == null:
		push_error("lk_capture_b: failed to load fight.tscn")
		get_tree().quit(3)
		return
	_fight = ps.instantiate()
	add_child(_fight)
	# Wait for both fighters to spawn, then take over the ticking.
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
	print("lk_capture_b: manual-tick bout running")

func _process(_delta: float) -> void:
	if not _ready_to_run or _fight == null:
		return
	for i in TICKS_PER_FRAME:
		_fight._physics_process(1.0 / 60.0)
		_ticks += 1
		if _fight.phase == _fight.Phase.FIGHT and _ticks % SHOT_EVERY == 0 and _shot < MAX_SHOTS:
			_shot += 1
			var img := get_viewport().get_texture().get_image()
			var path := "res://screenshots/laura_vs_karlach_%02d.png" % _shot
			var err := img.save_png(path)
			var p1: Fighter = _fight.fighters[0]
			var p2: Fighter = _fight.fighters[1]
			print("lk_capture_b: saved ", path, " err=", err, " tick=", _ticks,
				" laura_hp=", p1.health, " karlach_hp=", p2.health,
				" states=", p1.state, "/", p2.state)
			if _shot >= MAX_SHOTS:
				get_tree().quit(0 if err == OK else 4)
				return
