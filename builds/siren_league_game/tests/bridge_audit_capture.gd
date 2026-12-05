extends Node
## Per-girl fighter audit runner (needs a display - run under xvfb).
## Usage: set env GIRL_ID=<character id>; the girl fights Karlach (or Laura,
## if the girl IS Karlach) under Hard AI for ~20 s of manual ticks and saves
## two mid-fight screenshots to res://screenshots/audit_<girl>_<n>.png.
## Prints the retarget bridge verdict for the girl (ok / flat-rig warning).

var _fight = null
var _ticks := 0
var _shot := 0
var _ready_to_run := false
var _girl := ""
const SHOT_TICKS := [600, 1200]
const TICKS_PER_FRAME := 30

func _ready() -> void:
	_girl = OS.get_environment("GIRL_ID")
	var gs = get_node("/root/GameState")
	var girl: CharacterData = null
	var dummy: CharacterData = null
	for c in gs.roster:
		if c.id == StringName(_girl):
			girl = c
		elif c.id == &"karlach" and _girl != "karlach":
			dummy = c
		elif c.id == &"laura" and _girl == "karlach":
			dummy = c
	if girl == null or dummy == null:
		push_error("bridge_audit: girl/dummy missing: " + _girl)
		get_tree().quit(2)
		return
	gs.mode = gs.Mode.VS_CPU
	gs.player_character = girl
	gs.p2_character = dummy
	gs.stage_path = gs.DEFAULT_STAGE
	gs.match_seed = 777
	var ps = load("res://modules/fighter3d/scenes/fight.tscn")
	if ps == null:
		push_error("bridge_audit: failed to load fight.tscn")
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
	var model = p1.model
	if model != null and model._bridge != null:
		print("bridge_audit: girl=", _girl, " bridge_ok=", model._bridge.ok,
			" warning=", model._bridge.rig_warning)
	else:
		print("bridge_audit: girl=", _girl, " bridge=MISSING")
	_fight.start_match()
	_ready_to_run = true

func _process(_delta: float) -> void:
	if not _ready_to_run or _fight == null:
		return
	for i in TICKS_PER_FRAME:
		_fight._physics_process(1.0 / 60.0)
		_ticks += 1
		if _fight.phase == _fight.Phase.FIGHT and _shot < SHOT_TICKS.size() and _ticks >= SHOT_TICKS[_shot]:
			_shot += 1
			var img := get_viewport().get_texture().get_image()
			var path := "res://screenshots/audit_%s_%d.png" % [_girl, _shot]
			var err := img.save_png(path)
			print("bridge_audit: saved ", path, " err=", err, " tick=", _ticks)
			if _shot >= SHOT_TICKS.size():
				get_tree().quit(0 if err == OK else 4)
				return
