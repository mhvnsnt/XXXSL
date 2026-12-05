extends Node
## 3D Fighter SHOWCASE capture runner (needs a real display — run under xvfb,
## NOT --headless). Stock fighters only: presets GameState to a VS_CPU match
## between two stock fighters, swaps P1 to a Hard AIController (the same trick
## DEMO mode uses), trims both health pools so a full match — intro, exchanges,
## knockdown, K.O., round 2, match point, victory pose — plays out in a couple
## of minutes, and saves a story sequence of screenshots into
## screenshots/showcase/ as the story beats happen.
## Usage: godot --path . res://tests/showcase_capture.tscn -- \
##   [--p1 jin] [--p2 mira] [--seed 7] [--health 420] [--scale 2.0] [--steps 32]
## On slow software-rendered machines, --steps 32 lets each rendered frame
## advance the simulation up to 32 physics ticks so a full match completes in
## minutes instead of crawling; use the default 8 for real-time pacing.
## Video: add Godot's own movie writer on the command line:
##   godot --path . --write-movie screenshots/showcase/showcase_fight.avi \
##     --fixed-fps 30 res://tests/showcase_capture.tscn -- --scale 1.0

var _m: Node # FightManager
var _frames := 0
var _health := 420
var _seed := 7
var _swapped := false
var _shots: Dictionary = {}
var _pending: Array = [] # [{name, at_frame}]
var _done := false

func _ready() -> void:
	var p1_id := "jin"
	var p2_id := "mira"
	var scale := 2.0
	var steps := 8
	var args := OS.get_cmdline_user_args()
	var i := 0
	while i < args.size():
		match args[i]:
			"--p1": p1_id = args[i + 1]
			"--p2": p2_id = args[i + 1]
			"--seed": _seed = int(args[i + 1])
			"--health": _health = int(args[i + 1])
			"--scale": scale = float(args[i + 1])
			"--steps": steps = int(args[i + 1])
		i += 1
	Engine.time_scale = scale
	Engine.max_physics_steps_per_frame = steps
	DirAccess.make_dir_recursive_absolute("res://screenshots/showcase")
	var gs = get_node("/root/GameState")
	gs.mode = gs.Mode.VS_CPU
	for c in gs.roster:
		if c.id == StringName(p1_id):
			gs.player_character = c
		if c.id == StringName(p2_id):
			gs.p2_character = c
	gs.stage_path = gs.DEFAULT_STAGE
	gs.match_seed = _seed
	var ps = load("res://modules/fighter3d/scenes/fight.tscn")
	if ps == null:
		push_error("showcase_capture: fight scene failed to load")
		get_tree().quit(3)
		return
	_m = ps.instantiate()
	add_child(_m)
	_m.hit_landed.connect(_on_hit_landed)
	_m.round_ended.connect(_on_round_ended)
	_m.super_flash.connect(_on_super_flash)
	print("showcase_capture: ", p1_id, " vs ", p2_id, " seed=", _seed, " health=", _health)

func _schedule(name: String, delay_frames: int) -> void:
	if _shots.has(name):
		return
	_shots[name] = true # claimed; removed again if the save fails
	_pending.append({"name": name, "at": _frames + delay_frames})

func _save(name: String) -> void:
	var img := get_viewport().get_texture().get_image()
	var path := "res://screenshots/showcase/" + name + ".png"
	var err := img.save_png(path)
	print("showcase_capture: saved ", path, " err=", err, " size=", img.get_size())
	if err != OK:
		_shots.erase(name)

func _on_hit_landed(_atk: Fighter, _def: Fighter, move: MoveData, _r: Fighter.HitResult) -> void:
	_schedule("showcase_02_first_exchange", 4)
	if move.damage >= 75:
		_schedule("showcase_03_heavy_hit", 3)

func _on_round_ended(_w: Fighter, reason: String) -> void:
	print("showcase_capture: round ended: ", reason)
	if reason == "K.O.":
		_schedule("showcase_05_ko", 6) # the banner is up immediately; a long delay misses it

func _on_super_flash(_f: Fighter, _move: MoveData) -> void:
	_schedule("showcase_07_super", 50) # just after the freeze, mid-super

func _process(_delta: float) -> void:
	if _m == null or _done:
		return
	_frames += 1
	# Fire any scheduled shots whose moment has come.
	for p in _pending.duplicate():
		if _frames >= int(p["at"]):
			_pending.erase(p)
			_save(p["name"])
	if _m.phase == _m.Phase.INTRO and _frames > 40:
		_schedule("showcase_01_intro", 0)
	if not _swapped and _m.phase == _m.Phase.INTRO and _frames > 10:
		# P1 becomes a second CPU (DEMO mode's own trick), and both pools are
		# trimmed so the K.O. arrives inside the capture window. Round 2 starts
		# at full (trimmed) health again because _reset_round refills to
		# max_health — so also cap max_health itself.
		var p1_ai := AIController.new(AIController.Difficulty.HARD, _seed + 1)
		_m.fighters[0].controller = p1_ai
		p1_ai.attach(_m.fighters[0])
		for f in _m.fighters:
			f.data = f.data.duplicate()
			f.data.max_health = _health
			f.health = _health
			f.health_changed.emit(f.health, f.data.max_health)
		_swapped = true
		print("showcase_capture: P1 -> AI, health pools set to ", _health)
	if _swapped:
		for f in _m.fighters:
			if f.state == Fighter.State.KNOCKDOWN:
				_schedule("showcase_04_knockdown", 25) # past the hit-freeze, mid-fall
	if _m.round_number == 2 and _m.phase == _m.Phase.FIGHT and _m.phase_ticks > 30:
		_schedule("showcase_06_round2", 0)
	if _m.phase == _m.Phase.MATCH_OVER and _m.phase_ticks > 50:
		_schedule("showcase_08_victory", 0)
		if _m.phase_ticks > 200:
			_finish()
	if _frames > 30000: # hard stop: ~8 min at scale 2 — report what we got
		print("showcase_capture: TIMEOUT, shots claimed: ", _shots.keys())
		_finish()

func _finish() -> void:
	_done = true
	print("showcase_capture: DONE shots=", _shots.keys())
	get_tree().quit(0)
