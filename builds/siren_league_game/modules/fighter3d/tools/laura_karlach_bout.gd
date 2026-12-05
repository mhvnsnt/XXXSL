extends SceneTree
## Second-girl fight proof: Laura Matsuda (P1) vs Karlach (P2), CPU vs CPU, headless.
## Same hookup as balance_sim.gd: GameState picks the two CharacterData resources,
## fight.tscn spawns them, an AIController drives each side, and the simulation is
## ticked by hand at 60 Hz so the whole match runs without a display.
##
## Run: Godot_v4.7-stable_mono_linux_x86_64 --headless --path . \
##        -s res://modules/fighter3d/tools/laura_karlach_bout.gd
## Prints BOUT_RESULT lines; exit code 0 only if the match completes with a winner.

const TICK_CAP := 5 * 120 * 60 # same cap as balance_sim

var _m
var _hits := [0, 0]
var _blocked := [0, 0]
var _throws := [0, 0]
var _knockdowns := [0, 0] # times this fighter was knocked down
var _first_blood := ""

func _initialize() -> void:
	await process_frame
	ReplayRecorder.enabled = false
	var gs = root.get_node("GameState")
	gs.mode = gs.Mode.VS_CPU
	gs.stage_path = gs.DEFAULT_STAGE
	var laura: CharacterData = null
	var karlach: CharacterData = null
	for c: CharacterData in gs.roster:
		if c.id == &"laura":
			laura = c
		elif c.id == &"karlach":
			karlach = c
	if laura == null or karlach == null:
		push_error("bout: laura or karlach missing from roster")
		quit(2)
		return
	print("BOUT_SETUP P1=%s health=%d | P2=%s health=%d" % [
		laura.display_name, laura.max_health, karlach.display_name, karlach.max_health])
	gs.player_character = laura
	gs.p2_character = karlach
	change_scene_to_file("res://modules/fighter3d/scenes/fight.tscn")
	await process_frame
	_m = current_scene
	# Wait (up to ~30 s of frames) for the fight scene to finish spawning both
	# fighters; model/texture streaming can take longer than a fixed frame count.
	var waited := 0
	while (_m == null or _m.fighters.size() < 2) and waited < 1800:
		await process_frame
		waited += 1
		_m = current_scene
	printerr("BOUT_WAITED_FRAMES ", waited)
	if _m == null or _m.fighters.size() < 2:
		push_error("bout: fighters never spawned")
		quit(5)
		return
	_m.set_physics_process(false)
	var p1: Fighter = _m.fighters[0]
	var p2: Fighter = _m.fighters[1]
	var ai1 := AIController.new(AIController.Difficulty.HARD, 4242)
	ai1.attach(p1)
	var ai2 := AIController.new(AIController.Difficulty.HARD, 9001)
	ai2.attach(p2)
	p1.controller = ai1
	p2.controller = ai2
	var fighters := [p1, p2]
	_m.hit_landed.connect(func(attacker: Fighter, _defender: Fighter, _move: MoveData, result: Fighter.HitResult) -> void:
		var side := fighters.find(attacker)
		if result == Fighter.HitResult.BLOCKED:
			_blocked[side] += 1
		else:
			_hits[side] += 1
			if _first_blood == "":
				_first_blood = attacker.data.display_name)
	_m.throw_landed.connect(func(attacker: Fighter, _defender: Fighter) -> void:
		_throws[fighters.find(attacker)] += 1)
	_m.start_match()
	var prev_state := [p1.state, p2.state]
	var ticks := 0
	while _m.phase != _m.Phase.MATCH_OVER and ticks < TICK_CAP:
		_m._physics_process(1.0 / 60.0)
		ticks += 1
		for i in 2:
			var st = fighters[i].state
			if st != prev_state[i] and (st == Fighter.State.KNOCKDOWN or st == Fighter.State.KO):
				_knockdowns[i] += 1
			prev_state[i] = st
	var ok: bool = _m.phase == _m.Phase.MATCH_OVER and _m.match_winner != null
	print("BOUT_TICKS %d (%.1f s of sim)" % [ticks, ticks / 60.0])
	print("BOUT_HITS laura=%d (blocked %d) karlach=%d (blocked %d)" % [_hits[0], _blocked[0], _hits[1], _blocked[1]])
	print("BOUT_THROWS laura=%d karlach=%d" % [_throws[0], _throws[1]])
	print("BOUT_KNOCKDOWNS_SUFFERED laura=%d karlach=%d" % [_knockdowns[0], _knockdowns[1]])
	print("BOUT_FIRST_BLOOD %s" % _first_blood)
	print("BOUT_ROUNDS laura=%d karlach=%d" % [_m.round_wins[0], _m.round_wins[1]])
	if _m.match_winner != null:
		print("BOUT_WINNER %s (health left %d)" % [_m.match_winner.data.display_name, _m.match_winner.health])
	print("BOUT_RESULT %s" % ("OK" if ok else "INCOMPLETE"))
	quit(0 if ok else 3)
